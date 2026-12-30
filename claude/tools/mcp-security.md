---
title: Mcp Security
category: tools
subcategory: mcp-security
tags:
- claude-api
- claude-code
- mcp
- setup
- 新機能
date: '2026-05-28'
updated: '2026-12-30'
sources:
- url: https://zenn.dev/masuda_masuo/articles/2026-05-28-mcp-launcher
  title: MCPのクレデンシャルをconfigから追い出す：OSキーストアで一元管理するmcp-launcher
  date: '2026-05-28'
- url: https://qiita.com/Ju571nK/items/5b6a3f05e7e7de20e3ee
  title: AIコーディングエージェントを見張るOSSを、Claudeから『危険な設定どれ?』と聞けるようにした（MCP対応）
  date: '2026-05-28'
- url: https://zenn.dev/masuda_masuo/articles/2026-05-31-mcp-launcher-phase2
  title: mcp-launcher Phase 2：PATを短命トークンに置き換える
  date: '2026-05-31'
- url: https://qiita.com/jimiaki7/items/606da73f4ea0045ee696
  title: Claude CodeにMCPサーバーを繋ぐ前に、1コマンドで安全診断する「Aster Guard MCP」を作った
  date: '2026-06-10'
- url: https://ai-heartland.com/security/hexstrike-ai
  title: HexStrike AIとは｜AIに150のセキュリティツールを渡すMCPサーバの中身と危うさ
  date: '2026-11-09'
- url: https://zenn.dev/tranxision_miku/articles/mcp-governance-problem
  title: 社内の MCP サーバーが増えたら、誰が統制するのか
  date: '2026-12-12'
- url: https://zenn.dev/postgate_ai/articles/80dfa6a524583a
  title: サービスアカウントなしで Exchange Server を生成AIにつなぐ：MCP サーバーの権限設計と書き込み操作の守り方
  date: '2026-12-16'
- url: https://ai-heartland.com/security/owasp-secure-agent-playbook
  title: OWASP Secure Agent Playbookの使い方｜MCPの監査で差が出た1点
  date: '2026-12-28'
- url: https://zenn.dev/rakko_builds/articles/7c39e3a3b9251b
  title: Docker不要でAIエージェントの権限を絞る「sandbox-runtime（srt）」入門
  date: '2026-12-30'
---








# Mcp Security

---

## 2026-12-30

### Docker不要でAIエージェントの権限を絞る「sandbox-runtime（srt）」入門

Anthropic がオープンソースで公開している sandbox-runtime（srt）の README を整理した入門記事。コンテナ不要で、OS の仕組みとローカルプロキシにより、AI エージェントやローカル MCP サーバーのファイル読み書きと通信先を制限できる。通信と書き込みは原則拒否で、読み取りはデフォルトで広く許可されるため、SSH 鍵や .env は denyRead に追加する必要がある。設定は ~/.srt-settings.json に書き、.mcp.json の command を srt に差し替えて元のコマンドを args の先頭へ移すだけで MCP サーバーにも適用できる。Claude Code 組み込みの Bash サンドボックスはローカル MCP サーバーやフックを制限しないため、個別に srt で囲む方法が有効。許可ドメインへのデータ送信や Docker ソケットの開放といった注意点も解説している。

- **ソース**: [Zenn mcp](https://zenn.dev/rakko_builds/articles/7c39e3a3b9251b)
- **重要度**: 6/10
- **タグ**: mcp, claude-code, setup

---

## 2026-12-28

### OWASP Secure Agent Playbookの使い方｜MCPの監査で差が出た1点

OWASP Secure Agent Playbookは、Claude Codeのプラグインとして導入し、MCPサーバーや依存パッケージのセキュリティ監査を決まった手順でAIに実行させる手順書集（18スキル・15手順書）。筆者が17個の問題を仕込んだMCPサーバーで検証したところ、手順書なしでも16個を指摘でき、ありでは17個で、差はOriginの検証のみだった。また、依存パッケージ用手順書にある npm install -g osv-scanner は本物のosv-scannerとは別パッケージを指しており、公式の方法で導入すべきと警告している。PythonのHTTP MCPサーバー利用者にはmcpの1.23.0未満の更新とHost/Origin許可設定の確認も推奨している。

- **ソース**: [AI Heartland](https://ai-heartland.com/security/owasp-secure-agent-playbook)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, setup

---

## 2026-12-16

### サービスアカウントなしで Exchange Server を生成AIにつなぐ：MCP サーバーの権限設計と書き込み操作の守り方

社内運用の Exchange Server（SE/2019/2016）を Claude や ChatGPT に接続する MCP サーバーの設計について、サービスアカウントを使わず利用者本人の権限で EWS を呼ぶ方式を解説している。認証は「AI クライアントから MCP サーバー」と「MCP サーバーから Exchange」の2層に分け、前者は OAuth 2.0（RFC 9728/8414/7591/7636）、後者は利用者ごとに RSA-4096 で暗号化保管した認証情報を使う。動的クライアント登録の redirect_uri を制限し、接続前に確認画面を出すことで、認可コード流出などのリスクを抑える設計も紹介している。

- **ソース**: [Zenn claude](https://zenn.dev/postgate_ai/articles/80dfa6a524583a)
- **重要度**: 5/10
- **タグ**: mcp, setup, claude-api

---

## 2026-12-12

### 社内の MCP サーバーが増えたら、誰が統制するのか

社内で MCP サーバーが無秩序に増えるとシャドー IT と同様の統制問題が生じるとし、入口の統制・権限の統制・資格情報の置き場・監査の4つの論点を整理している。MCP は読み取りだけでなく実行まで行うため、エージェントに渡した権限がそのまま行動範囲になる点が固有のリスクだと指摘する。筆者は MCP ゲートウェイ「MCP Forge」を開発しており、13 リソース × 27 権限の RBAC を軸に fail-closed で認可し、Admin / Editor / Viewer / Auditor の既定ロールや IdP グループマッピングを備えるという。複数ゲートウェイやベンダー混在時の横断統制、ツール定義の改竄検知（Rug-Pull 対策）は今後の課題としている。自社製品の紹介色はあるが、組織での MCP 運用設計の観点として参考になる。

- **ソース**: [Zenn mcp](https://zenn.dev/tranxision_miku/articles/mcp-governance-problem)
- **重要度**: 4/10
- **タグ**: mcp

---

## 2026-11-09

### HexStrike AIとは｜AIに150のセキュリティツールを渡すMCPサーバの中身と危うさ

HexStrike AIは150以上のセキュリティツールをAIに使わせるMCPサーバだが、APIサーバに認証がなく0.0.0.0で待ち受け、任意コマンド実行のエンドポイントも持つため、設置場所を誤ると重大なセキュリティリスクとなる。専用VM・コンテナでの隔離実行と、ファイアウォールでのポート8888の遮断が必須。MCP経由でセキュリティツールを呼べる便利さの裏に、深刻な脆弱性が潜んでいる。

- **ソース**: [AI Heartland](https://ai-heartland.com/security/hexstrike-ai)
- **重要度**: 8/10
- **タグ**: mcp

---

## 2026-06-10

### Claude CodeにMCPサーバーを繋ぐ前に、1コマンドで安全診断する「Aster Guard MCP」を作った

Claude CodeのMCP設定を安全にスキャンする「Aster Guard MCP」がリリースされた。Tool Poisoning、秘密情報の直書き、危険なコマンドなど12種類の脅威を検出し、完全ローカル動作で外部API呼び出しなしの静的解析を行う。Claude Code自身にMCP設定の安全性を問い合わせられる6つの読み取り専用ツールも提供され、CI組み込みも可能。

- **ソース**: [Qiita claudecode](https://qiita.com/jimiaki7/items/606da73f4ea0045ee696)
- **重要度**: 7/10
- **タグ**: mcp, claude-code, setup

---

## 2026-05-31

### mcp-launcher Phase 2：PATを短命トークンに置き換える

mcp-launcherのPhase 2として、GitHub Personal Access Token（PAT）を短命トークン（最大1時間有効なGitHub Appインストールアクセストークン）に置き換える実装について解説。プロンプトインジェクション攻撃でトークンが漏洩した場合でも、ダメージを1時間に限定できる設計を実現。Claude Desktopがプロセスを常駐させる仕様に対応し、バックグラウンドでのトークン自動更新機能を追加した経緯と課題も説明している。

- **ソース**: [Zenn claude](https://zenn.dev/masuda_masuo/articles/2026-05-31-mcp-launcher-phase2)
- **重要度**: 7/10
- **タグ**: mcp

---

## 2026-05-28

### MCPのクレデンシャルをconfigから追い出す：OSキーストアで一元管理するmcp-launcher

MCPサーバーのクレデンシャル（PAT等）をconfigファイルから分離し、OSキーストア（macOS Keychain、Windows Credential Manager等）で一元管理するツール「mcp-launcher」の紹介。平文保存のリスク、設定の分散、更新コスト、config編集ミスといった課題を、既存のOS機能を活用して解決する実装が示されている。

- **ソース**: [Zenn claude](https://zenn.dev/masuda_masuo/articles/2026-05-28-mcp-launcher)
- **重要度**: 7/10
- **タグ**: mcp, setup, 新機能

---

### AIコーディングエージェントを見張るOSSを、Claudeから『危険な設定どれ?』と聞けるようにした（MCP対応）

AIコーディングエージェントの設定ファイルを監視するOSS「Sigil」にMCP対応機能が追加されました。v0.2.0では、sigil-mcpサーバーがフリート全体のセキュリティ状態を読み取り専用APIとして公開し、ClaudeからMCP経由で「どの設定が危険か」を日本語で問い合わせできるようになりました。AIを監視するツールをAIから問い合わせるという独特な構成で、ブロックはせず採点・記録に徹する設計です。

- **ソース**: [Qiita claudecode](https://qiita.com/Ju571nK/items/5b6a3f05e7e7de20e3ee)
- **重要度**: 6/10
- **タグ**: mcp, claude-code, setup

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-05-28 | 自動生成 |
