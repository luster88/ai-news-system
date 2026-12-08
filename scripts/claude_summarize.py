"""
claude_summarize.py — Claude エコシステム記事の要約・カテゴリ分類

記事を Claude API で日本語要約し、カテゴリ・サブカテゴリ・タグを自動分類する。
既存の summarize.py のパターンを踏襲しつつ、Claude エコシステム特化のプロンプトを使用。
"""

import json
import os
from collections import Counter

from anthropic import Anthropic
from dotenv import load_dotenv

from scripts.config import get as cfg, CLAUDE_MODEL as MODEL
from scripts.claude_render import list_major_topics
from scripts.utils import extract_text_from_message, clean_json_text, run_message_batch, rank_articles

load_dotenv()

MAX_ARTICLES = cfg("claude_max_articles", 20)
MAX_PER_SOURCE = cfg("claude_max_per_source", 4)
MIN_IMPORTANCE = cfg("claude_min_importance", 4)
USE_BATCH_API = cfg("use_batch_api", True)
BATCH_POLL_TIMEOUT = cfg("batch_poll_timeout", 1200)

# カテゴリ候補
CLAUDE_CATEGORIES = [
    "releases",
    "guides",
    "tools",
    "prompts",
    "troubleshooting",
    "ecosystem",
]

# タグ候補
CLAUDE_TAG_CANDIDATES = [
    "claude-code", "claude-console", "claude-api",
    "opus", "sonnet", "haiku",
    "mcp", "release", "bugfix", "新機能",
    "setup", "windows", "mac", "linux", "vscode",
    "prompt", "pricing", "performance",
    "cursor", "copilot", "cowork",
]

SYSTEM_PROMPT = """\
あなたは Claude エコシステムの専門情報アナリストです。
与えられた記事を分析し、必ず以下の JSON 形式のみで出力してください。
JSON 以外のテキスト（説明文やマークダウン）は絶対に含めないでください。

{
  "summary": "日本語で3-5文の要約",
  "category": "releases | guides | tools | prompts | troubleshooting | ecosystem",
  "subcategory": "カテゴリ内の細分類（kebab-case、例: claude-code, claude-api, setup-windows）",
  "tags": ["タグ1", "タグ2", "タグ3"],
  "importance_score": 1
}

カテゴリ判定基準:
- releases: 新バージョン、機能追加、API変更、モデルアップデート、リリースノート
- guides: セットアップ手順、使い方Tips、ワークフロー、ベストプラクティス
- tools: ツール比較、MCP サーバー、IDE連携、外部ツール情報
- prompts: プロンプトテンプレート、エンジニアリング技法、システムプロンプト
- troubleshooting: エラー対処、環境問題、バグ報告、FAQ
- ecosystem: 料金変更、コミュニティ動向、競合比較、業界ニュース

importance_score の基準:
- 9-10: Claude 公式の重大発表（新モデル・大幅な料金変更・新機能リリース）
- 7-8: 公式の機能追加・API変更・重要なアップデート
- 5-6: 有用な使い方Tips・ツール連携情報・ガイド
- 3-4: コミュニティの議論・マイナーな Tips
- 1-2: 既知情報の繰り返し・関連性の低い記事

リリースノート（ソース名が Releases で終わる、タイトルがバージョン番号の記事）の summary は、
次の3項目をこの順・この見出しで書いてください。該当がない項目は「なし」とします。
「変更点: …」「影響: …」「必要な対応: …」

tags は以下から最大3つ選択:
""" + ", ".join(CLAUDE_TAG_CANDIDATES)


# 要約前の一括採点（rank_articles）に渡す基準。SYSTEM_PROMPT の importance_score と同じ物差しにする
TRIAGE_CRITERIA = """採点基準（Claude / Anthropic を使う開発者にとっての重要度）:
- 9〜10: Claude 公式の重大発表（新モデル・大幅な料金変更・新機能リリース）
- 7〜8: 公式の機能追加・API変更・重要なアップデート、利用に影響する障害や仕様変更
- 5〜6: 有用な使い方Tips・ツール連携情報・ガイド
- 3〜4: コミュニティの議論・マイナーな Tips
- 1〜2: 既知情報の繰り返し・Claude との関連が薄い記事・宣伝"""


def _safe_parse_claude_json(text: str) -> dict:
    """Claude API のレスポンスを安全にパースする。"""
    cleaned = clean_json_text(text)

    try:
        parsed = json.loads(cleaned)

        # category バリデーション
        category = str(parsed.get("category", "ecosystem")).strip()
        if category not in CLAUDE_CATEGORIES:
            category = "ecosystem"

        # tags バリデーション
        raw_tags = parsed.get("tags", [])
        if isinstance(raw_tags, list):
            tags = [t for t in raw_tags if isinstance(t, str) and t in CLAUDE_TAG_CANDIDATES][:3]
        else:
            tags = []

        return {
            "summary": str(parsed.get("summary", "")).strip(),
            "category": category,
            "subcategory": str(parsed.get("subcategory", "")).strip().lower().replace(" ", "-"),
            "tags": tags,
            "importance_score": max(1, min(10, int(parsed.get("importance_score", 1)))),
        }
    except Exception:
        return {
            "summary": f"[解析失敗] {cleaned[:200]}",
            "category": "ecosystem",
            "subcategory": "",
            "tags": [],
            "importance_score": 1,
        }


def _select_articles(articles: list[dict]) -> list[dict]:
    """ソース偏りを防ぎながら記事を選択する。各ソース最大 MAX_PER_SOURCE 件。"""
    selected: list[dict] = []
    source_counts: Counter = Counter()

    for article in articles:
        if len(selected) >= MAX_ARTICLES:
            break
        source = article.get("source", "unknown")
        if source_counts[source] >= MAX_PER_SOURCE:
            continue
        selected.append(article)
        source_counts[source] += 1

    return selected


def _build_claude_prompt(article: dict) -> str:
    """記事分析用のユーザープロンプトを構築する。"""
    title = article.get("title", "")
    body = article.get("body", "")
    summary = article.get("summary", "")
    source = article.get("source", "")
    link = article.get("link", "")

    # 本文がなければ summary をフォールバック
    content = body or summary or title

    return f"""以下の記事を分析してください。

タイトル: {title}
ソース: {source}
URL: {link}

本文:
{content[:2000]}"""


_FALLBACK_PARSED = {
    "category": "ecosystem",
    "subcategory": "",
    "tags": [],
    "importance_score": 1,
}


def _build_system_prompt() -> str:
    """SYSTEM_PROMPT に既存トピック一覧を付けて返す。"""
    topics = list_major_topics()
    if not topics:
        return SYSTEM_PROMPT
    lines = [f"- {cat}: {', '.join(slugs)}" for cat, slugs in topics.items()]
    return (
        SYSTEM_PROMPT
        + "\n\nsubcategory は、選んだ category の下記の既存トピックに内容が合うものがあれば、"
        + "必ずその名前をそのまま使ってください。どれにも合わない場合だけ新しい名前を付けてください。\n"
        + "既存トピック:\n" + "\n".join(lines)
    )


def _summarize_one_live(client: Anthropic, article: dict, system_prompt: str) -> dict:
    """1記事を通常のAPI呼び出しで要約する。失敗時はフォールバック値を返す。"""
    try:
        msg = client.messages.create(
            model=MODEL,
            max_tokens=2000,
            timeout=120,
            system=system_prompt,
            messages=[{"role": "user", "content": _build_claude_prompt(article)}],
        )
        return _safe_parse_claude_json(extract_text_from_message(msg))
    except Exception as e:
        title = article.get("title", "")
        print(f"[warn] claude_summarize: API error for '{title[:40]}': {e}")
        return {**_FALLBACK_PARSED, "summary": f"[要約失敗] {title}"}


def _apply_claude_summary(article: dict, parsed: dict) -> dict:
    article["summary_ja"] = parsed["summary"]
    article["category"] = parsed["category"]
    article["subcategory"] = parsed["subcategory"]
    article["tags"] = parsed["tags"]
    article["importance_score"] = parsed["importance_score"]
    return article


def summarize_claude_articles(articles: list[dict]) -> list[dict]:
    """Claude 関連記事を要約・カテゴリ分類する。

    引数:
        articles: 収集済みの記事リスト（各記事は title/link/summary/body 等を持つ）

    戻り値:
        要約済みの記事リスト（summary_ja/category/subcategory/tags/importance_score が追加済み）
    """
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError("ANTHROPIC_API_KEY is not set")

    client = Anthropic(api_key=api_key, timeout=120.0)

    # 内容で選ぶため、先に全記事を採点して高得点順に並べる（ソース上限は選択側で維持）
    articles = rank_articles(client, articles, MODEL, TRIAGE_CRITERIA)

    # ソース偏り防止付きの記事選択
    target_articles = _select_articles(articles)
    print(f"[info] claude_summarize: {len(target_articles)}/{len(articles)} articles selected (model={MODEL})")

    system_prompt = _build_system_prompt()

    # Batches API（50%コスト）で一括要約し、失敗時は従来の逐次実行にフォールバック
    batch_results = None
    if USE_BATCH_API and len(target_articles) >= 2:
        batch_requests = [
            {
                "custom_id": f"claude-{i}",
                "params": {
                    "model": MODEL,
                    "max_tokens": 2000,
                    "system": system_prompt,
                    "messages": [{"role": "user", "content": _build_claude_prompt(a)}],
                },
            }
            for i, a in enumerate(target_articles)
        ]
        batch_results = run_message_batch(client, batch_requests, timeout=BATCH_POLL_TIMEOUT)

    results = []
    for i, article in enumerate(target_articles):
        if batch_results is not None:
            msg = batch_results.get(f"claude-{i}")
            if msg is not None:
                parsed = _safe_parse_claude_json(extract_text_from_message(msg))
            else:
                # バッチで失敗したエントリのみ個別に再実行
                parsed = _summarize_one_live(client, article, system_prompt)
        else:
            parsed = _summarize_one_live(client, article, system_prompt)

        results.append(_apply_claude_summary(article, parsed))

    print(f"[info] claude_summarize: {len(results)} articles processed")

    # 全件が API エラーなら異常終了する（モデル廃止・キー失効などを「0件の正常終了」にしない。
    # ここで止めれば seen_urls も更新されず、復旧後に同じ記事を再処理できる）
    api_failures = sum(1 for a in results if a["summary_ja"].startswith("[要約失敗]"))
    if results and api_failures == len(results):
        raise RuntimeError(
            f"claude_summarize: all {api_failures} API calls failed (model={MODEL})"
        )

    # importance_score でフィルタ
    filtered = [a for a in results if a["importance_score"] >= MIN_IMPORTANCE]
    skipped = len(results) - len(filtered)
    if skipped:
        print(f"[info] claude_summarize: {skipped} articles below importance threshold ({MIN_IMPORTANCE})")

    return filtered
