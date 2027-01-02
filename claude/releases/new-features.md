---
title: New Features
category: releases
subcategory: new-features
tags:
- claude-api
- claude-code
- claude-console
- cowork
- mac
- mcp
- opus
- performance
- pricing
- release
- windows
- 新機能
date: '2026-07-21'
updated: '2027-01-02'
sources:
- url: https://www.reddit.com/r/ClaudeAI/comments/1v2qdct/new_teach_claude_a_skill
  title: 'New: Teach Claude a skill'
  date: '2026-07-21'
- url: https://the-decoder.com/claude-can-now-generate-animated-explainer-videos-and-live-data-dashboards-from-text-prompts
  title: Claude can now generate animated explainer videos and live data dashboards
    from text prompts
  date: '2026-10-09'
- url: https://ai-heartland.com/explain/claude-sheets-whiteboards-data
  title: Claude Sheets・Whiteboards・Dataとは｜できること・使えるプラン・ベータの制限を整理
  date: '2026-11-11'
- url: https://www.anthropic.com/research/claude-code-auto-mode
  title: 'How we built Claude Code auto mode: a safer way to skip permissions'
  date: '2026-12-08'
- url: https://the-decoder.com/anthropic-bans-cryptanalysis-with-claude-as-its-own-mathematician-claims-breakthroughs-in-number-theory
  title: Anthropic bans cryptanalysis with Claude as its own mathematician claims
    breakthroughs in number theory
  date: '2026-12-09'
- url: https://claude.com/resources/articles/explore-artifacts
  title: Anthropic announces Explore, a Claude artifacts app store
  date: '2026-12-10'
- url: https://techcrunch.com/2026/12/09/claudes-new-explore-page-will-let-you-find-artifacts-created-by-your-colleagues
  title: Claude’s new explore page will let you find artifacts created by your colleagues
  date: '2026-12-10'
- url: https://the-decoder.com/claude-enterprise-gets-an-automatic-model-router-that-picks-between-haiku-sonnet-and-opus
  title: Claude Enterprise gets an automatic model router that picks between Haiku,
    Sonnet, and Opus
  date: '2026-12-15'
- url: https://techcrunch.com/2026/12/15/claude-now-lets-you-create-widgets-on-ios-and-android
  title: Claude now lets you create widgets on iOS and Android
  date: '2026-12-15'
- url: https://the-decoder.com/claudes-new-widgets-hint-at-a-future-where-you-prompt-your-own-phone-os
  title: Claude's new widgets hint at a future where you prompt your own phone OS
  date: '2026-12-15'
- url: https://gigazine.net/news/20261215-claude-widget
  title: スマホのウィジェットを作れる機能がClaudeに追加される
  date: '2026-12-17'
- url: https://techcrunch.com/2026/12/17/claude-will-now-let-you-trigger-tasks-and-write-emails-by-voice
  title: Claude will now let you trigger tasks and write emails by voice
  date: '2026-12-18'
- url: https://the-decoder.com/claudes-new-quick-write-feature-lets-you-dictate-into-almost-any-desktop-app
  title: Claude's new Quick Write feature lets you dictate into almost any desktop
    app
  date: '2026-12-18'
- url: https://qiita.com/Sidejob/items/9389fe5d56ad998b5169
  title: Claude Projects 並列実行がTeam/Enterpriseでベータ開始——企業でのAI活用が変わる3つの使い方（2026年12月速報）
  date: '2026-12-19'
- url: https://www.itmedia.co.jp/news/article/2612/18/2000004168
  title: Claude、ほぼ全てのPCアプリに声で文章を入力できる「クイック入力」 対面会話の音声翻訳も
  date: '2026-12-19'
- url: https://the-decoder.com/anthropic-to-block-claude-users-from-ai-pretraining-research-while-exempting-its-own-labs
  title: Anthropic to block Claude users from AI pretraining research while exempting
    its own labs
  date: '2026-12-20'
- url: https://qiita.com/Sidejob/items/816468d69a7d58b5eba1
  title: Claude 3D Builds企業活用ガイド——テキストから3Dオブジェクトを生成する新機能（2026年12月）
  date: '2027-01-02'
---












# New Features

---

## 2027-01-02

### Claude 3D Builds企業活用ガイド——テキストから3Dオブジェクトを生成する新機能（2026年12月）

Anthropicが2026年12月21日にClaude Desktopへ追加した「Claude 3D Builds」機能を、企業での活用視点から解説した記事。文章で形状を指示するとSTLなどの3Dオブジェクトを生成でき、「もう少し高くして」といった指示でその場で修正もできる。活用例は製品の初期コンセプト検討、研修資料・マニュアルの3D図解、提案資料のビジュアル化の3つ。注意点として、データが社外サーバーを経由するため情報セキュリティポリシーの確認が必要なこと、精度はコンセプト検討用で最終仕様には使えないこと、Proプラン以上が対象であることが挙げられている。

- **ソース**: [Qiita claude](https://qiita.com/Sidejob/items/816468d69a7d58b5eba1)
- **重要度**: 6/10
- **タグ**: claude-code, 新機能, pricing

---

## 2026-12-20

### Anthropic to block Claude users from AI pretraining research while exempting its own labs

Anthropic は次期 Opus モデルから、大規模言語モデルの事前学習（pretraining）に関するリクエストをブロックすると発表した。対象は事前学習データ、トークナイザー、モデルアーキテクチャ、オプティマイザー、スケーリングで、モデルの規模は問わない。2024年11月以降、公開版 Claude では学習段階でこれらの能力を抑える対応も行っている。目的は、公開モデルの LLM 研究能力を Claude Opus 5.5 より大きく伸ばさないことで、少ないチップ数で同等性能を出せる「compute multipliers」を懸念している。一般的なプログラミングや、金融モデリング・レコメンド・不正検知などの LLM 以外の従来型機械学習は対象外で、Anthropic 自身の研究にも制限は適用されない。

- **ソース**: [The Decoder Claude](https://the-decoder.com/anthropic-to-block-claude-users-from-ai-pretraining-research-while-exempting-its-own-labs)
- **重要度**: 7/10
- **タグ**: claude-api, opus, 新機能

---

## 2026-12-19

### Claude Projects 並列実行がTeam/Enterpriseでベータ開始——企業でのAI活用が変わる3つの使い方（2026年12月速報）

2026年12月第1週に、AnthropicがClaude ProjectsのTeam/Enterpriseプラン向けに、1つのプロジェクト内で複数のリクエストを個別スレッドとして並列実行できる機能をベータ提供開始したと紹介する記事。従来は会話が1スレッドずつ順番に処理されていたが、長文要約と別文書のレビューの同時依頼や、5部門のレポート同時生成（時間を1/5に短縮と記載）、社内問い合わせの並列処理などに使えるとしている。並列スレッドはAPIのrate limitと共有されるため大量並列では制限に当たる可能性があり、システムプロンプトやドキュメントなどのプロジェクトのコンテキストはスレッド間で共有される。なお記事は個人の速報で、末尾にコンサルや自動化セットの宣伝を含み、公式情報での裏付けは本文からは確認できない。また「Copilotを展開しているチーム向け」という文脈の混在があり、記述の正確性には注意が必要。

- **ソース**: [Qiita claude](https://qiita.com/Sidejob/items/9389fe5d56ad998b5169)
- **重要度**: 6/10
- **タグ**: 新機能, claude-api, performance

---

### Claude、ほぼ全てのPCアプリに声で文章を入力できる「クイック入力」 対面会話の音声翻訳も

Anthropicは12月17日（現地時間）、Claudeデスクトップアプリにほぼ全てのPCアプリで音声による文章入力・編集ができる「クイック入力」（quick write）をβ版として追加した。Free、Pro、Max、Ultraの各プランで利用でき、macOS 14以降、Windows、Linux（X11）に対応する。右Command/右Ctrlキーを押している間だけ音声を聞き取り、言い直しを整えたり、Claudeにメール返信などを下書きさせたりできる。スマートフォンアプリには50言語対応のリアルタイム音声翻訳（有料プラン限定のβ版）も加わり、音声入力は60言語、音声モードは50言語に拡大した。OpenAIのSkydiveやGoogleのGeminiなど、競合の音声機能強化の動きにも触れている。

- **ソース**: [Hatena Bookmark Claude](https://www.itmedia.co.jp/news/article/2612/18/2000004168)
- **重要度**: 7/10
- **タグ**: 新機能, mac, windows

---

## 2026-12-18

### Claude will now let you trigger tasks and write emails by voice

Anthropic は Claude の音声モードを拡張し、プレゼン資料の作成、ドキュメントの執筆、スプレッドシートの更新といったタスクを音声で指示できるようにした。Claude が処理している間も会話を続けられる。あわせて Mac、Windows、Linux 向けのディクテーション機能と、音声コマンドでメッセージを下書きして推敲できる Quick Write を追加した。ディクテーションは 60 言語、音声モードは 50 言語に対応し、Android と iOS ではベータ版の Live Translate で対面翻訳もできる。スクリーンショットは取得せず、画面上のテキストを見る際は許可を求める。音声は保存されず、モデルの学習にも使われない。ディクテーションは Free プランを含む全有料プランで使え、タスク起動は Pro、Max、Ultra、Team プランが対象となる。

- **ソース**: [TechCrunch Claude](https://techcrunch.com/2026/12/17/claude-will-now-let-you-trigger-tasks-and-write-emails-by-voice)
- **重要度**: 7/10
- **タグ**: 新機能, release, mac

---

### Claude's new Quick Write feature lets you dictate into almost any desktop app

AnthropicがClaudeデスクトップアプリにベータ版の音声入力機能「Quick Write」を追加した。Mac・Windows・Linuxで、キーボードショートカットを使うとほぼあらゆるアプリやWebサイトに直接音声入力でき、AIが発話内容を自動で整える。2つ目のショートカットで、返信の下書きや選択テキストの編集も可能。キーを押している間だけ音声を聞き取り、スクリーンショットは取らず、未選択テキストの読み取りには許可を求める。音声は保存せず、リクエストと整形後のテキストのみ保存される。Free・Pro・Max・Ultraプランで利用でき、TeamとEnterpriseは対象外で、ターミナルとパスワード欄では動作しない。あわせて音声入力は23言語から60言語、音声モードは15言語から50言語に拡大し、モバイルでの会話の音声翻訳（ベータ）、音声モード中の資料作成、Apple WatchやCarPlayからの利用も加わった。

- **ソース**: [The Decoder Claude](https://the-decoder.com/claudes-new-quick-write-feature-lets-you-dictate-into-almost-any-desktop-app)
- **重要度**: 7/10
- **タグ**: 新機能, mac, windows

---

## 2026-12-17

### スマホのウィジェットを作れる機能がClaudeに追加される

AnthropicがClaudeアプリで、AndroidとiPhone向けのホーム画面ウィジェットを作成できるベータ機能を追加しました。Claudeに依頼するだけでウィジェットが作られ、会議予定の表示、リリースまでのカウントダウン、スコアボードなどを作れます。各ウィジェットはClaudeに接続したアプリ1つか許可したウェブサイトを利用でき、アプリを閉じていても通常15〜60分間隔で更新されます。ウィジェットの作成と、アプリを閉じている間に送信されるリクエストは各プランの利用上限にカウントされます。ベータ版のため初回で正しく作成できない場合があり、共有機能や、ほとんどのヘルスケア・金融系コネクタには未対応です。Androidではリストのスクロール、ウィジェットへの直接入力、壁紙に合わせたデザイン調整も可能です。

- **ソース**: [Hatena Bookmark Claude](https://gigazine.net/news/20261215-claude-widget)
- **重要度**: 7/10
- **タグ**: 新機能, mcp, pricing

---

## 2026-12-15

### Claude Enterprise gets an automatic model router that picks between Haiku, Sonnet, and Opus

Anthropic が Claude Enterprise 向けに、最初のメッセージを読んでモデルと推論の深さ（reasoning effort）を自動選択する「Auto」オプションをベータ提供開始した。文法修正などの簡単な作業は Haiku 5.5、日常業務は Sonnet 5.5、複数ステップや重要度の高いタスクは Opus 5.5 に振り分けられる。対象組織の管理者が有効化すると既定になるが、ユーザーは手動でモデルを切り替えられる。Anthropic の社内テストでは総コストはほぼ同水準だが組織ごとに差があり、Sonnet や Haiku を既定にしていた組織はやや高くなる傾向がある。チャットと Cowork を統合した新UIでのみ動作し、ゼロデータ保持・HIPAA対応設定・自己管理の暗号鍵を使う組織は利用できない。

- **ソース**: [The Decoder Claude](https://the-decoder.com/claude-enterprise-gets-an-automatic-model-router-that-picks-between-haiku-sonnet-and-opus)
- **重要度**: 7/10
- **タグ**: claude-console, cowork, 新機能

---

### Claude now lets you create widgets on iOS and Android

Anthropicは、ClaudeのiOS/Android向けに、ユーザーがカスタムウィジェットを作成できる新機能を公開した。作りたいウィジェットをClaudeに説明するだけで生成され、アプリストアへの申請は不要。作成したウィジェットはホーム画面のウィジェット追加候補に表示され、チャットから直接ホーム画面に追加することもできる。ウィジェットはClaudeと連携したアプリやWebサイトをナレッジベースとして利用できる。対象はPro、Max、Ultraプランの購読者で、Android 12以上、iOS 26.4またはiPadOS 26.4以上のデバイスで利用可能。Nothing、Google（Gemini）、Samsungなど競合も同様のウィジェット作成機能を展開・準備している。

- **ソース**: [TechCrunch Claude](https://techcrunch.com/2026/12/15/claude-now-lets-you-create-widgets-on-ios-and-android)
- **重要度**: 7/10
- **タグ**: 新機能, release, claude-api

---

### Claude's new widgets hint at a future where you prompt your own phone OS

Anthropic の Claude アプリが、テキストプロンプトから iPhone・iPad・Android 向けのカスタムホーム画面ウィジェットを生成できるようになった（ベータ版）。各ウィジェットは接続済みの1つのアプリまたは承認済みの Web サイトに連携でき、Claude 自体も呼び出せる。アプリを閉じていても 15〜60 分ごとに更新され、7日間アプリを開かないと更新が停止する。ウィジェットごとに 1 デバイスあたり 1 日 30 回の Claude リクエストが可能で、作成とリクエストはプランの利用上限を消費する。利用には iOS 26.4 または Android 12 以上と Pro・Max・Ultra プランが必要で、ほとんどのヘルス系・金融系コネクタは対象外。

- **ソース**: [The Decoder Claude](https://the-decoder.com/claudes-new-widgets-hint-at-a-future-where-you-prompt-your-own-phone-os)
- **重要度**: 7/10
- **タグ**: 新機能, claude-console, mac

---

## 2026-12-10

### Anthropic announces Explore, a Claude artifacts app store

Anthropicは、Claudeのアーティファクトを共有・発見できる「Explore」ページをベータ版として発表した。同僚が作ったダッシュボードや計算ツールなどを、そのまま利用することも、「Make your own」で非公開コピーを作って改変することもできる。TeamおよびEnterpriseの組織には専用のExploreページが提供され、誰でも閲覧できる公開ページもある。管理者が有用なアーティファクトをページ上部に固定することも可能。Webとデスクトップで提供され、Enterpriseでは既定でオフ、公開ページはEU・英国では利用できない。派生版には元のファイルや保存データが含まれる場合があるため、共有前の確認が推奨されている。

- **ソース**: [Hacker News Claude](https://claude.com/resources/articles/explore-artifacts)
- **重要度**: 7/10
- **タグ**: 新機能, claude-console, release

---

### Claude’s new explore page will let you find artifacts created by your colleagues

Anthropicは、同僚が作成したアーティファクト（文書、ダッシュボード、小型アプリなど）を探して自分の業務向けに調整できる新しい「Explore」ページを公開した。あわせて、Anthropicの社員やその他のクリエイターがClaudeで作った作品を誰でも閲覧できる公開ページも提供する。会社ページはTeamおよびEnterpriseプランの顧客限定で、Teamではデフォルトで有効、Enterpriseでは所有者が有効化する必要がある。モバイルアプリとHIPAA対応組織では利用できない。OpenAIが終了させるカスタムGPTの公開マーケットプレイスとは異なり、社内に閉じたコレクションで重複作業を防ぐ設計となっている。

- **ソース**: [TechCrunch Claude](https://techcrunch.com/2026/12/09/claudes-new-explore-page-will-let-you-find-artifacts-created-by-your-colleagues)
- **重要度**: 7/10
- **タグ**: 新機能, claude-console, release

---

## 2026-12-09

### Anthropic bans cryptanalysis with Claude as its own mathematician claims breakthroughs in number theory

Anthropic は利用ポリシーを改定し、広く使われている暗号を破る手法の開発や、その安全性を支える数学的問題を解くための Claude の利用を禁止した。背景には、Anthropic と OpenAI のモデルが楕円曲線暗号の弱点を見つけたとする NYT の報道がある。変更履歴によると、拡張フィルターは Claude Opus 5.5、Fable 5.2、Mythos 5.2 ですでに有効で、Opus セッションの 0.006% 未満に影響する見込み。Cyber Verification Program の参加者を含む全顧客が対象で、検知された依頼は「cryptanalysis」カテゴリで表示される。アプリへの暗号の実装、暗号に関わらない量子アルゴリズムの研究、既存の暗号コードのバグ修正は引き続き許可されるが、新しい暗号手法の開発や数論・計算量理論の研究が誤ってブロックされる可能性は Anthropic も認めている。同時期に Anthropic の数学者 Levent Alpöge が、Claude を使った数論の複数の未解決問題への成果と、AI 支援による新たな証明の公開予定を発表した。

- **ソース**: [The Decoder Claude](https://the-decoder.com/anthropic-bans-cryptanalysis-with-claude-as-its-own-mathematician-claims-breakthroughs-in-number-theory)
- **重要度**: 7/10
- **タグ**: claude-api, opus, 新機能

---

## 2026-12-08

### How we built Claude Code auto mode: a safer way to skip permissions

Anthropic Engineering が、Claude Code の新モード「auto mode」の設計背景と仕組みを解説した記事。手動承認ではユーザーが93%を承認してしまう「承認疲れ」が起きており、サンドボックスは保守が大変で、--dangerously-skip-permissions は無防備という課題があった。auto mode は承認をモデルベースの分類器に委任する中間的な方式で、入力層ではサーバー側のプロンプトインジェクション検知プローブがツール出力をスキャンし、行動層でも危険な操作を判定する二層防御を採る。社内インシデントログにある、リモートブランチの誤削除や認証トークンの流出、本番DBへのマイグレーション試行といった、モデルの過剰な自発性による事故の抑止を狙っている。

- **ソース**: [Anthropic Engineering](https://www.anthropic.com/research/claude-code-auto-mode)
- **重要度**: 8/10
- **タグ**: claude-code, 新機能, mcp

---

## 2026-11-11

### Claude Sheets・Whiteboards・Dataとは｜できること・使えるプラン・ベータの制限を整理

Claude の新機能として、チーム編集可能なスプレッドシート（Sheets）、ホワイトボード（Whiteboards）、ダッシュボード（Data）が追加された。Sheets と Whiteboards はベータ版で機能制限があり、Data は旧 Dashboards の正式版。Pro 以上のプランで利用可能だが、Free プランは対象外。会話から直接作成でき、チーム間で共同編集できるアーティファクトとして提供される。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/claude-sheets-whiteboards-data)
- **重要度**: 8/10
- **タグ**: 新機能, claude-console, release

---

## 2026-10-09

### Claude can now generate animated explainer videos and live data dashboards from text prompts

Anthropic が Claude に2つの新機能を追加しました。Dashboards は BigQuery や Snowflake などのデータソースと連携し、テキストプロンプトから自動更新されるダッシュボードを生成します。Motion はテキスト、図、画像からアニメーション解説動画を作成し、MP4 としてエクスポート可能です。Docs、Slides、Design はベータ版を卒業し、無料アカウントを含む全プランで利用可能になりました。Claude Design は12月14日までにメインアプリに統合される予定です。

- **ソース**: [The Decoder Claude](https://the-decoder.com/claude-can-now-generate-animated-explainer-videos-and-live-data-dashboards-from-text-prompts)
- **重要度**: 8/10
- **タグ**: 新機能, claude-console, release

---

## 2026-07-21

### New: Teach Claude a skill

Claude に新機能「Teach Claude a skill」が追加されたことがRedditで報告されています。ユーザーが Claude に特定のスキルを教えることができる機能のようです。コミュニティではトークン使用量などの実用性について議論が始まっています。公式発表ではなくユーザー発見の情報のため、詳細は不明な点が多い状況です。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1v2qdct/new_teach_claude_a_skill)
- **重要度**: 7/10
- **タグ**: 新機能, claude-console, cowork

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-07-21 | 自動生成 |
