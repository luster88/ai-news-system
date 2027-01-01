---
title: Claude Code Integration
category: guides
subcategory: claude-code-integration
tags:
- claude-api
- claude-code
- cowork
- mac
- mcp
- prompt
- setup
- 新機能
date: '2026-04-02'
updated: '2027-01-01'
sources:
- url: https://zenn.dev/caphtech/articles/feed-curator-ai-rss-with-claude-code
  title: Claude CodeでAI RSSリーダーを作ったら、その日にInoreaderを解約した
  date: '2026-04-02'
- url: https://qiita.com/Tadashi_Kudo/items/c35c0aaed00878d88b05
  title: ObsidianとClaude Codeで作る「第二の脳」——Vault自動管理の全体設計
  date: '2026-04-24'
- url: https://qiita.com/ikkun9595/items/56ae15af2e6dfc106ea1
  title: HTMLで動画を作る HyperFrames をClaude Codeから動かしてみた検証メモ
  date: '2026-05-07'
- url: https://qiita.com/daizou703/items/3e47d8b7ecc0bcf60eb1
  title: Claude Code × Microsoft Fabric (3) － Power BI レポートを AI に作らせる：.pbip を使ったビジュアルページの自動生成
  date: '2026-05-19'
- url: https://qiita.com/sescore/items/3bebfa78a916ca44316f
  title: OpenClaw×Claude Code連携で変わる開発体験——実践コマンドと具体ユースケース完全解説【2026年】
  date: '2026-06-11'
- url: https://qiita.com/tri-ponte/items/6d309b2f9f029ec1d53f
  title: iPhoneでしゃべった内容を1秒でClaude Codeに届ける
  date: '2026-08-20'
- url: https://qiita.com/NOAH_412/items/8bf948f5f149bb322483
  title: Claude CodeにローカルStable Diffusion(ComfyUI)を繋いで、チャットだけで画像生成する
  date: '2026-09-17'
- url: https://zenn.dev/zundamon_tools/articles/a2ui-claude-app-components
  title: A2UI で Claude にアプリの部品で画面を組ませる：押した値で予約まで進み、テーマ変更にもついてくる
  date: '2026-12-10'
- url: https://dev.classmethod.jp/articles/claude-code-cloud-azure-devops
  title: Claude Code のクラウド環境から Azure DevOps のリポジトリを使えるようにする
  date: '2027-01-01'
- url: https://zenn.dev/rakko_builds/articles/c505983f855b19
  title: Expo Observeでエラーとクラッシュを集めて、Claude Code・Codexに渡す
  date: '2027-01-01'
---









# Claude Code Integration

---

## 2027-01-01

### Claude Code のクラウド環境から Azure DevOps のリポジトリを使えるようにする

Claude Code のクラウド環境は標準では GitHub のリポジトリしか clone できないため、Azure DevOps のリポジトリを使うための設定手順を紹介する記事。Azure DevOps で Work Items と Code の「Read & write」権限を付けた PAT を作成し、クラウド環境の「ネットワークシークレット」にユーザー名とパスワード形式で dev.azure.com 向けに登録する。登録後は Claude が dev.azure.com と通信する際に PAT が自動付与され、git コマンドと Azure DevOps の REST API で clone、push、PR 作成、作業項目の更新を行える。GitHub の承認機能や SSO は非公開リポジトリだと Enterprise プランが必要になり、Azure DevOps の方が費用を抑えられるという背景も解説している。

- **ソース**: [DevelopersIO claude-code](https://dev.classmethod.jp/articles/claude-code-cloud-azure-devops)
- **重要度**: 5/10
- **タグ**: claude-code, setup, 新機能

---

### Expo Observeでエラーとクラッシュを集めて、Claude Code・Codexに渡す

2026年12月10日に Expo Observe のエラー・クラッシュ記録が正式提供（GA）となった。JavaScript エラーとネイティブクラッシュを、起動時間などのパフォーマンスデータと同じダッシュボードで確認できる。ダッシュボードの「Hand off to AI」から Claude Code や Codex に集めたエラーを渡せる。記事では導入手順として、ObserveRoot や ObserveErrorBoundary の設定、Observe.reportError() による処理済みエラーの送信、eas.json でのソースマップとデバッグシンボルのアップロード設定を解説している。個人情報をエラーメッセージに含めない注意点や、eas build --local ではアップロードされない点にも触れている。

- **ソース**: [Zenn claudecode](https://zenn.dev/rakko_builds/articles/c505983f855b19)
- **重要度**: 5/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-12-10

### A2UI で Claude にアプリの部品で画面を組ませる：押した値で予約まで進み、テーマ変更にもついてくる

A2UI は、AI が HTML を書く代わりに、アプリが持つ部品のどれを・どう組み・どのデータを表示し・押したら何を送るかを JSON で返す仕組み。この記事では Claude Code（claude -p）を使ったお店予約サンプルで、店カードから予約番号つきの確定まで、押した値で往復できることを確認している。ボタンの context には値でなく @path（JSON Pointer）を書かせ、押した瞬間にアプリが dataModel の現在値を入れて /api/action に送る。テーマ CSS を青から緑に差し替えても JSON は1文字も変わらず、AI が組んだ部品の色と角丸もそろって変わった。検証は各操作1回で、再現性や Claude 以外のモデルは未確認である。

- **ソース**: [Zenn claude](https://zenn.dev/zundamon_tools/articles/a2ui-claude-app-components)
- **重要度**: 5/10
- **タグ**: claude-code, claude-api, setup

---

## 2026-09-17

### Claude CodeにローカルStable Diffusion(ComfyUI)を繋いで、チャットだけで画像生成する

Claude Code に自作の MCP サーバー経由で ComfyUI（ローカル Stable Diffusion）を接続し、チャットのみで画像生成を実現。RTX 3060 Ti で SDXL 画像を従量課金なしで生成でき、生成物の商用利用ライセンスも自分で管理可能。個人開発アプリ NovelCraft の背景イラスト素材制作に活用し、Claude Code が画像をレビューしてプロンプト調整も支援。アニメ特化モデル（Illustrious-XL）導入時にはライセンス確認を徹底し、商用利用可否を個別に判断。

- **ソース**: [Qiita claudecode](https://qiita.com/NOAH_412/items/8bf948f5f149bb322483)
- **重要度**: 7/10
- **タグ**: claude-code, mcp, setup

---

## 2026-08-20

### iPhoneでしゃべった内容を1秒でClaude Codeに届ける

iPhoneの音声入力をMacのClaude Codeに直接転送する仕組みの解説記事。Pythonの標準ライブラリで軽量なHTTPサーバーを構築し、Wi-Fi経由で1秒以内に音声テキストを届ける。Macの音声入力は117秒でタイムアウトする制約があるが、この方法ならiPhoneのショートカットから直接Claudeに指示を送り込める。追加購入不要で実装可能。

- **ソース**: [Qiita claudecode](https://qiita.com/tri-ponte/items/6d309b2f9f029ec1d53f)
- **重要度**: 6/10
- **タグ**: claude-code, setup, mac

---

## 2026-06-11

### OpenClaw×Claude Code連携で変わる開発体験——実践コマンドと具体ユースケース完全解説【2026年】

OpenClawとClaude Codeを組み合わせた開発フローを解説。OpenClawが「思考・記憶・指示」を担当し、Claude Codeが「開発・実行」を担当する役割分担により、セッションをまたいだ文脈保持が可能になる。実践コマンド、単価相場調査、スキルアップ戦略立案などの具体的ユースケースを紹介し、SESエンジニアのキャリア形成にも言及している。

- **ソース**: [Qiita claude](https://qiita.com/sescore/items/3bebfa78a916ca44316f)
- **重要度**: 4/10
- **タグ**: claude-code, cowork, setup

---

## 2026-05-19

### Claude Code × Microsoft Fabric (3) － Power BI レポートを AI に作らせる：.pbip を使ったビジュアルページの自動生成

Power BI レポートを .pbip 形式で保存すると、レポート定義が JSON に分解され、Claude Code が直接 visual.json を生成できる。Semantic Model が整備されていれば、Entity/Property の指定だけでデータバインディングが完了し、30+ページ・90+ビジュアルを AI 駆動で生成可能。/pbip-visual という Claude Code Skill にパッケージング済みで、Power BI Desktop を開かずにレポートプロジェクトを初期セットアップできる。

- **ソース**: [Qiita claudecode](https://qiita.com/daizou703/items/3e47d8b7ecc0bcf60eb1)
- **重要度**: 6/10
- **タグ**: claude-code, 新機能, cowork

---

## 2026-05-07

### HTMLで動画を作る HyperFrames をClaude Codeから動かしてみた検証メモ

HeyGenがオープンソース公開したHyperFramesを、Claude Codeと組み合わせて動かすまでの検証記録。HyperFramesはHTML/CSS/JavaScriptで書いたコンポジションをヘッドレスChromeでキャプチャし、FFmpegでMP4に変換する動画レンダリングフレームワーク。skills CLIが`.agents/skills/`にスキルを配置する一方、Claude Codeが`.claude/skills/`を参照するパスのズレが原因でスキルが認識されない問題が発生し、シンボリックリンクで解決。GSAPタイムラインを`paused: true`で作成し`window.__timelines`に登録する規約など、実装上の注意点も解説。

- **ソース**: [Qiita claude](https://qiita.com/ikkun9595/items/56ae15af2e6dfc106ea1)
- **重要度**: 6/10
- **タグ**: claude-code, setup

---

### HTMLで動画を作る HyperFrames をClaude Codeから動かしてみた検証メモ

HeyGenがオープンソース公開したHyperFramesをClaude Codeで動作検証した記事。HyperFramesはHTML/CSS/JSで書いたコンポジションをヘッドレスChromeでキャプチャしFFmpegで動画化する決定論的レンダリングフレームワーク。スキルがClaude Codeに認識されない問題は、.agents/skills/と.claude/skills/のパス不一致が原因で、シンボリックリンクで解決。GSAPタイムラインのpaused:true指定など、動画レンダリングの規約とワークフローを詳細に解説している。

- **ソース**: [Qiita claudecode](https://qiita.com/ikkun9595/items/56ae15af2e6dfc106ea1)
- **重要度**: 6/10
- **タグ**: claude-code, setup, cowork

---

## 2026-04-24

### ObsidianとClaude Codeで作る「第二の脳」——Vault自動管理の全体設計

ObsidianとClaude Codeを組み合わせ、AIエージェントが自動的にVaultを管理する「第二の脳」システムの設計を紹介。CLAUDE.mdによる行動ルール明文化、MEMORY.mdでの状態永続化、scheduled-tasksによる定期メンテ自動化、ベクトル検索MCPによる概念検索、Gitによる変更履歴管理の5つの要素で構成される。AIに整理・検索・連携を任せることで、ノート作成に集中できる環境を実現する。

- **ソース**: [Qiita claudecode](https://qiita.com/Tadashi_Kudo/items/c35c0aaed00878d88b05)
- **重要度**: 7/10
- **タグ**: claude-code, mcp, cowork

---

## 2026-04-02

### Claude CodeでAI RSSリーダーを作ったら、その日にInoreaderを解約した

Claude Code CLIの-pオプションを活用したパーソナライズRSSリーダー「Feed Curator」の開発事例。APIキー不要でClaude Codeの認証を流用し、既読履歴から嗜好を学習して技術ブリーフィングを自動生成。トークン消費を抑えるため記事全文ではなく先頭500文字+末尾300文字のみ送信し、1日2-4万トークンで運用可能。開発当日にInoreaderを解約した実体験レポート。

- **ソース**: [Zenn claude](https://zenn.dev/caphtech/articles/feed-curator-ai-rss-with-claude-code)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-02 | 自動生成 |
