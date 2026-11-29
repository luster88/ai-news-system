---
title: Mcp Server Implementation
category: tools
subcategory: mcp-server-implementation
tags:
- claude-api
- claude-console
- cowork
- mcp
- setup
date: '2026-05-07'
updated: '2026-11-29'
sources:
- url: https://zenn.dev/btiw/articles/c9ca6cee92ecff
  title: 健康データ基盤にMCPサーバーを組み込んで、Claudeから自分のデータにアクセスできるようにした
  date: '2026-05-07'
- url: https://zenn.dev/takotaro/articles/3ef388b95e16b4
  title: 自分の学習アプリを、自分のAIから読めるようにした — 手元AI接続（MCP）の設計と実装記録
  date: '2026-11-29'
---


# Mcp Server Implementation

---

## 2026-11-29

### 自分の学習アプリを、自分のAIから読めるようにした — 手元AI接続（MCP）の設計と実装記録

個人開発の学習アプリに MCP サーバーを実装し、Claude などのパーソナル AI から学習状態を読み出せるようにした事例。学習進捗・苦手分野・復習候補の3つのツールを提供し、問題本文は外部に出さず状態のみを返す設計。各 AI クライアントの認証方式の違いを実測し、Bearer トークンと OAuth の分岐設計を記録している。

- **ソース**: [Zenn claude](https://zenn.dev/takotaro/articles/3ef388b95e16b4)
- **重要度**: 6/10
- **タグ**: mcp, claude-console, cowork

---

## 2026-05-07

### 健康データ基盤にMCPサーバーを組み込んで、Claudeから自分のデータにアクセスできるようにした

個人の健康データ基盤にMCPサーバーを組み込み、Claude.aiやClaude Codeから自分の健康データにアクセスできるようにした実装事例。RailsアプリにMCPエンドポイントを追加し、OAuth 2.1認証を実装。「今日筋トレしたほうがいいか？」といった日常的な質問に対し、実データを参照した回答が得られるようになった。

- **ソース**: [Zenn claude](https://zenn.dev/btiw/articles/c9ca6cee92ecff)
- **重要度**: 6/10
- **タグ**: mcp, claude-api, setup

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-05-07 | 自動生成 |
