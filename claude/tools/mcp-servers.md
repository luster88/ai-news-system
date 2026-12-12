---
title: Mcp Servers
category: tools
subcategory: mcp-servers
tags:
- claude-api
- claude-code
- claude-console
- cowork
- cursor
- mcp
- setup
- 新機能
date: '2026-04-21'
updated: '2026-12-12'
sources:
- url: https://zenn.dev/megaphone_tokyo/articles/9c0cffdf9e176b
  title: Claude Code / Desktop の記憶 OSS「KIOKU」に PDF / URL 取り込みを実装した
  date: '2026-04-21'
- url: https://ai-heartland.com/mcp/sv-excel-agent
  title: sv-excel-agent解説｜LLMがExcelを直接編集するMCPサーバ＋AIエージェント
  date: '2026-05-10'
- url: https://ai-heartland.com/agent/archify-claude-skill-architecture-diagram
  title: Archify徹底解説：Claude Skillで5種類の技術図を一発生成する自己完結HTML
  date: '2026-05-16'
- url: https://ai-heartland.com/tool/go-whatsapp-web-multidevice-rest-api
  title: GOWAとは：WhatsApp APIをセルフホスト｜REST・Webhook・MCPでAI連携する非公式OSS
  date: '2026-07-23'
- url: https://www.reddit.com/r/ClaudeAI/comments/1w2grux/whats_a_good_useful_mcp_you_connected_to_that
  title: What’s a good useful MCP you connected to that brings you real value?
  date: '2026-08-31'
- url: https://ai-heartland.com/agent/hindsight-agent-memory
  title: Hindsightとは｜学習するAIエージェント記憶OSSをMCP 39ツールと6.8GBの実測で解説
  date: '2026-09-29'
- url: https://ai-heartland.com/mcp/recommended-servers
  title: MCPサーバーおすすめ24選｜開発・業務・デザイン別の選び方と、入れる前に確かめる権限とコンテキストの重さ
  date: '2026-11-29'
- url: https://zenn.dev/agentok/articles/38f81f466f76b7
  title: 日本で使われている300サービス、AIエージェントに公式の方法でつなげるのは何割か調べた
  date: '2026-12-12'
---








# Mcp Servers

---

## 2026-12-12

### 日本で使われている300サービス、AIエージェントに公式の方法でつなげるのは何割か調べた

日本で使われている300サービス（国産190件・海外110件）を、公式MCP・AIの公式コネクタ・公式APIのいずれかでAIエージェントにつなげられるかを1件ずつ公式情報で調査した記事。74%（222件）が公式の方法でつなげるが、公式MCPがあるのは海外70%に対し国産は19%と差が大きい。国産の4割は公式APIのみでMCPもコネクタもなく、Claudeの公式コネクタは69件、ChatGPTは68件、国産はどのAIでも1〜9件にとどまる。分野別では情報共有96%、開発・デザイン・IT 82%に対し、銀行など金融は14%、グルメは0%と、暮らし系サービスは未整備である。

- **ソース**: [Zenn mcp](https://zenn.dev/agentok/articles/38f81f466f76b7)
- **重要度**: 5/10
- **タグ**: mcp, claude-api

---

## 2026-11-29

### MCPサーバーおすすめ24選｜開発・業務・デザイン別の選び方と、入れる前に確かめる権限とコンテキストの重さ

Claude CodeやCursorなどのAIエージェントに外部サービスを接続するMCPサーバーの選び方ガイド。24本を用途別（開発・業務・デザイン）に分類し、権限範囲とコンテキストサイズを実測。Serenaのライセンス変更（MIT→GPL-3.0）やChrome DevToolsの--slimオプションによる軽量化など、2026年11月29日時点の保守状況を確認。選定基準は用途・権限・保守の3軸で整理している。

- **ソース**: [AI Heartland](https://ai-heartland.com/mcp/recommended-servers)
- **重要度**: 7/10
- **タグ**: mcp, claude-code, cursor

---

## 2026-09-29

### Hindsightとは｜学習するAIエージェント記憶OSSをMCP 39ツールと6.8GBの実測で解説

Hindsightは、AIエージェントに学習する記憶を持たせるためのOSSで、GitHubで39.4k starを獲得している。pip installで6.8GB（CUDA含む）、MCPサーバーとして39ツール・16,603トークンを提供し、記憶を「世界の事実」と「経験」に分けて観察と心的モデルを構築する設計。LLM APIキー必須で、デフォルトはgpt-4o-mini。

- **ソース**: [AI Heartland](https://ai-heartland.com/agent/hindsight-agent-memory)
- **重要度**: 6/10
- **タグ**: mcp, claude-api, setup

---

## 2026-08-31

### What’s a good useful MCP you connected to that brings you real value?

Reddit の ClaudeAI コミュニティで、実際に価値をもたらす有用な MCP（Model Context Protocol）サーバーについてのディスカッションが行われています。投稿者は日常のワークフローを改善するために、他のユーザーがどのような MCP を活用しているか情報を求めています。Claude の日常業務での実用的な活用方法に関心を持つユーザー間の情報交換の場となっています。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1w2grux/whats_a_good_useful_mcp_you_connected_to_that)
- **重要度**: 5/10
- **タグ**: mcp, cowork, claude-code

---

## 2026-07-23

### GOWAとは：WhatsApp APIをセルフホスト｜REST・Webhook・MCPでAI連携する非公式OSS

GOWAは、WhatsAppをREST APIとして操作できるGo製のセルフホスト型OSSツール。公式Business APIの審査・従量課金を回避し、自分のアカウントをQRコードでリンクしてメッセージ送受信、Webhook転送、マルチアカウント運用が可能。MCPサーバー機能により約40種のツールを公開し、CursorなどのAIエージェントと連携して自動応答システムを構築できる。GitHubスター約4,300、MITライセンス、最新版v9.0.0。

- **ソース**: [AI Heartland](https://ai-heartland.com/tool/go-whatsapp-web-multidevice-rest-api)
- **重要度**: 5/10
- **タグ**: mcp, cowork, claude-api

---

## 2026-05-16

### Archify徹底解説：Claude Skillで5種類の技術図を一発生成する自己完結HTML

ArchifyはClaude Skillとして配布される技術図生成ツールで、自然言語から5種類の図（アーキテクチャ、ワークフロー、シーケンス、データフロー、ライフサイクル）を単一HTMLで生成する。Cocoon-AIのarchitecture-diagram-generatorのfork rewriteバージョンで、深色/浅色テーマ切替、4倍解像度PNG出力、SVG自動配色対応などの拡張機能を持つ。Claude Skillの仕組みを活用し、ユーザーは図の構文を学ぶ必要なく自然言語で説明するだけでプロ品質の図を生成できる。

- **ソース**: [AI Heartland](https://ai-heartland.com/agent/archify-claude-skill-architecture-diagram)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, 新機能

---

## 2026-05-10

### sv-excel-agent解説｜LLMがExcelを直接編集するMCPサーバ＋AIエージェント

sv-excel-agentは、LLMがExcelファイルを直接編集できるMCPサーバとエージェントランナーのセット。約30のMCPツールでExcel操作をカバーし、fastmcpで実装されている。SpreadsheetBenchの検証50題でモデル別ベンチマーク結果を公開しており、Claude DesktopやCursorなど既存MCPクライアントから即座に接続可能。WebデモとSlackボット実装も含む4点セット構成。

- **ソース**: [AI Heartland](https://ai-heartland.com/mcp/sv-excel-agent)
- **重要度**: 6/10
- **タグ**: mcp, claude-code, cowork

---

## 2026-04-21

### Claude Code / Desktop の記憶 OSS「KIOKU」に PDF / URL 取り込みを実装した

Claude Code/Desktop の記憶 OSS「KIOKU」に PDF と URL の取り込み機能を実装。kioku_ingest_pdf と kioku_ingest_url の 2 つの MCP ツールを追加し、会話の流れで「この PDF 読んで」「この URL の記事をまとめて」と自然に頼めるようになった。raw-sources パイプラインに乗せる設計により冪等性を担保し、既存の自動要約機能との統合を実現。

- **ソース**: [Zenn claude](https://zenn.dev/megaphone_tokyo/articles/9c0cffdf9e176b)
- **重要度**: 6/10
- **タグ**: mcp, claude-code, claude-console

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-21 | 自動生成 |
