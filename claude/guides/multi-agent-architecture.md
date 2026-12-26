---
title: Multi Agent Architecture
category: guides
subcategory: multi-agent-architecture
tags:
- claude-api
- claude-code
- cowork
- mcp
- opus
- performance
- prompt
- sonnet
- 新機能
date: '2026-04-24'
updated: '2026-12-26'
sources:
- url: https://qiita.com/bit-tanghao/items/29708ac044a58e8e0844
  title: 【AIエージェントシリーズ 第7弾】マルチAgent基礎：Anthropic Harness論文に学ぶ専門家チームレビューの作り方
  date: '2026-04-24'
- url: https://qiita.com/portalmatsuki/items/0d5fe7892b813f29a58a
  title: brain と hands を切り離す — エージェントの「手」はどこまで抽象化できるか
  date: '2026-09-18'
- url: https://qiita.com/hathibei7/items/b3b6aa8874aab70717ff
  title: サブエージェントはメインループに「畳む」べきか？Anthropicの記事をモックECサポートで実測してみた
  date: '2026-10-24'
- url: https://the-decoder.com/anthropic-says-one-ai-agent-beats-many-subagents-now-that-models-can-handle-complexity-alone
  title: Anthropic says one AI agent beats many subagents now that models can handle
    complexity alone
  date: '2026-10-25'
- url: https://zenn.dev/handesen/articles/aibuilt-magi-ai-council-bias
  title: 7つのAIに合議させたら、まとめはClaudeの答えだった ― 偏りを数えて直すまで
  date: '2026-12-26'
---





# Multi Agent Architecture

---

## 2026-12-26

### 7つのAIに合議させたら、まとめはClaudeの答えだった ― 偏りを数えて直すまで

7つのAI（DeepSeek・Claude・GPT・Grok・Perplexity・Gemini・Qwen）に同じ問いを投げ、議長役が回答をまとめる合議ツール「magi」の検証記事。まとめに各席の答えが何字そのまま入るかを difflib で数えると、Claude席だけが38%で、他の6席は8%以下だった。原因は、議長もClaude（sonnet）だったこと、およびClaude席が claude -p で CLAUDE.md と作業履歴を読み込んでいたことにある。議長をKimi K3に替え、Claude席を空フォルダと --setting-sources project で起こすと一致率は17%まで下がった。一方で費用は1回あたり約0.015から0.0205 USDに上がり、~/.claude/CLAUDE.md の一部は依然として混入する。

- **ソース**: [Zenn claude](https://zenn.dev/handesen/articles/aibuilt-magi-ai-council-bias)
- **重要度**: 4/10
- **タグ**: claude-code, sonnet, prompt

---

## 2026-10-25

### Anthropic says one AI agent beats many subagents now that models can handle complexity alone

Anthropic が、最新モデル（Opus 4.5、Opus 5.5、Fable 5.1）の能力向上により、複数のサブエージェント構成よりも単一エージェントの方が品質・コスト・レイテンシで優れているとの知見を発表。企業向けに GitHub でマイグレーションキットを公開し、サブエージェント統合を推奨。実測では単一エージェント構成が約2倍高速で、モデル自体がオーケストレーション処理を担えるようになったことが背景。

- **ソース**: [The Decoder Claude](https://the-decoder.com/anthropic-says-one-ai-agent-beats-many-subagents-now-that-models-can-handle-complexity-alone)
- **重要度**: 7/10
- **タグ**: 新機能, opus, performance

---

## 2026-10-24

### サブエージェントはメインループに「畳む」べきか？Anthropicの記事をモックECサポートで実測してみた

Anthropic公式記事の「サブエージェントをメインループに統合すべきか」という主張を、モックECサポート環境で実測検証。組織図どおりに分けたサブエージェント構成(A)とシングルループ+スキル構成(B)を比較した結果、Bは平均2.1倍高速で1.7〜2.6倍低コストだった。品質面では明確な差は見られなかったが、ベンチマークが易しすぎて天井効果の可能性がある。Anthropicの推奨する段階的開示アプローチの有効性を実データで裏付けた。

- **ソース**: [Qiita claude](https://qiita.com/hathibei7/items/b3b6aa8874aab70717ff)
- **重要度**: 7/10
- **タグ**: claude-api, performance, 新機能

---

## 2026-09-18

### brain と hands を切り離す — エージェントの「手」はどこまで抽象化できるか

Anthropic が公開した「Scaling Managed Agents」の解説記事。エージェントアーキテクチャを brain（判断）と hands（実行）に分離し、セッション情報を外部化することで、応答時間を p50 で約60%、p95 で90%以上短縮。ハーネスを「ペット」から「家畜」（stateless で交換可能）に変え、MCP を含む任意のツールを統一インターフェースで接続可能にした設計思想を紹介。

- **ソース**: [Qiita claude](https://qiita.com/portalmatsuki/items/0d5fe7892b813f29a58a)
- **重要度**: 7/10
- **タグ**: mcp, claude-api, performance

---

## 2026-04-24

### 【AIエージェントシリーズ 第7弾】マルチAgent基礎：Anthropic Harness論文に学ぶ専門家チームレビューの作り方

Anthropic Harness論文に基づき、コードレビューAgentをマルチAgent構造に改良した実装解説。Self-evaluation Bias（自己評価バイアス）を回避するため、Security/Performance/Styleの3つの専門Agentに分離し、それぞれが担当観点のみを指摘する設計を採用。結果の重複排除とseverity順ソートを実装し、専門性の向上による多角的レビューの実現を確認。

- **ソース**: [Qiita claude](https://qiita.com/bit-tanghao/items/29708ac044a58e8e0844)
- **重要度**: 7/10
- **タグ**: claude-api, prompt, cowork

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-24 | 自動生成 |
