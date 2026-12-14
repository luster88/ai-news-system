---
title: Claude Code Setup
category: troubleshooting
subcategory: claude-code-setup
tags:
- bugfix
- claude-code
- mac
- setup
date: '2026-03-23'
updated: '2026-12-14'
sources:
- url: https://qiita.com/juliuse/items/981cee0228c394ffc28f
  title: Claude Codeさいしょのつまずき【claudeコマンドが使えない】
  date: '2026-03-23'
- url: https://zenn.dev/nabecoach/articles/6a4d2a9709424a
  title: Claude Code setup トラブルシューティング API連携になっていたので、サブスクリプションに切り替えた
  date: '2026-04-26'
- url: https://qiita.com/toshi-arch/items/5a791548dc4ccadc9ab0
  title: agentcore deployと打ってれば大丈夫、は罠だった話【Bedrock AgentCore】
  date: '2026-05-14'
- url: https://qiita.com/homhom44/items/df28cc82f3ecb64ee947
  title: 起動直後に資格情報の取得に失敗する原因と対処まとめ！Claude Code でつまずいたときの切り分けメモ（2026-09-27）
  date: '2026-09-27'
- url: https://zenn.dev/litalico/articles/7bd7f64a29c7ae
  title: 大切なClaudeのセッションを、テナント移行で失う前に
  date: '2026-12-10'
- url: https://dev.classmethod.jp/articles/claude-code-sandbox-excluded-commands-drawio
  title: Claude Codeの excludedCommands で draw.io のCLIをサンドボックスの外で動かしてみた
  date: '2026-12-14'
---






# Claude Code Setup

---

## 2026-12-14

### Claude Codeの excludedCommands で draw.io のCLIをサンドボックスの外で動かしてみた

Claude Code のサンドボックスを有効にすると、draw.io（Electron）の CLI が起動時の bootstrap_check_in（Mach サービス登録）を拒否されて終了コード 133 で止まる問題を検証した記事。書き込み先や allowMachLookup を許可しても解消せず、sandbox.excludedCommands に「drawio *」を追加するとサンドボックス外で実行され、PNG 書き出しに成功した。ただし cd など他のコマンドと組み合わせるとサンドボックス内で実行されてしまうため、CLAUDE.md に drawio の実行方法を明記しておく対策が有効だった。検証環境は draw.io 32.6.10（macOS、brew でインストール）。

- **ソース**: [DevelopersIO claude-code](https://dev.classmethod.jp/articles/claude-code-sandbox-excluded-commands-drawio)
- **重要度**: 5/10
- **タグ**: claude-code, mac, setup

---

## 2026-12-10

### 大切なClaudeのセッションを、テナント移行で失う前に

Claudeのテナント移行時に、デスクトップアプリの「Code」タブのサイドバーが ~/.claude/projects/ を直接参照せず、アカウント・組織ごとのインデックスを見ているため、バックアップを戻しても過去セッションが表示されない問題を解説した記事。対処として、旧テナントでセッションごとに「決定事項」と「未解決の論点」を分けた引き継ぎメモ(md)を作成し、新テナントで読み込ませる方法を紹介している。さらにCLIの claude --resume を使えば、バックアップした .jsonl セッションをそのまま復元できることも示す。cleanupPeriodDays の設定により30日超のトランスクリプトが起動時に自動削除される点や、cp /. で projects を入れ子にせずコピーする注意点も触れている。

- **ソース**: [Zenn claude](https://zenn.dev/litalico/articles/7bd7f64a29c7ae)
- **重要度**: 5/10
- **タグ**: claude-code, setup, mac

---

## 2026-09-27

### 起動直後に資格情報の取得に失敗する原因と対処まとめ！Claude Code でつまずいたときの切り分けメモ（2026-09-27）

Claude Code の起動時・接続時によく発生するトラブルを GitHub Issues の実例をもとに整理したメモ。起動直後の入力不足エラー、リモート接続時の認証失敗、通信切断の3パターンについて、実際にコマンドを実行して確認した対処手順をまとめている。

- **ソース**: [Qiita claudecode](https://qiita.com/homhom44/items/df28cc82f3ecb64ee947)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, setup

---

## 2026-05-14

### agentcore deployと打ってれば大丈夫、は罠だった話【Bedrock AgentCore】

AWS Bedrock AgentCoreのデプロイ時、Claude Codeが古いlegacy版CLI（pip版starter-toolkit）を提案することがある。新旧両方のCLIで`agentcore deploy`コマンドが使えるため、コマンド名だけでは最新版か判別できず、気づかずlegacy版を使い続けてしまう罠がある。AIアシスタントは学習データの関係で古い情報を参照しがちなため、新サービスのセットアップ時は提案内容が最新か確認すべき。

- **ソース**: [Qiita claudecode](https://qiita.com/toshi-arch/items/5a791548dc4ccadc9ab0)
- **重要度**: 6/10
- **タグ**: claude-code, setup, bugfix

---

## 2026-04-26

### Claude Code setup トラブルシューティング API連携になっていたので、サブスクリプションに切り替えた

Claude Codeのセットアップで「command not found」やAPI課金問題に遭遇した事例の解決方法を解説。2026年現在の公式推奨手順として、npmではなくネイティブインストーラーを使用し、PATHを~/.local/binに通す方法を紹介。さらに、API認証からClaude Proサブスクリプション認証への切り替え手順（/logoutして再ログイン）と、トラブル時のclaude doctorコマンドの活用方法を詳述している。

- **ソース**: [Zenn claude](https://zenn.dev/nabecoach/articles/6a4d2a9709424a)
- **重要度**: 6/10
- **タグ**: claude-code, setup, mac

---

## 2026-03-23

### Claude Codeさいしょのつまずき【claudeコマンドが使えない】

Claude Code のインストール後に `claude` コマンドが使えない問題について解説。公式インストールスクリプト実行後もパスが通っていないため、手動でパスを通す必要がある。初回実行時にセットアップが開始され、`quit` コマンドで終了できる。

- **ソース**: [Qiita claudecode](https://qiita.com/juliuse/items/981cee0228c394ffc28f)
- **重要度**: 5/10
- **タグ**: claude-code, setup, bugfix

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-23 | 自動生成 |
