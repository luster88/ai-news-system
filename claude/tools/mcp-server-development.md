---
title: Mcp Server Development
category: tools
subcategory: mcp-server-development
tags:
- claude-api
- claude-code
- mcp
- prompt
- setup
- 新機能
date: '2026-04-10'
updated: '2027-01-01'
sources:
- url: https://zenn.dev/hittskapi/articles/e215e34c04143e
  title: タニタの体重・体脂肪データをClaudeから呼べるようにした話
  date: '2026-04-10'
- url: https://www.reddit.com/r/ClaudeAI/comments/1x60bmf/i_built_an_mcp_server_with_claude_code_that_lets
  title: I built an MCP server with Claude Code that lets Claude search and apply
    to jobs. Here’s how the build went (and what you can learn)
  date: '2026-10-15'
- url: https://zenn.dev/hakshu/articles/hono-mcp-vs-mcp-sdk-v2
  title: '@hono/mcp は役目を終えたか：MCP SDK v2 と比較して分かった使い分け'
  date: '2026-12-22'
- url: https://zenn.dev/gadgelog/articles/25b42c51ede90d
  title: 自作PCの相性判定を生成AIに任せすぎないためのMCP設計：根拠URL・予算・VRAMを分離する
  date: '2027-01-01'
---




# Mcp Server Development

---

## 2027-01-01

### 自作PCの相性判定を生成AIに任せすぎないためのMCP設計：根拠URL・予算・VRAMを分離する

自作PCの構成提案を題材に、LLMの判断とソフトウェアによる判定をMCPで分離する設計を解説した記事。ガジェログの公開MCPサーバー（読み取り専用の3ツール）が、登録パーツID、仕様の照合結果、根拠URL、3D表示用URLを返し、LLMは意図整理と検索条件の決定だけを担当する。予算40万円・専用VRAM16GB以上の検証で、CPU・マザーボード・メモリの照合は9項目がpassだった。ただし結果は仕様上の適合に限られ、起動保証ではない。「確認できた項目」「確認できない項目」「不適合」を区別して扱う点が要点となっている。

- **ソース**: [Zenn mcp](https://zenn.dev/gadgelog/articles/25b42c51ede90d)
- **重要度**: 4/10
- **タグ**: mcp, prompt, setup

---

## 2026-12-22

### @hono/mcp は役目を終えたか：MCP SDK v2 と比較して分かった使い分け

Hono で MCP サーバーを作る際、@hono/mcp は公式 MCP TypeScript SDK v2 の @modelcontextprotocol/hono で不要になるのかを、実際に動かして比較した記事。結論は、古いクライアント向けのセッション維持が不要で認可を外部サービスに任せるなら、新規サーバーは SDK v2 だけで足りるというもの。@hono/mcp は SDK v1（^1.32.2）上で動き、2025-11-25 版までの対応であるのに対し、SDK v2 は MCP 2026-07-28 版（_meta、server/discover、subscriptions/listen）に対応している。@hono/mcp の使いどころは、独自機能に依存する既存サーバーと、Hono 上に OAuth 認可サーバーまで立てる場合の2つとされる。

- **ソース**: [Zenn mcp](https://zenn.dev/hakshu/articles/hono-mcp-vs-mcp-sdk-v2)
- **重要度**: 5/10
- **タグ**: mcp, claude-api, 新機能

---

## 2026-10-15

### I built an MCP server with Claude Code that lets Claude search and apply to jobs. Here’s how the build went (and what you can learn)

Reddit ユーザーが Claude Code を使って求人検索・応募を自動化する MCP サーバーを構築した事例を共有。450ユーザー、75人のデイリーアクティブを獲得し、有料購読者の83%が面接獲得に成功。Web アプリと MCP の機能を統一したレジストリで管理し、型安全性を確保しながら開発を進めた点が特徴的。Claude Code による実装のベストプラクティスとして、機能の一元管理、段階的な開発、テスト駆動開発を推奨している。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1x60bmf/i_built_an_mcp_server_with_claude_code_that_lets)
- **重要度**: 6/10
- **タグ**: mcp, claude-code

---

## 2026-04-10

### タニタの体重・体脂肪データをClaudeから呼べるようにした話

タニタ体組成計のデータをHealthPlanet APIとFastMCPを使ってClaude Desktopから取得可能にした実装事例。Claude Codeを活用してMCPサーバーを構築し、体重・体脂肪率だけでなく、BMI・基礎代謝計算などの機能を追加。要件定義から実装まで、Claudeとの対話を通じて進めた開発プロセスと、実際の使用例（除脂肪体重の分析、摂取カロリー計算など）を紹介。

- **ソース**: [Zenn claude](https://zenn.dev/hittskapi/articles/e215e34c04143e)
- **重要度**: 6/10
- **タグ**: mcp, claude-code, setup

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-10 | 自動生成 |
