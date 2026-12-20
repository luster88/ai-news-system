---
title: Workflow Automation
category: guides
subcategory: workflow-automation
tags:
- claude-api
- claude-code
- cowork
- haiku
- mcp
- prompt
- setup
- sonnet
- windows
- 新機能
date: '2026-04-26'
updated: '2026-12-20'
sources:
- url: https://zenn.dev/saytooy_arch/articles/14-zenn-auto-publish-pipeline
  title: Zenn自動公開パイプラインをclaude -pで構築した話
  date: '2026-04-26'
- url: https://zenn.dev/aiflowlab/articles/n8n-claude-haiku-inquiry-workflow
  title: Claude Haiku 4.5 + n8n で問い合わせ対応ワークフローを作ったら、100% 精度・1 件 0.5 円で運用できた
  date: '2026-05-08'
- url: https://zenn.dev/rkpg/articles/claude-code-content-factory
  title: Claude Codeを「コンテンツ工場」にした話。スラッシュコマンド60個 + Agent Teamsで個人メディアを半自動化する
  date: '2026-05-23'
- url: https://zenn.dev/sonicgarden/articles/402096a0f7b0c2
  title: 親方エージェントと毎日ふりかえりをするワークフロー
  date: '2026-05-24'
- url: https://qiita.com/10yama_k/items/845b08ad280ce1c832a6
  title: Googlecolabで無料で文字おこし
  date: '2026-07-03'
- url: https://qiita.com/yuta0709dev/items/74a77195e37e50bda29c
  title: Claude Codeでworktree作成時にmise trustを自動実行する
  date: '2026-07-06'
- url: https://zenn.dev/hitori_pm_lab/articles/222b03a2a97a32
  title: AIに「自分の分身」を育てさせたら、指示がほぼ要らなくなった — 第二の脳の始め方
  date: '2026-07-06'
- url: https://zenn.dev/handa_lab/articles/e5876facbd2135
  title: 打ち合わせの録音を置くだけで議事録にする仕組みを作った
  date: '2026-08-04'
- url: https://zenn.dev/yktsnet/articles/202608-hatena-github-digest
  title: 月0.28ドルで、はてブと Zenn の AI・開発の記事だけがスマホに届く
  date: '2026-08-07'
- url: https://zenn.dev/sprix_it/articles/2906903093cafc
  title: タスクが増えてパンクしたので「自分のタスクの外部記憶装置」を作った話
  date: '2026-09-04'
- url: https://qiita.com/sescore/items/5836d47f648ac9c11fd0
  title: OpenClaw×Claude Code連携実践ガイド：思考と実行を分けるAI開発フロー
  date: '2026-09-19'
- url: https://zenn.dev/daichi1002/articles/feeb4b63aac7d3
  title: Jiraのステータスを動かすだけでPRが積み上がる自動実装フローを作った話
  date: '2026-10-10'
- url: https://qiita.com/emptybaba/items/ad6ed1ed3ac2f6662bb2
  title: 面倒な作業は、我慢するものだと思っていた｜個人開発したWebサイト校正ツール「fuSen」第二十話
  date: '2026-11-18'
- url: https://qiita.com/NekoByte/items/91162d82bd0a7523abf6
  title: Claude Code で実際に自動化したタスク10選
  date: '2026-11-29'
- url: https://zenn.dev/harieshokunin/articles/voicevox-melt-video-build
  title: 編集ソフトを触らずに、Claude Code と無料ツールで操作説明動画を作って尺を自動で検品した
  date: '2026-12-09'
- url: https://zenn.dev/genda_jp/articles/9fc84b211ed00b
  title: 判断は人に、実行はAIに。Agent SkillsとMagicPod MCPサーバーで実現するバッチ分析の自動化
  date: '2026-12-10'
- url: https://blog.craftz.dog/how-i-auto-generate-narrated-feature-videos-for-my-app-with-remotion-and-claude-code
  title: RemotionとClaude Codeで、アプリの機能説明動画を音声付きでいい感じに自動生成するコツ
  date: '2026-12-14'
- url: https://qiita.com/tademushi/items/e7abd888ec41efb8d657
  title: 報告書もスライドも卒論もすべてQuartoで。｜Git/GitHubとClaudeで回す卒研文書作成ワークフロー
  date: '2026-12-15'
- url: https://zenn.dev/hanadev/articles/25a9a2adfa8244
  title: ブラウザでのデータ登録を安全に AI に任せるために試したこと（WebMCPっぽいことにトライ)
  date: '2026-12-16'
- url: https://zenn.dev/imochuhai/articles/f6d8fa027ddc52
  title: 小さな会社の仕事を、Claude Code でどこまで回せたか
  date: '2026-12-18'
- url: https://qiita.com/hc_terashima/items/e5ed917fa5c7d1a0e766
  title: AIが7分で作った改善案を、私は11日寝かせている。PaseoとN個のループの記録
  date: '2026-12-18'
- url: https://zenn.dev/kamezooo/articles/scheduled-task-two-stage
  title: 定期タスクはチャットと使えるツールが違う。2段に分けてGoogleドライブで受け渡した
  date: '2026-12-19'
- url: https://qiita.com/Sidejob/items/a5aadedf63513641362e
  title: Cowork（Dispatch）終了後にClaudeを常駐エージェントにする3つの設定——2026年12月・代替手段まとめ
  date: '2026-12-20'
---





















# Workflow Automation

---

## 2026-12-20

### Cowork（Dispatch）終了後にClaudeを常駐エージェントにする3つの設定——2026年12月・代替手段まとめ

Microsoft 365 Copilot の「Cowork（旧Dispatch）」が2026年12月7日から順次停止されるとして、Claude を PC 常駐エージェント的に使い続けるための代替手段を3つ紹介する記事。設定1は Claude Code（v2.1以降）を Windows タスクスケジューラから時刻指定で実行する方法。設定2は Claude API を Python から呼び出し、タスクスケジューラや cron で定期実行する構成。設定3は Google Apps Script の URLFetchApp で Claude API を呼び、スプレッドシートのデータ分析結果をセルに書き戻す方法。本文は断片的で手順の詳細が乏しく、コンサルや有料セットの宣伝を含む。Claude 公式の Cowork とは別製品の話である点にも注意が必要。

- **ソース**: [Qiita claude](https://qiita.com/Sidejob/items/a5aadedf63513641362e)
- **重要度**: 4/10
- **タグ**: claude-code, claude-api, windows

---

## 2026-12-19

### 定期タスクはチャットと使えるツールが違う。2段に分けてGoogleドライブで受け渡した

Claudeの定期タスク（スケジュール実行）では、チャットと使えるツールが異なり、過去のやりとりを検索するツールが定期実行環境に入っていないことが判明した。筆者は検索可能なチャット側で毎朝5時半にメモを作ってGoogleドライブに置き、6時の下書きタスクがそれを読む2段構成で回避した。また、定期タスクは作成元のチャットにひもづくため別チャットからは書き換えられず、出力もファイル保存しない限りそのタスクのチャット内にしか残らない点を整理している。5時半タスクの精度は1回の試運転（6件）しか確認していない。

- **ソース**: [Zenn claude](https://zenn.dev/kamezooo/articles/scheduled-task-two-stage)
- **重要度**: 5/10
- **タグ**: cowork, 新機能, setup

---

## 2026-12-18

### 小さな会社の仕事を、Claude Code でどこまで回せたか

福井で小さな会社を営む著者が、Claude Code と Codex を使って業務のどこまでを AI に任せられたかを整理した Advent Calendar 記事。SNS 運用(Instagram・YouTube に毎日投稿、初月22本目まで予約済み)、動画編集(素材9本からリール5本を追加費用0円で制作)、MCP で接続した社内台帳(決定記録43件、自動テスト815件)などが本番で稼働している。台帳では AI が書けるのは「案」と「メモ」までで、採用・完了は人か決まりが付ける運用にしている。一方、AI の声の動画は本番利用0本で、文字起こしが噛みを直してしまう問題や Instagram 側の失敗による投稿停止、プロンプトインジェクション対策が完全ではない点など、うまくいかなかった部分も率直に共有している。

- **ソース**: [Zenn claudecode](https://zenn.dev/imochuhai/articles/f6d8fa027ddc52)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, cowork

---

### AIが7分で作った改善案を、私は11日寝かせている。PaseoとN個のループの記録

筆者は、Claude が定期的に研究用台帳（手数料・証拠金率・仮説一覧のJSON）を見直し、約7分で改善候補を作る自己改善ループを運用している。別社のAI（Codex）が根拠を検証して通すものの、人間が読まないため候補は11日間積み上がり、ループ側は「前の候補が未読」と確認して何もせず止まる設計になっている。Paseo（Claude Code や Codex を一つの窓口で動かすOSS）の Schedule（毎回新規エージェント）と Heartbeat（同じ会話へ定期指示）の使い分け、15日ごとの振り返りの流れ、試行5回・定期実行1回の数字が報告されている。利益が出ると確認できた取引規則は0件で、「本当に良くなるか」にはまだ答えられないと明記している。

- **ソース**: [Qiita claudecode](https://qiita.com/hc_terashima/items/e5ed917fa5c7d1a0e766)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, 新機能

---

## 2026-12-16

### ブラウザでのデータ登録を安全に AI に任せるために試したこと（WebMCPっぽいことにトライ)

管理画面へのデータ登録を Claude in Chrome にチャットで任せるため、操作手順を Skill 化し、さらに WebMCP 的な AI 向け操作ツールを自作の Chrome 拡張機能で管理画面に追加した事例の紹介記事。AI と一緒に一度操作すると手順書が作られ、項目は既定値と毎回変わる項目に分けられる。拡張機能により、画面を見て推測する往復がツール呼び出し 1 回になり、速度向上とミス削減が得られる。作成や保存の直前に入力値の一覧を人に見せて OK を得る確認ステップも組み込み、安全性を確保している。拡張機能は Skill と同じフォルダに置いて管理し、Chrome への読み込みは手作業で行う。

- **ソース**: [Zenn claude](https://zenn.dev/hanadev/articles/25a9a2adfa8244)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, setup

---

## 2026-12-15

### 報告書もスライドも卒論もすべてQuartoで。｜Git/GitHubとClaudeで回す卒研文書作成ワークフロー

卒業研究の週報・概要・スライド・卒論といった多様な提出物を、1つのQuartoリポジトリとGitHubで一元管理し、デスクトップアプリのClaudeに書式ひな形作成や体裁調整を任せるワークフローの紹介記事。.qmd/.yml/.bibをすべてテキストにし、見た目設定をstyles/に集約、metadata-filesで提出物ごとに読み込む構成にすることで、Claudeがリポジトリ全体を見て安全に編集できる。文献はreferences.bibとCSLで共通化し、APAからSIST 02への変更もcsl行の差し替えだけで対応できる。テンプレートリポジトリも公開されている。

- **ソース**: [Qiita claude](https://qiita.com/tademushi/items/e7abd888ec41efb8d657)
- **重要度**: 4/10
- **タグ**: claude-code, setup, prompt

---

## 2026-12-14

### RemotionとClaude Codeで、アプリの機能説明動画を音声付きでいい感じに自動生成するコツ

個人開発アプリ Inkdrop の開発者が、Claude Code と Remotion を使って新機能の紹介動画やユーザーマニュアル用の動画を音声付きで自動生成するワークフローを紹介している。バージョンごとのまとめノートを MCP サーバー経由で Claude Code に読ませて新機能を把握させ、Remotion で動画をコードとして記述する。カーソルやクリックの描画、背景アニメーション、マスコットキャラクターなどの素材も組み合わせる。リリースノート作成やスクリーンショット撮影といった手作業を AI に任せ、個人開発者でもチュートリアル動画を作れるようにする実践的なガイドである。

- **ソース**: [Hatena Bookmark Claude](https://blog.craftz.dog/how-i-auto-generate-narrated-feature-videos-for-my-app-with-remotion-and-claude-code)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, prompt

---

## 2026-12-10

### 判断は人に、実行はAIに。Agent SkillsとMagicPod MCPサーバーで実現するバッチ分析の自動化

GENDAのQA担当者が、ClaudeのAgent SkillsとMagicPod MCPサーバーを使ったバッチ実行結果レビューを、スケジュール済みタスクによる定期実行へ発展させた事例を紹介している。実行は自動化しつつ、最終判断は人が行う設計を維持している。刷新されたMagicPod MCPサーバーから実行ログ・失敗時画面・過去履歴などを読み取り専用で取得し、失敗ケースごとに4種類のラベルと見解を付与する。AIが「分からない」と言える「判断保留」ラベルを設け、誤判定を防ぐ設計にも触れている。

- **ソース**: [Zenn mcp](https://zenn.dev/genda_jp/articles/9fc84b211ed00b)
- **重要度**: 5/10
- **タグ**: mcp, claude-code, 新機能

---

## 2026-12-09

### 編集ソフトを触らずに、Claude Code と無料ツールで操作説明動画を作って尺を自動で検品した

Claude Code と無料ツール（HTML+Chrome、VOICEVOX、ffmpeg、Shotcut の melt）を組み合わせ、動画編集ソフトを手で操作せずに約230秒の操作説明動画をビルドする手順を紹介した記事。原稿・スライド・収録区間をファイル化し、Claude Code に依頼するだけで mp4 が生成され、レビュー指摘に応じて6日間で11版を作り直した。全体の尺±0.5秒、シーン開始18か所±0.2秒をスクリプトで自動検品する仕組みや、CapCut のプロジェクトが暗号化され引き継げなかった事情、Mac での VOICEVOX ENGINE 導入や libass 対応 ffmpeg のハマりどころも解説している。

- **ソース**: [Zenn claudecode](https://zenn.dev/harieshokunin/articles/voicevox-melt-video-build)
- **重要度**: 5/10
- **タグ**: claude-code, setup, windows

---

## 2026-11-29

### Claude Code で実際に自動化したタスク10選

Claude Code を使った実務での自動化事例を10個紹介する記事。コミットメッセージ生成、コードレビュー、テストログ解析、PR テンプレート作成、一括置換、プロジェクト情報管理、カスタムコマンド、ログ要約、ドキュメント整合性チェック、コードベース理解支援など、実際に開発フローに組み込んで効果があったタスクを詰まったポイントとともに解説。毎回同じ作業から順番に自動化し、作業時間を大幅に短縮した実践例。

- **ソース**: [Qiita claudecode](https://qiita.com/NekoByte/items/91162d82bd0a7523abf6)
- **重要度**: 6/10
- **タグ**: claude-code

---

## 2026-11-18

### 面倒な作業は、我慢するものだと思っていた｜個人開発したWebサイト校正ツール「fuSen」第二十話

個人開発者が、ブログ記事を複数プラットフォーム（note/Zenn/Qiita）に投稿する手作業を自動化するため「BlogSync」という自分専用ツールを開発した体験談。受託制作での面倒な反復作業を「我慢するもの」と考えがちだが、自分用ツールなら最小限の実装で素早く作れることを実践。同じ発想で開発したWebサイト校正ツール「fuSen」の開発背景も紹介している。

- **ソース**: [Qiita claude](https://qiita.com/emptybaba/items/ad6ed1ed3ac2f6662bb2)
- **重要度**: 4/10
- **タグ**: claude-code

---

## 2026-10-10

### Jiraのステータスを動かすだけでPRが積み上がる自動実装フローを作った話

Jiraのステータス変更をトリガーに、Claude Codeのルーティーン機能で「実装→レビュー→PR作成」を自動化したフロー構築事例。1時間おきに/patrolスキルが起動し、tasks.mdからサブタスクを切り出してPRを積み上げる。実装とレビューで異なるモデル（Sonnet 5.5/Opus 5.5）を使い分け、2週間で29件のサブタスクを処理。未マージPR上限や仕様の不明点での自動停止など、無人運用のための工夫が詳述されている。

- **ソース**: [Zenn claude](https://zenn.dev/daichi1002/articles/feeb4b63aac7d3)
- **重要度**: 7/10
- **タグ**: claude-code, cowork, sonnet

---

## 2026-09-19

### OpenClaw×Claude Code連携実践ガイド：思考と実行を分けるAI開発フロー

OpenClawとClaude Codeを組み合わせた2層構成の実践ガイド。判断・記憶を担うOpenClaw層と、コード実行を担うClaude Code層を分離し、cronによるヘルスチェック、CLAUDE.mdでの安全ルール明文化、lessons.mdでの教訓蓄積などを通じて、無人実行可能なAI開発フローを構築する方法を解説。タイムアウト挙動やエラーハンドリングなど実務で踏んだ落とし穴も共有。

- **ソース**: [Qiita claude](https://qiita.com/sescore/items/5836d47f648ac9c11fd0)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, setup

---

## 2026-09-04

### タスクが増えてパンクしたので「自分のタスクの外部記憶装置」を作った話

エンジニアがタスク増加によるパンク状態を解消するため、Claude Code を使って自動で活動記録を作成・管理するシステムを構築した事例。Slack・カレンダー・GitHub を連携させ、朝晩に自動でサマリを生成し、プライベートリポジトリに保存。コンテキストスイッチ時の負担が大幅に軽減され、上長への報告も自動化された。実装はほぼ Claude Code に任せ、一晩で完成。

- **ソース**: [Zenn claude](https://zenn.dev/sprix_it/articles/2906903093cafc)
- **重要度**: 6/10
- **タグ**: claude-code, 新機能, cowork

---

## 2026-08-07

### 月0.28ドルで、はてブと Zenn の AI・開発の記事だけがスマホに届く

はてなブックマークとZennから毎日40件の記事を収集し、Claude Haiku (claude-haiku-4-5) にAI・開発関連記事だけを選別させてTelegramに配信するシステム。GitHub Actionsで動作し、月額0.28ドルで運用。前日との重複除外にactions/cacheを活用し、サーバーレスで実現。LLMには要約ではなく「選別」のみを担当させることで、低コストかつ実用的な情報フィルタリングを実現している。

- **ソース**: [Zenn claude](https://zenn.dev/yktsnet/articles/202608-hatena-github-digest)
- **重要度**: 6/10
- **タグ**: haiku, claude-api, cowork

---

## 2026-08-04

### 打ち合わせの録音を置くだけで議事録にする仕組みを作った

Claude Code を使い、会議録音から議事録を自動生成する仕組みを構築した事例。faster-whisper での文字起こし、pyannote.audio での話者分離、固有名詞補正を Python で処理し、Claude が話者の実名化と議事録生成を担当。社外秘音声を扱うためローカル実行にこだわり、不確実な情報は「要確認事項」として分離する設計を採用。

- **ソース**: [Zenn claude](https://zenn.dev/handa_lab/articles/e5876facbd2135)
- **重要度**: 6/10
- **タグ**: claude-code, setup, cowork

---

## 2026-07-06

### Claude Codeでworktree作成時にmise trustを自動実行する

Claude Code で PR ごとに worktree を作成する際、mise を使用しているプロジェクトで mise.toml が trust されていないために作業が止まる問題の解決策。~/.claude/settings.json の hooks 設定で SessionStart イベントに mise trust コマンドを登録することで、worktree セッション開始時に自動実行できる。WorktreeCreate フックは git 操作全体を置き換えるため不適切で、SessionStart が適切。

- **ソース**: [Qiita claude](https://qiita.com/yuta0709dev/items/74a77195e37e50bda29c)
- **重要度**: 6/10
- **タグ**: claude-code, setup, 新機能

---

### AIに「自分の分身」を育てさせたら、指示がほぼ要らなくなった — 第二の脳の始め方

個人でWeb開発会社を経営する著者が、AIに「自分の分身」を育てさせる手法を紹介。Markdownファイルで判断基準・仕事の進め方・文章スタイルを体系化し、Claude Codeに読ませることで指示を大幅に削減。identity（判断原則）、playbooks（場面ごとの手順）、projects（案件情報）の3層構成で管理し、AIへの指示として書くことがポイント。運用ルールとして「収穫」による更新、人間による承認制、鮮度管理を実施し、指示の短縮化とアウトプット品質向上を実現。

- **ソース**: [Zenn claude](https://zenn.dev/hitori_pm_lab/articles/222b03a2a97a32)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-07-03

### Googlecolabで無料で文字おこし

Google Colabの無料枠とWhisperを使って音声ファイルを日本語で文字起こしする方法の備忘録。Claude Codeを秘書役として使い、夜の思いつきをボイスメモ→文字起こし→保存する個人的なワークフローが紹介されている。複数ファイルの一括処理にも対応。

- **ソース**: [Qiita claude](https://qiita.com/10yama_k/items/845b08ad280ce1c832a6)
- **重要度**: 4/10
- **タグ**: claude-code, cowork, setup

---

## 2026-05-24

### 親方エージェントと毎日ふりかえりをするワークフロー

ソニックガーデンのエンジニアが、Claude Codeを使って毎日の振り返りと週次KPTの準備を自動化するワークフローを構築。会社の文化や親方の実際のコミュニケーションスタイルを学習させたカスタムエージェント「oyakata」を作成し、日報レビューとKPT準備を自動化。コードを一切書かず、Markdownファイルとカスタムスキル・サブエージェント機能のみで実装し、振り返りの質が大幅に向上した事例。

- **ソース**: [Zenn claude](https://zenn.dev/sonicgarden/articles/402096a0f7b0c2)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, prompt

---

## 2026-05-23

### Claude Codeを「コンテンツ工場」にした話。スラッシュコマンド60個 + Agent Teamsで個人メディアを半自動化する

個人メディア運営者がClaude Codeを「コンテンツ工場」として設計した実践事例。60個のカスタムスラッシュコマンドと複数のエージェントロールを組み合わせ、ブログ記事生成を7段階のパイプラインで半自動化。エージェント間のデータ受け渡しをファイルベースにすることで、長尺タスクでもコンテキスト切れに強い設計を実現。並列実行（Agent Teams）と逐次実行（Task tool）の使い分け、承認フロー、AI臭検査など、実運用で得た知見を詳述。

- **ソース**: [Zenn claude](https://zenn.dev/rkpg/articles/claude-code-content-factory)
- **重要度**: 7/10
- **タグ**: claude-code, mcp, cowork

---

## 2026-05-08

### Claude Haiku 4.5 + n8n で問い合わせ対応ワークフローを作ったら、100% 精度・1 件 0.5 円で運用できた

Claude Haiku 4.5とn8nを組み合わせた問い合わせ対応自動化ワークフローの実装事例。4軸分類（カテゴリ・緊急度・感情・推奨回答期限）で100%の精度を達成し、1件あたり約0.5円で運用可能。緊急度別に3つのドラフト生成ルートを分離し、Slack通知まで自動化している。分類とドラフト生成を分離する設計により、各タスクの精度を維持しながらコスト効率を実現。

- **ソース**: [Zenn claude](https://zenn.dev/aiflowlab/articles/n8n-claude-haiku-inquiry-workflow)
- **重要度**: 7/10
- **タグ**: haiku, claude-api

---

## 2026-04-26

### Zenn自動公開パイプラインをclaude -pで構築した話

Zennの投稿制限に対処するため、claude -pで全記事を一括俯瞰レビューし、1日1件自動公開するcronパイプラインを構築。個別レビューではなく全記事を俯瞰することで、重複テーマの統合や記事分割などの全体最適を実現。制約を手動対処ではなく恒久的な仕組みで解決した事例。

- **ソース**: [Zenn claude](https://zenn.dev/saytooy_arch/articles/14-zenn-auto-publish-pipeline)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-26 | 自動生成 |
