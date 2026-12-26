---
title: Agent Memory
category: guides
subcategory: agent-memory
tags:
- claude-api
- claude-code
- mcp
- opus
- performance
- prompt
- sonnet
- 新機能
date: '2026-04-19'
updated: '2026-12-26'
sources:
- url: https://qiita.com/bit-tanghao/items/20e0366ce3f08f291ce5
  title: '# 【AIエージェントシリーズ 第4弾】メモリを持つAgent：プロジェクト文脈を覚えているレビュアーを作る'
  date: '2026-04-19'
- url: https://ai-heartland.com/explain/continual-arc-agent-memory
  title: Continual-ARCとは｜エージェントの「メモリ」は学習になっていたか、新ベンチと3つの教訓
  date: '2026-11-12'
- url: https://the-decoder.com/anthropic-says-the-key-to-agent-memory-is-knowing-what-to-forget-not-how-much-to-store
  title: Anthropic says the key to agent memory is knowing what to forget, not how
    much to store
  date: '2026-11-17'
- url: https://zenn.dev/kotakotahiro/articles/19fd5a3e0e67f0
  title: コンテキスト圧縮で「決めたこと」を忘れるAIエージェントに「眠って夢見る時間」を――Anthropicの記憶設計
  date: '2026-11-24'
- url: https://zenn.dev/miyan/articles/agent-memory-dreaming
  title: エージェント記憶の4層設計：Dreamingで学びを蒸留する
  date: '2026-12-08'
- url: https://zenn.dev/bbt/articles/2966740a38c081
  title: Claude CodeとCodexが同じosFoundryのノートを記憶に使うと、どれくらい書き込みが衝突するのか
  date: '2026-12-26'
---






# Agent Memory

---

## 2026-12-26

### Claude CodeとCodexが同じosFoundryのノートを記憶に使うと、どれくらい書き込みが衝突するのか

osFoundry のノートを Claude Code と Codex の共有メモリとして使う際の書き込み衝突を、シミュレーションで測定した記事。記憶の更新は常に全文差し替えで、上書きを防げるのは expected_version だけである。チェックなしで開始時の内容を書き戻すと、1日の終わりにエージェントが書いた項目の48.8%が消える。開始時の版で書く方式でも書き込みの64%が一度は弾かれ、チェックありなら項目は消えない。ツール一覧48KBのうち記憶用は3.7KBで、4ツールだけに絞る運用も提案している。なお、セッション長や書き込み頻度は仮定に基づくもので、実機の計測ではない。

- **ソース**: [Zenn mcp](https://zenn.dev/bbt/articles/2966740a38c081)
- **重要度**: 4/10
- **タグ**: claude-code, mcp, performance

---

## 2026-12-08

### エージェント記憶の4層設計：Dreamingで学びを蒸留する

Anthropic が公開したエンジニアリング記事「The components of agent memory」と公式 cookbook をもとに、エージェント記憶の4層設計と、夜間にノートを整理して学びを蒸留する「Dreaming」を解説した記事。記憶は「セッションをまたいで保持される知識」に限定され、in-context learning や compaction は対象外とされる。ポケモン赤のプレイ実験では、何でも記録した Sonnet 3.7 より、推論で得た知識だけを小さなノートに残した Fable 5 や Opus 5.5 の方が成果を出した。「失敗だけを記録せよ」のような固定ルールは強いモデルの性能を削ぐことも示され、環境から再取得できる情報は書かないことが実践的な教訓とされる。本文は途中で切れており、Dreaming の4つの仕事や cookbook の自作手順とコストは確認できない。

- **ソース**: [Zenn claude](https://zenn.dev/miyan/articles/agent-memory-dreaming)
- **重要度**: 6/10
- **タグ**: claude-code, claude-api, opus

---

## 2026-11-24

### コンテキスト圧縮で「決めたこと」を忘れるAIエージェントに「眠って夢見る時間」を――Anthropicの記憶設計

Anthropicが提案する「dreaming（夢見）」によるAIエージェントの記憶設計を解説。リアルタイム圧縮（compaction）が「今」の都合で削るのに対し、夜間の整理（dreaming）は「明日の判断に要るか」で剪定する。セッション記録を読み返してメモを整理することで、連続性の高いエージェント動作を実現する。ポケモンプレイの実験でClaude Sonnet 3.7の記憶管理能力が示された。

- **ソース**: [Zenn claude](https://zenn.dev/kotakotahiro/articles/19fd5a3e0e67f0)
- **重要度**: 7/10
- **タグ**: claude-api, sonnet, 新機能

---

## 2026-11-17

### Anthropic says the key to agent memory is knowing what to forget, not how much to store

Anthropic は、AI エージェントの記憶管理において「何を記憶するか」よりも「何を忘れるか」が重要であることを発表しました。ポケモン Red を用いた実験では、全ての情報を記録する手法よりも、戦略やルールを選択的に記録する方が効果的であることが判明しました。また、セッション後に「Dreaming」と呼ばれるプロセスで Claude が自身のメモリを見直し、誤りを修正する機能も紹介されています。この研究は、長期的なタスクにおける AI エージェントの記憶保持の課題に対する新しいアプローチを示しています。

- **ソース**: [The Decoder Claude](https://the-decoder.com/anthropic-says-the-key-to-agent-memory-is-knowing-what-to-forget-not-how-much-to-store)
- **重要度**: 7/10
- **タグ**: 新機能, sonnet, performance

---

## 2026-11-12

### Continual-ARCとは｜エージェントの「メモリ」は学習になっていたか、新ベンチと3つの教訓

Continual-ARCは、AIエージェントのメモリ機能が本当に学習になっているかを測定する新ベンチマーク。ARC-AGIをベースに、記憶（既見タスク）と汎化（未見タスク）の2軸で評価した結果、ハーネスの記憶機能は明示的な指示がないと効果が薄く、未見タスクではモデルの重み学習のみが有効だった。エージェント設計における「保存しない・読まない・一般論ばかり」という失敗パターンが明らかになった。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/continual-arc-agent-memory)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, performance

---

## 2026-04-19

### # 【AIエージェントシリーズ 第4弾】メモリを持つAgent：プロジェクト文脈を覚えているレビュアーを作る

Claude Agentに短期メモリ（messages配列）と長期メモリ（JSON）の2層構造を実装し、プロジェクト文脈を記憶するコードレビューAgentを構築。remember_rule/recall_historyツールでAgent自身が記憶を管理し、2回目以降のレビューで過去履歴を参照して指摘内容を変化させる。ReActパターンとツール連携でセッションをまたいだ記憶の永続化を実現。

- **ソース**: [Qiita claude](https://qiita.com/bit-tanghao/items/20e0366ce3f08f291ce5)
- **重要度**: 6/10
- **タグ**: claude-api, prompt, mcp

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-19 | 自動生成 |
