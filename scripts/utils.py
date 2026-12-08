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


def rank_articles(client, articles: list[dict], model: str, criteria: str) -> list[dict]:
    """
    要約対象を選ぶ前に、全記事をタイトルと概要だけで一括採点し、高得点順に並べ替えて返す。

    要約できる件数には上限があるため、フィードの並び順ではなく内容で選べるようにする。
    採点に失敗した場合は元の並びのまま返す（呼び出し側は従来どおりの選び方になる）。
    """
    if len(articles) < 2:
        return articles

    lines = []
    for i, a in enumerate(articles, start=1):
        snippet = " ".join((a.get("summary") or a.get("body") or "").split())[:160]
        lines.append(f"{i}. [{a.get('source', '')}] {a.get('title', '')} — {snippet}")

    prompt = (
        "以下は今日収集した記事の一覧です。各記事を 1〜10 の整数で採点してください。\n\n"
        f"{criteria}\n\n"
        "同じ出来事を扱う記事が複数ある場合は、最も一次情報に近い1件を高くし、残りは下げてください。\n"
        "必ず JSON オブジェクトのみを返してください。キーは記事番号、値は点数です（例: {\"1\": 7, \"2\": 3}）。\n\n"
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
        scores = {int(k): int(v) for k, v in raw.items()}
    except Exception as e:
        print(f"[warn] triage failed, falling back to feed order: {e}")
        return articles

    if len(scores) < len(articles) * 0.8:
        print(f"[warn] triage returned {len(scores)}/{len(articles)} scores, falling back to feed order")
        return articles

    for i, a in enumerate(articles, start=1):
        a["triage_score"] = max(1, min(10, scores.get(i, 1)))

    print(f"[info] triage scored {len(articles)} articles")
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
