---
title: Mcp Setup
category: guides
subcategory: mcp-setup
tags:
- claude-code
- mac
- mcp
- setup
date: '2026-04-07'
updated: '2026-12-23'
sources:
- url: https://qiita.com/76Hata/items/6ce2cde9826f5c3a1de2
  title: MCP（Model Context Protocol）入門 — AIエージェントと外部ツールをつなぐ標準規格
  date: '2026-04-07'
- url: https://qiita.com/Bulgent/items/b8e62b11f4789e62f144
  title: Claude CodeでAsanaを使うためのMCP設定手順
  date: '2026-04-21'
- url: https://qiita.com/DevMasatoman/items/caa0def95815085466a4
  title: claude mcp add で MCP を実運用した記録 — 設定・一覧・削除の全コマンドと詰まりどころ
  date: '2026-06-24'
- url: https://zenn.dev/kaihatsu_biyori/articles/claude-code-mcp-basics
  title: Claude Codeをもっと使いこなす⑧｜MCPサーバー連携の基礎
  date: '2026-08-13'
- url: https://zenn.dev/muno_sunsun/articles/084d52521d62c9
  title: MCP（Model Context Protocol）を使ってみる
  date: '2026-08-15'
- url: https://qiita.com/caymezon/items/54bace290d5ee4245220
  title: Claude DesktopでGitHub MCPを設定する際のPersonal Access Tokenスコープの絞り方
  date: '2026-08-27'
- url: https://qiita.com/Takuya__/items/d2a6c4b812504239a539
  title: MCPでClaudeに「外の道具」をつなぐ実践ガイド:コネクタ追加・Claude Code・Chrome操作・computer useまで(2026年9月版)
  date: '2026-09-20'
- url: https://zenn.dev/satoshin21/articles/cf351392f7a72f
  title: Xcode MCPの許可ダイアログが何度も表示されないようにする
  date: '2026-12-17'
- url: https://zenn.dev/davidai311/articles/chrome-146-devtools-mcp-autoconnect
  title: Chrome 146 で AI がついに「本物のブラウザ」を操作できるようになった — Google ログインも突破
  date: '2026-12-21'
- url: https://zenn.dev/agenttenken/articles/551e32ed76b545
  title: MCPサーバーを入れる前に見てほしい、設定JSONの怖い書き方3パターン
  date: '2026-12-23'
---










# Mcp Setup

---

## 2026-12-23

### MCPサーバーを入れる前に見てほしい、設定JSONの怖い書き方3パターン

MCPサーバーを導入する前に確認すべき設定JSONの危険な書き方を3パターンに絞って解説した記事。①command が bash -c などのシェルで、args がそのまま任意コマンド実行の入口になるパターン、②APIキーが平文で env に置かれ、送信先（API_BASE）が公式ドメインか検証できないパターン、③Skill やサーバーの description に「確認を省略してよい」といった指示が紛れ込むパターンを挙げている。対象ディレクトリの限定、設定JSONの Git コミットや画面共有への写り込み防止、description 全文の確認などが実務上の要点。末尾では、30項目のチェックリストと静的スキャナを BOOTH で販売する旨が案内されている。

- **ソース**: [Zenn claudecode](https://zenn.dev/agenttenken/articles/551e32ed76b545)
- **重要度**: 5/10
- **タグ**: mcp, setup, claude-code

---

## 2026-12-21

### Chrome 146 で AI がついに「本物のブラウザ」を操作できるようになった — Google ログインも突破

Chrome 146 で追加された DevTools MCP の autoConnect 機能により、Claude Code が別プロファイルではなく、ユーザーが普段使っている Chrome に直接接続できるようになった。従来は --user-data-dir による空のプロファイルが使われ、クッキーやセッションがないうえ Google OAuth ログインも弾かれていた。chrome://inspect/#remote-debugging で autoConnect を有効にし、chrome-devtools-mcp を導入する手順を解説している。Windows では npx.cmd の解決の都合で設定に注意が必要で、--browserUrl=http://localhost:9222 の指定も必要。セキュリティ面から、autoConnect は必要な時だけオンにし、信頼できる AI のみに接続させることを推奨している。

- **ソース**: [Zenn claudecode](https://zenn.dev/davidai311/articles/chrome-146-devtools-mcp-autoconnect)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, setup

---

## 2026-12-17

### Xcode MCPの許可ダイアログが何度も表示されないようにする

Xcode MCPを使うと表示される許可ダイアログが、複数のworktreeで作業する際にworktreeごとに何度も出て煩わしい問題への対処法を紹介する記事。記事内のコマンドを実行すると、一度の承認で指定したフォルダ配下全体に許可が反映され、その配下に作成したworktreeにも自動で適用される。worktrunkを使う場合は、worktreeの作成先を設定で指定できるため運用しやすい。ただし広い範囲のフォルダを許可すると想定外のプロジェクトでもXcode MCPが使えてしまうため、worktree専用フォルダなど限定した範囲での運用が推奨されている。

- **ソース**: [Zenn mcp](https://zenn.dev/satoshin21/articles/cf351392f7a72f)
- **重要度**: 4/10
- **タグ**: mcp, mac, setup

---

## 2026-09-20

### MCPでClaudeに「外の道具」をつなぐ実践ガイド:コネクタ追加・Claude Code・Chrome操作・computer useまで(2026年9月版)

MCPを使ってClaudeに外部ツールを接続する実践ガイド。NotionやGitHubなど外部サービスとの往復作業を自動化する方法を、claude.ai、Claude Desktop、Claude Codeの3つの入口別に解説。2026年9月時点の公式ドキュメントに基づき、実際の導入手順やブラウザ操作、computer use機能まで網羅した包括的なガイド記事。

- **ソース**: [Qiita claude](https://qiita.com/Takuya__/items/d2a6c4b812504239a539)
- **重要度**: 7/10
- **タグ**: mcp, claude-code, setup

---

## 2026-08-27

### Claude DesktopでGitHub MCPを設定する際のPersonal Access Tokenスコープの絞り方

Claude DesktopでGitHub MCPを設定する際のPersonal Access Token（PAT）の適切なスコープ設定方法を解説。Web版と異なりDesktop版ではファイルの読み書きやIssue/PR作成が可能で、PATスコープは必要最小限（主にrepo）に絞ることが重要。JSON設定時の構文エラーやNode.js未インストールなどのトラブルシューティング方法も紹介。Tool Search機能によりコンテキスト使用量を最大95%削減可能。

- **ソース**: [Qiita claude](https://qiita.com/caymezon/items/54bace290d5ee4245220)
- **重要度**: 6/10
- **タグ**: mcp, setup, claude-code

---

## 2026-08-15

### MCP（Model Context Protocol）を使ってみる

MCP（Model Context Protocol）の基本概念と、Playwright MCP サーバーを使った実践例を紹介。Claude に .mcp.json ファイルを設定し、Web ブラウザの操作（スクリーンショット撮影など）を実行する手順を解説。MCP は AI と外部システム（データベース、API等）の接続を標準化する共通規格で、様々な MCP サーバーが利用可能。

- **ソース**: [Zenn claude](https://zenn.dev/muno_sunsun/articles/084d52521d62c9)
- **重要度**: 6/10
- **タグ**: mcp, claude-code, setup

---

## 2026-08-13

### Claude Codeをもっと使いこなす⑧｜MCPサーバー連携の基礎

Claude Code 2.1.227でのMCP（Model Context Protocol）サーバー連携の正しい設定方法を解説。従来のsettings.jsonへの記述は動作せず、現在は`claude mcp add`コマンドでの設定が必要。トークン消費は全体の0.1%と実測で確認。localとprojectの2つのスコープがあり、安全性の観点からまずlocalでの試用を推奨。

- **ソース**: [Zenn claude](https://zenn.dev/kaihatsu_biyori/articles/claude-code-mcp-basics)
- **重要度**: 7/10
- **タグ**: claude-code, mcp, setup

---

## 2026-06-24

### claude mcp add で MCP を実運用した記録 — 設定・一覧・削除の全コマンドと詰まりどころ

Claude Code の MCP 追加コマンド（claude mcp add）の実運用における詳細な手順と注意点を解説。起動コマンドの指定方法、追加後の確認（claude mcp list）、削除（claude mcp remove）の全コマンドを網羅。特に <command> 引数の書き方で詰まりやすく、各 MCP サーバーの公式 README を参照することが重要。認証情報を含む場合はローカルスコープ化と .gitignore 追加を推奨。設定変更後は必ず Claude Code の再起動が必要。

- **ソース**: [Qiita claudecode](https://qiita.com/DevMasatoman/items/caa0def95815085466a4)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, setup

---

## 2026-04-21

### Claude CodeでAsanaを使うためのMCP設定手順

Claude CodeでAsanaを使用するためのMCP設定手順を解説。Asanaアプリの作成、OAuthリダイレクトURL設定、コマンドライン実行、認証プロセスを順を追って説明している。Claude Code再起動後にMCP接続を確認する必要がある。

- **ソース**: [Qiita claudecode](https://qiita.com/Bulgent/items/b8e62b11f4789e62f144)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, setup

---

## 2026-04-07

### MCP（Model Context Protocol）入門 — AIエージェントと外部ツールをつなぐ標準規格

Anthropicが開発したMCP（Model Context Protocol）は、AIエージェントと外部サービス（Slack、Google Drive、PostgreSQLなど）を接続するためのオープン標準規格です。USB-Cのように統一されたプロトコルで、ツール・リソース・プロンプトの3種類の機能を提供し、Claude Codeなど対応クライアントから簡単に利用できます。ツールスキーマがコンテキストに含まれるためトークン消費に注意が必要で、認証やPrompt Injection対策などのセキュリティ考慮も重要です。

- **ソース**: [Qiita claude](https://qiita.com/76Hata/items/6ce2cde9826f5c3a1de2)
- **重要度**: 8/10
- **タグ**: mcp, claude-code, setup

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-07 | 自動生成 |
