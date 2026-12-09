---
title: Claude Code Breaking Changes
category: releases
subcategory: claude-code-breaking-changes
tags:
- bugfix
- claude-code
- release
- setup
- windows
- 新機能
date: '2026-11-05'
updated: '2026-12-09'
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
---



# Claude Code Breaking Changes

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
