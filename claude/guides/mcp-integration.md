---
title: Mcp Integration
category: guides
subcategory: mcp-integration
tags:
- claude-api
- claude-code
- cowork
- cursor
- mcp
- performance
- setup
- sonnet
- 新機能
date: '2026-04-04'
updated: '2026-12-29'
sources:
- url: https://qiita.com/lovanaut/items/15fb6f0703f114000b78
  title: ChatGPTやClaudeからFORMLOVAを触り始める最短ガイド
  date: '2026-04-04'
- url: https://qiita.com/toguri/items/571b5ebb7c9243b807f4
  title: Claude Code で Chrome DevTools MCP と Playwright MCP を同時に使ってフロントエンドを品質チェックする
  date: '2026-04-15'
- url: https://zenn.dev/tsukulink/articles/ffb7a8ab9899e1
  title: BugSnagに通知されたエラーの調査をAIに任せる ─ Claude Code × SmartBear MCPの活用例
  date: '2026-04-19'
- url: https://qiita.com/k_ryu/items/ff8d5c13047f8ea342c8
  title: Claude CodeのSkillsとMCPでBacklogへのタスク起票を効率化した
  date: '2026-06-08'
- url: https://zenn.dev/mochitec_tech/articles/c9c6c1209bd8af
  title: Claude デスクトップアプリから Snowflake のマネージド MCP で SQL を叩く
  date: '2026-07-28'
- url: https://qiita.com/Takuya__/items/d2a6c4b812504239a539
  title: MCPでClaudeに「外の道具」をつなぐ実践ガイド:コネクタ追加・Claude Code・Chrome操作・computer useまで(2026年9月版)
  date: '2026-09-20'
- url: https://qiita.com/homhom44/items/71e6d921e21783354a91
  title: MCPをAPIに組み込む設計の考え方と見せ方の自由度！Claude Code開発者が押さえておきたいAnthropicニュース（2026-09-30）
  date: '2026-09-30'
- url: https://zenn.dev/zackchew/articles/3479eb603c9cd4
  title: ChatGPT から自分のボットに仕事を頼む ― MCP コネクタでつなぐ手順
  date: '2026-10-21'
- url: https://zenn.dev/kokemusu/articles/7e8409f0875402
  title: Blender未経験者がClaude Code×Blender MCPで3DCG制作
  date: '2026-11-29'
- url: https://zenn.dev/gobrowz/articles/5f2c7d2e63b7f2
  title: Playwright MCPにログイン状態を覚えさせる：AIエージェントごとに専用のブラウザプロファイルを持たせる
  date: '2026-12-10'
- url: https://zenn.dev/kmn/articles/c3633463de58fe
  title: 'Figma MCPの使い方: コードとデザインを往復する準備'
  date: '2026-12-13'
- url: https://dev.classmethod.jp/articles/mcp-skills-extension-claude-code
  title: MCP サーバーから Claude Code に skill を配る Skills extension の仕組みと使い方
  date: '2026-12-14'
- url: https://takanakahiko.hatenablog.com/entry/2026/12/12/020727
  title: Skills over MCP の話をさせてくれ - takanakahiko’s blog
  date: '2026-12-14'
- url: https://zenn.dev/nalt/articles/claude-code-skills-over-mcp
  title: Claude CodeでMCPからスキルを配ってみたら、意外と無視される機能が多かった
  date: '2026-12-24'
- url: https://zenn.dev/nocodesolutions/articles/833daaf31495f0
  title: Skillsは最新ですか？全員に最新版が届くMCPの作り方
  date: '2026-12-24'
- url: https://zenn.dev/yamato_snow/articles/claude-code-skills-from-mcp-server
  title: Claude Code の Skill を MCP サーバーから配る｜正式提供で変わったことと、手元の Skill との使い分け
  date: '2026-12-29'
- url: https://qiita.com/unoshinichiro4/items/66999c875b8c33573bf7
  title: MCPアプリを6本申請して分かった、差し戻しを減らす23のコツと提出前チェックリスト
  date: '2026-12-29'
---














# Mcp Integration

---

## 2026-12-29

### Claude Code の Skill を MCP サーバーから配る｜正式提供で変わったことと、手元の Skill との使い分け

Claude Code 2.1.353 で、MCP サーバーから Skill を配布する機能が正式提供になったことを解説する Zenn 記事。Skill を1つだけ配る MCP サーバーを Python SDK（2.4.0 以降）で作り、手元の Skill と同じ中身で比較検証している。使い分けの基準はリポジトリ数ではなく、「個人用の手順は ~/.claude/skills/」「利用者や契約で中身が変わる手順やサーバーの Tool と一緒に直したい手順は MCP」「単一リポジトリ専用の手順は .claude/skills/」という整理である。Team/Enterprise では 2027年1月21日に初期設定がオンになる予定で、ゼロデータ保持などの設定がある組織はオフのままとのこと。

- **ソース**: [Zenn claude](https://zenn.dev/yamato_snow/articles/claude-code-skills-from-mcp-server)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, 新機能

---

### MCPアプリを6本申請して分かった、差し戻しを減らす23のコツと提出前チェックリスト

ProtoductAI株式会社が、MCPでつなぐアプリ6本をChatGPTのプラグイン一覧、Claudeのコネクタディレクトリ、公式MCP Registryに申請した経験から、差し戻しを減らす23のコツと提出前チェックリストをまとめた記事。指摘は道具の注釈（readOnlyHint等）、道具の説明や結果の書き方、掲載文に集中した。たとえば「読むだけ」の道具が初回に入れ物を自動作成していたため、書き込みとみなされて差し戻された例がある。ChatGPTの下書きの自動チェックは提出前に0件にでき、Lore 1.1.0は0件にして約半日で承認された。審査の待ち時間は1分以内から49日までばらついた。ChatGPTもClaudeも承認後に自分で公開操作が必要で、公式MCP Registryは人の審査がなく同日に6本が掲載された。Cursor・Grok向けは公開リポジトリで対応した。

- **ソース**: [Qiita claude](https://qiita.com/unoshinichiro4/items/66999c875b8c33573bf7)
- **重要度**: 6/10
- **タグ**: mcp, claude-api, cursor

---

### Claude Code の Skill を MCP サーバーから配る｜正式提供で変わったことと、手元の Skill との使い分け

Claude Code 2.1.353 で、MCP サーバーから Skill を配布する機能が正式提供になった。記事では Skill を1つ配るローカル MCP サーバーを Python SDK（2.4.0 以降）で作り、手元の Skill と同じ内容で比較している。分ける基準はリポジトリ数ではなく、使う人や契約で中身が変わる手順やサーバーの Tool と一緒に直したい手順は MCP 向き、自分用は ~/.claude/skills/、単一リポジトリ用は .claude/skills/ とする。Team/Enterprise では 2027年1月21日に初期設定がオンになる予定で、事前に使うか止めるかの判断が必要。SKILL.md の name とフォルダ名の不一致で起動しないなど、トラブル対処も紹介されている。

- **ソース**: [Zenn mcp](https://zenn.dev/yamato_snow/articles/claude-code-skills-from-mcp-server)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, 新機能

---

## 2026-12-24

### Claude CodeでMCPからスキルを配ってみたら、意外と無視される機能が多かった

Claude Code の Skills over MCP（MCP サーバー経由での Agent Skills 配信、SEP-2640 準拠、v2.1.331 以降）を、Python 標準ライブラリのみの最小サーバーで macOS の stdio 接続上に実測した記事。ローカルの .claude/skills/ のスキルをそのまま MCP に移すと、エラーを出さずに無視される機能が複数あることを報告している。プロトコルは server/discover での拡張宣言、skills/list によるマニフェスト配信、resources/read での遅延読み込み、SHA-256 と frontmatter のクライアント側検証で構成される。TypeScript SDK では server.connect() を使うとスキルが 0 件になる点や、Python mcp 2.4.0 の mcp[skills] による provisional サポートにも触れている。

- **ソース**: [Zenn mcp](https://zenn.dev/nalt/articles/claude-code-skills-over-mcp)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, 新機能

---

### Skillsは最新ですか？全員に最新版が届くMCPの作り方

社内のClaude Code Skillsを、MCPサーバー経由で全員に最新版として配信する構成と作り方を解説した記事。GitHubを正本とし、サーバーが60秒ごとに更新を確認して配信内容を切り替えるため、利用者のpullや再設定は不要になる。Skillsを端末にインストールせず必要な会話で本文を取得する方式で、Claude CodeとCodexの両方で使え、部署ごとの検索候補の出し分けや個人キーによるアクセス停止も可能。一方で自動発動しないため呼び出し方に工夫が必要で、SKILL.mdが端末ローカルのフォルダを前提にしていると配布先で動かない点にも注意が必要と指摘している。リポジトリ・プラグイン・組織スキルなど公式の共有方法との比較や、MCPのSkills拡張（SEP-2640）との違いにも触れている。

- **ソース**: [Zenn mcp](https://zenn.dev/nocodesolutions/articles/833daaf31495f0)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, setup

---

## 2026-12-14

### MCP サーバーから Claude Code に skill を配る Skills extension の仕組みと使い方

MCP サーバーから Claude Code に skill を配信する「Skills extension」の仕組みと使い方を解説した記事。サーバーが skills/list と skills/get の2メソッドを実装し、skill 本文や付属ファイルは resources/read で返す。ホストは manifest の SHA-256 digest と大きさで内容を検証し、ずれていれば取り直す。skill は S3 などに置けるため、プラグインの版を上げずにサーバー側の差し替えだけで更新を全員に届けられる。Claude Code では <サーバー名>:<skill 名> の形で / 一覧に並び、1サーバーあたり表示は100個までという制約がある。筆者は個人プランの Claude Code 2.1.340 で PR レビュー手順の見本 skill を配信して動作を確認した。

- **ソース**: [DevelopersIO claude-code](https://dev.classmethod.jp/articles/mcp-skills-extension-claude-code)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, 新機能

---

### Skills over MCP の話をさせてくれ - takanakahiko’s blog

MCP サーバー自体が Skill を配布できるようになる「Skills over MCP」（SEP-2640）を解説したブログ記事。MCP サーバーが skill:// URI でリソースを公開し、エージェントは skills/list で一覧を取得する。起動時にコンテキストへ載るのは Skill の名前と Description だけで、本体は使用時に読み込まれる。そのため、これまで Description に詰め込んでいたツールの使い方（例: SQL MCP のテーブル説明）を Skill に移してコンテキストを節約できる。Claude Code が Description を 4,096 文字で切り詰める点や、Tool search 利用時にも残る課題にも触れており、HubSpot・Atlassian などの採用例も紹介されている。

- **ソース**: [Hatena Bookmark Claude](https://takanakahiko.hatenablog.com/entry/2026/12/12/020727)
- **重要度**: 6/10
- **タグ**: mcp, claude-code, performance

---

## 2026-12-13

### Figma MCPの使い方: コードとデザインを往復する準備

Figma MCPを使い、コードで作ったUIをFigmaに戻してレビューし、再びコードに戻す往復ワークフローを整理した記事。generate_figma_designは動作中のUIをキャプチャして編集可能なFigmaフレームに変換し、use_figmaはAIエージェントがFigmaファイル内にフレーム、コンポーネント、変数、Auto Layoutなどを書き込む仕組みだと説明している。MCP導入前に整えるべき項目として、コンポーネント名や変数・トークンの整理、FigmaとコードのコンポーネントIDの対応づけ、複数案を比較するレビュー観点の決定などを挙げる。生成AI時代のボトルネックは作成ではレビューにあるという視点も紹介している。記事は2026年6月8日時点の公式ドキュメントに基づく。

- **ソース**: [Zenn mcp](https://zenn.dev/kmn/articles/c3633463de58fe)
- **重要度**: 5/10
- **タグ**: mcp, claude-code, 新機能

---

## 2026-12-10

### Playwright MCPにログイン状態を覚えさせる：AIエージェントごとに専用のブラウザプロファイルを持たせる

Playwright MCPはクライアント接続ごとに新しいブラウザを起動し切断時に破棄するため、ログイン状態が消えたり、複数エージェントがブラウザを共有してCookieやアカウント履歴が混ざったりする問題がある。本記事は、Browzのブラウザプロファイルをエージェントごとに1つ割り当てる解決策を紹介している。ラッパースクリプト(browz-playwright-mcp.mjs)がBrowzのLocal APIでプロファイルを起動し、そのDevTools エンドポイントを --cdp-endpoint としてPlaywright MCPに渡す。切断時にはプロファイルを停止してCookieとストレージを保存し、使い捨てプロファイルは削除する。Playwright MCP 0.0.86とClaude Codeで動作確認した手順で、Cookie・ストレージ・フィンガープリント・プロキシをエージェントごとに分離できる。なお本文は途中で切れており、「起動せず…」というルールの詳細は不明。

- **ソース**: [Zenn mcp](https://zenn.dev/gobrowz/articles/5f2c7d2e63b7f2)
- **重要度**: 5/10
- **タグ**: mcp, claude-code, setup

---

## 2026-11-29

### Blender未経験者がClaude Code×Blender MCPで3DCG制作

Blender未経験者がClaude CodeとBlender MCPを連携し、3DCG制作に成功した事例。Blenderの画面操作なしに、Claudeとの会話だけでゴシック都市のレンダリング画像を作成。MCPを使うことでAIが外部ツールを操作し、モデリングからレンダリングまで自動化できることを実証した実践的なガイド。

- **ソース**: [Zenn claude](https://zenn.dev/kokemusu/articles/7e8409f0875402)
- **重要度**: 7/10
- **タグ**: mcp, claude-code, setup

---

## 2026-10-21

### ChatGPT から自分のボットに仕事を頼む ― MCP コネクタでつなぐ手順

ChatGPTからMCPコネクタを使って自分のボット（Hermes/OpenClaw）に仕事を依頼する手順を解説。Connector URLをコピーしてChatGPTまたはClaudeに貼るだけで、ボットの記憶やスキル、接続済みアプリ（Gmail、カレンダー等）を活用できる。無料プランでは利用不可。

- **ソース**: [Zenn claude](https://zenn.dev/zackchew/articles/3479eb603c9cd4)
- **重要度**: 6/10
- **タグ**: mcp, setup, cowork

---

## 2026-09-30

### MCPをAPIに組み込む設計の考え方と見せ方の自由度！Claude Code開発者が押さえておきたいAnthropicニュース（2026-09-30）

MCPをAPIに組み込む際の設計課題とClaude Codeの多様な利用環境について解説。MCP接続は容易になったが、何を読ませ操作させるかの設計が本質的課題。Claude CodeのCLI/VS Code/Desktop/Web各環境での使い分けと、Sonnet 5.5の実用性重視のバランス設計を紹介。

- **ソース**: [Qiita claude](https://qiita.com/homhom44/items/71e6d921e21783354a91)
- **重要度**: 6/10
- **タグ**: mcp, claude-code, sonnet

---

## 2026-09-20

### MCPでClaudeに「外の道具」をつなぐ実践ガイド:コネクタ追加・Claude Code・Chrome操作・computer useまで(2026年9月版)

MCPを使ってClaudeに外部ツールを接続する実践ガイド。Notion、GitHubなどのデータを手動コピーせず、Claudeが直接アクセスできる仕組みを解説。claude.ai、Claude Desktop、Claude Codeの3つの導入方法と、ブラウザ操作やcomputer useなどの組み込みツールの使い方を、2026年9月の最新仕様に基づいて説明。MCPは2025年12月にLinux Foundationへ移管され、オープンな標準規格となった。

- **ソース**: [Qiita claudecode](https://qiita.com/Takuya__/items/d2a6c4b812504239a539)
- **重要度**: 7/10
- **タグ**: mcp, claude-code, setup

---

## 2026-07-28

### Claude デスクトップアプリから Snowflake のマネージド MCP で SQL を叩く

Snowflake が提供するマネージド MCP サーバー（2025-11-04 GA）に Claude デスクトップアプリを接続し、チャットから直接 SQL を実行する手順を解説。Snowflake 側で OAuth クライアントと MCP サーバーを設定し、Claude 側で公式コネクタを使って接続する。DEFAULT_ROLE と DEFAULT_WAREHOUSE の設定が重要で、ACCOUNTADMIN などの特権ロールは使用不可。

- **ソース**: [Zenn claude](https://zenn.dev/mochitec_tech/articles/c9c6c1209bd8af)
- **重要度**: 6/10
- **タグ**: mcp, setup, claude-api

---

## 2026-06-08

### Claude CodeのSkillsとMCPでBacklogへのタスク起票を効率化した

Backlogでのタスク起票を効率化するため、Claude CodeのSkillsとMCPを活用した事例。Skillsに調査観点・起票条件・テンプレートを定義し、MCP経由でBacklog APIと連携。未確定事項がある場合は質問を返し、内容を詰めてから起票する仕組みを構築。複数タスクの同時処理が可能になり、起票の粒度も統一できた。

- **ソース**: [Qiita claudecode](https://qiita.com/k_ryu/items/ff8d5c13047f8ea342c8)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, cowork

---

## 2026-04-19

### BugSnagに通知されたエラーの調査をAIに任せる ─ Claude Code × SmartBear MCPの活用例

BugSnagで検出されたエラーをClaude CodeとSmartBear MCPを使って自動分析する実践例。エラー対応の効率化を目的に、スキル機能を活用してコマンド一つで一貫性のある分析レポートを生成する方法を紹介。経験値に依存しないエラー調査の質の向上を実現。

- **ソース**: [Zenn claude](https://zenn.dev/tsukulink/articles/ffb7a8ab9899e1)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, setup

---

## 2026-04-15

### Claude Code で Chrome DevTools MCP と Playwright MCP を同時に使ってフロントエンドを品質チェックする

Claude Code で Chrome DevTools MCP と Playwright MCP を同時に使用し、フロントエンドの品質チェックを自動化するワークフローを紹介。パフォーマンス測定（Core Web Vitals）、Lighthouse 監査、スクリーンショット撮影を並列実行し、LCP 339ms、CLS 0.09 などの Good 基準を達成。ブラウザプロファイル競合やスナップショットサイズ制限などの実装上の注意点と解決策も解説。

- **ソース**: [Qiita claudecode](https://qiita.com/toguri/items/571b5ebb7c9243b807f4)
- **重要度**: 7/10
- **タグ**: claude-code, mcp, performance

---

## 2026-04-04

### ChatGPTやClaudeからFORMLOVAを触り始める最短ガイド

ChatGPTやClaudeからMCP経由でフォーム作成サービスFORMLOVAを利用する手順を解説。短いプロンプトから下書きを作成し、レビュー・微調整のサイクルで効率的にフォームを完成させる方法を紹介。MCP対応の各種AIクライアント（Claude Desktop、ChatGPT、Cursor等）との接続方法と、公開前レビューまでの実践的なワークフローを説明。

- **ソース**: [Qiita claude](https://qiita.com/lovanaut/items/15fb6f0703f114000b78)
- **重要度**: 5/10
- **タグ**: mcp, claude-code, setup

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-04 | 自動生成 |
