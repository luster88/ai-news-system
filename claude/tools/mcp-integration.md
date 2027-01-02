---
title: Mcp Integration
category: tools
subcategory: mcp-integration
tags:
- claude-api
- claude-code
- claude-console
- cowork
- cursor
- mac
- mcp
- opus
- setup
- 新機能
date: '2026-04-02'
updated: '2027-01-02'
sources:
- url: https://ai-heartland.com/news/cursor-firecrawl-mcp-aiagent
  title: Cursor × Firecrawl MCPで任意ウェブサイト複製が可能に。AIAgent強化
  date: '2026-04-02'
- url: https://qiita.com/trailfusion_ai/items/c8604bc73aac4b12d5c4
  title: AIに「回路設計して」と言うだけで動く電子回路ができる時代がきた — LTSpice × Claude Code を MCP で繋ぐ
  date: '2026-04-30'
- url: https://qiita.com/YushiYamamoto/items/7227a4be0a3a90cd3029
  title: n8n公式MCPが「実行」から「構築」へ：Claude/Codexからワークフローを直接作る時代が来た
  date: '2026-05-05'
- url: https://www.reddit.com/r/ClaudeAI/comments/1vg206l/i_built_a_captioning_app_for_shortform_video_then
  title: I built a captioning app for short-form video, then gave Claude an MCP so
    it can work with captions alone
  date: '2026-08-05'
- url: https://ai-heartland.com/tool/photocraft-agent-control
  title: PhotoCraftとは｜Photoshop互換OSSの自己採点150項目と、エージェント運転用の20ツールを数えた
  date: '2026-10-11'
- url: https://qiita.com/ontoloop/items/8597217d05074713a4aa
  title: Claude Code と Codex を MCP で Ontoloop につなぎ、人が確認したチームの事実を共有する
  date: '2026-11-11'
- url: https://ai-heartland.com/tool/yogurt
  title: Yogurtとは｜Granolaの代わりになる無料OSS、会議の文字起こしと要約をローカルだけで完結させる
  date: '2026-11-13'
- url: https://qiita.com/na-tamura/items/59c5206f24de24ab3bd5
  title: 【本気で学ぶOCI】Autonomous AI DatabaseのMCPサーバーをClaude Codeで使ってみた
  date: '2026-12-11'
- url: https://qiita.com/offhandapp/items/1ea83bddcca91fe74630
  title: Muse と Claude / ChatGPT を MCP で連携する方法 — Offhand でタスクを渡し合う
  date: '2026-12-18'
- url: https://zenn.dev/zhiyuanvision/articles/ff6ee4e386926b
  title: 【個人開発】単一入力欄のTODO分解・日付引用QA・ローカルMCPエージェント連携を1つにまとめたアプリ「NoteHandoff」実践ガイド
  date: '2026-12-21'
- url: https://techcrunch.com/2026/12/24/popular-to-do-app-things-now-works-with-chatgpt-and-claude
  title: Popular to-do app Things now works with ChatGPT and Claude
  date: '2026-12-25'
- url: https://zenn.dev/cnych/articles/73a4eeb5275b45
  title: Claude Code・Codex・Gemini CLIに2分で画像・動画生成機能を追加する方法【Nano Banana 3 & Seeda
  date: '2026-12-27'
- url: https://zenn.dev/seiuchi3939/articles/claude-skills-over-mcp-azure-4b7d
  title: Claude Skills over MCPを試してみた：Azureに置いたスキルをclaude.aiから使う
  date: '2026-12-31'
- url: https://zenn.dev/job/articles/webmcp-shop-admin
  title: AIに「冬物を全部20%引きにして」と話すと、管理画面がそのまま変わる。WebMCPを試した
  date: '2027-01-02'
---














# Mcp Integration

---

## 2027-01-02

### AIに「冬物を全部20%引きにして」と話すと、管理画面がそのまま変わる。WebMCPを試した

Chrome が試験的に対応する提案段階の Web 標準「WebMCP」を、自作の橋渡しを通じて Claude Code から試した事例記事。ページが list_products と draft_changes の2つの操作を登録しておくと、AI は画面のボタンを押さず、変更の一覧を渡すだけで管理画面の値段を一括変更できる。120個の商品では、WebMCP が13〜14秒、文字で読む方法が31〜34秒、写真で見る方法が70〜79秒と差が出た。確定操作はあえて登録せず AI が変えられるのは下書きに限定し、エラーは文字で具体的に返す、といった設計上のコツも紹介している。

- **ソース**: [Zenn mcp](https://zenn.dev/job/articles/webmcp-shop-admin)
- **重要度**: 5/10
- **タグ**: mcp, claude-code, opus

---

## 2026-12-31

### Claude Skills over MCPを試してみた：Azureに置いたスキルをclaude.aiから使う

MCPサーバからClaudeのスキル（作業手順書）を配信できる「Skills over MCP」（SEP-2640、拡張機能としてはベータ段階）を、Azure Container AppsとCloudflare Quick Tunnelを使って検証した記事。claude.aiのカスタムコネクタ経由で、スキル名を伝えなくてもClaudeが自動で適切なスキルを選び、SKILL.md本文と参照ファイルを必要になった時点でサーバから読み込めることを確認している。TypeScript SDKのスキル用機能で一覧作成やハッシュ計算が自動化され、従来の自作ツールで手順書を読ませる方式が標準化されたと整理している。MCP tunnelsはEnterprise限定やリサーチプレビューのため個人検証には使えず、APIキー認証と組み合わせたQuick Tunnelを採用した。

- **ソース**: [Zenn claude](https://zenn.dev/seiuchi3939/articles/claude-skills-over-mcp-azure-4b7d)
- **重要度**: 6/10
- **タグ**: mcp, claude-console, 新機能

---

## 2026-12-27

### Claude Code・Codex・Gemini CLIに2分で画像・動画生成機能を追加する方法【Nano Banana 3 & Seeda

Claude Code・OpenAI Codex・Gemini CLI といったターミナル型コーディングエージェントに、APIPod の Remote Streamable HTTP MCP サーバー（OAuth 2.1 接続）を追加し、画像・動画生成機能を持たせる方法を紹介する記事。Nano Banana 3、Seedream 5.5、GPT Image 2.6、Seedance 2.5 などのモデルを使い、透過 RGBA アイコン、文字崩れのない OGP バナー、5秒のヒーロー動画を生成してリポジトリへ配置するまでをエージェントに任せられる。APIキー不要で、初回接続時に $0.20 の体験クレジットが付与され、その後は $10 からの従量課金。大容量ファイルのアップロードや CI/CD 向けには MIT ライセンスの apipod CLI の併用が有効とされている。なお、記事はプロモーション色が強く、APIPod という外部サービスの紹介である点に留意が必要。

- **ソース**: [Zenn mcp](https://zenn.dev/cnych/articles/73a4eeb5275b45)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, setup

---

## 2026-12-25

### Popular to-do app Things now works with ChatGPT and Claude

Apple の2026年 Mac App of the Year に選ばれた To-Do アプリ「Things」が、MCP（Model Context Protocol）対応をパブリックベータで開始した。Claude や ChatGPT などの AI アシスタントから、To-Do やリストの作成、見出し・ノートによるプロジェクト整理、内容の参照ができる。Mac 上で動くローカル MCP サーバーはデータへの完全アクセスが可能で、クラウド MCP サーバーはモバイルの AI アプリからの追加・編集のみ可能で、データの読み取りはできない。Todoist、Notion、Asana、ClickUp など生産性アプリで MCP 対応が広がる流れの一例である。

- **ソース**: [TechCrunch Claude](https://techcrunch.com/2026/12/24/popular-to-do-app-things-now-works-with-chatgpt-and-claude)
- **重要度**: 5/10
- **タグ**: mcp, mac, claude-api

---

## 2026-12-21

### 【個人開発】単一入力欄のTODO分解・日付引用QA・ローカルMCPエージェント連携を1つにまとめたアプリ「NoteHandoff」実践ガイド

個人開発者向けのローカル優先デスクトップアプリ「NoteHandoff」（macOS/Windows/Ubuntu対応）の実践ガイド。1つの入力欄に書いたメモをAIが種別・優先度・複数TODOに分解し、確認後に保存する。過去ノートへの質問では日付バッジ付きの引用で回答し、未記録なら打ち切る。整理したTODOはローカルMCP経由でコーディングエージェントへ引き渡せる構成で、データは ~/NoteHandoff にMarkdownで保存される。OpenAI、Claude、DeepSeek などの自前APIキーを利用できる。記事の本文は途中までで、MCP連携の詳細部分は確認できない。

- **ソース**: [Zenn mcp](https://zenn.dev/zhiyuanvision/articles/ff6ee4e386926b)
- **重要度**: 4/10
- **タグ**: mcp, claude-api, setup

---

## 2026-12-18

### Muse と Claude / ChatGPT を MCP で連携する方法 — Offhand でタスクを渡し合う

Offhand MCP（リモートMCPサーバー https://offhandapp.com/mcp）を使い、Muse と Claude／ChatGPT の間でタスクを受け渡して連携する方法を解説した記事。Offhand はエージェントに共通の to-do リストを提供し、add_task の assignTo で相手の名前を指定すると別のエージェントに作業を渡せ、update_task で状態変更や引き継ぎ、メモ追記ができる。Claude 側は OAuth 2.1 と PKCE で接続し、Muse は API キーで接続する。いずれも同じ Offhand アカウントに接続する必要があり、エージェントには名前変更や削除の権限が与えられない。

- **ソース**: [Qiita claude](https://qiita.com/offhandapp/items/1ea83bddcca91fe74630)
- **重要度**: 4/10
- **タグ**: mcp, claude-code, setup

---

## 2026-12-11

### 【本気で学ぶOCI】Autonomous AI DatabaseのMCPサーバーをClaude Codeで使ってみた

Oracle Autonomous AI Database に組み込まれた MCP サーバーを Claude Code から接続して試した Qiita の記事。フリーフォーム・タグ adb$feature で MCP サーバーを有効化し、DBMS_CLOUD_AI_AGENT.CREATE_TOOL で RUN_QUERY と RUN_STATEMENT のツールを登録して、OAuth（DCR）でログインする流れを説明している。料金の集計は SQL の結果と一致した。一方、表の削除を確認なしで依頼すると DROP 文まで投げられたが、DB 側の権限（ORA-01031）で拒否された。AI に DB を触らせる際は、サインインするユーザーの権限を最小限に絞ることが重要だと結論づけている。

- **ソース**: [Qiita claudecode](https://qiita.com/na-tamura/items/59c5206f24de24ab3bd5)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, claude-api

---

## 2026-11-13

### Yogurtとは｜Granolaの代わりになる無料OSS、会議の文字起こしと要約をローカルだけで完結させる

Yogurtは会議の録音・文字起こし・要約をローカル環境で完結できる無料OSSツール。Whisper.cppとllama.cppを使い、Mac/Windows/Linuxに対応。初回5GB以上のモデルダウンロードが必要で、MCP機能を有効にするとClaudeなどのアシスタントが会議内容を読めるようになる。Granolaの代替として、音声データを外部サービスに送らずプライバシーを保護できる。

- **ソース**: [AI Heartland](https://ai-heartland.com/tool/yogurt)
- **重要度**: 6/10
- **タグ**: mcp, claude-api, cowork

---

## 2026-11-11

### Claude Code と Codex を MCP で Ontoloop につなぎ、人が確認したチームの事実を共有する

Claude Code と Codex を MCP 経由で Ontoloop に接続し、チーム全体でコーディング Agent の意思決定や事実を共有する手順を解説。Ontoloop は招待制のアーリーアクセスで、リモート MCP により OAuth 認証を使用。プロジェクトをまたいだ user スコープでの接続方法や、チーム内での Agent 管理について具体的なセットアップコマンドと手順を提供。

- **ソース**: [Qiita claude](https://qiita.com/ontoloop/items/8597217d05074713a4aa)
- **重要度**: 6/10
- **タグ**: mcp, claude-code, setup

---

## 2026-10-11

### PhotoCraftとは｜Photoshop互換OSSの自己採点150項目と、エージェント運転用の20ツールを数えた

PhotoCraftはPhotoshopのクリーンルーム再実装をRustで行うOSSプロジェクト。公開8日で11,500 star、24万7千行のコードを持つ。自己採点150項目のうち完了は12項目（8%）で、特徴的なのはエージェントによる自動操作を想定した設計で、MCPサーバーとJSON制御チャネルを実装している点。AI画像生成機能は含まず、AIに操作させる側の設計思想を持つ。

- **ソース**: [AI Heartland](https://ai-heartland.com/tool/photocraft-agent-control)
- **重要度**: 4/10
- **タグ**: mcp, setup, claude-api

---

## 2026-08-05

### I built a captioning app for short-form video, then gave Claude an MCP so it can work with captions alone

CapForgeという動画字幕生成アプリを開発し、MCP経由でClaudeと統合した事例。Claudeは文字起こしテキストを読み取り、キーワードの強調、フィラーワードの削除、フレームのレンダリング確認が可能。さらにHTML/CSS/JSで新しい字幕スタイルを生成する共同制作モードも搭載。ローカル動作でクラウドアップロード不要のオープンソースツール。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1vg206l/i_built_a_captioning_app_for_shortform_video_then)
- **重要度**: 6/10
- **タグ**: mcp, claude-api, cowork

---

## 2026-05-05

### n8n公式MCPが「実行」から「構築」へ：Claude/Codexからワークフローを直接作る時代が来た

n8nの公式MCPサーバーが大幅アップデート。これまでの「実行」中心から、Claude/Codex等のAIクライアントからワークフローを直接作成・編集できる「構築」機能へ進化。TypeScript SDKベースでノード定義を参照しながら検証・修正を繰り返せるため、従来のJSON推測より実用的。2.18.4以上推奨でPublic Preview段階。Instance-level MCP serverとMCP Server Trigger nodeは別機能なので注意。

- **ソース**: [Qiita claudecode](https://qiita.com/YushiYamamoto/items/7227a4be0a3a90cd3029)
- **重要度**: 7/10
- **タグ**: mcp, claude-code

---

## 2026-04-30

### AIに「回路設計して」と言うだけで動く電子回路ができる時代がきた — LTSpice × Claude Code を MCP で繋ぐ

MCP（Model Context Protocol）を使って、LTSpiceとClaude Codeを連携させ、AI指示だけで電子回路の設計・シミュレーション・検証を自動実行できる実装事例。Claude Code、Codex CLI、GitHub Copilot、Cursorなど複数クライアントで同じMCPサーバーを使い回せる。従来のLLMが公式を返すだけだったのに対し、実際にツールを動かして検証済み数値を返す点が革新的。

- **ソース**: [Qiita claude](https://qiita.com/trailfusion_ai/items/c8604bc73aac4b12d5c4)
- **重要度**: 7/10
- **タグ**: mcp, claude-code, cowork

---

## 2026-04-02

### Cursor × Firecrawl MCPで任意ウェブサイト複製が可能に。AIAgent強化

CursorがFirecrawl MCPサーバーを統合し、任意のウェブサイトからデータを抽出してAIが完全に理解できるようになった。JavaScriptレンダリングや複雑なレイアウトにも対応し、参考サイトを指定するだけでAIエージェントが自動的にコード生成から実装まで完結させる革新的なワークフローが実現。MCPプロトコルによるシームレスな連携により、Web開発の民主化とAI開発ツール市場の標準化が加速する見込み。

- **ソース**: [AI Heartland](https://ai-heartland.com/news/cursor-firecrawl-mcp-aiagent)
- **重要度**: 7/10
- **タグ**: mcp, cursor, 新機能

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-02 | 自動生成 |
