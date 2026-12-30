---
title: Claude Code セットアップガイド
category: guides
subcategory: setup
tags:
- claude-code
- claude-console
- installation
- setup
- vscode
- windows
date: 2026-03-23
updated: '2026-12-30'
sources:
- url: https://code.claude.com/docs/en/setup
  title: Claude Code Advanced Setup
  date: 2026-03-23
- url: https://interworks.com/blog/2026/01/27/how-to-install-claude-code-on-windows-11/
  title: How to Install Claude Code on Windows 11
  date: 2026-01-27
- url: https://zenn.dev/aicoding_guide/articles/acg-claude-code-vscode-setup
  title: Claude Code VS Code 拡張のインストールと初期設定【最初に見直したい 5 項目】
  date: '2026-12-09'
- url: https://dev.classmethod.jp/articles/claude-desktop-bedrock-to-claudeai
  title: Claude Desktop の接続先を Amazon Bedrock から Anthropic の契約に切り替えるにはどう設定変更したらいいのか確認してみた
  date: '2026-12-30'
---



# Claude Code セットアップガイド

Claude Code のインストールから初期設定までの手順をまとめる。

---

## 前提条件

- **Node.js**: v18 以上
- **Git**: Git for Windows（Windows の場合）
- **ターミナル**: PowerShell / Git Bash / CMD いずれか
- **認証**: Claude Pro / Max / Team / Enterprise のいずれかのサブスクリプション、または Anthropic Console の API キー

---

## インストール

### Windows（PowerShell）

```powershell
irm https://claude.ai/install.ps1 | iex
```

### macOS / Linux

```bash
npm install -g @anthropic-ai/claude-code
```

### 確認

```bash
claude --version
```

---

## 初期設定

### 認証方式の選択

初回起動時に認証方式を選択する:

1. **Claude account with subscription**（推奨）— ブラウザ認証でログイン
2. **Anthropic Console API key** — API キーを直接入力

Claude のサブスクリプションがある場合は「1」を選択する。API キーは Anthropic Console (platform.claude.com) で発行可能。

### テキストスタイル

初回起動時にターミナルのテキストスタイルを選択する。後から `/config` で変更可能。

---

## Windows 固有の注意点

### PATH の設定

インストール後に `claude` コマンドが見つからない場合、PATH に `C:\Users\{ユーザー名}\.local\bin` が含まれているか確認する。

**手動で追加する方法:**
1. 「システムのプロパティ」→「環境変数」を開く
2. ユーザー環境変数の `PATH` を編集
3. `C:\Users\{ユーザー名}\.local\bin` を追加

管理者権限は不要。

### PowerShell の実行ポリシー

スクリプト実行がブロックされる場合:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Git Bash との併用

Git Bash から `claude` を起動する場合、`.bashrc` に PATH を追加する場合がある。

---

## VS Code 連携

### 拡張機能

Claude Code は VS Code との連携機能を備えている:

- プランプレビュー: Claude の作業計画を VS Code 上でリアルタイム確認
- 差分レビュー: 変更内容を VS Code のエディタで確認・承認
- ターミナル統合: VS Code の統合ターミナルで直接利用可能

---

## このプロジェクト（ai-news-system）での初期設定

1. リポジトリをクローン後、`.env` ファイルを作成:

```bash
echo "ANTHROPIC_API_KEY=sk-ant-..." > .env
```

2. Python 仮想環境をセットアップ:

```bash
python -m venv .venv
source .venv/bin/activate      # Linux/Mac
# .venv\Scripts\activate       # Windows
pip install -r requirements.txt
```

3. Claude Code セッション開始時に最初に読むべきファイル:
   - `docs/HANDOFF.md` — 引き継ぎドキュメント（現状把握）
   - `README.md` — プロジェクト概要

---

## 関連リンク

- [Claude Code アップデート履歴](../releases/claude-code-updates.md)
- [ツール比較](../tools/comparison.md)

---

## 2026-12-30

### Claude Desktop の接続先を Amazon Bedrock から Anthropic の契約に切り替えるにはどう設定変更したらいいのか確認してみた

Claude Desktop を Amazon Bedrock 接続から Anthropic の通常契約（Team プラン）に切り替える手順を検証した記事。設定変更は不要で、ログアウトして Claude.ai でサインインし直すだけで切り替わる。作業フォルダを手動で選び直せば CLAUDE.md やフォルダ内スキルはそのまま使える。一方、Bedrock 時代の会話履歴は Desktop の一覧に表示されないが、ターミナルで claude --resume を使えば確認できる。Bedrock 設定を削除する場合は configLibrary/ のみを削除し、親の Claude-3p/ は消さないよう注意が必要。

- **ソース**: [DevelopersIO claude-code](https://dev.classmethod.jp/articles/claude-desktop-bedrock-to-claudeai)
- **重要度**: 5/10
- **タグ**: claude-code, setup, claude-console

---

## 2026-12-09

### Claude Code VS Code 拡張のインストールと初期設定【最初に見直したい 5 項目】

Claude Code の VS Code 拡張機能をインストールし、最初のタスクを実行するまでの手順と、導入直後に見直すべき設定をまとめた要約版の記事。拡張機能は発行元が Anthropic のものを選び、利用には Pro 以上のプランか API キーが必要で、無料プランでは使えないと説明している。CLI も併せて入れておくと設定コマンドや非対話モードが使えるとしている。導入直後に権限モード、CLAUDE.md、秘密情報の deny 設定を整えることが、その後の使い勝手を左右するとしている。設定例や手順の全文は外部ページで公開されている。

- **ソース**: [Zenn claudecode](https://zenn.dev/aicoding_guide/articles/acg-claude-code-vscode-setup)
- **重要度**: 5/10
- **タグ**: claude-code, vscode, setup

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-23 | 初版作成 |
