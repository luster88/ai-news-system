---
title: Claude Code Memory
category: guides
subcategory: claude-code-memory
tags:
- claude-code
- cowork
- haiku
- performance
- prompt
- setup
- sonnet
- 新機能
date: '2026-03-26'
updated: '2026-12-29'
sources:
- url: https://zenn.dev/nup/articles/20260326-9a43417f4ffb
  title: Claude Codeに長期記憶を持たせたら、開発壁打ちが激変した話
  date: '2026-03-26'
- url: https://ai-heartland.com/explain/claude-code-3-preserved-tail-relinking
  title: Claude Codeの記憶管理を完全解説 — 3層圧縮とpreserved-tail relinkingの仕組み
  date: '2026-04-02'
- url: https://zenn.dev/helloworld/articles/dce7eb8033aac7
  title: Claude Codeに何回言えば覚えるの——CLAUDE.md・auto memory・compact完全ガイド
  date: '2026-04-23'
- url: https://zenn.dev/pakupaku_x/articles/0f99e8243a7fed
  title: Claude Codeの長期記憶を素のObsidianに置く
  date: '2026-09-19'
- url: https://qiita.com/yuuki4135/items/9df9e75de6a67cad4c86
  title: Claude Code に Markdown と git で「第二の脳」を持たせ、ルールを指摘から育てる
  date: '2026-12-16'
- url: https://zenn.dev/nishi0001/articles/claude-code-memory-stale-paths
  title: Claude Codeのメモリに書いたパスは、17%がもう無かった。起動時のフックで警告すると、効き目は文の書き方で変わった
  date: '2026-12-25'
- url: https://zenn.dev/kuma_reborn_dev/articles/17937b23096e23
  title: CLAUDE.mdはいつ読まれるのか。親・直下・サブフォルダに合言葉を書いて確かめた
  date: '2026-12-29'
---







# Claude Code Memory

---

## 2026-12-29

### CLAUDE.mdはいつ読まれるのか。親・直下・サブフォルダに合言葉を書いて確かめた

Claude Codeで、親フォルダ・作業フォルダ直下・サブフォルダのCLAUDE.mdにそれぞれ別の合言葉を書き、どの時点で読み込まれるかを検証した記事。起動時に渡るのは作業フォルダとその上位（親）のCLAUDE.mdで、上書きではなく上から順に連結されて全部渡る。サブフォルダのCLAUDE.mdは、その中のファイルを読み書きした時点で渡ることが確認できた。著者は親のCLAUDE.mdに書いた「テストはまだ無い」という古い記述に22日間気づかなかった経験から、プロジェクト固有の内容を各プロジェクトのCLAUDE.mdへ移し、親には共通事項だけを残す整理方針を示している。

- **ソース**: [Zenn claude](https://zenn.dev/kuma_reborn_dev/articles/17937b23096e23)
- **重要度**: 5/10
- **タグ**: claude-code, setup, prompt

---

## 2026-12-25

### Claude Codeのメモリに書いたパスは、17%がもう無かった。起動時のフックで警告すると、効き目は文の書き方で変わった

Claude Code の自動メモリに書かれたパスの17%（著者の環境で946ファイル中148か所）が既に存在しないことを点検し、その対策として SessionStart フックで古いパスを警告する Python スクリプトを紹介した記事。検証では、警告を出すと Sonnet 5.6 は間違いが20回から0回に減ったが、Haiku 5.5 は0回から7回に増えた。原因は探し方の違いで、「探すこと」と言われて古い名前だけで探し、見つからず作り直してしまうケースがあったため、警告文の書き方で効果が変わることを示している。点検は AI を使わず、~/ かホームフォルダ始まりのパスに絞り、「移した」「旧」などの語が近くにあるパスは除外する工夫もしている。

- **ソース**: [Zenn claude](https://zenn.dev/nishi0001/articles/claude-code-memory-stale-paths)
- **重要度**: 6/10
- **タグ**: claude-code, sonnet, haiku

---

## 2026-12-16

### Claude Code に Markdown と git で「第二の脳」を持たせ、ルールを指摘から育てる

Claude Code が会話をまたいで記憶を持てない問題と、CLAUDE.md が肥大化して管理しづらくなる問題に対し、Markdown と git で「第二の脳」を構築する方法を紹介する記事。番号付きフォルダと「上から順に問い、最初に Yes になった場所へ置く」配置ルールで保存場所の迷いをなくし、ルールは命令形1行で 00-rules/ に集約する。タスクはカード形式で管理し、Stop hook による催促、sync.sh による複数 PC 同期、check-structure.sh による pre-commit/pre-push 検査、観点を分けたサブエージェントの並列レビューまでを一通り実装している。作者は約1年運用し、ルール103行・タスクカード約1,700枚に達している。

- **ソース**: [Qiita claudecode](https://qiita.com/yuuki4135/items/9df9e75de6a67cad4c86)
- **重要度**: 6/10
- **タグ**: claude-code, setup, prompt

---

## 2026-09-19

### Claude Codeの長期記憶を素のObsidianに置く

Claude Codeに長期記憶を持たせるため、リポジトリには現在の仕様のみを置き、過去の判断理由はObsidianのVaultに分離する運用方法を紹介。MCPサーバー不要でRead・Grep・Globのみで実現。「Decisionを書き換えない」「索引ファイルを生成しない」などのルール設定により、AIが過去に却下した選択肢を再提案する問題を防止。3プロジェクト・54ノート運用の実例を公開。

- **ソース**: [Zenn claude](https://zenn.dev/pakupaku_x/articles/0f99e8243a7fed)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-04-23

### Claude Codeに何回言えば覚えるの——CLAUDE.md・auto memory・compact完全ガイド

Claude Codeのメモリ機能の完全ガイド。セッションを跨いでも情報を失わないための3つの保存場所（CLAUDE.md、auto memory、WIP.md）と、compaction（自動圧縮）の仕組みを詳しく解説。CLAUDE.mdはルートに置けば永続化され、auto memoryは自動で好みや教訓を学習し、WIP.mdで作業状態を保存することで、毎回イチから説明し直す問題を解決できる。

- **ソース**: [Zenn claude](https://zenn.dev/helloworld/articles/dce7eb8033aac7)
- **重要度**: 8/10
- **タグ**: claude-code, setup, prompt

---

## 2026-04-02

### Claude Codeの記憶管理を完全解説 — 3層圧縮とpreserved-tail relinkingの仕組み

Claude Codeの内部コードから、AI記憶管理システムの全貌が明らかになった。従来「Claudeが会話を忘れる」とされていた現象は、実際には3層の段階的圧縮パイプライン（MicroCompact、Session Memory Compact、Legacy Compact）による設計的な最適化である。特に「preserved-tail relinking」という手法により、要約後も直近メッセージの尾部を保存し再開時にリンクすることで、現在の作業コンテキストを極力維持する設計になっている。これは単なるトークン削減ではなく、複数の階層で記憶の品質を保ちながら効率化する戦略的アプローチである。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/claude-code-3-preserved-tail-relinking)
- **重要度**: 7/10
- **タグ**: claude-code, performance, 新機能

---

## 2026-03-26

### Claude Codeに長期記憶を持たせたら、開発壁打ちが激変した話

Claude Codeに長期記憶機能を実装することで、開発時の壁打ちが劇的に改善された事例。プロジェクト全体像や関数仕様を毎回説明する手間が省け、文脈を保持した対話が可能になった。開発初期段階のモックアップ作成や設計議論において、AIとの協働効率が大幅に向上した実践的なアプローチを紹介。

- **ソース**: [Zenn claude](https://zenn.dev/nup/articles/20260326-9a43417f4ffb)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-26 | 自動生成 |
