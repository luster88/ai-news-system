---
title: Agent Skills Testing
category: guides
subcategory: agent-skills-testing
tags:
- claude-code
- opus
- 新機能
date: '2026-12-26'
updated: '2026-12-26'
sources:
- url: https://zenn.dev/ryok/articles/rattle-weak-contract-mutation
  title: 証明は通った。0を返すミキサーで ── Anthropic の Rattle で契約の穴を18回のビルドで測る
  date: '2026-12-26'
---

# Agent Skills Testing

---

## 2026-12-26

### 証明は通った。0を返すミキサーで ── Anthropic の Rattle で契約の穴を18回のビルドで測る

Anthropic が公開した形式検証言語 Rattle（研究プレビュー、保守なし）で、16bit 音声ミキサー関数を題材に、契約（requires/ensures）の強さを測定した記事。契約3種×本体6種の計18回ビルドの結果、正しい契約は誤った本体5つをすべて反例つきで拒否したが、緩い契約は常に0を返す本体を含む6つすべてを通し、それらしい契約も範囲超過時に反対側の端へ飛ぶ実装を通した。Claude Code（Opus 5.5）に契約を書かせると6回とも正しい契約を書いたが、本体を壊して検証した回数は0〜3か所とばらつき、3回は意味を標準ライブラリの定義に預けていた。結論は、証明が通ったかどうかは契約の強さを示さず、壊した本体を何個止めたかで強さが分かるという点である。

- **ソース**: [Zenn claudecode](https://zenn.dev/ryok/articles/rattle-weak-contract-mutation)
- **重要度**: 4/10
- **タグ**: claude-code, opus, 新機能

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-12-26 | 自動生成 |
