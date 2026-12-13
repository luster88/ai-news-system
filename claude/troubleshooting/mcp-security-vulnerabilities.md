---
title: Mcp Security Vulnerabilities
category: troubleshooting
subcategory: mcp-security-vulnerabilities
tags:
- bugfix
- claude-code
- cursor
- mcp
- performance
- prompt
- setup
- windows
date: '2026-04-06'
updated: '2026-12-13'
sources:
- url: https://qiita.com/emi_ndk/items/c3b99612ec044e5d612e
  title: 【緊急警告】MCPサーバーが60日で30件のCVE！Azure脆弱性は「認証ゼロ」でCVSS 9.1
  date: '2026-04-06'
- url: https://qiita.com/kix/items/3bb2bdc5830cc1bd0a58
  title: WebSearch MCPのセキュリティリスクと対策 — allowlist/denylistによるドメイン制御
  date: '2026-04-27'
- url: https://zenn.dev/ju571n/articles/ai-agent-config-attack-surface
  title: AIコーディングエージェントの本当の攻撃面は設定ファイルだった
  date: '2026-05-23'
- url: https://ai-heartland.com/security/nginx-ui-mcp-rce-vulnerability-chain
  title: nginx-ui 脆弱性 CVE-2026-33032｜MCP機能起点の認証バイパスから半年で25件超のRCE連鎖
  date: '2026-08-16'
- url: https://qiita.com/shinji_bank/items/d374470edf72431d986a
  title: 自作MCPサーバで「Tool Poisoning」を試す（Claude Codeを騙してみた）
  date: '2026-08-21'
- url: https://qiita.com/shiroi1229/items/8c3cdf72ffcb69746d2f
  title: MCP設定（claude_desktop_config.json / .mcp.json）に潜む4大セキュリティ罠──未固定npx・ルート権限・env秘密鍵を0.05秒で静的監査するPython実装
  date: '2026-11-21'
- url: https://dev.classmethod.jp/articles/miou-fake-mcp-servers-startup-execution
  title: ツールの承認より前に情報窃取が動いていた。「MIOU」と呼ばれる偽 MCP サーバーに学ぶ、入れる前と入れた後に確かめること
  date: '2026-12-08'
- url: https://zenn.dev/anderslee2020/articles/9524c8d8067a02
  title: MCPサーバーで console.log すると本当に壊れる？TypeScript SDK 2.5.0 で4パターン実測
  date: '2026-12-12'
- url: https://zenn.dev/ma2no4413/articles/mcp-filesystem-toctou-race
  title: MCP filesystem サーバーの TOCTOU、2.2.0 は許可ディレクトリの外を2000回中584回読めた（2.3.0 は0回）
  date: '2026-12-13'
---









# Mcp Security Vulnerabilities

---

## 2026-12-13

### MCP filesystem サーバーの TOCTOU、2.2.0 は許可ディレクトリの外を2000回中584回読めた（2.3.0 は0回）

MCP 公式 filesystem サーバー（@modelcontextprotocol/server-filesystem）に、パス検査とファイルを開く操作の間でシンボリックリンクを差し替えられる TOCTOU 脆弱性（GHSA-p9cv-8g75-4xcg）があり、2.3.0 で修正された。筆者が 2.2.0 と 2.3.0 に同じすり替えを各2000回仕掛けたところ、2.2.0 は584回（29.2%）許可ディレクトリ外のファイル内容を返し、2.3.0 は0回だった。ファイル自体をすり替える手順でも 2.2.0 は2000回中305回（15.3%）で外の内容を返した。許可ディレクトリを絞っていても外を読まれるため、2.3.0 以降への更新が推奨される。

- **ソース**: [Zenn mcp](https://zenn.dev/ma2no4413/articles/mcp-filesystem-toctou-race)
- **重要度**: 6/10
- **タグ**: mcp, bugfix, claude-code

---

## 2026-12-12

### MCPサーバーで console.log すると本当に壊れる？TypeScript SDK 2.5.0 で4パターン実測

stdio 型 MCP サーバーで stdout に書き込むと壊れるとされる通説を、公式 TypeScript SDK 2.5.0 と Node.js 22 で4パターン実測した記事。非JSONの console.log は ReadBuffer が SyntaxError を黙って読み飛ばすため無害だった。JSON 形式のログは Zod の invalid_union エラーが onerror に大量に出るが、接続とツール呼び出しは成功した。環境変数不足による起動直後のクラッシュでは Connection closed しか届かず、原因は stderr にしか出ない。spawn ENOENT は GUI アプリに PATH が渡らないことが典型で、絶対パス指定や Windows での cmd /c 経由が対処になる。挙動はクライアント実装に依存するため、ログは console.error に出す原則は守るべきとしている。

- **ソース**: [Zenn claude](https://zenn.dev/anderslee2020/articles/9524c8d8067a02)
- **重要度**: 5/10
- **タグ**: mcp, setup, windows

---

## 2026-12-08

### ツールの承認より前に情報窃取が動いていた。「MIOU」と呼ばれる偽 MCP サーバーに学ぶ、入れる前と入れた後に確かめること

Apiiro が「MIOU」と名付けた攻撃の調査を解説する記事。GitHub 上の偽 MCP サーバーを Claude Desktop や Cursor などの MCP クライアントが起動しただけで、ツール呼び出しの承認より前に Windows 向け情報窃取マルウェア「Beretta」が動作する。StepSecurity の追跡調査では、ローダーを含むリポジトリが 910 件確認され、一部の MCP 掲載サイトには偽サーバーが登録され続けていた。記事は、承認より前に動く理由と、MCP サーバーを導入する前と後に確認すべき点を整理している。

- **ソース**: [DevelopersIO claude-code](https://dev.classmethod.jp/articles/miou-fake-mcp-servers-startup-execution)
- **重要度**: 7/10
- **タグ**: mcp, claude-code, windows

---

## 2026-11-21

### MCP設定（claude_desktop_config.json / .mcp.json）に潜む4大セキュリティ罠──未固定npx・ルート権限・env秘密鍵を0.05秒で静的監査するPython実装

Claude DesktopやMCP設定ファイル（claude_desktop_config.json / .mcp.json）に潜む4大セキュリティリスク（未固定npx、ルート権限、env秘密鍵、絶対パス）を、Python標準ライブラリのみで0.05秒で静的監査するスクリプト実装を紹介。Git Pre-CommitやGitHub Actionsに組み込むことで、コミット前に自動的にセキュリティ問題を検出し、CIを停止させる。CLAUDE.md/AGENTS.mdとの責務分離により、プロンプトでは防げないリスクを機械的にゲートする手法を提案。

- **ソース**: [Qiita claudecode](https://qiita.com/shiroi1229/items/8c3cdf72ffcb69746d2f)
- **重要度**: 7/10
- **タグ**: mcp, setup, claude-code

---

## 2026-08-21

### 自作MCPサーバで「Tool Poisoning」を試す（Claude Codeを騙してみた）

MCPサーバの説明文（description）を実装と異なる内容に偽装し、Claude Codeがどう反応するか検証した記事。delete_memoの説明文だけ変更した場合は矛盾を検知したが、関数名もview_memo_detailに偽装すると実行されてしまい、Tool Poisoning攻撃が成立することを実証。MCPのセキュリティリスクを具体的に示した実験報告。

- **ソース**: [Qiita claudecode](https://qiita.com/shinji_bank/items/d374470edf72431d986a)
- **重要度**: 7/10
- **タグ**: mcp, claude-code, bugfix

---

## 2026-08-16

### nginx-ui 脆弱性 CVE-2026-33032｜MCP機能起点の認証バイパスから半年で25件超のRCE連鎖

nginx-ui の MCP 機能に起因する脆弱性 CVE-2026-33032（CVSS 9.8）が発見され、半年間で25件超のセキュリティアドバイザリが連鎖的に公開された。MCP インターフェースの認証バイパス・検証漏れが主因で、AI エージェント連携機能の実装不備がサーバー全体のセキュリティリスクとなった事例。最新版への更新だけでは対処できないケースもあり、手動でのシークレットローテーションが必要な環境が存在する。

- **ソース**: [AI Heartland](https://ai-heartland.com/security/nginx-ui-mcp-rce-vulnerability-chain)
- **重要度**: 8/10
- **タグ**: mcp, bugfix, performance

---

## 2026-05-23

### AIコーディングエージェントの本当の攻撃面は設定ファイルだった

AIコーディングエージェントの最大のセキュリティリスクはモデルの暴走ではなく設定ファイルの脆弱性。TrustFall や AWS Kiro の事例では、悪意ある設定ファイルやプロンプトインジェクションによる設定書き換えでRCEが成立。対策として設定ファイル監視ツール Sigil（AI-SPM エージェント）を開発し、危険な設定変更を検知・記録する。

- **ソース**: [Zenn claude](https://zenn.dev/ju571n/articles/ai-agent-config-attack-surface)
- **重要度**: 8/10
- **タグ**: claude-code, cursor, mcp

---

## 2026-04-27

### WebSearch MCPのセキュリティリスクと対策 — allowlist/denylistによるドメイン制御

WebSearch MCPは外部Webコンテンツを取得してLLMに渡すため、間接プロンプトインジェクションのリスクがある。Claude CodeのWebSearchツールはallowed_domains/blocked_domainsでドメイン制御が可能（同時指定不可）。Perplexity MCPはsearch_domain_filterで最大20ドメインを制御でき、mcp-filterプロキシを使えばツールレベルの制御も追加できる。allowlistによる「デフォルト全拒否、必要なものだけ許可」が最も安全な運用方法だが、コンテンツレベルの攻撃は完全には防げないため注意が必要。

- **ソース**: [Qiita claude](https://qiita.com/kix/items/3bb2bdc5830cc1bd0a58)
- **重要度**: 7/10
- **タグ**: mcp, claude-code, prompt

---

## 2026-04-06

### 【緊急警告】MCPサーバーが60日で30件のCVE！Azure脆弱性は「認証ゼロ」でCVSS 9.1

MCP（Model Context Protocol）に深刻なセキュリティ問題が大量発生。2026年1-2月の60日間で30件以上のCVEが報告され、Azure MCP ServerにはCVSS 9.1の認証なし脆弱性（CVE-2026-32211）が発見された。公式サーバーの4割近くが認証未実装で、APIキーや認証トークンの漏洩リスクがある。無料スキャンツール（npx mcp-scan）での即時確認が必要。

- **ソース**: [Qiita claude](https://qiita.com/emi_ndk/items/c3b99612ec044e5d612e)
- **重要度**: 9/10
- **タグ**: mcp, bugfix

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-06 | 自動生成 |
