---
title: Certification Study
category: guides
subcategory: certification-study
tags:
- claude-api
- claude-code
- claude-console
- mcp
- prompt
- setup
- 新機能
date: '2026-06-29'
updated: '2026-12-26'
sources:
- url: https://zenn.dev/yujmatsu/articles/20260629_cca_foundations_02_basics
  title: '【CCA-F学習ログ #2】基礎編：Anthropic Academy のレベル100で土台を固める'
  date: '2026-06-29'
- url: https://qiita.com/Ray_T/items/78598353ec1df33f899f
  title: 【第4回】ゼロから目指す! CCDV-F合格への道：LLMのしくみ
  date: '2026-11-18'
- url: https://qiita.com/Ray_T/items/1eaa0892c3ed5d89300b
  title: 【第19回】ゼロから目指す! CCDV-F合格への道：Claudeでエージェントを作る
  date: '2026-11-22'
- url: https://zenn.dev/atrae/articles/ef1a196fc8ee7a
  title: AIを使うなら、Claude Academyの「最初のほう」だけは受けといたほうがよくない？というお話。
  date: '2026-12-24'
- url: https://zenn.dev/trangineer/articles/2699395be88e4e
  title: Claude Codeを使いこなせていますか？認定試験対策の5問でチェック
  date: '2026-12-26'
---





# Certification Study

---

## 2026-12-26

### Claude Codeを使いこなせていますか？認定試験対策の5問でチェック

Claude Certified Architect – Foundations（CCAR-F）対策の非公式模擬問題5問を、チーム開発の場面に合わせて解説したZenn記事。共通規約はリポジトリ直下のCLAUDE.mdにコミットして共有すること、パス限定の規約は.claude/rules/にpathsを指定して読み込ませること、といった判断を扱う。ほかに、指針はCLAUDE.md、読み取り禁止はpermissionsのdeny、書き込み後の自動整形はPostToolUse Hookという使い分けを説明する。また、大量の調査ログを出すSkillはcontext: forkと読み取り専用サブエージェントで分離し、長い調査では根拠と未確認点をファイルに記録して翌日に再開する方法も紹介している。

- **ソース**: [Zenn claude](https://zenn.dev/trangineer/articles/2699395be88e4e)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, setup

---

## 2026-12-24

### AIを使うなら、Claude Academyの「最初のほう」だけは受けといたほうがよくない？というお話。

Atrae のコーポレートエンジニアが、Claude Academy（旧 Anthropic Academy）の入門コース2つを推奨する Zenn 記事。1つは AI Fluency の「4Dフレームワーク」で、プロンプト記述（Description）は4つの力のうち1つにすぎず、任せる判断、出力の検証、最終責任（Diligence）まで含むと説明している。もう1つは AI の4つの性質（次トークン予測・知識・作業記憶・指示追従性）を扱うコースで、長いチャットで性能が落ちる現象やハルシネーションの原因を理解できる。AI Fluency は日本語吹き替えがあり、もう一方は動画が英語のみ。著者は自身も学習途中で、2026年12月時点の公式情報と照らして内容が古くなっていないかも確認している。

- **ソース**: [Zenn claude](https://zenn.dev/atrae/articles/ef1a196fc8ee7a)
- **重要度**: 4/10
- **タグ**: prompt, claude-console

---

## 2026-11-22

### 【第19回】ゼロから目指す! CCDV-F合格への道：Claudeでエージェントを作る

Claude Certified Developer – Foundations(CCDV-F)認定資格の非公式学習シリーズ第19回。Claudeでエージェントを構築する手法を解説。Claude Agent SDK、カスタムエージェントループとハーネス、マネージドエージェントのデプロイモデル（セルフホスト型とAnthropicホスト型）、決定論的なアクションのためのフックという4つの主要要素について、公式ガイドをもとに筆者が解釈・整理した内容を提供。試験の出題範囲（5.3%）に対応する学習教材。

- **ソース**: [Qiita claude](https://qiita.com/Ray_T/items/1eaa0892c3ed5d89300b)
- **重要度**: 4/10
- **タグ**: claude-api, setup

---

## 2026-11-18

### 【第4回】ゼロから目指す! CCDV-F合格への道：LLMのしくみ

Claude認定資格CCDV-F向けの学習シリーズ第4回。LLMの基本動作（トークン、コンテキストウィンドウ、サンプリング）を解説。モデルによるトークン数の違い（Claude 4.7以降は約30%増加）や、コンテキストウィンドウの管理の重要性を説明している。

- **ソース**: [Qiita claudecode](https://qiita.com/Ray_T/items/78598353ec1df33f899f)
- **重要度**: 4/10
- **タグ**: claude-api, prompt

---

## 2026-06-29

### 【CCA-F学習ログ #2】基礎編：Anthropic Academy のレベル100で土台を固める

Claude Certified Architect – Foundations（CCA-F）試験の学習ログ第2弾。Anthropic AcademyのレベL100コース5つを「考え方の土台」（AI Fluency/Claude 101）と「手を動かす土台」（Claude API実装）の2層に整理し、初学者向けに基礎を固める内容。生成AIの仕組み、プロンプトとトークンの概念、Claude APIの最小実装方法を解説。tool use、RAG、MCPなどの発展トピックは次回以降に扱う。

- **ソース**: [Zenn claude](https://zenn.dev/yujmatsu/articles/20260629_cca_foundations_02_basics)
- **重要度**: 5/10
- **タグ**: claude-api, setup, 新機能

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-06-29 | 自動生成 |
