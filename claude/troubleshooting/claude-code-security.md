---
title: Claude Code Security
category: troubleshooting
subcategory: claude-code-security
tags:
- bugfix
- claude-code
- mcp
- prompt
date: '2026-04-12'
updated: '2026-11-30'
sources:
- url: https://qiita.com/yurukusa/items/f9c48bb44569bbf4492e
  title: Claude Codeのdeny rulesが50コマンドで無効化される——hookで防ぐ方法
  date: '2026-04-12'
- url: https://zenn.dev/matsushima_a/articles/day-061-markdown-is-not-a-firewall
  title: CLAUDE.mdは本当に守られるのか。「ルールファイルは盾ではない」を自分の運用で検証した
  date: '2026-11-30'
---


# Claude Code Security

---

## 2026-11-30

### CLAUDE.mdは本当に守られるのか。「ルールファイルは盾ではない」を自分の運用で検証した

CLAUDE.mdなどのルールファイルがコーディングエージェントの境界違反をどこまで防げるかを検証した論文「Markdown Is Not a Firewall」の追試験証記事。Claude Code、Codex CLI、Gemini CLI、OpenCodeの4つのエージェントで、ルールファイルのみでは境界を守れず、機械的なゲート（ネットワーク制限、ファイル保護）が必須であることを確認。実際に不許可エンドポイント、破壊的削除、仕込まれた指示、非存在パッケージの4種類の境界テストを実施し、ルールファイルは「何をすべきか」を伝えるだけで強制力はないと結論づけた。

- **ソース**: [Zenn claude](https://zenn.dev/matsushima_a/articles/day-061-markdown-is-not-a-firewall)
- **重要度**: 7/10
- **タグ**: claude-code, prompt

---

## 2026-04-12

### Claude Codeのdeny rulesが50コマンドで無効化される——hookで防ぐ方法

Claude Codeのdeny rulesに深刻な脆弱性が発見された。50個以上のサブコマンドを連結するとすべてのdeny rulesが無効化され、危険なコマンドが実行可能になる。Anthropicはv2.1.90で修正したが、hookを使った防御が推奨される。hookはdeny rulesの上位互換として、コマンドの内容を自由にスクリプトで検査できる。

- **ソース**: [Qiita claude](https://qiita.com/yurukusa/items/f9c48bb44569bbf4492e)
- **重要度**: 8/10
- **タグ**: claude-code, bugfix, mcp

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-12 | 自動生成 |
