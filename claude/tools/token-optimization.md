---
title: Token Optimization
category: tools
subcategory: token-optimization
tags:
- claude-code
- cursor
- mcp
- performance
date: '2026-04-09'
updated: '2026-12-29'
sources:
- url: https://ai-heartland.com/ai/claude/rtk
  title: RTK（Rust Token Killer）完全ガイド：Claude Codeのトークン消費を80%削減するCLIプロキシ
  date: '2026-04-09'
- url: https://ai-heartland.com/explain/claude-code-token-optimization-tools-comparison
  title: Claude Codeトークン最適化ツール比較2026：97%削減MCPから619バイトCLAUDE.mdまで5選
  date: '2026-04-24'
- url: https://zenn.dev/yamitake/articles/rtk-token-killer-introduction
  title: RTK (Rust Token Killer) - AIコーディングアシスタントのトークン消費を最大80%削減するCLIツール
  date: '2026-05-01'
- url: https://ai-heartland.com/tool/lean-ctx
  title: lean-ctxでClaude Codeの料金は80%減る？作者の計測は12〜15%減
  date: '2026-12-28'
- url: https://zenn.dev/specforge/articles/13ac64c651f58d
  title: 公開MCPサーバー420件を実測して見えた「コンテキストToken爆発」とキャッシュ安全性の検証
  date: '2026-12-29'
---





# Token Optimization

---

## 2026-12-29

### 公開MCPサーバー420件を実測して見えた「コンテキストToken爆発」とキャッシュ安全性の検証

公開されている認証不要の Streamable HTTP MCP エンドポイント420件をプローブし、tools/list が正常に返った94件について、ツール定義のトークン消費量とプロンプトキャッシュ安全性を計測した記事。ツール定義トークンの中央値は約1,414 tokens（chars/4 の概算）で、100ターンあたりの未キャッシュ入力コストは中央値 $0.42。連続2回の tools/list がバイト単位で一致する Cache-Safe は94件すべてで、順序やスキーマの揺れはなかった。説明文や inputSchema が簡潔なサーバーは軽量だが、肥大化したサーバーは単一ツールで800 tokensを超えることがあった。著者の計測ツールやリーダーボード、Remote MCP Server の宣伝、Cloudflare Workers での Webhook HMAC 検証の補足も含まれる。

- **ソース**: [Zenn mcp](https://zenn.dev/specforge/articles/13ac64c651f58d)
- **重要度**: 5/10
- **タグ**: mcp, performance, claude-code

---

## 2026-12-28

### lean-ctxでClaude Codeの料金は80%減る？作者の計測は12〜15%減

オープンソースツール lean-ctx が「Claude Codeの料金が80%減る」とXで拡散されたため、最新版3.12.29で検証した記事。80%減の根拠は見つからず、投稿のリンク先は更新が止まった旧版（3.4.7）で、削減率はトークン数の話であり料金ではなかった。作者自身の計測でもフックのみの構成で12〜15%減、MCPサーバー中心の構成では8〜23%増だった。READMEの手順 wrap claude ではMCPサーバー構成が入り、料金削減を狙う構成にならない点や、dockerやkubectlが止まる初期設定、使用状況送信が最初からオンである点にも注意が必要と指摘している。

- **ソース**: [AI Heartland](https://ai-heartland.com/tool/lean-ctx)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, performance

---

## 2026-05-01

### RTK (Rust Token Killer) - AIコーディングアシスタントのトークン消費を最大80%削減するCLIツール

RTK (Rust Token Killer) は、Claude Code、GitHub Copilot、Cursor などの AI コーディングアシスタントのトークン消費を 60-90% 削減する CLI プロキシツールです。シェルコマンドの出力を最適化し、不要なノイズ除去、冗長性削減、重複行の折りたたみを行います。git、テスト、ビルドツールなど主要なコマンドをサポートし、10ms 未満の低オーバーヘッドで動作します。

- **ソース**: [Zenn claude](https://zenn.dev/yamitake/articles/rtk-token-killer-introduction)
- **重要度**: 7/10
- **タグ**: claude-code, cursor, performance

---

## 2026-04-24

### Claude Codeトークン最適化ツール比較2026：97%削減MCPから619バイトCLAUDE.mdまで5選

Claude Codeのトークンコスト削減を目指す5つのOSSツールを比較。claude-token-efficient（619バイトのCLAUDE.mdで40〜63%削減）、Token Optimizer（幽霊トークンをHTMLダッシュボードで可視化）など、プロンプト制御・MCPサーバー・プラグインの3カテゴリで異なるアプローチを紹介。合計GitHubスター数72,000超のツール群が、ファイル読み込み・出力冗長性・コンテキスト重複の3大問題に対処する。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/claude-code-token-optimization-tools-comparison)
- **重要度**: 7/10
- **タグ**: claude-code, performance, mcp

---

## 2026-04-09

### RTK（Rust Token Killer）完全ガイド：Claude Codeのトークン消費を80%削減するCLIプロキシ

RTK（Rust Token Killer）は、Claude CodeやCursor等のAIコーディングツールのトークン消費を60〜90%削減するCLIプロキシツール。単一Rustバイナリで、フック設定1行で既存ワークフローを変えずに導入可能。30分のClaude Codeセッションで約94,000トークン（80%）を削減でき、コスト効率を大幅に向上させる。100以上のコマンドに対応し、Auto-Rewriteフックによる完全透過動作が特徴。

- **ソース**: [AI Heartland](https://ai-heartland.com/ai/claude/rtk)
- **重要度**: 7/10
- **タグ**: claude-code, cursor, performance

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-09 | 自動生成 |
