"""
utils.py — 複数モジュールで共有するユーティリティ関数
"""

import json
import time


def extract_text_from_message(msg) -> str:
    """Claude API レスポンスからテキスト部分を抽出する。"""
    return "".join(
        block.text for block in msg.content
        if getattr(block, "type", "") == "text"
    ).strip()


def clean_json_text(text: str) -> str:
    """Claude API レスポンスから JSON 文字列を抽出する。
    コードブロック（```json ... ```）のマーカーを除去する。"""
    text = text.strip()
    if text.startswith("```json"):
        text = text[len("```json"):].strip()
    elif text.startswith("```"):
        text = text[len("```"):].strip()
    if text.endswith("```"):
        text = text[:-3].strip()
    return text


def _merge_duplicate_groups(articles: list[dict], groups) -> list[dict]:
    """同じ出来事を扱う記事をまとめ、代表1件に also_reported（他の報道）を付けて残りを除く。

    代表は採点が最も高い記事。同点なら公式ソース（kind: official）、次にフィードの並び順を優先する。
    groups は採点時に返された記事番号（1始まり）のリストのリスト。不正な値は無視する。
    """
    used: set[int] = set()
    dropped: set[int] = set()
    for group in groups if isinstance(groups, list) else []:
        if not isinstance(group, list):
            continue
        idx = []
        for n in group:
            if isinstance(n, int) and 1 <= n <= len(articles) and n not in used and n not in idx:
                idx.append(n)
        if len(idx) < 2:
            continue
        used.update(idx)

        idx.sort()
        members = [articles[n - 1] for n in idx]
        rep = max(members, key=lambda m: (m.get("triage_score", 0), m.get("kind") == "official"))
        rep["also_reported"] = [
            {"title": m.get("title", ""), "source": m.get("source", ""), "link": m.get("link", "")}
            for m in members if m is not rep
        ]
        dropped.update(id(m) for m in members if m is not rep)

    return [a for a in articles if id(a) not in dropped]


def rank_articles(
    client,
    articles: list[dict],
    model: str,
    criteria: str,
    group_duplicates: bool = False,
) -> list[dict]:
    """
    要約対象を選ぶ前に、全記事をタイトルと概要だけで一括採点し、高得点順に並べ替えて返す。

    要約できる件数には上限があるため、フィードの並び順ではなく内容で選べるようにする。
    group_duplicates=True のときは、同じ出来事の記事を代表1件にまとめる（_merge_duplicate_groups）。
    採点に失敗した場合は元の並びのまま返す（呼び出し側は従来どおりの選び方になる）。
    """
    if len(articles) < 2:
        return articles

    lines = []
    for i, a in enumerate(articles, start=1):
        snippet = " ".join((a.get("summary") or a.get("body") or "").split())[:160]
        lines.append(f"{i}. [{a.get('source', '')}] {a.get('title', '')} — {snippet}")

    if group_duplicates:
        duplicate_rule = (
            "同じ出来事（同じ発表・同じ事件）を扱う記事が複数ある場合は、その記事番号を groups にまとめてください。"
            "話題が近いだけの別の出来事はまとめないでください。単独の記事は groups に入れません。\n"
            '必ず JSON オブジェクトのみを返してください（例: {"scores": {"1": 7, "2": 3, "3": 7}, "groups": [[1, 3]]}）。'
        )
    else:
        duplicate_rule = (
            "同じ出来事を扱う記事が複数ある場合は、最も一次情報に近い1件を高くし、残りは下げてください。\n"
            '必ず JSON オブジェクトのみを返してください（例: {"scores": {"1": 7, "2": 3}}）。'
        )

    prompt = (
        "以下は今日収集した記事の一覧です。各記事を 1〜10 の整数で採点してください。\n\n"
        f"{criteria}\n\n"
        f"{duplicate_rule}\n"
        "scores のキーは記事番号、値は点数です。\n\n"
        "記事一覧:\n" + "\n".join(lines)
    )

    try:
        msg = client.messages.create(
            model=model,
            # 思考分のトークンも max_tokens に含まれるため、出力量に対して余裕を持たせる
            max_tokens=len(articles) * 12 + 6000,
            messages=[{"role": "user", "content": prompt}],
        )
        raw = json.loads(clean_json_text(extract_text_from_message(msg)))
        scores = {int(k): int(v) for k, v in raw["scores"].items()}
    except Exception as e:
        print(f"[warn] triage failed, falling back to feed order: {e}")
        return articles

    if len(scores) < len(articles) * 0.8:
        print(f"[warn] triage returned {len(scores)}/{len(articles)} scores, falling back to feed order")
        return articles

    for i, a in enumerate(articles, start=1):
        a["triage_score"] = max(1, min(10, scores.get(i, 1)))

    print(f"[info] triage scored {len(articles)} articles")

    if group_duplicates:
        before = len(articles)
        articles = _merge_duplicate_groups(articles, raw.get("groups", []))
        if len(articles) < before:
            print(f"[info] triage merged {before - len(articles)} duplicate reports into {sum(1 for a in articles if a.get('also_reported'))} stories")

    # sorted は安定ソートなので、同点の記事は元の並び順を保つ
    return sorted(articles, key=lambda a: a["triage_score"], reverse=True)


def run_message_batch(
    client,
    batch_requests: list[dict],
    poll_interval: int = 15,
    timeout: int = 1200,
) -> dict | None:
    """
    Message Batches API でリクエストを一括実行する（通常のAPI呼び出しの50%のコスト）。

    引数:
        client: Anthropic クライアント
        batch_requests: [{"custom_id": ..., "params": {...}}, ...]
        poll_interval: 完了ポーリング間隔（秒）
        timeout: 完了待ちの上限（秒）

    戻り値:
        {custom_id: Message} の dict（succeeded のエントリのみ）。
        タイムアウト・送信失敗時は None（呼び出し側で逐次実行にフォールバックする）。
    """
    try:
        batch = client.messages.batches.create(requests=batch_requests)
        print(f"[info] batch submitted: {batch.id} ({len(batch_requests)} requests)")

        deadline = time.monotonic() + timeout
        while batch.processing_status != "ended":
            if time.monotonic() > deadline:
                print(f"[warn] batch {batch.id} timed out after {timeout}s, cancelling")
                try:
                    client.messages.batches.cancel(batch.id)
                except Exception:
                    pass
                return None
            time.sleep(poll_interval)
            batch = client.messages.batches.retrieve(batch.id)

        results = {}
        for entry in client.messages.batches.results(batch.id):
            if entry.result.type == "succeeded":
                results[entry.custom_id] = entry.result.message
            else:
                print(f"[warn] batch entry {entry.custom_id}: {entry.result.type}")

        print(f"[info] batch complete: {len(results)}/{len(batch_requests)} succeeded")
        return results

    except Exception as e:
        print(f"[warn] batch execution failed: {e}")
        return None
