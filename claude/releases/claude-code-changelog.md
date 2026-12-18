---
title: Claude Code Changelog
category: releases
subcategory: claude-code-changelog
tags:
- bugfix
- claude-api
- claude-code
- mcp
- performance
- release
- sonnet
- 新機能
date: '2026-06-29'
updated: '2026-12-18'
sources:
- url: https://qiita.com/moha0918_/items/8bd90fc2c1391c4769a1
  title: Claude Code v0.2.21〜v2.1.195｜CLIからマルチエージェント基盤への全履歴｜毎日Changelog解説
  date: '2026-06-29'
- url: https://qiita.com/moha0918_/items/8bd90fc2c1391c4769a1
  title: Claude Code v0.2.21〜v2.1.195｜CLIからマルチエージェント基盤への全履歴｜毎日Changelog解説
  date: '2026-06-29'
- url: https://qiita.com/moha0918_/items/6fac5264ef4c4497d188
  title: Claude Code v2.1.196〜v2.1.197｜Sonnet 5 がデフォルトに｜毎日Changelog解説
  date: '2026-06-30'
- url: https://qiita.com/moha0918_/items/181b45d5e97df7012263
  title: Claude Code v2.1.198｜背景エージェントがdraft PRまで自走｜毎日Changelog解説
  date: '2026-07-01'
- url: https://qiita.com/picnic/items/333e17bf379a0e6a9952
  title: Claude Code v2.1.198：Claude in Chrome GAと自動PR作成のインパクト解説
  date: '2026-07-02'
- url: https://qiita.com/moha0918_/items/6fc5910d8bdf6343498b
  title: Claude Code v2.1.201｜Sonnet 5 が会話途中の system role をやめる｜毎日Changelog解説
  date: '2026-07-05'
- url: https://qiita.com/moha0918_/items/bcd8b890eb0f4c224365
  title: Claude Code v2.1.202〜v2.1.203｜バックグラウンドエージェント総ざらい修正｜毎日Changelog解説
  date: '2026-07-07'
- url: https://qiita.com/moha0918_/items/6b07151a020d40ff6657
  title: Claude Code v2.1.204〜v2.1.205｜自動モードの安全弁が増える｜毎日Changelog解説
  date: '2026-07-08'
- url: https://qiita.com/picnic/items/e6d330b7723ee647fdcd
  title: Claude Code v2.1.205まとめ：MCP名予約の破壊的変更と安全性強化
  date: '2026-07-09'
- url: https://qiita.com/moha0918_/items/719ee336cd64f9e78423
  title: Claude Code v2.1.206｜/doctor が CLAUDE.md を削れと言い出す｜毎日Changelog解説
  date: '2026-07-10'
- url: https://qiita.com/picnic/items/d1ac24b797423941d494
  title: Claude Code v2.1.207の破壊的変更まとめ：Auto mode既定化とプラグインのシェル対策
  date: '2026-07-11'
- url: https://qiita.com/moha0918_/items/7701fef6ec098243ba32
  title: Claude Code v2.1.208〜v2.1.209｜長時間セッションのメモリリーク一掃｜毎日Changelog解説
  date: '2026-07-14'
- url: https://qiita.com/moha0918_/items/b604352231f9a8a76a38
  title: Claude Code v2.1.233｜TodoWrite が Fable 5 / Sonnet 5 で無効に｜毎日Changelog解説
  date: '2026-08-15'
- url: https://qiita.com/moha0918_/items/8075926f722e7cd5fca3
  title: Claude Code v2.1.299〜v2.1.302｜54 分の放置で idle compaction が走る｜週刊Changelog解説
  date: '2026-10-18'
- url: https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.340
  title: v0.3.340
  date: '2026-12-09'
- url: https://github.com/anthropics/claude-code/releases/tag/v2.1.341
  title: v2.1.341
  date: '2026-12-10'
- url: https://github.com/anthropics/claude-code/releases/tag/v2.1.345
  title: v2.1.345
  date: '2026-12-11'
- url: https://github.com/anthropics/claude-code/releases/tag/v2.1.346
  title: v2.1.346
  date: '2026-12-12'
- url: https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.346
  title: v0.3.346
  date: '2026-12-12'
- url: https://dev.classmethod.jp/articles/20261212-cc-updates-v2-1-346
  title: Claude Code v2.1.346 の主要アップデート - OpenTelemetry スパンの拡充とサンドボックスの挙動変更
  date: '2026-12-14'
- url: https://dev.classmethod.jp/articles/20261216-cc-updates-v2-1-348
  title: Claude Code v2.1.348 の主要アップデート - フックへの attachments 追加と auto mode のプロンプト改善
  date: '2026-12-17'
- url: https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.349
  title: v0.3.349
  date: '2026-12-17'
- url: https://github.com/anthropics/claude-code/releases/tag/v2.1.352
  title: v2.1.352
  date: '2026-12-18'
---





















# Claude Code Changelog

---

## 2026-12-18

### v2.1.352

変更点: /code-review --stack によるスタックされたブランチの一括レビュー（--comment 指定で各ブランチの PR に個別コメント）、MCP ツールの個別パラメータに対する deny/ask ルール、pluginRedirects 管理設定、/diff のリポジトリ別タブ、macOS サンドボックスの sandbox.network.allowLocalPorts、Google Cloud 上の Claude モデルでの /fast モード（Opus 5.5 と最新の Fable 対象）、OTEL_LOG_TOOL_NAMES、/claude-api スキルの Rust 対応、CLAUDE_CONFIG_DIR が ~ で始まる場合の起動時警告、/doctor の macOS 警告を追加。2.1.349 で発生した Claude in Chrome のページ置換頻度の増加と、ホームフォルダが git リポジトリの場合に git コマンドが毎回確認を求める問題も修正。
影響: スタック型ブランチ運用のレビュー効率や、MCP ツール権限の細かな制御、組織でのプラグイン管理、macOS サンドボックスでの localhost 接続が改善される。2.1.349 由来の回帰も解消される。
必要な対応: CLAUDE_CONFIG_DIR を ~ で始まる値にしている場合は展開されないため、絶対パスへの変更が必要。それ以外は任意で、新しい設定や機能を必要に応じて利用する。

- **ソース**: [Claude Code Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.352)
- **重要度**: 7/10
- **タグ**: claude-code, release, 新機能

---

## 2026-12-17

### Claude Code v2.1.348 の主要アップデート - フックへの attachments 追加と auto mode のプロンプト改善

変更点: Claude Code v2.1.348 は104件の変更を含み、UserPromptSubmit フックの入力に attachments が追加され、送信した画像のファイルパスを受け取れるようになった。環境変数 CLAUDE_CODE_RESTORE_CONFIG_FROM_BACKUP により、claude -p は ~/.claude.json が破損していても正常なバックアップから復元して継続できる。auto mode でブロックされたパイプや && を含むコマンドは、セッション中ずっと許可できるようになった。2.1.347 のリグレッションも修正され、短いネットワーク切断後に HTTP MCP サーバーのツールが失われる問題と、beta ヘッダーが 403 で拒否されて新モデルへのメッセージが全て失敗する問題が解消された。サブエージェント報告時にコミットやプッシュがバックグラウンド化され、コミットフック失敗で Claude の編集が消える問題も直った。セキュリティ面では、Windows の Git Bash でホームフォルダーへの rm を拒否するチェックが追加され、VS Code 拡張の許可プロンプトへの意図しない回答も修正された。
影響: 2.1.347 で HTTP MCP ツールの消失やゲートウェイ経由の 403 失敗が出ていた環境は、更新で解消する。破壊的変更が8件あり、MEMORY.md に厳密なルールを書いている場合や、コンテナに .credentials.json をマウントしている場合は更新後に動作が変わる。Windows の rm チェックは bash -c、PowerShell、スクリプト経由の削除を対象外とするため、これだけでは防御にならない。
必要な対応: 更新前に破壊的変更の節を確認し、MEMORY.md や .credentials.json のマウントを使っている場合は影響を点検する。2.1.347 利用者は 2.1.348 へ更新する。

- **ソース**: [DevelopersIO claude-code](https://dev.classmethod.jp/articles/20261216-cc-updates-v2-1-348)
- **重要度**: 7/10
- **タグ**: claude-code, release, 新機能

---

### v0.3.349

Claude Agent SDK TypeScript の v0.3.349 リリース。setMcpServers() が無効な command・args・url を持つサーバーでセッションを終了したり内部エラーを報告したりする問題や、args を省略した stdio MCP サーバーが起動しない問題を修正した。forkSession() による履歴欠落、context: fork を使うスキルの最終テキストが失われる問題、readMcpResource() の _meta.ui 欠落なども修正されている。また、query()・startup()・prewarm() が渡されたオプションをコピーするようになり、中止済みの abortController では Claude Code プロセスを起動しなくなるなど、動作の変更も含まれる。

- **ソース**: [Claude Agent SDK TS Releases](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.349)
- **重要度**: 6/10
- **タグ**: claude-api, mcp, bugfix

---

## 2026-12-14

### Claude Code v2.1.346 の主要アップデート - OpenTelemetry スパンの拡充とサンドボックスの挙動変更

変更点: Claude Code v2.1.346（2026-12-12公開）で計83件の変更（追加9・変更11・改善5・修正58）。OTEL_LOG_SYSTEM_PROMPTS が追加され、カスタム／追加のシステムプロンプトを OpenTelemetry のトレーススパンに載せられる（既定は無効）。macOS サンドボックスに sandbox.allowNewRepositories が追加され、サンドボックス内での git リポジトリのクローン・作成が可能になった。また、Claude が書いたファイルへのユーザー編集が元に戻る問題、claude agents 削除時に別セッションの worktree が未コミット変更ごと消える問題、VS Code の差分変更が破棄される問題などが修正された。VS Code 拡張向けの変更は16件。
影響: OpenTelemetry の変更に伴い、既存のダッシュボードやスクリプトの見直しが必要になる場合がある。CHANGELOG で breaking と明記された変更が1件、利用者側の対応が必要な挙動変更が4件ある。
必要な対応: OpenTelemetry のダッシュボードやスクリプトを使っている場合は変更内容を確認して見直す。「破壊的変更・要対応」の節の5件を確認し、サンドボックス設定やシステムプロンプトのトレース取得が必要なら各設定を有効化する。なお記事では、Claude のステータスページの稼働率が、実際のリクエスト成功率（5分バケットの平均）に基づく算出へ刷新されたことも紹介している。

- **ソース**: [DevelopersIO claude-code](https://dev.classmethod.jp/articles/20261212-cc-updates-v2-1-346)
- **重要度**: 7/10
- **タグ**: claude-code, release, 新機能

---

## 2026-12-12

### v2.1.346

変更点: macOS向けにsandbox.allowNewRepositoriesを追加し、サンドボックス内でgitリポジトリの clone/作成が可能に。プラグインのアンインストール時に設定やシークレットが残る可能性がある場合の警告を追加。OpenTelemetry関連ではOTEL_LOG_SYSTEM_PROMPTS（デフォルトOFF）、スパンへのerror.type・リクエスト設定・ツール名の追加、失敗ターンのerrorステータス化、LLMゲートウェイ経由のmetadata.user_idへのcc_entrypoint追加（CLAUDE_CODE_ATTRIBUTION_HEADER=0で除外可）が入った。多数のバグ修正として、/compactや/rewind後のEsc操作で次のメッセージが無視される問題、/rewindの「Summarize from here」で会話が欠落する問題、CLAUDE.md大幅変更後の「Prompt is too long」エラー、claude agentsで他セッションが使うworktreeが削除される問題、サブエージェントがMonitor開始後に結果なく終了する問題、10分超のタイムアウトが途中停止する問題、VS Codeのdiff編集が失われる問題などを修正。
影響: OpenTelemetryのダッシュボードやアラートで、失敗ターンがerrorステータスとして計上されるようになるため、集計条件の確認が必要。LLMゲートウェイ経由のリクエストメタデータにcc_entrypointが加わる。会話操作・サブエージェント・長時間コマンド・worktree管理の安定性が向上する。
必要な対応: OpenTelemetryでエラー数を監視している場合は、ダッシュボードとアラートの定義を見直す。cc_entrypointをメタデータに含めたくない場合はCLAUDE_CODE_ATTRIBUTION_HEADER=0を設定する。システムプロンプトをトレースに記録したい場合のみOTEL_LOG_SYSTEM_PROMPTSを有効化する。

- **ソース**: [Claude Code Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.346)
- **重要度**: 6/10
- **タグ**: claude-code, release, bugfix

---

### v0.3.346

Claude Agent SDK TypeScript の v0.3.346 は、Claude Code v2.1.346 と同等の内容に更新されたリリースです。Settings 型への sandbox.allowNewRepositories の追加、Read ツール出力への part フィールドと notText フィールドの追加といった新機能があります。バックグラウンド移行後のシェルコマンドのタイムアウト、context: fork を使うスキルの結果報告、MCP ツールの更新、sessionStore の resume、SpareProcess.claim() に関する不具合も修正されています。一方で、プロンプトストリームと Query.streamInput() が制御メッセージを TypeError で拒否するようになり、sandbox オプションの filesystem.disabled の扱いも変わるなど、既存コードに影響しうる挙動変更が含まれます。

- **ソース**: [Claude Agent SDK TS Releases](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.346)
- **重要度**: 6/10
- **タグ**: claude-code, release, bugfix

---

## 2026-12-11

### v2.1.345

変更点: ワークフローの失敗・中断後の再開（/workflows で p キー）、フルスクリーンでの Shift-click テキスト選択、fast モードの利用クレジット消費通知、暗号解析と判定されたメッセージでの自動モデル切替（Fable 5.2→5.1、Opus 5.5→5）を追加。Vertex AI の Workforce Identity と Foundry の Microsoft Entra ID による /login、管理設定 permissions.webFetchAllowRulesSkipAsk と sandbox.allowManagedExcludedCommandsOnly、フックへの model と context_window_size の追加、OpenTelemetry の canonical_model などの拡張も含まれる。Bedrock/Vertex でリージョンや [1m] 設定の不整合に対する警告も追加された。修正では、Node.js 18/20 で npm install すると古い 2.1.197 が入る問題、MCP ツールが大きすぎて「Prompt is too long」から抜け出せない問題、MCP サーバーの設定修正後に最大15分スキップされる問題やスリープ復帰時のタイムアウト、Claude Code 停止時に無関係なプログラムが終了される問題が解消された。
影響: 企業管理環境での認証や権限管理が柔軟になり、監視・テレメトリの精度が向上する。MCP 利用時の安定性とインストールの信頼性も改善される。暗号解析と判定された場合は、より低いバージョンのモデルへ自動で切り替わる。
必要な対応: 特になし。Node.js 18/20 で古い版が入っていた場合は再インストールで最新版を取得する。fast モード利用者は利用クレジットを消費する点に注意する。

- **ソース**: [Claude Code Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.345)
- **重要度**: 7/10
- **タグ**: claude-code, release, mcp

---

## 2026-12-10

### v2.1.341

変更点: モデルへのリクエストにHTTPヘッダーを追加するコマンドを指定できる設定 customHeadersHelper が追加された（短期トークンが必要なゲートウェイ向け）。あわせて多数の不具合が修正された。auto モードの誤起動（トップレベルの "defaultMode": "default" 指定時）、テレメトリー無効時の claude.ai プラグイン／スキル同期失敗、リモートMCPサーバーの再サインイン問題、画像の欠落、コンパクション失敗や "Autocompact is thrashing"、スケジュールタスクの多重実行、バックグラウンドセッションの再起動時の挙動、macOS ログアウト後のサインイン喪失、Sonnet 5.5／Haiku 5.5 での auto モード拒否、"Always allow" ルールの再確認、claude -p の再開セッションやエラー表示、/model と /fast の fast mode 表示、大きなファイルを何度も編集した際のメモリ肥大化などが対象。
影響: 認証付きゲートウェイ環境での運用性が上がる。auto モードやバックグラウンドセッション、MCP 連携、長い会話や画像を多用するワークフロー、claude -p を使う自動化の安定性が向上する。managed／user 設定で defaultMode を default にしていた環境では、手動モードで起動するようになる。
必要な対応: 必須の対応はなし。ゲートウェイで短期トークンを使う場合は customHeadersHelper を設定する。macOS のバックグラウンドセッションはログアウト後、次に claude agents を開くと再起動される。

- **ソース**: [Claude Code Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.341)
- **重要度**: 6/10
- **タグ**: claude-code, release, bugfix

---

## 2026-12-09

### v0.3.340

変更点: Settings型にlockedEffortLevel（ユーザーが変更できない管理設定のeffortレベル）を追加。環境変数CLAUDE_CODE_ENABLE_BG_SHELL_PRESSURE_REAPを追加し、メモリが危機的に不足した際にアイドル状態のヘッドレスセッションがバックグラウンドコマンドを停止できるようにした。フォークされたセッションが、元セッションで実行中のバックグラウンドタスクを停止済みとClaudeに伝えてしまう不具合を修正。acceptEditsパーミッションモードがmvをカバーしなくなった（Bash(mv *)などのルールで許可しない限りcanUseToolに渡される）。ピア依存の@modelcontextprotocol/sdk（MCP SDK v1）、アプリ側で未宣言の同パッケージからのimport、createSdkMcpServer().instanceのv1サーバーが非推奨となった。Claude Code v2.1.340と同等になった。
影響: acceptEditsモードでmvが自動承認されなくなるため、mvを多用する自動化ワークフローで承認フローや挙動が変わる。MCP SDKはv2へ移行する予定で、本リリースの7日以上後の0.3.xリリースでピア依存が@modelcontextprotocol/server ^2.3.0に置き換わり、instanceの型も新しくなる。createSdkMcpServer({ name, tools })とtool()の引数は変わらない。
必要な対応: mvを自動許可したい場合はBash(mv *)などの許可ルールを追加する。アプリ内で@modelcontextprotocol/sdkを直接importしている場合は、v2ピア版のリリースで削除されるため、今のうちに自前のdependenciesへ追加する。createSdkMcpServer().instanceを直接利用しているコードはv2の新しい型への対応を準備する。

- **ソース**: [Claude Agent SDK TS Releases](https://github.com/anthropics/claude-agent-sdk-typescript/releases/tag/v0.3.340)
- **重要度**: 7/10
- **タグ**: claude-api, release, mcp

---

## 2026-10-18

### Claude Code v2.1.299〜v2.1.302｜54 分の放置で idle compaction が走る｜週刊Changelog解説

Claude Code v2.1.299〜v2.1.302のリリースノート解説。20万トークン以上の会話を54分放置すると、プロンプトキャッシュ期限切れ前に自動要約する idle compaction 機能が追加された。MCPのallowルール仕様変更、文字コード変換の仕様変更、fork subagentのデフォルト有効化なども含まれる。

- **ソース**: [Qiita claude](https://qiita.com/moha0918_/items/8075926f722e7cd5fca3)
- **重要度**: 7/10
- **タグ**: claude-code, release, 新機能

---

## 2026-08-15

### Claude Code v2.1.233｜TodoWrite が Fable 5 / Sonnet 5 で無効に｜毎日Changelog解説

Claude Code v2.1.233 のリリースで、Opus 4.8・Sonnet 5・Fable 5・Mythos 5 以降のモデルでは TodoWrite / TaskCreate などの Todo 系ツールがデフォルトで無効化されました。これにより、これらのツールに依存していた hook や statusline が動作しなくなります。環境変数 CLAUDE_CODE_ENABLE_TODO_TOOLS=1 で再有効化できますが、今後の互換性を考慮して依存を外す方向での見直しが推奨されます。Windows 版では v2.1.232 の Bash コマンド権限問題と NTLM 認証情報漏洩の脆弱性が修正され、GitLab のマージリクエスト URL サポートや MCP v2 の改善も含まれています。

- **ソース**: [Qiita claude](https://qiita.com/moha0918_/items/b604352231f9a8a76a38)
- **重要度**: 7/10
- **タグ**: claude-code, release, 新機能

---

## 2026-07-14

### Claude Code v2.1.208〜v2.1.209｜長時間セッションのメモリリーク一掃｜毎日Changelog解説

Claude Code v2.1.208では長時間セッションのメモリリークを修正し、ツール実行が最大7倍、transcriptサイズが最大79倍改善された。MCP stdeerの64MB制限、LSPドキュメントのLRU管理、file editキャッシュの16MB上限化など、複数のメモリ最適化が実施された。v2.1.209は背景セッションのダイアログ回帰を修正するhotfixリリース。

- **ソース**: [Qiita claude](https://qiita.com/moha0918_/items/7701fef6ec098243ba32)
- **重要度**: 7/10
- **タグ**: claude-code, bugfix, performance

---

### Claude Code v2.1.208〜v2.1.209｜長時間セッションのメモリリーク一掃｜毎日Changelog解説

Claude Code v2.1.208では長時間セッションで発生していた複数のメモリリークを修正し、ツール実行を最大7倍高速化、transcriptサイズを最大79倍削減しました。MCP stdioの stderr制限（64MB）、LSPドキュメントのLRU管理、file editキャッシュの制限など、メモリとパフォーマンスの最適化が中心です。v2.1.209は背景セッションでのダイアログ表示の回帰バグを修正するhotfixです。

- **ソース**: [Qiita claudecode](https://qiita.com/moha0918_/items/7701fef6ec098243ba32)
- **重要度**: 7/10
- **タグ**: claude-code, release, performance

---

## 2026-07-11

### Claude Code v2.1.207の破壊的変更まとめ：Auto mode既定化とプラグインのシェル対策

Claude Code v2.1.207では、Bedrock/Vertex/Foundry経由のデフォルトモデルがClaude Opus 4.8に変更され、Auto modeが既定で有効化されました。最も重要な破壊的変更として、プラグインのheadersHelperでシェル形式コマンド内での${user_config.*}展開がセキュリティ上の理由で禁止されました。また、.claude/settings.local.jsonとプロジェクトの.claude/settings.jsonの読み込み制限が強化され、既存の設定が無視される可能性があります。

- **ソース**: [Qiita claude](https://qiita.com/picnic/items/d1ac24b797423941d494)
- **重要度**: 8/10
- **タグ**: claude-code, release, bugfix

---

## 2026-07-10

### Claude Code v2.1.206｜/doctor が CLAUDE.md を削れと言い出す｜毎日Changelog解説

Claude Code v2.1.206 では /doctor コマンドに CLAUDE.md の冗長な記述を削除する診断機能が追加されました。コードベースから読み取れる内容を自動検出し削除候補として提示します。また MCP のサーバーごとの request_timeout_ms 設定が正しく反映されるようになり、60秒で切れていた長時間処理が解消されました。/commit-push-pr は pushDefault リモートも自動許可し、EnterWorktree は管理外 worktree で確認を挟むようになりました。

- **ソース**: [Qiita claude](https://qiita.com/moha0918_/items/719ee336cd64f9e78423)
- **重要度**: 7/10
- **タグ**: claude-code, 新機能, bugfix

---

### Claude Code v2.1.206｜/doctor が CLAUDE.md を削れと言い出す｜毎日Changelog解説

Claude Code v2.1.206がリリースされ、/doctorコマンドにCLAUDE.mdの肥大化診断機能が追加されました。コードから読み取れる重複記述を削除候補として提案し、コンテキスト圧迫を防ぎます。またMCPのper-server request_timeout_ms設定が正しく反映されるようになり、60秒で打ち切られていた長時間ツール呼び出しが動作するようになりました。その他、/commit-push-prがpushDefaultリモートを自動許可、バックグラウンドエージェントの自己更新が即座に行われるなど、18件のバグ修正を含む改善が施されています。

- **ソース**: [Qiita claudecode](https://qiita.com/moha0918_/items/719ee336cd64f9e78423)
- **重要度**: 7/10
- **タグ**: claude-code, 新機能, bugfix

---

## 2026-07-09

### Claude Code v2.1.205まとめ：MCP名予約の破壊的変更と安全性強化

Claude Code v2.1.205がリリースされ、MCPサーバー名「Claude Browser」「Claude Preview」の予約化という破壊的変更が実施されました。autoモードでのトランスクリプト改ざん防止や危険なコマンド実行前の確認など安全性が大幅に強化され、Windowsでのworktree削除時のデータ損失バグなど重大なバグが修正されました。自動更新のメモリ使用量も約400MB削減され、/doctorコマンドが診断だけでなく修復機能も持つように進化しています。

- **ソース**: [Qiita claudecode](https://qiita.com/picnic/items/e6d330b7723ee647fdcd)
- **重要度**: 8/10
- **タグ**: claude-code, mcp, bugfix

---

## 2026-07-08

### Claude Code v2.1.204〜v2.1.205｜自動モードの安全弁が増える｜毎日Changelog解説

Claude Code v2.1.205で自動モードの安全機能が強化されました。セッション記録の改ざん禁止、未解決変数へのrm -rf実行前確認、通知への「人間の承認なし」明記が追加され、バックグラウンドエージェントの安全性が向上。自動更新のメモリ使用量も約400MB削減され、/doctorコマンドが総合セットアップ点検機能に拡張されました。

- **ソース**: [Qiita claude](https://qiita.com/moha0918_/items/6b07151a020d40ff6657)
- **重要度**: 7/10
- **タグ**: claude-code, release, 新機能

---

### Claude Code v2.1.204〜v2.1.205｜自動モードの安全弁が増える｜毎日Changelog解説

Claude Code v2.1.205で自動モード利用時の安全対策が大幅強化。セッション記録の改ざん禁止、未解決変数のrm -rf実行前確認、通知への「人間承認なし」明記が追加された。JSON Schema無効時の黙った挙動変更も修正され、--dangerously-skip-permissionsでの無人実行の安全性が向上。/doctorコマンドが総合セットアップ点検に進化し、自動更新のメモリ使用量も約400MB削減された。

- **ソース**: [Qiita claudecode](https://qiita.com/moha0918_/items/6b07151a020d40ff6657)
- **重要度**: 7/10
- **タグ**: claude-code, release, 新機能

---

## 2026-07-07

### Claude Code v2.1.202〜v2.1.203｜バックグラウンドエージェント総ざらい修正｜毎日Changelog解説

Claude Code v2.1.202〜v2.1.203のリリース解説。バックグラウンドエージェントの安定性向上が中心で、ANTHROPIC_BASE_URL環境変数が無視されAPIキーが既定エンドポイントに送信される重大なバグを修正。macOSで起動・切替時に15〜20秒フリーズする問題（v2.1.196のリグレッション）も解消。サブエージェントの作業引き継ぎ、Dynamic workflow size設定の追加、スキル再読み込みの二重化修正など20件超の修正を実施。

- **ソース**: [Qiita claude](https://qiita.com/moha0918_/items/bcd8b890eb0f4c224365)
- **重要度**: 7/10
- **タグ**: claude-code, release, bugfix

---

### Claude Code v2.1.202〜v2.1.203｜バックグラウンドエージェント総ざらい修正｜毎日Changelog解説

Claude Code v2.1.202〜v2.1.203のChangelog解説。バックグラウンドエージェント周りの安定化が中心で、ANTHROPIC_BASE_URLが無視されてAPIキーが既定エンドポイントに送信される重大なバグや、macOSで15〜20秒フリーズする問題（v2.1.196のリグレッション）が修正された。その他、サブエージェントの作業引き継ぎ、動的ワークフローサイズ設定の追加、スキル再読み込み時の二重化修正など20件超の改善を含む。

- **ソース**: [Qiita claudecode](https://qiita.com/moha0918_/items/bcd8b890eb0f4c224365)
- **重要度**: 7/10
- **タグ**: claude-code, bugfix, release

---

## 2026-07-05

### Claude Code v2.1.201｜Sonnet 5 が会話途中の system role をやめる｜毎日Changelog解説

Claude Code v2.1.201 で、Claude Sonnet 5 のセッションにおいて会話途中に system role で差し込んでいた harness reminder（TODO リスト、開いているファイル、ツール利用可否などのリマインダー）を通常のメッセージ列に変更。system role で渡すか user 側で渡すかでモデルの受け取り方が変わるため、Sonnet 5 向けにロール構成を調整した。対話利用では体感差はなく、セッションログを直接扱う開発者向けの変更。

- **ソース**: [Qiita claudecode](https://qiita.com/moha0918_/items/6fc5910d8bdf6343498b)
- **重要度**: 6/10
- **タグ**: claude-code, sonnet, release

---

## 2026-07-05

### Claude Code v2.1.201｜Sonnet 5 が会話途中の system role をやめる｜毎日Changelog解説

Claude Code v2.1.201 では、Claude Sonnet 5 のセッションにおいて、会話途中に system role で差し込んでいた harness reminder の挙動が変更された。リマインダー自体は残るが、system role ではなく通常のメッセージ列に載せる形に変更。対話利用では体感差はなく、セッションログを直接扱う開発者向けの調整となる。

- **ソース**: [Qiita claude](https://qiita.com/moha0918_/items/6fc5910d8bdf6343498b)
- **重要度**: 6/10
- **タグ**: claude-code, sonnet, release

---

## 2026-07-02

### Claude Code v2.1.198：Claude in Chrome GAと自動PR作成のインパクト解説

Claude Code v2.1.198がリリースされ、Chrome拡張機能の一般提供開始とバックグラウンドエージェントの自律化が進みました。最も重要な変更は、エージェントが完了時に確認なしで自動的にcommit・push・ドラフトPR作成まで行うようになった点です。これはCI/CDやブランチ保護ルールを運用するチームに大きな影響を与える破壊的変更であり、/agentsウィザードの廃止と合わせて運用手順の見直しが必要です。

- **ソース**: [Qiita claude](https://qiita.com/picnic/items/333e17bf379a0e6a9952)
- **重要度**: 8/10
- **タグ**: claude-code, release, 新機能

---

## 2026-07-01

### Claude Code v2.1.198｜背景エージェントがdraft PRまで自走｜毎日Changelog解説

Claude Code v2.1.198では、背景エージェントがworktree作業完了後に確認待ちで止まらず、commit・push・draft PR作成まで自動実行するようになった。agent_needs_input/agent_completedの通知フックが追加され、離席中の作業完了を検知可能に。ExploreエージェントがHaiku固定を廃止しメインセッションのモデルを継承、サブエージェントとコンパクションがextended thinking設定を引き継ぐようになり、出力品質が向上した。

- **ソース**: [Qiita claude](https://qiita.com/moha0918_/items/181b45d5e97df7012263)
- **重要度**: 8/10
- **タグ**: claude-code, 新機能, release

---

### Claude Code v2.1.198｜背景エージェントがdraft PRまで自走｜毎日Changelog解説

Claude Code v2.1.198で背景エージェントがworktreeでの作業完了後、commit・push・draft PR作成まで自動実行するようになった。agent_needs_input/agent_completedの通知フック追加により、離席中のエージェント状態を把握可能に。Exploreエージェントがメインセッションのモデルを継承し、サブエージェントとコンパクションがextended thinking設定を引き継ぐよう改善された。

- **ソース**: [Qiita claudecode](https://qiita.com/moha0918_/items/181b45d5e97df7012263)
- **重要度**: 8/10
- **タグ**: claude-code, release, 新機能

---

## 2026-06-30

### Claude Code v2.1.196〜v2.1.197｜Sonnet 5 がデフォルトに｜毎日Changelog解説

Claude Code v2.1.197でデフォルトモデルがClaude Sonnet 5に変更され、1Mトークンのコンテキスト窓と8/31までの$2/$10 per Mtokプロモ価格が利用可能に。v2.1.196では、コミット済み設定でのMCP自己承認の脆弱性修正、バックグラウンドジョブ復帰時の会話消失バグ修正、ストリーム監視のデフォルト有効化など、セキュリティと安定性の大幅な改善が実施された。

- **ソース**: [Qiita claude](https://qiita.com/moha0918_/items/6fac5264ef4c4497d188)
- **重要度**: 8/10
- **タグ**: claude-code, sonnet, release

---

## 2026-06-29

### Claude Code v0.2.21〜v2.1.195｜CLIからマルチエージェント基盤への全履歴｜毎日Changelog解説

Claude Codeの初期バージョンv0.2.21から最新v2.1.195までの全変更履歴を解説。単純なCLIツールからマルチエージェント基盤への進化を追跡し、Fable 5の一般公開、サブエージェントの5階層spawn、動的ワークフロー（数百エージェント編成）、プラグイン機構とSkills、Hooksなどの主要機能を網羅。PermissionルールやSandboxの修正履歴も詳述し、サブエージェントやバックグラウンド実行を業務活用する開発者向けに包括的な変遷をまとめている。

- **ソース**: [Qiita claude](https://qiita.com/moha0918_/items/8bd90fc2c1391c4769a1)
- **重要度**: 8/10
- **タグ**: claude-code, release, 新機能

---

### Claude Code v0.2.21〜v2.1.195｜CLIからマルチエージェント基盤への全履歴｜毎日Changelog解説

Claude Codeの最初の公開v0.2.21から最新v2.1.195までの全履歴を振り返る記事。単純なCLI補助ツールから、サブエージェントの多階層spawn・バックグラウンド実行・数百エージェントの動的ワークフローを扱うマルチエージェント基盤へと進化した経緯を解説。Fable 5の一般公開(v2.1.170)が大きな節目となり、/rewindによるコード巻き戻し、/usageによるプラン消費確認、プラグイン機構、Hooks、permission修正など多岐にわたる機能追加が紹介されている。

- **ソース**: [Qiita claudecode](https://qiita.com/moha0918_/items/8bd90fc2c1391c4769a1)
- **重要度**: 8/10
- **タグ**: claude-code, release, 新機能

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-06-29 | 自動生成 |
