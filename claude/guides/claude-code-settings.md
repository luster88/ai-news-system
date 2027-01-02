---
title: Claude Code Settings
category: guides
subcategory: claude-code-settings
tags:
- claude-api
- claude-code
- performance
- pricing
- prompt
- setup
- vscode
- 新機能
date: '2026-03-31'
updated: '2027-01-02'
sources:
- url: https://qiita.com/makoto-ogata@github/items/641a26f0d5d40aa1c0c4
  title: Claude Codeのsettings.jsonの設定をしよう
  date: '2026-03-31'
- url: https://qiita.com/makoto-ogata@github/items/641a26f0d5d40aa1c0c4
  title: Claude Codeのsettings.jsonの設定をしよう
  date: '2026-03-31'
- url: https://zenn.dev/kuzzken/articles/5c73122da6b93b
  title: Claude Code の settings.json を棚卸ししたら、許可ルールの9割が消せた
  date: '2026-07-23'
- url: https://ai-heartland.com/explain/claude-code-settings-guide
  title: Claude Code 設定ガイド｜settings.jsonのスコープ優先順位とpermissions設計
  date: '2026-08-12'
- url: https://zenn.dev/manntera/articles/9e98c6850f63c7
  title: Claude Codeの回答がイマイチだなぁ？って思った時に読む記事(非エンジニア向け)
  date: '2026-08-21'
- url: https://qiita.com/sescore/items/70cccbb575e6f5d02508
  title: Claude Code実践Tips15選：フリーランスエンジニアの市場価値を上げる設定術
  date: '2026-09-27'
- url: https://zenn.dev/zundamon_tools/articles/claude-news-weekly-2026-11-08
  title: Claude Code 週間ニュース（11/1〜11/7）：deny の Grep(パス) は無効・hook が Monitor にも走る
  date: '2026-11-08'
- url: https://ai-heartland.com/tool/claude-code-feedback-drafts
  title: Claude-drafted feedback とは｜Claude Code の報告下書きと止め方
  date: '2026-12-09'
- url: https://zenn.dev/miyan/articles/claude-code-autocompact-400k
  title: Claude Codeのauto-compactが約400Kに：確認・判断・戻し方
  date: '2026-12-20'
- url: https://qiita.com/ai_lab_0358/items/c15b68ed5281e901611d
  title: Claude Code設定ファイルの優先順位｜どのファイルに書けば効くかを公式ドキュメントで整理
  date: '2026-12-27'
- url: https://forest.watch.impress.co.jp/docs/serial/aistream/2167855.html
  title: マニアックな「Claude」の使いこなし！ 定額契約はそのままに“秘書役”をAPIで運用する【生成AIストリーム】
  date: '2026-12-29'
- url: https://zenn.dev/ryo_papa_eng/articles/6b90c0d56b7f06
  title: Claude Codeの権限モードを作業の種類で選ぶ：確認が残る操作の比較表
  date: '2027-01-02'
---











# Claude Code Settings

---

## 2027-01-02

### Claude Codeの権限モードを作業の種類で選ぶ：確認が残る操作の比較表

Claude Codeの権限モード（Manual・acceptEdits・auto・plan・dontAsk・bypassPermissions）ごとに、どの操作で確認が残るかを公式ドキュメント（2026年12月時点）に基づいて比較し、作業内容に合うモードの選び方を解説した記事。v2.1.283以降は対話型ターミナルとVS Codeの新規セッションがautoで始まること、Shift+Tabでの切り替え順、planで調査してから承認時に後続モードを選ぶ流れを説明している。また、planモードでも分類器が許可したシェルコマンドでファイルが変わり得ること、rm/rmdirによる重要パスの削除や.git・.claude・.vscodeなど保護パスへの書き込みの扱いがモードごとに異なること、denyルールはbypassPermissionsでも効くがallowルールは効かないことにも触れている。

- **ソース**: [Zenn claude](https://zenn.dev/ryo_papa_eng/articles/6b90c0d56b7f06)
- **重要度**: 6/10
- **タグ**: claude-code, setup, vscode

---

## 2026-12-29

### マニアックな「Claude」の使いこなし！ 定額契約はそのままに“秘書役”をAPIで運用する【生成AIストリーム】

Claude の定額契約（Team プラン等）は開発用にそのまま残し、秘書役の Claude Code だけを API 従量課金に分離して運用する方法を解説した記事。鍵を .env に置き、鍵を出力するだけの PowerShell スクリプトを apiKeyHelper に指定した専用設定ファイルを作り、起動時に --settings オプションで渡すことで、他のセッションに影響させずに実現できる。Team プランに付く月次 API クレジットは claude -p や自作プログラムでは使えるが、Claude Code の対話では「Credit balance too low」となり使えない点にも注意が必要。Windows 11・Claude Code v2.1.348/v2.1.353 で検証済みで、最後に秘書役から別の API を呼ぶ例も紹介している。

- **ソース**: [Hatena Bookmark Claude](https://forest.watch.impress.co.jp/docs/serial/aistream/2167855.html)
- **重要度**: 5/10
- **タグ**: claude-code, claude-api, pricing

---

## 2026-12-27

### Claude Code設定ファイルの優先順位｜どのファイルに書けば効くかを公式ドキュメントで整理

Claude Codeの設定ファイル（ユーザー、共有プロジェクト、プロジェクトローカル、管理設定の4種）の優先順位を、公式ドキュメントに基づいて整理した解説記事。同一キーの優先順位は管理設定 ＞ コマンドライン ＞ プロジェクトローカル ＞ 共有プロジェクト ＞ ユーザーの順で、環境変数は階層の外にあり、キーごとに扱いが決まっている。permissions.allow のようなリスト型は結合され、一部のセキュリティ系キーは厳しい値が優先される。設定が効かない場合は /status で読み込まれたファイルを確認し、上位階層での上書きやJSON書式エラー（コメントや末尾カンマ）を疑うのが基本。なお本記事は公式ドキュメントの要約で、実機検証は行われていない。

- **ソース**: [Qiita claudecode](https://qiita.com/ai_lab_0358/items/c15b68ed5281e901611d)
- **重要度**: 5/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-12-20

### Claude Codeのauto-compactが約400Kに：確認・判断・戻し方

Claude Code v2.1.334（2026年12月1日）で、ネイティブ1Mコンテキストを持つ現行モデルの auto-compact 窓の既定値（auto）が約400Kに変更された経緯と、その確認・判断・戻し方を解説した記事。実際の発動点は窓の約33K手前（窓400Kなら約367K、ステータスラインの使用率で約37%）で、表示が壊れているわけではない。現在値は /autocompact（引数なし）や /config の Auto-compact window 行で確認でき、公式推奨は auto のまま使うこと。巨大な読み込みを扱う作業のときだけ /autocompact 1M などで広げ、組織では managed settings で既定を配布する運用を提案している。変更はロールアウト中で、サードパーティープロバイダー利用時やテレメトリ無効時は先行して有効になっている。

- **ソース**: [Zenn claude](https://zenn.dev/miyan/articles/claude-code-autocompact-400k)
- **重要度**: 6/10
- **タグ**: claude-code, performance, 新機能

---

## 2026-12-09

### Claude-drafted feedback とは｜Claude Code の報告下書きと止め方

Claude Code の「Claude-drafted feedback」は、ツールの失敗が続いた場合などに Claude が SendFeedback ツールで報告の下書きを作り、~/.claude/feedback/drafts/ に保存する機能で、既定でオン（feedbackDrafts の既定値は notify）。送信するまで Anthropic には何も届かないが、/feedback の一覧から送る場合は会話履歴を付ける選択（Send transcript）が yes から始まり、共有した履歴は5年保持される。止めるには /config で off にするか、ユーザー設定に "feedbackDrafts": "off" を指定する（quiet はカードを消すだけで下書きは続く）。業務コードを扱うセッションでは送信前に Send transcript の値を確認する必要がある。

- **ソース**: [AI Heartland](https://ai-heartland.com/tool/claude-code-feedback-drafts)
- **重要度**: 5/10
- **タグ**: claude-code, 新機能, setup

---

## 2026-11-08

### Claude Code 週間ニュース（11/1〜11/7）：deny の Grep(パス) は無効・hook が Monitor にも走る

Claude Code の設定に関する重要な仕様変更と注意点をまとめた週間ニュース。deny設定でGrep(パス)が無効であること、Bashのhookが Monitor ツールでも実行されること、auto mode の hook、新機能（ログイン期限、/btw、VS Code拡張）、API の message threads（beta）と電子透かし対象追加、組織向けセキュリティ機能などが報告されている。

- **ソース**: [Zenn claude](https://zenn.dev/zundamon_tools/articles/claude-news-weekly-2026-11-08)
- **重要度**: 6/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-09-27

### Claude Code実践Tips15選：フリーランスエンジニアの市場価値を上げる設定術

Claude Codeを毎日使用するフリーランスエンジニアが、2026年9月時点での実践的な設定術15選を共有。CLAUDE.mdの使い分け、permissionsとhooksによる安全対策、サブエージェントの役割分担、カスタムスラッシュコマンド、Plan Mode活用、モデル選択基準（Opus 5/Sonnet 5/Haiku 4.5）、Playwright MCP連携など、実際の運用で効果があった設定と失敗事例を紹介している。

- **ソース**: [Qiita claude](https://qiita.com/sescore/items/70cccbb575e6f5d02508)
- **重要度**: 6/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-08-21

### Claude Codeの回答がイマイチだなぁ？って思った時に読む記事(非エンジニア向け)

Claude Codeのeffort設定（低～最大の5段階）は「頭の良さ」ではなく「どこまで手間をかけるか」を制御する。最大設定にすると、指示があいまいな場合に推測で余計な作業をして長文で的外れな回答になることがある。迷ったらmedium/highを選び、maxは一時的な使用に留める。より良い回答を得るには、effortを上げるより指示を具体的にすることが重要。

- **ソース**: [Zenn claude](https://zenn.dev/manntera/articles/9e98c6850f63c7)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, setup

---

## 2026-08-12

### Claude Code 設定ガイド｜settings.jsonのスコープ優先順位とpermissions設計

Claude Code の設定ファイル（settings.json）は5段階のスコープ（Managed > コマンドライン引数 > Local > Project > User）で構成され、権限（permissions）は上書きではなくマージされる仕組みを持つ。各スコープの優先順位と適用範囲を理解し、組織・チーム・個人それぞれのレベルで適切に設定を管理する必要がある。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/claude-code-settings-guide)
- **重要度**: 6/10
- **タグ**: claude-code, setup, vscode

---

## 2026-07-23

### Claude Code の settings.json を棚卸ししたら、許可ルールの9割が消せた

Claude Code の settings.json を数ヶ月分棚卸ししたところ、45個の許可ルールのうち32個が不要なゴミだった。特定URLのcurlや一時的なプロセスIDのkillなど、二度と実行されないコマンドが大半を占め、5つの分類パターン（一時的コマンド、旧環境のパス、古いMCPサーバID、壊れたパターン、重複ルール）で整理できた。Claude Codeは読み取り専用コマンドを自動許可しており、グローバルのdenyが全レイヤーで優先されるため、安全側の設定はグローバルdenyに置くのが基本。

- **ソース**: [Zenn claude](https://zenn.dev/kuzzken/articles/5c73122da6b93b)
- **重要度**: 6/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-03-31

### Claude Codeのsettings.jsonの設定をしよう

Claude Code の settings.json 設定ガイド。設定ファイルは「何ができるかを制御する（権限・動作）」がメインで、指示内容は CLAUDE.md に記載すべきという基本方針を解説。コンテキスト自動圧縮（70%）、処理時間表示、Git 連携、日本語設定など実用的な設定例を紹介している。

- **ソース**: [Qiita claude](https://qiita.com/makoto-ogata@github/items/641a26f0d5d40aa1c0c4)
- **重要度**: 6/10
- **タグ**: claude-code, setup, vscode

---

### Claude Codeのsettings.jsonの設定をしよう

Claude Codeのsettings.jsonの設定方法についての初心者向けガイド。settings.jsonは権限・動作の制御がメイン、指示はCLAUDE.mdに書くべきと解説。コンテキスト圧縮タイミング(70%)、タイマー表示、Git連携、言語設定など実用的な設定例を紹介。gitコマンドは閲覧のみallow、push/削除は確認付きにする運用を推奨している。

- **ソース**: [Qiita claudecode](https://qiita.com/makoto-ogata@github/items/641a26f0d5d40aa1c0c4)
- **重要度**: 6/10
- **タグ**: claude-code, setup, vscode

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-31 | 自動生成 |
