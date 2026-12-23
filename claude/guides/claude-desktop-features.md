---
title: Claude Desktop Features
category: guides
subcategory: claude-desktop-features
tags:
- claude-code
- claude-console
- cowork
- mac
- mcp
- prompt
- setup
- vscode
- windows
- 新機能
date: '2026-06-05'
updated: '2026-12-23'
sources:
- url: https://qiita.com/yurubito/items/a40692f9058683a61e28
  title: 今更だけどClaudeの3機能の使い分けまとめてみた。
  date: '2026-06-05'
- url: https://ai-heartland.com/explain/claude-desktop-guide
  title: Claude Desktop 使い方入門｜MCP接続で広がるデスクトップAIの可能性とローカル連携
  date: '2026-06-11'
- url: https://qiita.com/shokan/items/524c376889317641626e
  title: Claude Code ではなく Claude Desktop を使うメリット
  date: '2026-08-20'
- url: https://qiita.com/shimo512/items/3d26a3f1fe8a7f2e4361
  title: Claude DesktopのQuick writeで開発メモを音声入力する前に確認したいこと
  date: '2026-12-19'
- url: https://qiita.com/suwa_nobu/items/356c5560772f3ec2e644
  title: Claude にカメラを使うアプリを頼むと、許可はどこで求められるのか
  date: '2026-12-23'
---





# Claude Desktop Features

---

## 2026-12-23

### Claude にカメラを使うアプリを頼むと、許可はどこで求められるのか

2026年12月22日にClaudeDevsが発表した、アーティファクトでカメラとマイクが使えるようになった機能の許可確認がどこで出るかを、筆者が実際に検証した記事。手動モードでは作成中にチャット欄で「今回のみ許可」などの確認が出る。自動モードではチャット欄には出ず、アプリ内のボタンを押したときにアプリ上で確認が出た。Chrome自体の確認は一度だけだった。公式投稿では、Web版・デスクトップ版の全プランで使え（Enterpriseはオプトイン）、Opus 5.6は不要とされている。なお、確認時点では更新履歴やヘルプ記事に記載がなかった。

- **ソース**: [Qiita claude](https://qiita.com/suwa_nobu/items/356c5560772f3ec2e644)
- **重要度**: 6/10
- **タグ**: 新機能, claude-console, prompt

---

## 2026-12-19

### Claude DesktopのQuick writeで開発メモを音声入力する前に確認したいこと

AnthropicがClaude Desktopの音声入力機能「Quick write」をベータとして順次提供していることを受け、発表とヘルプに基づいて設定手順と制約を整理した記事。対象はFree/Pro/Max/Ultraで、Claude Desktop 19.28495.0以降、macOS 14以降、Windows、X11のLinuxが条件（Waylandは対象外）。送信・保存されるデータの範囲、2分での自動停止、端末には直接入力できない点などの注意が挙げられている。筆者は実機での動作確認を行っておらず、開発メモの音声入力では否定表現の取り違えなどを読み返すよう勧めている。

- **ソース**: [Qiita claude](https://qiita.com/shimo512/items/3d26a3f1fe8a7f2e4361)
- **重要度**: 5/10
- **タグ**: setup, mac, windows

---

## 2026-08-20

### Claude Code ではなく Claude Desktop を使うメリット

Claude Desktop の Code 機能と Cowork 機能の違いを解説。Code 機能はディレクトリごとのセッション管理、プレビュー画面、GitHub Actions 連携など、開発作業を統合した新しい IDE 体験を提供。Cowork 機能は Chat にローカルファイル操作を追加し、グローバル設定やプラグイン管理を GUI で行える。両者とも Agent SDK をベースにしているが、システムプロンプトやコンテキスト圧縮が異なるため動作に違いがある。

- **ソース**: [Qiita claude](https://qiita.com/shokan/items/524c376889317641626e)
- **重要度**: 6/10
- **タグ**: claude-code, setup, vscode

---

## 2026-06-11

### Claude Desktop 使い方入門｜MCP接続で広がるデスクトップAIの可能性とローカル連携

Claude Desktopの使い方を解説する入門記事。Mac・Windowsへのインストール方法、アカウント連携、MCP接続の手順を網羅的に説明している。Web版との最大の違いとして、ローカルMCPサーバー接続によりPCのファイルやアプリを操作できる点を強調。config編集とDesktop Extensions（.mcpb）による2つの導入方法、安全設計としてツール実行前の承認フローを解説。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/claude-desktop-guide)
- **重要度**: 7/10
- **タグ**: claude-code, mcp, setup

---

## 2026-06-05

### 今更だけどClaudeの3機能の使い分けまとめてみた。

Claudeデスクトップアプリの3機能（Chat/Cowork/Code）の使い分けを初心者向けに解説。Chatは通常の質問応答、Coworkは非エンジニア向けのファイル・アプリ操作自動化（有料プラン限定）、Codeは開発者向けコマンドラインツール。それぞれの特徴と適した用途を実例とともに紹介している。

- **ソース**: [Qiita claudecode](https://qiita.com/yurubito/items/a40692f9058683a61e28)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, setup

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-06-05 | 自動生成 |
