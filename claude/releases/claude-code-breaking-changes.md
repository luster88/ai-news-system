---
title: Claude Code Breaking Changes
category: releases
subcategory: claude-code-breaking-changes
tags:
- bugfix
- claude-api
- claude-code
- mcp
- release
- setup
- windows
- 新機能
date: '2026-11-05'
updated: '2026-12-22'
sources:
- url: https://qiita.com/picnic/items/6984d8e59c0e8b52dfab
  title: Claude Code v2.1.318 破壊的変更まとめ：ランナーログ・IDE拡張・deniedMcpServers
  date: '2026-11-05'
- url: https://qiita.com/NaokiIshimura/items/497afd9a11879d369d19
  title: Claude Code 開発者が注目している5つのアップデート（v2.1.321 - v2.1.325）
  date: '2026-11-14'
- url: https://qiita.com/NaokiIshimura/items/59520039c1504a84cf89
  title: Claude Code v2.1.321 - v2.1.325 リリースノートまとめ
  date: '2026-11-14'
- url: https://qiita.com/picnic/items/743e6af250b8f747de8b
  title: Claude Code v2.1.340 破壊的変更まとめ：mv確認必須化とrunner課金変更
  date: '2026-12-09'
- url: https://dev.classmethod.jp/articles/20261210-cc-updates-v2-1-341
  title: Claude Code v2.1.341 の主要アップデート - sandbox が保存済みログイン情報を既定で読まない変更と customHeadersHelper
    の追加
  date: '2026-12-11'
- url: https://dev.classmethod.jp/articles/20261209-cc-updates-v2-1-340
  title: Claude Code v2.1.340 の主要アップデート - accept edits モードの mv 確認と lockedEffortLevel
    追加
  date: '2026-12-11'
- url: https://qiita.com/picnic/items/3cd16f9e9e47f518c200
  title: Claude API tracing拡張とTerraform・Managed Agentsの破壊的変更
  date: '2026-12-16'
- url: https://qiita.com/picnic/items/d3f4413d533966a327dd
  title: Claude Code v2.1.348の破壊的変更と対応まとめ
  date: '2026-12-16'
- url: https://ai-heartland.com/news/claude-code-2-1-334-update
  title: Claude Code 2.1.334｜REVIEW.md対応と起動が止まる変更
  date: '2026-12-22'
---






# Claude Code Breaking Changes

---

## 2026-12-22

### Claude Code 2.1.334｜REVIEW.md対応と起動が止まる変更

変更点: Claude Code 2.1.333/2.1.334（2026-12-01公開）で、/code-review が REVIEW.md に従うようになった（2.1.333はリポジトリ直下、2.1.334はコミット済み変更があるファイルの上位フォルダ単位）。読まれるのは origin のデフォルトブランチ上のものに限られる。また、--allowedTools と --tools を複数値で渡した一部のリストや、リスト後ろに置いた指示文で起動が止まる破壊的変更が2.1.333で入り、2.1.334では自動コンパクトの auto 設定が現行1Mモデルで約1Mから約400Kに下がった。
影響: 作業ブランチにだけ REVIEW.md を置いても効かず、未コミット変更のみのフォルダや tests・examples・vendor などは対象外になる。既存スクリプトで --allowedTools を複数値指定していると起動が止まる恐れがあり、長時間セッションでは自動コンパクトが早く働く。
必要な対応: --allowedTools/--tools は1つの値にカンマ区切りでまとめ、指示文は前に置く。古いツール名や単独の「*」で止まる問題は2.1.337で修正済みなので更新を検討する。従来のコンパクト挙動に戻すなら /autocompact 1M を実行する。REVIEW.md はデフォルトブランチにコミットして使う。

- **ソース**: [AI Heartland](https://ai-heartland.com/news/claude-code-2-1-334-update)
- **重要度**: 7/10
- **タグ**: claude-code, release, 新機能

---

## 2026-12-16

### Claude API tracing拡張とTerraform・Managed Agentsの破壊的変更

2026年12月15日・16日付のAnthropic更新で、対応が必要な破壊的変更が3件ありました。Terraform providerでは一部の引数・属性が文字列からオブジェクト型に変わり、文字列比較が残っているとエラーなしにリソースが変更・破棄・作成される恐れがあります。Managed Agentsのlimitedネットワークのサンドボックスでは、別組織のAPIキーを使った呼び出しなど、Claude APIが拒否する対象が段階的に拡大されます。API tracingはコンパクションの使用量の記録先をモデルリクエストのspanに変更し、Google Cloud (Anthropic managed)やMCPクライアントspanにも対応しました。移行準備が整うまではproviderのバージョン固定が推奨されています。

- **ソース**: [Qiita claude](https://qiita.com/picnic/items/3cd16f9e9e47f518c200)
- **重要度**: 8/10
- **タグ**: claude-api, release, 新機能

---

### Claude Code v2.1.348の破壊的変更と対応まとめ

変更点: Claude Code v2.1.348 は多数の不具合修正に加え、既存運用に影響する挙動変更を含む。Self-hosted runner の git 読み取り（クローンフィルターのスキップ、シンボリックリンクでの失敗、git ラッパーの要件）、MEMORY.md が厳守指示として扱われなくなった点、OpenTelemetry へのプラグイン名・スキル名の追加、claude -p のアカウント切り替えやパイプ引数付き ! シェル行の挙動、コンテナでのサインアウト時にホストもサインアウトされる点が変わった。2.1.347 のゲートウェイ通信失敗や MCP ツール消失のリグレッションも修正され、大規模リポジトリの git fetch は最大10分待つようになった。
影響: CI や自動化で claude -p や Self-hosted runner を使う環境、独自の git ラッパーや部分クローンを使う環境に影響する。.credentials.json をコンテナにマウントしている場合はサインアウトの影響も受ける。MEMORY.md に書いた必須ルールは守られなくなる恐れがある。社内ゲートウェイ経由で使うチームには修正のメリットが大きい。Windows では Git Bash で直接書かれたホームフォルダーの rm を拒否するチェックが追加されたが、完全な保護ではない。
必要な対応: Self-hosted runner の git ラッパー、部分クローン、シンボリックリンク構成を確認する。MEMORY.md の必須ルールは CLAUDE.md へ移す。アカウント切り替えが必要な場合は /fork、--fork-session、--allow-account-switch を使う。テレメトリにプラグイン名を含めたくない場合は除外設定を検討する。

- **ソース**: [Qiita claude](https://qiita.com/picnic/items/d3f4413d533966a327dd)
- **重要度**: 7/10
- **タグ**: claude-code, release, bugfix

---

## 2026-12-11

### Claude Code v2.1.341 の主要アップデート - sandbox が保存済みログイン情報を既定で読まない変更と customHeadersHelper の追加

変更点: Claude Code v2.1.341（2026-12-09公開）は90件の変更を含み、新設定 customHeadersHelper が追加された。これはモデルへのリクエストに HTTP ヘッダーを付与するコマンドを指定する設定で、短時間有効なトークンを要求するゲートウェイ向け。ヘッダーは5分または JWT 期限の30秒前に再取得される。また sandbox 化されたコマンドが保存済みの SSH やクラウドのログイン情報を既定で読まなくなり、claude -p は別アカウントや別 API キーで始めたセッションを続ける前に停止する（段階的に展開中）。
影響: sandbox を有効にして aws や ssh を使っている環境では、アップデート後に資格情報が見つからず失敗する可能性がある。claude -p を使う自動化も、別アカウントのセッション再開時に止まる場合がある。CHANGELOG に breaking の明記はないが、既存の設定や自動化の見直しが必要になりうる変更が9件ある。
必要な対応: sandbox 内で資格情報が必要な場合は、sandbox.filesystem.allowRead に対象パスを追加するか、sandbox.credentials.preset を "none" に設定する。claude -p で別アカウントのセッションを続けるには --allow-account-switch か CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1 を指定する。短時間有効なトークンを使うゲートウェイの管理者は、customHeadersHelper の導入を検討する。

- **ソース**: [DevelopersIO claude-code](https://dev.classmethod.jp/articles/20261210-cc-updates-v2-1-341)
- **重要度**: 8/10
- **タグ**: claude-code, release, 新機能

---

### Claude Code v2.1.340 の主要アップデート - accept edits モードの mv 確認と lockedEffortLevel 追加

変更点: Claude Code v2.1.340 では計75件の変更が入った（追加8件、修正44件、改善9件、変更14件）。管理設定に lockedEffortLevel が追加され、Gateway には managed.require_loaded_settings と、サインイン・IPアドレス・User-Agent の監査イベントが加わった。accept edits モードでは mv の実行ごとに確認が入るようになり、auto モードでは安全チェックが問題を検出した場合、許可ルールがあっても MCP サーバーのブラウザ操作（Playwright のクリックなど）をブロックする。
影響: accept edits モードのヘッドレス・バックグラウンド・スケジュール実行では、許可ルールがないと mv が実行されなくなる。Playwright などの MCP でブラウザ操作を自動化している場合、auto モードでブロックされる場面が出る。自動化の利用者への影響が大きい。
必要な対応: ヘッドレス実行などで mv を使う場合は Bash(mv *) などの許可ルールを追加する。auto モードで MCP のブラウザ操作を自動化している場合は挙動を確認する。組織管理者は lockedEffortLevel と managed.require_loaded_settings の導入を検討する。
（補足: Claude Managed Agents と Claude Tag がベータ版で Workload Authorization Grants に対応した。）

- **ソース**: [DevelopersIO claude-code](https://dev.classmethod.jp/articles/20261209-cc-updates-v2-1-340)
- **重要度**: 7/10
- **タグ**: claude-code, release, mcp

---

## 2026-12-09

### Claude Code v2.1.340 破壊的変更まとめ：mv確認必須化とrunner課金変更

変更点: Claude Code v2.1.340 で、accept edits モードの mv コマンドが毎回確認制になり、Self-hosted runner のセッションが managed-settings.json のクラウドプロバイダ設定とサインインコマンドを使うようになった。Windows の Bash ツールではバックスラッシュが Git Bash 準拠で解釈される。auto モードでは安全チェックが問題ありと判定した場合、allow ルールで許可していても MCP のブラウザ・シミュレータ操作がブロックされ得る。--debug-dir に書き出したファイルはオーケストレーター終了時に削除される。Claude Desktop の chatTabEnabled を含む4設定は 2026年12月17日に廃止される。
影響: claude -p、CI、cron、スケジュール実行などの無人実行で mv を含む処理が確認待ちのまま止まる可能性がある。Self-hosted runner では managed-settings.json に古い設定が残っていると課金先（Bedrock・Vertex など）や認証経路が意図せず変わるおそれがある。Windows で二重バックスラッシュを使う skill やカスタムコマンド、Playwright MCP を auto モードで使う E2E 自動化、Claude Desktop を組織管理している環境にも影響する。
必要な対応: permissions の allow に Bash(mv *) などのルールを明示的に追加する。更新前に managed-settings.json の不要なプロバイダ設定を削除する。--debug-dir のログは終了前に回収する。Windows のバックスラッシュ記述と auto モードの MCP 操作を見直し、Claude Desktop の廃止対象設定は 2026年12月17日までに対応する。

- **ソース**: [Qiita claudecode](https://qiita.com/picnic/items/743e6af250b8f747de8b)
- **重要度**: 8/10
- **タグ**: claude-code, release, windows

---

## 2026-11-14

### Claude Code 開発者が注目している5つのアップデート（v2.1.321 - v2.1.325）

Claude Code v2.1.321～v2.1.325の5つの重要なアップデートを解説。サンドボックス内Bashコマンドの権限フローが変更され、無人実行には設定の見直しが必要に。未知のモデルIDのコンテキストウィンドウが200Kから1Mに拡大され、サードパーティゲートウェイ利用時は環境変数での調整が推奨される。Claude Fable 5.2がデフォルトモデルとなり、fast modeのレート制限時の挙動が改善された。

- **ソース**: [Qiita claude](https://qiita.com/NaokiIshimura/items/497afd9a11879d369d19)
- **重要度**: 7/10
- **タグ**: claude-code, release, 新機能

---

### Claude Code 開発者が注目している5つのアップデート（v2.1.321 - v2.1.325）

Claude Code v2.1.321〜v2.1.325の実務影響が大きい5つのアップデートを解説。サンドボックス内Bashの確認動作変更により無人実行が停止する可能性、未知モデルIDのコンテキストウィンドウが200Kから1Mへ変更されサードパーティゲートウェイでエラーが発生しうる問題、Claude Fable 5.2のデフォルト化とfast modeの改善について詳説。

- **ソース**: [Qiita claudecode](https://qiita.com/NaokiIshimura/items/497afd9a11879d369d19)
- **重要度**: 7/10
- **タグ**: claude-code, release, setup

---

### Claude Code v2.1.321 - v2.1.325 リリースノートまとめ

Claude Code v2.1.321-v2.1.325では、新デフォルトモデル Claude Fable 5.2（1Mコンテキスト、入力$8/出力$40）が追加され、実験的なCode Mode（ClaudeがJavaScriptでツールを呼び出す機能）が導入されました。プラグインのengines["claude-code"]によるバージョン範囲指定が可能になり、Bashコマンドの権限フローとセキュリティ修正が大幅に改善されました。MCP関連では、v1クライアントが削除され、v2互換モードへ移行しています。

- **ソース**: [Qiita claudecode](https://qiita.com/NaokiIshimura/items/59520039c1504a84cf89)
- **重要度**: 8/10
- **タグ**: claude-code, release, 新機能

---

## 2026-11-05

### Claude Code v2.1.318 破壊的変更まとめ：ランナーログ・IDE拡張・deniedMcpServers

Claude Code v2.1.318がリリースされ、3件の破壊的変更が含まれています。セルフホストランナーのログ行フォーマット変更により既存の監視スクリプトが動作しなくなる、IDEターミナルからの拡張自動インストールが廃止される、deniedMcpServersのURL適用範囲が拡大し既存のサーバーがブロックされる可能性があります。また、共有ネットワークホームでの設定消失、セッション継続性の問題、ヘッドレス実行での失敗が成功扱いになる問題など、重要なバグ修正も多数含まれています。

- **ソース**: [Qiita claude](https://qiita.com/picnic/items/6984d8e59c0e8b52dfab)
- **重要度**: 8/10
- **タグ**: claude-code, release, bugfix

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-11-05 | 自動生成 |
