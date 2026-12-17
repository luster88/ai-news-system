---
title: Ccdv Certification
category: guides
subcategory: ccdv-certification
tags:
- claude-api
- claude-code
- mcp
- prompt
- setup
- 新機能
date: '2026-11-18'
updated: '2026-12-17'
sources:
- url: https://qiita.com/Ray_T/items/78598353ec1df33f899f
  title: 【第4回】ゼロから目指す! CCDV-F合格への道：LLMのしくみ
  date: '2026-11-18'
- url: https://qiita.com/Ray_T/items/8a04fc572d33d614d21a
  title: 【第17回】ゼロから目指す! CCDV-F合格への道：拡張手段の選び方
  date: '2026-11-22'
- url: https://qiita.com/macha_soda7/items/1d8fef12891ed062eaf3
  title: 機械工学科の大学生がCCDV-F (Claude公式認定資格) に挑戦してみた
  date: '2026-11-29'
- url: https://qiita.com/maskot1977/items/501e205ebf9d1ae57306
  title: CCDV-F対策：Claude Agent SDKを実践する — 最小エージェントの実装と権限モード
  date: '2026-12-17'
---




# Ccdv Certification

---

## 2026-12-17

### CCDV-F対策：Claude Agent SDKを実践する — 最小エージェントの実装と権限モード

Claude Certified Developer – Foundations (CCDV-F) 対策として、Claude Agent SDK（Python）で最小エージェントを実装する方法を学習ノート形式で解説した記事。エージェントループ（AssistantMessage → ツール実行 → UserMessage → ResultMessage）、max_turns による error_max_turns、ResultMessage.subtype の確認、setting_sources=[] による再現性確保を説明する。権限モードでは評価順序（フック → 拒否ルール → 確認ルール → 権限モード → 許可ルール → can_use_tool）を示し、allowed_tools は「確認不要」であって「これだけ許可」ではない点、bypassPermissions でも disallowed_tools は有効な点、全件検査は PreToolUse フックで行う点など、間違えやすいポイントを整理している。

- **ソース**: [Qiita claude](https://qiita.com/maskot1977/items/501e205ebf9d1ae57306)
- **重要度**: 5/10
- **タグ**: claude-api, claude-code, setup

---

## 2026-11-29

### 機械工学科の大学生がCCDV-F (Claude公式認定資格) に挑戦してみた

機械工学科の大学生がプログラミング未経験ながら、Claude公式認定資格CCDV-Fに一週間の勉強で920点合格した体験記。公式コースの読み込みと問題集の繰り返し、AIを活用した効率的な学習方法を紹介。試験は4択53問120分で、判断力とベストプラクティスの理解が重視される。

- **ソース**: [Qiita claude](https://qiita.com/macha_soda7/items/1d8fef12891ed062eaf3)
- **重要度**: 6/10
- **タグ**: claude-api, setup, 新機能

---

## 2026-11-22

### 【第17回】ゼロから目指す! CCDV-F合格への道：拡張手段の選び方

Claude認定試験CCDV-F向けの非公式学習シリーズ第17回。Claudeの機能を拡張する際の4つの手段（組み込みツール、カスタムツール、Skills、MCP）の選択方法を解説。各手段の役割の違いと、状況に応じた適切な選択方法を学ぶ内容で、試験の「エージェントのカスタマイズ」分野（4.1%）に対応している。

- **ソース**: [Qiita claude](https://qiita.com/Ray_T/items/8a04fc572d33d614d21a)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, setup

---

## 2026-11-18

### 【第4回】ゼロから目指す! CCDV-F合格への道：LLMのしくみ

Claude Certified Developer – Foundations(CCDV-F)認定資格の非公式学習シリーズ第4回。LLM（大規模言語モデル）の仕組み、特にトークンとコンテキストウィンドウの概念を解説。トークンは文章を細かく切ったブロックで、モデルによって数が変わり、Claude 4.7以降では約30%増加する。コンテキストウィンドウには入力・出力・システムプロンプト・ツール定義がすべて含まれ、文章が増えると正確さが落ちる「コンテキストロット」が発生する。

- **ソース**: [Qiita claude](https://qiita.com/Ray_T/items/78598353ec1df33f899f)
- **重要度**: 5/10
- **タグ**: claude-api, prompt, 新機能

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-11-18 | 自動生成 |
