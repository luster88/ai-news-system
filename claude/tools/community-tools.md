---
title: Community Tools
category: tools
subcategory: community-tools
tags:
- claude-code
- cowork
- mac
- opus
- performance
- prompt
- setup
- 新機能
date: '2026-03-27'
updated: '2026-12-28'
sources:
- url: https://www.reddit.com/r/ClaudeAI/comments/1s5bc5e/showcase_world_visualizer_is_claude_dumb_for_you
  title: Showcase] (World Visualizer) Is claude dumb for you today?
  date: '2026-03-27'
- url: https://www.reddit.com/r/ClaudeAI/comments/1vqx297/i_coded_terminal_manager_for_adhd_brains_100
  title: I coded terminal manager for ADHD brains. 100% Opensource.
  date: '2026-08-17'
- url: https://www.reddit.com/r/ClaudeAI/comments/1vvi3x1/i_built_an_english_claudish_translator
  title: I built an English ↔ Claudish translator
  date: '2026-08-22'
- url: https://qiita.com/tasekino/items/e8d0c6f104213a557d1a
  title: 7文字しか投稿できない社内SNSを作った ―「パッション575」
  date: '2026-09-24'
- url: https://qiita.com/connectonion/items/2f3adb8058ea59387fc4
  title: Codex の会話を Claude Code に引き継ぐ：`co handoff` でセッションを渡す方法
  date: '2026-12-28'
- url: https://qiita.com/deeplink_jp/items/93a185e4954378cde262
  title: Claude Code / Codex のスマホ連携がつながらない日のための逃げ道
  date: '2026-12-28'
---





# Community Tools

---

## 2026-12-28

### Codex の会話を Claude Code に引き継ぐ：`co handoff` でセッションを渡す方法

ConnectOnion の実験的機能 `co handoff` を使い、Codex や Claude Code などのセッションを引き継ぎ資料にまとめて、同僚や自分宛てに渡す方法を解説した記事。資料には自分のメッセージ全文、AI の返答、短いレポート、コードの場所が含まれる。送信前にはプライベートな文や秘密情報が除去され、外部に出る内容の全文がプレビュー表示されるため、承認したときだけ送られる。受け取った側は表示された 1 行を Codex か Claude Code に貼り付けるだけで作業を再開できる。Codex から Claude Code へ移す場合は、自分宛てに送る形で行う。handoff スキルと Python 3.11 以降が必要な co CLI のインストール手順、--agent や --session などのオプションも紹介している。

- **ソース**: [Qiita claudecode](https://qiita.com/connectonion/items/2f3adb8058ea59387fc4)
- **重要度**: 5/10
- **タグ**: claude-code, setup, 新機能

---

### Claude Code / Codex のスマホ連携がつながらない日のための逃げ道

Claude Code の Remote Control や Codex のスマホ QR ペアリングが GitHub issue で不具合報告されている状況を踏まえ、公式の経路を通らずスマホから PC のターミナルへ直接入る回避策を紹介する記事。筆者は自社ツール DeepLink リモート版の開発者で、記事は自社ツールの紹介である。PC に DeepLink を入れてリモートターミナルを有効にし、許可するフォルダーを追加すると、スマホから claude / codex を PC 上と同じように操作できる。AI へのリクエストは中継せず、認証も PC 側の設定をそのまま使う。リモートライセンス（月6ドル）が必要で、通知からの直接承認はできず、PC のスリープ中は接続できないなどの制約もある。

- **ソース**: [Qiita claudecode](https://qiita.com/deeplink_jp/items/93a185e4954378cde262)
- **重要度**: 4/10
- **タグ**: claude-code, setup, mac

---

## 2026-09-24

### 7文字しか投稿できない社内SNSを作った ―「パッション575」

社内ハッカソンで7文字以内の投稿に制限した社内SNS「パッション575」を開発。投稿を極端に短くし、リアクションを「をかし」「あはれ」の2つに絞ることで、部署横断のコミュニケーションを活性化。スワイプ操作のみのUIで「書く・読む」コストをゼロに近づけた。技術スタックはFastAPI+React、後半ではAIによる実装でやらかした記録も紹介。

- **ソース**: [Qiita claudecode](https://qiita.com/tasekino/items/e8d0c6f104213a557d1a)
- **重要度**: 4/10
- **タグ**: claude-code, setup

---

## 2026-08-22

### I built an English ↔ Claudish translator

コミュニティメンバーが「Claudish」（Claudeの特徴的な表現スタイル）と英語を相互翻訳するツールを開発しました。ProgramAsWeightsを使用したニューラルプログラムとして実装されており、CPUで動作可能です。デモサイトとGitHubでコードが公開されており、以前投稿されたClaudish翻訳プラグインに触発されて作成されました。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1vvi3x1/i_built_an_english_claudish_translator)
- **重要度**: 4/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-08-17

### I coded terminal manager for ADHD brains. 100% Opensource.

ADHD向けに開発されたオープンソースのターミナルマネージャーの紹介。複数プロジェクトやSSH接続の管理を単一キャンバスで行え、永続的なセッション、Git統合、ターミナル間通信などの機能を備える。Claudeを使って開発され、r/ClaudeCodeで30万ビューを記録。Mac Terminalの代替として、VS Codeの負荷軽減も目的としている。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1vqx297/i_coded_terminal_manager_for_adhd_brains_100)
- **重要度**: 5/10
- **タグ**: claude-code

---

## 2026-03-27

### Showcase] (World Visualizer) Is claude dumb for you today?

コミュニティメンバーがClaudeを使って「claudedumb.com」というWebサイトを構築。世界中のユーザーからClaudeのパフォーマンス（特にOpus）に関するフィードバックをリアルタイムで可視化するツール。Claudeが5プロンプト以下でRender上のインフラ、データベース、リアルタイム同期などすべてを構築した実例として紹介されている。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1s5bc5e/showcase_world_visualizer_is_claude_dumb_for_you)
- **重要度**: 4/10
- **タグ**: opus, performance, cowork

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-27 | 自動生成 |
