"""
model_status.py — 使用中の Claude モデルの廃止予定を確認する

Anthropic 公式の廃止予定ページ（Markdown 版）の「Model status」表を読み、
設定中のモデルが Deprecated / Retired になっていないかを調べる。
metrics.py の --check（CI の健全性チェック）から呼ばれる。

使い方:
  python -m scripts.model_status     # 設定中のモデルの状態を表示
"""

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests

from scripts.config import MODEL, CLAUDE_MODEL

DEPRECATIONS_URL = "https://platform.claude.com/docs/en/about-claude/model-deprecations.md"
# サイトの「モデル廃止カレンダー」用に保存するスナップショット
MODEL_STATUS_FILE = Path(__file__).resolve().parent.parent / "data" / "model_status.json"


def parse_model_status(markdown_text: str) -> list[dict]:
    """「Model status」表の行を [{model, state, deprecated, retirement}] で返す。"""
    rows = []
    for line in markdown_text.splitlines():
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if len(cells) == 4 and cells[0].startswith("claude-") and cells[1] in {"Active", "Legacy", "Deprecated", "Retired"}:
            rows.append({
                "model": cells[0],
                "state": cells[1],
                "deprecated": cells[2],
                "retirement": cells[3],
            })
    return rows


def find_model_row(rows: list[dict], model: str) -> dict | None:
    """モデル ID に対応する行を返す。日付なしの別名（claude-sonnet-4-5）は日付付き ID の行に対応させる。"""
    for row in rows:
        if row["model"] == model or re.fullmatch(re.escape(model) + r"-\d{8}", row["model"]):
            return row
    return None


def model_warnings(rows: list[dict], models: list[str]) -> list[str]:
    """設定中のモデルについての警告文を返す（問題なければ空）。"""
    if not rows:
        return ["モデル廃止予定ページの表を読み取れませんでした（ページ形式が変わった可能性）"]

    warnings = []
    for model in dict.fromkeys(models):
        row = find_model_row(rows, model)
        if row is None:
            warnings.append(f"使用中のモデル {model} が廃止予定ページの一覧に見つかりません")
        elif row["state"] == "Retired":
            warnings.append(f"使用中のモデル {model} は廃止済みです（{row['retirement']}）。data/config.yaml の model を変更してください")
        elif row["state"] == "Deprecated":
            warnings.append(f"使用中のモデル {model} は {row['retirement']} に廃止予定です。data/config.yaml の model を変更してください")
    return warnings


def fetch_model_status() -> list[dict] | None:
    """公式ページを取得して表の行を返す。取得できなければ None。"""
    try:
        resp = requests.get(DEPRECATIONS_URL, timeout=20, headers={
            "User-Agent": "Mozilla/5.0 (compatible; AiNewsBot/1.0)"
        })
        resp.raise_for_status()
    except requests.RequestException as e:
        # --check の標準出力は Issue 本文になるため、通信失敗は標準エラーに出す
        print(f"[warn] モデル廃止予定ページを取得できませんでした: {e}", file=sys.stderr)
        return None
    return parse_model_status(resp.text)


def check_configured_models() -> list[str]:
    """設定中のモデルを確認する。ページを取得できない場合は警告なしで戻る（一時的な通信失敗で Issue を立てない）。"""
    rows = fetch_model_status()
    if rows is None:
        return []
    return model_warnings(rows, [MODEL, CLAUDE_MODEL])


def save_model_status_snapshot() -> None:
    """表を data/model_status.json に保存する。取得・解析できなかった場合は前回のファイルを残す。"""
    rows = fetch_model_status()
    if not rows:
        return
    snapshot = {"fetched": datetime.now(timezone.utc).strftime("%Y-%m-%d"), "models": rows}
    MODEL_STATUS_FILE.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[info] model status saved: {len(rows)} models")


if __name__ == "__main__":
    found = check_configured_models()
    for line in found:
        print(line)
    if not found:
        print(f"問題なし: {', '.join(dict.fromkeys([MODEL, CLAUDE_MODEL]))}")
