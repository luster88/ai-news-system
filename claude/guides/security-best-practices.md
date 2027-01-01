---
title: Security Best Practices
category: guides
subcategory: security-best-practices
tags:
- claude-api
- claude-code
- claude-console
- mcp
- prompt
- setup
- 新機能
date: '2026-07-21'
updated: '2027-01-01'
sources:
- url: https://qiita.com/suzuyoshi/items/49710258b7cf11e17ae7
  title: AIに全自動でサービスを作らせたら、セキュリティはどうなる? — Claude Codeに組んだ「多層防御スタック」
  date: '2026-07-21'
- url: https://zenn.dev/stkaji/articles/1dff8ba2f4ef04
  title: AI駆動開発時代のセキュリティと開発速度の天秤
  date: '2026-09-11'
- url: https://zenn.dev/whshido/articles/claude-code-security-measures-2026
  title: 個人開発者がClaudeでできるセキュリティ対策まとめてみた
  date: '2026-10-25'
- url: https://zenn.dev/taru_neko/articles/ai-agent-identity-wag
  title: AIエージェントのIdentity設計 ― 何単位で分けるか、WAGをどう活用するか
  date: '2026-12-14'
- url: https://zenn.dev/knowledgesense/articles/56fbae890ad15b
  title: Anthropicの提唱するAIエージェントの不正アクセスをハニートークンで防ぐ方法
  date: '2026-12-16'
- url: https://zenn.dev/agenttenken/articles/04f624ea899ed6
  title: MCPサーバーにキーを渡す前に見てほしい、認証情報の怖い扱い4パターン
  date: '2026-12-31'
- url: https://dev.classmethod.jp/articles/github-actions-claude-api-workload-identity-federation
  title: APIキーを保存せずにGitHub ActionsからClaude APIを呼び出せる？Workload Identity Federationで検証してみた
  date: '2027-01-01'
---







# Security Best Practices

---

## 2027-01-01

### APIキーを保存せずにGitHub ActionsからClaude APIを呼び出せる？Workload Identity Federationで検証してみた

GitHub ActionsからClaude APIを呼び出す際、APIキーをSecretsに保存せず、Workload Identity Federation（WIF）でGitHubのOIDCトークンを短期間有効なアクセストークンに交換する手順を検証した記事。Claude Consoleで発行者・フェデレーションルール・サービスアカウントの3つを設定し、SDKが交換とAPI呼び出しを行う。ルールで許可したブランチからは呼び出せること、許可していないブランチからは拒否されることを確認する構成で、失敗時の確認ポイントも整理されている。APIキーの漏洩対策や失効管理の負担を減らしたいCI/CD運用者に有用。

- **ソース**: [DevelopersIO claude-code](https://dev.classmethod.jp/articles/github-actions-claude-api-workload-identity-federation)
- **重要度**: 6/10
- **タグ**: claude-api, claude-console, setup

---

## 2026-12-31

### MCPサーバーにキーを渡す前に見てほしい、認証情報の怖い扱い4パターン

MCPサーバーやSkillにAPIキーなどの認証情報を渡す際の危険な扱い4パターンを解説したZenn記事。(1) 設定JSONやSKILL.mdへの平文キー直書き、(2) キーを含む設定ファイルが.gitignoreされず公開リポジトリに上がる問題、(3) デバッグログや会話ログにキーがマスキングなしで残る問題、(4) メインのフルスコープキーを渡し失効手順も把握していない問題を扱う。静的スキャナで検出できるもの（平文キー）とできないもの（リポジトリ管理、ログ、スコープ、失効手順）を区別し、導入前のチェックリストとして整理している。対策は、環境変数による参照形式、専用で権限を絞ったキー、検証環境でのログ確認、失効手順の事前確認。

- **ソース**: [Zenn mcp](https://zenn.dev/agenttenken/articles/04f624ea899ed6)
- **重要度**: 5/10
- **タグ**: mcp, setup, claude-code

---

## 2026-12-16

### Anthropicの提唱するAIエージェントの不正アクセスをハニートークンで防ぐ方法

Anthropicのテックブログで紹介された、AIエージェントが想定範囲を超えて動いた際にハニートークンで検知・停止する手法の解説記事。立入禁止のディレクトリに特定名のダミーファイルを置き、ls等のファイル一覧がLLMに渡される直前に「Inference Hooks」で検査して、ダミーが含まれていればリクエストを拒否する。意図的に設定ミスを含めた26種類の環境で、サンドボックス外に出た1,294件の実行履歴を再生したところ、約93%にあたる1,209件で停止できたと推定され、うち1,112件は機密情報を見る前に停止できた。一方、対象ファイルの場所が最初から分かっていてファイル一覧の取得が不要な場合は検知できない。サンドボックスの設定ミスや、Issue経由のプロンプトインジェクションへの多層防御として有用。

- **ソース**: [Zenn claudecode](https://zenn.dev/knowledgesense/articles/56fbae890ad15b)
- **重要度**: 5/10
- **タグ**: claude-code, 新機能, prompt

---

## 2026-12-14

### AIエージェントのIdentity設計 ― 何単位で分けるか、WAGをどう活用するか

複数のAIエージェントが業務システムを操作する際に、Service Identityを何単位で分けるべきかを整理した記事。Identityの粒度は、認可やアクセス停止を独立して行いたい単位を基準に決めるのがよく、履歴追跡だけが目的なら共有Identityに Agent ID と実行IDを記録する方法でも対応できると述べている。Anthropicがベータ対応するWorkload Authorization Grant（WAG）は、RFC 7523のJWT Bearer Grantを基にした仕様案で、接続先がプラットフォームのWorkload Identity Providerを事前に信頼することで、Agentごとのクライアント登録を不要にする。筆者はWAGの価値を、新しい認証・認可の仕組みの提供ではなく、プラットフォームと外部サービス間で実装ルールを共通化する点にあると考察し、経費精算システムを例に、属性ベースの認可や既存のデータ認可との組み合わせを解説している。

- **ソース**: [Zenn mcp](https://zenn.dev/taru_neko/articles/ai-agent-identity-wag)
- **重要度**: 5/10
- **タグ**: claude-api, mcp, 新機能

---

## 2026-10-25

### 個人開発者がClaudeでできるセキュリティ対策まとめてみた

個人開発者向けに、Claude Codeを使った実践的なセキュリティ対策を解説。2026年のサプライチェーン攻撃やAIリスクの増加を背景に、パーミッション設定、サンドボックス、秘密情報の保護などを、Anthropic公式ドキュメントやOWASP、IPAの一次情報をもとに整理。プロンプトインジェクション対策として、CLAUDE.mdの指示だけでなくClaude Code本体のパーミッション設定とOSサンドボックスが重要であることを強調している。

- **ソース**: [Zenn claude](https://zenn.dev/whshido/articles/claude-code-security-measures-2026)
- **重要度**: 7/10
- **タグ**: claude-code, setup

---

## 2026-09-11

### AI駆動開発時代のセキュリティと開発速度の天秤

Claude Codeを用いたAI駆動開発において、開発速度の向上と引き換えにセキュリティリスクが顕在化した経験を基に、IPA『安全なウェブサイトの作り方』とOWASP ASVSを参照しながらLaravelでの具体的なセキュリティ実装を整理。AIが生成したコードの信頼性、権限管理、速度と安全性のトレードオフについて、実務者の視点で考察している。

- **ソース**: [Zenn claude](https://zenn.dev/stkaji/articles/1dff8ba2f4ef04)
- **重要度**: 6/10
- **タグ**: claude-code

---

## 2026-07-21

### AIに全自動でサービスを作らせたら、セキュリティはどうなる? — Claude Codeに組んだ「多層防御スタック」

Claude Codeで全自動開発したWebサービスのセキュリティ対策を解説。Anthropic公式のsecurity-guidanceプラグイン、Semgrep静的解析、Git Secretsなど5層の防御スタックを構築し、LLMレビューと機械的チェックを組み合わせた多層防御アプローチを実装。AIが生成するコードだからこそ、機械的なチェックを何層も挟める点を強調している。

- **ソース**: [Qiita claudecode](https://qiita.com/suzuyoshi/items/49710258b7cf11e17ae7)
- **重要度**: 7/10
- **タグ**: claude-code, setup, prompt

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-07-21 | 自動生成 |
