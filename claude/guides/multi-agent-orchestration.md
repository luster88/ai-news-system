---
title: Multi Agent Orchestration
category: guides
subcategory: multi-agent-orchestration
tags:
- claude-code
- cowork
- haiku
- mcp
- opus
- performance
- prompt
- setup
- sonnet
- 新機能
date: '2026-04-12'
updated: '2027-01-02'
sources:
- url: https://qiita.com/saitoko/items/648124fec66afe2cd8df
  title: Claude Codeで8体AIエージェント組織を作った6日間 — 人間とAIはどんな対話をしたか
  date: '2026-04-12'
- url: https://www.reddit.com/r/ClaudeAI/comments/1ur2ml9/anthropic_just_benchmarked_fable_5_orchestrates
  title: 'Anthropic just benchmarked "Fable 5 orchestrates, cheap models execute":
    96% of the performance at 46% of the cost. You can run this pattern in Claude
    Code today'
  date: '2026-07-08'
- url: https://zenn.dev/canly/articles/7dd489193c41e4
  title: Claude Codeのスキルでお問い合わせ調査を半自動化し、チームで育てている話
  date: '2026-07-24'
- url: https://zenn.dev/chisatom/articles/d6881ea76ada27
  title: 執事とメイドを雇ったら、AIエージェントが暴走しなくなった話
  date: '2026-08-04'
- url: https://zenn.dev/kumukumu/articles/aiplay-wordwolf-claude-p
  title: claude -p でAIたちにワードウルフを300戦させて、反省メモだけで強くしている仕組み
  date: '2026-12-21'
- url: https://techblog.whitehealthcare.co.jp/entry/2026/12/24/234802
  title: Claude Code のハーネスは、作り込んでも固執しない：自作から公式の Projects に寄せた話 - ホワイトヘルスケア - テックブログ
  date: '2026-12-25'
- url: https://zenn.dev/mtk0/articles/claude-code-pm-multi-session
  title: Claude CodeやCodexなどの大量のセッションをまとめて管理するPMエージェントを置いてみた
  date: '2027-01-02'
---







# Multi Agent Orchestration

---

## 2027-01-02

### Claude CodeやCodexなどの大量のセッションをまとめて管理するPMエージェントを置いてみた

Claude CodeやCodex、ローカルLLMツールで多数のセッションを並列運用する際の巡回負担を減らすため、1つのセッションを「PM」に指名する運用の紹介記事。PMはタスクの配分・調整、進捗と障害の管理、簡易な品質チェック、GPUやトークンなどのリソース管理を担い、タスクの実行は担当のタスカーセッションが行う。ツールをまたぐ場合は各ツール側にもPMを置き、共有ファイルで状況を共有して1画面で一覧できるようにする。PMの会話が長くなるとトークンを消費するため、報告を絞る工夫も解説している。承認は人間の発言のみとするなど、安全面の設計にも触れている。約2か月の運用メモ。

- **ソース**: [Zenn claudecode](https://zenn.dev/mtk0/articles/claude-code-pm-multi-session)
- **重要度**: 5/10
- **タグ**: claude-code, performance, setup

---

## 2026-12-25

### Claude Code のハーネスは、作り込んでも固執しない：自作から公式の Projects に寄せた話 - ホワイトヘルスケア - テックブログ

ホワイトヘルスケアのテックブログ記事。Claude Code の開発者 Boris Cherny 氏が「作業の95%は Projects で行う」と投稿したことを受け、筆者がターミナルマルチプレクサ（herdr、のちに Rex）と Claude Code で自作していた「Chief of Staff」というオーケストレーションから、公式の Projects に移行した経緯を紹介している。窓口となる会話がスレッドを切り出し、各スレッドが独立したコンテキストで並行動作する Projects の設計を、自作の司令塔・ワーカー構成や Home Repo への知見書き戻しと比較している。結論は「自作か公式かの二択ではなく、作り込んだ経験があるから公式の良さがわかる」という点である。

- **ソース**: [Hatena Bookmark Claude](https://techblog.whitehealthcare.co.jp/entry/2026/12/24/234802)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, 新機能

---

## 2026-12-21

### claude -p でAIたちにワードウルフを300戦させて、反省メモだけで強くしている仕組み

claude -p をゲームのプレイヤーとして使い、人格を持つAIたちにワードウルフを334試合・約1万発言ぶん遊ばせた仕組みの解説記事。1人1会話を --session-id と --resume で維持して差分だけを渡す設計、--setting-sources '' や --strict-mcp-config、--tools '' で開発環境の設定を遮断する方法、試合後に書かせる反省メモ（学び帳）だけで市民側が強くなった結果を紹介している。サーバーは Node 標準モジュールのみの約1,500行の1ファイルで、判定や点数計算はAIを使わない通常のコードに任せている。--tools が可変長引数のため、プロンプトは stdin で渡すというハマりどころも共有している。

- **ソース**: [Zenn claudecode](https://zenn.dev/kumukumu/articles/aiplay-wordwolf-claude-p)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, 新機能

---

## 2026-08-04

### 執事とメイドを雇ったら、AIエージェントが暴走しなくなった話

Claude Code を6体のエージェント（執事長、執事、メイド4体）に分割し、「屋敷」の世界観でロールプレイさせることで、約5ヶ月間265件のタスクを安定処理した事例。キャラクター設定により役割境界が守られ、訓練データの統計的パターンを活用することで、明文化しなくても適切な振る舞いを引き出せることを実証。tmux+YAML キュー+fswatch でエージェント間通信を実現し、安全ルールを「屋敷の掟」として世界観に組み込むことでプロンプトインジェクション防御も強化。

- **ソース**: [Zenn claude](https://zenn.dev/chisatom/articles/d6881ea76ada27)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-07-24

### Claude Codeのスキルでお問い合わせ調査を半自動化し、チームで育てている話

カンリー店舗集客のチームが、Claude Codeのスキル機能を使ってお問い合わせ調査を半自動化した事例。DB・ログ・コードの3つを調査対象とし、メインエージェントと3つのサブエージェントによるマルチエージェント設計（Orchestrator-Workerパターン）を採用。各サブエージェントが要点のみを返すことでコンテキスト消費を抑え、メインエージェントが結果を統合して回答文案と調査レポートを作成する仕組みを構築した。

- **ソース**: [Zenn claude](https://zenn.dev/canly/articles/7dd489193c41e4)
- **重要度**: 7/10
- **タグ**: claude-code, cowork, prompt

---

## 2026-07-08

### Anthropic just benchmarked "Fable 5 orchestrates, cheap models execute": 96% of the performance at 46% of the cost. You can run this pattern in Claude Code today

Anthropic が公式ベンチマークで「Opus が指示、安価なモデルが実行」パターンを検証し、全 Opus 構成の 96% の性能を 46% のコストで達成できることを実証。Claude Code では subagent の model フロントマター、effort 設定、CLAUDE.md ポリシーの 3 機能を組み合わせて同じパターンを実装可能。pilotfish という 6 役割構成のパッケージが公開され、Haiku スカウト、Sonnet 実行、Opus 判断といった役割分担でコスト最適化を実現。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1ur2ml9/anthropic_just_benchmarked_fable_5_orchestrates)
- **重要度**: 8/10
- **タグ**: opus, sonnet, haiku

---

## 2026-04-12

### Claude Codeで8体AIエージェント組織を作った6日間 — 人間とAIはどんな対話をしたか

SE歴26年の筆者が、Claude Codeを使い6日間でコードを1行も書かずに8体のAIエージェント組織を構築した実践記録。CLAUDE.mdを17行から育て、resarcherの調査提案を基に優先度判断を行い、CEOによるレビューサイクルを通じて組織を成長させた。重要なのは「人間が何をやらないかを決め、AIが提案を尽くす」という役割分担。

- **ソース**: [Qiita claudecode](https://qiita.com/saitoko/items/648124fec66afe2cd8df)
- **重要度**: 7/10
- **タグ**: claude-code, cowork, prompt

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-12 | 自動生成 |
