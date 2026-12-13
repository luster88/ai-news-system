---
title: Mcp Development
category: guides
subcategory: mcp-development
tags:
- claude-code
- mcp
- setup
- sonnet
- 新機能
date: '2026-03-23'
updated: '2026-12-13'
sources:
- url: https://qiita.com/AI-SKILL-LAB/items/49680a622965f14336d6
  title: Claude Code Channelsで自作MCP Connectorを実装する — Slack連携を作ってみよう
  date: '2026-03-23'
- url: https://zenn.dev/aoi___ei/articles/claude-mcp-ts-2-moya6yny
  title: Claude MCPサーバー自作ハンズオン｜TS版・公開まで【無料サンプル2個公開】
  date: '2026-05-09'
- url: https://qiita.com/LemonCake/items/ec3bb86abbbeedec6347
  title: 【完全保存版】MCP サーバー開発 2026 年最新ガイド — 設計・実装・公開・収益化まで一気通貫
  date: '2026-05-24'
- url: https://qiita.com/Tatsuhiro_Iwasaki/items/294d6c984bbf6d070dfd
  title: 【Salesforce】Hosted MCP のツール説明文の効果的な記述と管理パッケージ化のハマったポイント
  date: '2026-12-13'
---




# Mcp Development

---

## 2026-12-13

### 【Salesforce】Hosted MCP のツール説明文の効果的な記述と管理パッケージ化のハマったポイント

Salesforce の ISV パートナーが、Hosted MCP のツールを Apex で自作し、Managed 2GP の管理パッケージとして配布するまでの実体験をまとめた記事。標準の MCP サーバーは Salesforce 側の更新で振る舞いが変わるため、読み取り・書き込みともに Apex ツールで実装した。導入先の Sandbox で Claude（Sonnet 5）に登録・検索の6シナリオを試した結果、項目説明に「必ず確認してから渡すこと」と書くと AI が聞き返し、書かないと「不明」などの値で埋めて渡す場合があった。ToDo ツールの全体説明に「承諾を得てから呼び出すこと」と書くと、新規依頼では内容提示と承諾確認が行われたが、利用者が質問に答えた直後は挙動が異なるケースもあった。認証は ECA で PKCE が必須、MCP サーバーは有効中はツール編集不可といった注意点も紹介している。

- **ソース**: [Qiita claude](https://qiita.com/Tatsuhiro_Iwasaki/items/294d6c984bbf6d070dfd)
- **重要度**: 5/10
- **タグ**: mcp, sonnet, setup

---

## 2026-05-24

### 【完全保存版】MCP サーバー開発 2026 年最新ガイド — 設計・実装・公開・収益化まで一気通貫

MCPサーバー開発の完全ガイド。設計から実装、npm公開、Claude Desktop/Cursor/Windsurf/Clineでの設定、MCP Registry/Glama/Smitheryへの登録、そして@lemon-cake/x402-serverを使った有料化までを網羅。stdio/SSE/HTTPの3つのtransport、tools/resources/promptsの機能、デバッグ方法、収益化の具体的手順を解説。個人開発者がAIエージェント時代に収益を得る方法として、1日で公開から有料化まで完走できる速度感を強調している。

- **ソース**: [Qiita claudecode](https://qiita.com/LemonCake/items/ec3bb86abbbeedec6347)
- **重要度**: 8/10
- **タグ**: mcp, claude-code, 新機能

---

## 2026-05-09

### Claude MCPサーバー自作ハンズオン｜TS版・公開まで【無料サンプル2個公開】

Claude MCPサーバーをTypeScriptで自作する方法を解説した記事。プロジェクト初期化からpackage.json設定、Claude Desktopへの接続、npm公開までの一連の流れを紹介。記事では環境構築の土台となる2つの無料サンプル（プロジェクト初期化コマンドとpackage.jsonテンプレート）を公開し、ESM前提の設定やbin指定の重要性を強調。完全版ではEcho、ファイル読み込み、外部API連携の3つの実装例とトラブルシュート集を提供している。

- **ソース**: [Zenn claude](https://zenn.dev/aoi___ei/articles/claude-mcp-ts-2-moya6yny)
- **重要度**: 7/10
- **タグ**: mcp, setup, claude-code

---

## 2026-03-23

### Claude Code Channelsで自作MCP Connectorを実装する — Slack連携を作ってみよう

Claude Code ChannelsでSlack連携用のカスタムMCPコネクターを実装する方法を解説。公式のTelegram/Discord以外にも、MCPサーバーとして実装すれば好きなチャットツールと連携可能。Fakechatデモを使った仕組みの理解から、公式プラグインの構造分析、実装に必要な要素（capability宣言、返信用ツール、allowlist）まで段階的に説明している。

- **ソース**: [Qiita claudecode](https://qiita.com/AI-SKILL-LAB/items/49680a622965f14336d6)
- **重要度**: 7/10
- **タグ**: claude-code, mcp

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-23 | 自動生成 |
