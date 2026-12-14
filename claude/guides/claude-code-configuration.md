---
title: Claude Code Configuration
category: guides
subcategory: claude-code-configuration
tags:
- claude-code
- cowork
- mac
- prompt
- setup
- 新機能
date: '2026-05-12'
updated: '2026-12-14'
sources:
- url: https://qiita.com/Tadashi_Kudo/items/80a6a0c8fe73bd9450c3
  title: 104kスターのKarpathy CLAUDE.mdを試したら、手元に既にあった話——グローバルCLAUDE.mdで全PJ適用済みの実態
  date: '2026-05-12'
- url: https://qiita.com/Tadashi_Kudo/items/56efa02ba181e0094ec9
  title: Claude CodeチームがMarkdownにHTMLを持ち込んだ理由——そして自分はHTMLすら読まないという現実
  date: '2026-05-19'
- url: https://qiita.com/goki602/items/8af4792b8e8794173e7c
  title: Claude Code の CLAUDE.md と Skills を使い分ける ― 常時ルールとタスク別手順の設計
  date: '2026-05-31'
- url: https://qiita.com/YujiNaramoto/items/1ec99042d59c9744cf98
  title: なぜClaude Code Skillsの設定をプロジェクト外に出すのか
  date: '2026-06-19'
- url: https://qiita.com/syun136_616/items/549b3e6d077edd40d106
  title: CLAUDE.md の書き方とプロジェクト規模別の設計パターン7選
  date: '2026-07-23'
- url: https://qiita.com/f_uto/items/438336db3684cf662321
  title: Claude Code「/config」設定の教科書 ― 全42項目を1つずつ解説＋おすすめ設定（v2.1.220対応）
  date: '2026-07-27'
- url: https://qiita.com/kai_kou/items/314e244a33163709220d
  title: Claude Code v2.1.296のサブエージェント設定入門、新3設定の効き方
  date: '2026-10-14'
- url: https://qiita.com/acshu_moriyama/items/0d35781c10fe8d436b5c
  title: コーディングエージェントの「指示書・Skill・Hooks」役割分担
  date: '2026-10-22'
- url: https://qiita.com/FPT_Oshima/items/ccb50c7767d43bd23870
  title: 【Day 8】CLAUDE.md の階層構造は、Active Directory の GPO 継承に似ている
  date: '2026-11-28'
- url: https://dev.classmethod.jp/articles/claude-code-config-dir-multiple-orgs
  title: Claude Codeで別の組織を使うならCLAUDE_CONFIG_DIRで設定フォルダを分けよう
  date: '2026-12-14'
---











# Claude Code Configuration

---

## 2026-12-14

### Claude Codeで別の組織を使うならCLAUDE_CONFIG_DIRで設定フォルダを分けよう

Claude Codeで普段と別の組織にログインしたい場合、/login のやり直しではPC全体のログインが置き換わってしまう。この記事では環境変数 CLAUDE_CONFIG_DIR で設定フォルダを分け、ターミナルごとに2つの組織を並行利用する方法を検証している。フォルダを分けると、認証情報（macOSではキーチェーン項目）、サーバー管理設定、claude.aiのスキル、MCP登録がフォルダごとに独立する。既存設定をシンボリックリンクで共有する場合は、設定の置き場所によってリンク対象を変える必要があり、~/.claude の中身をまとめてリンクすると動かないものがあったと報告している。

- **ソース**: [DevelopersIO claude-code](https://dev.classmethod.jp/articles/claude-code-config-dir-multiple-orgs)
- **重要度**: 5/10
- **タグ**: claude-code, setup, mac

---

## 2026-11-28

### 【Day 8】CLAUDE.md の階層構造は、Active Directory の GPO 継承に似ている

CLAUDE.mdの階層構造とActive DirectoryのGPO継承の類似点・相違点を解説。CLAUDE.mdは親フォルダから順に読み込まれるが、GPOと異なり上書きではなく全てが結合される。矛盾するルールがあると動作が不定になるため、例外は明示的に記述する必要がある。企業利用では管理ポリシーとして/etc/claude-code/CLAUDE.mdに配置する方法を推奨。

- **ソース**: [Qiita claudecode](https://qiita.com/FPT_Oshima/items/ccb50c7767d43bd23870)
- **重要度**: 6/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-10-22

### コーディングエージェントの「指示書・Skill・Hooks」役割分担

コーディングエージェント（Claude Code、Codex等）における「指示書」「Skill」「Hooks」の役割分担を解説。指示書は方針・共通ルール、Skillは作業手順・知識、Hooksは機械的な検査・強制を担当する。PR作成を例に、各仕組みの使い分けと設定方法を整理し、目的に応じた適切な選択基準を提示。

- **ソース**: [Qiita claudecode](https://qiita.com/acshu_moriyama/items/0d35781c10fe8d436b5c)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, setup

---

## 2026-10-14

### Claude Code v2.1.296のサブエージェント設定入門、新3設定の効き方

Claude Code v2.1.296で追加された3つのサブエージェント設定（autoCompactWindow、CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL、CLAUDE_CODE_OVERLOADED_RETRY_MAX_DELAY_MS）について、実行ファイルの解析により動作を検証。autoCompactWindowはコンテキスト圧縮の閾値設定、WORKFLOW_SUBAGENT_MODELはワークフロー専用のモデル指定、OVERLOADED_RETRY_MAX_DELAY_MSは529エラー時の再試行上限を調整する機能。公式ドキュメントに未掲載の設定のため、実際の運用前の検証を推奨。

- **ソース**: [Qiita claudecode](https://qiita.com/kai_kou/items/314e244a33163709220d)
- **重要度**: 6/10
- **タグ**: claude-code, 新機能, setup

---

## 2026-07-27

### Claude Code「/config」設定の教科書 ― 全42項目を1つずつ解説＋おすすめ設定（v2.1.220対応）

Claude Code v2.1.220の設定画面（/config）に並ぶ全42項目を順番に解説する詳細ガイド。設定のスコープ階層、Auto-compactの圧縮タイミング、セキュリティフラグ時の自動モデル切替、Extended Thinking有効化など、各項目の動作原理と業務リポジトリでの注意点を網羅的に説明し、用途別おすすめ設定とsettings.jsonスニペットを提供。

- **ソース**: [Qiita claude](https://qiita.com/f_uto/items/438336db3684cf662321)
- **重要度**: 8/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-07-23

### CLAUDE.md の書き方とプロジェクト規模別の設計パターン7選

Claude Codeが自動読み込みするCLAUDE.mdの書き方を、プロジェクト規模別に7パターンで解説。個人スクリプトからエンタープライズまで、必要最小限のルール記述から段階的に拡張する設計手法を紹介。グローバル設定とローカル設定の使い分け、@インポート記法による分割管理、チーム運用のベストプラクティスなど実践的なテンプレートを提供。

- **ソース**: [Qiita claudecode](https://qiita.com/syun136_616/items/549b3e6d077edd40d106)
- **重要度**: 7/10
- **タグ**: claude-code, setup, prompt

---

## 2026-06-19

### なぜClaude Code Skillsの設定をプロジェクト外に出すのか

Claude Code Skillsで繰り返し作業をAIワークフローとして定義する際、プロジェクト固有の設定値をスキル本体から分離する設計手法を解説。skill-config.jsonによる3層コンフィグマージ（グローバル・プロジェクト・デフォルト）を用い、jqのdeep mergeで設定を統合することで、同じスキルを複数プロジェクトで再利用可能にする。これにより「自動化ツールを手動で移植する」矛盾を解消し、スキル作成の心理的ハードルを下げる効果がある。

- **ソース**: [Qiita claudecode](https://qiita.com/YujiNaramoto/items/1ec99042d59c9744cf98)
- **重要度**: 6/10
- **タグ**: claude-code, setup, cowork

---

## 2026-05-31

### Claude Code の CLAUDE.md と Skills を使い分ける ― 常時ルールとタスク別手順の設計

Claude Code の CLAUDE.md と Skills の使い分けを解説。CLAUDE.md は毎セッション読み込まれる常時ルール（500行以下推奨）、Skills は条件付きで発動するタスク別手順書として設計されている。v2.1.152 から /reload-skills コマンドや disallowed-tools フィールドが追加され、スキル管理が強化された。description の前半 250 文字にトリガー条件を凝縮することが自動発動の鍵となる。

- **ソース**: [Qiita claudecode](https://qiita.com/goki602/items/8af4792b8e8794173e7c)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-05-31

### Claude Code の CLAUDE.md と Skills を使い分ける ― 常時ルールとタスク別手順の設計

Claude Code における CLAUDE.md と Skills の使い分けを解説。CLAUDE.md は毎セッション読み込まれる常時ルール（500行以下推奨）、Skills は条件付きで発動するタスク別手順という役割分担を明確化。/init コマンドでの初期化、description フィールドによる自動発動制御、v2.1.152 の /reload-skills や disallowed-tools などの新機能も紹介している。

- **ソース**: [Qiita claude](https://qiita.com/goki602/items/8af4792b8e8794173e7c)
- **重要度**: 6/10
- **タグ**: claude-code, setup, prompt

---

## 2026-05-19

### Claude CodeチームがMarkdownにHTMLを持ち込んだ理由——そして自分はHTMLすら読まないという現実

Claude CodeのCLAUDE.mdファイルにおけるHTMLコメント機能の仕様変更について解説。HTMLコメント内のテキストは自動注入時にClaudeからは隠され、人間だけが読める層となった。しかし筆者は書いたコメントを読み返さない問題に直面し、定期的なレビューや期限設定の重要性を指摘している。

- **ソース**: [Qiita claudecode](https://qiita.com/Tadashi_Kudo/items/56efa02ba181e0094ec9)
- **重要度**: 6/10
- **タグ**: claude-code, setup, prompt

---

## 2026-05-12

### 104kスターのKarpathy CLAUDE.mdを試したら、手元に既にあった話——グローバルCLAUDE.mdで全PJ適用済みの実態

Andrej Karpathy氏の104kスターのCLAUDE.mdテンプレートを検証した結果、その原則の多くが既にグローバル設定で実装済みだったという実例報告。プロジェクトごとにテンプレートをコピペするのではなく、~/.claude/CLAUDE.mdにコア原則を集約し、プロジェクト固有の設定のみローカルに記述する運用方法を解説。「小さく正確な変更（Surgical Changes）」「仕様が曖昧なら質問させる」など5つのコア原則と、200行以下に抑える実践的なメンテナンス手法を紹介。

- **ソース**: [Qiita claudecode](https://qiita.com/Tadashi_Kudo/items/80a6a0c8fe73bd9450c3)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, setup

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-05-12 | 自動生成 |
