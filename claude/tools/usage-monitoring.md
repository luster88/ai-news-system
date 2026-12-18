---
title: Usage Monitoring
category: tools
subcategory: usage-monitoring
tags:
- claude-api
- claude-code
- cowork
- mac
- prompt
- setup
- 新機能
date: '2026-04-24'
updated: '2026-12-18'
sources:
- url: https://zenn.dev/ouchan_ip/articles/aimo-ai-usage-monitor
  title: Claude / Codex / ZAI / Ollama の使用量を一画面でまとめて見る「aimo」を作った
  date: '2026-04-24'
- url: https://techcrunch.com/2026/05/14/clawdmeter-turns-your-claude-code-usage-stats-into-a-tiny-desktop-dashboard
  title: Clawdmeter turns your Claude Code usage stats into a tiny desktop dashboard
  date: '2026-05-14'
- url: https://www.reddit.com/r/ClaudeAI/comments/1tmo1sz/fav_desk_gadget_claude_code_usage_display
  title: 'Fav Desk Gadget: Claude Code Usage Display, codeMeter'
  date: '2026-05-24'
- url: https://www.reddit.com/r/ClaudeAI/comments/1u324g0/turned_this_lamp_into_a_claude_usage_meter_and_cc
  title: Turned this lamp into a Claude usage meter and CC status indicator
  date: '2026-06-11'
- url: https://zenn.dev/scalar_sol_blog/articles/20261218-012241-ccrec-guide
  title: 'Claude Code のやりとりを全部残して見返す: ccrec の使い方'
  date: '2026-12-18'
---





# Usage Monitoring

---

## 2026-12-18

### Claude Code のやりとりを全部残して見返す: ccrec の使い方

Claude Code のやりとりを記録・閲覧するツール ccrec（claude-code-recorder）の使い方を解説した記事です。Claude Code は ~/.claude/projects に JSONL でトランスクリプトを保存しますが、既定 30 日で自動削除され、人が読みにくく横断集計もできません。ccrec はフックで応答ごとの差分を SQLite に記録し、セッションの閲覧、Markdown 書き出し、Skill・モデル・プロジェクト別の使用量と推定費用、外部通信の確認、プロンプトの振り返りレポートを提供します。macOS アプリ（.dmg）と CLI の 2 通りで導入でき、Apache License 2.0 で公開されています。

- **ソース**: [Zenn claudecode](https://zenn.dev/scalar_sol_blog/articles/20261218-012241-ccrec-guide)
- **重要度**: 5/10
- **タグ**: claude-code, mac, prompt

---

## 2026-06-11

### Turned this lamp into a Claude usage meter and CC status indicator

Reddit ユーザーが Claude の使用状況とステータスをリアルタイムで可視化する物理デバイスを制作。Bluetooth スマートランプを利用し、Claude Code の動作状態（作業中は青、入力待ちはピンク、アイドルは白）と 5 時間の使用制限の残量をプログレスバーで表示する。Python スクリプトで実装され、CLI・IDE プラグイン・デスクトップアプリに対応。GitHub でオープンソース公開されている。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1u324g0/turned_this_lamp_into_a_claude_usage_meter_and_cc)
- **重要度**: 5/10
- **タグ**: claude-code, 新機能, cowork

---

## 2026-05-24

### Fav Desk Gadget: Claude Code Usage Display, codeMeter

Claude Code の使用状況を物理的なデスク用ディスプレイで表示する「codeMeter」というガジェットの紹介。5時間の使用量、週間使用量、リセットまでのカウントダウン、制限に近づくとカラー警告を表示する。WiFi接続で動作し、ブラウザタブやアプリ不要で使用状況を常時確認できる。ソースコードは無料で共有可能、完成品は Encinitas3D.com で販売中。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1tmo1sz/fav_desk_gadget_claude_code_usage_display)
- **重要度**: 4/10
- **タグ**: claude-code, 新機能, setup

---

## 2026-05-14

### Clawdmeter turns your Claude Code usage stats into a tiny desktop dashboard

オープンソースプロジェクト「Clawdmeter」が登場。Claude Code の使用統計をデスクトップ上の小型ハードウェアダッシュボードで可視化できるツール。アイスランドの開発者が Claude の支援を受けて数日で開発し、AI トークン消費を最大化する「tokenmaxxing」トレンドを象徴するプロジェクトとして注目されている。ESP32ベースのデバイスで Bluetooth 接続により動作する。

- **ソース**: [TechCrunch Claude](https://techcrunch.com/2026/05/14/clawdmeter-turns-your-claude-code-usage-stats-into-a-tiny-desktop-dashboard)
- **重要度**: 6/10
- **タグ**: claude-code, 新機能, cowork

---

## 2026-04-24

### Claude / Codex / ZAI / Ollama の使用量を一画面でまとめて見る「aimo」を作った

Claude、ChatGPT、Z.ai、Ollamaの使用量を1画面で確認できるダッシュボードツール「aimo」が公開されました。ブラウザ拡張とローカルHTTPサーバーで動作し、各サービスのログインセッションを活用するため追加のAPI key設定が不要です。複数AIサービスの利用制限を統合表示し、エージェント向けJSON APIも提供します。

- **ソース**: [Zenn claude](https://zenn.dev/ouchan_ip/articles/aimo-ai-usage-monitor)
- **重要度**: 6/10
- **タグ**: claude-api, cowork, 新機能

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-24 | 自動生成 |
