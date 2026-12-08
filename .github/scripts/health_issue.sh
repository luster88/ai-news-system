#!/usr/bin/env bash
# 健全性警告を Issue で管理する（警告あり: 作成/更新、警告なし: 自動クローズ）
# 必要な環境変数: GH_TOKEN, RUN_URL
set -u

python -m scripts.metrics --check > /tmp/health.txt || true
gh label create ai-news-health --force --description "パイプライン健全性チェックの警告" --color D93F0B 2>/dev/null || true

EXISTING=$(gh issue list --label ai-news-health --state open --json number --jq '.[0].number // empty')

if [ -s /tmp/health.txt ]; then
  BODY=$(printf '健全性チェックの警告が検出されました。\n\n```\n%s\n```\n\n最終確認: %s\n[workflow run](%s)\n\n警告が解消されると自動でクローズされます。' \
    "$(cat /tmp/health.txt)" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$RUN_URL")
  if [ -n "$EXISTING" ]; then
    gh issue edit "$EXISTING" --body "$BODY"
    echo "updated health issue #$EXISTING"
  else
    gh issue create --title "健全性チェック警告: 収集品質に問題があります" \
      --label ai-news-health --body "$BODY"
  fi
elif [ -n "$EXISTING" ]; then
  gh issue close "$EXISTING" --comment "警告が解消されたため自動クローズします。"
fi
