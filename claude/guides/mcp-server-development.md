---
title: Mcp Server Development
category: guides
subcategory: mcp-server-development
tags:
- claude-api
- claude-code
- mcp
- performance
- prompt
- setup
- 新機能
date: '2026-04-07'
updated: '2027-01-02'
sources:
- url: https://ai-heartland.com/explain/mcp-server-build-guide
  title: MCPサーバーの作り方2026年完全ガイド：TypeScript・Python両対応チュートリアル
  date: '2026-04-07'
- url: https://zenn.dev/dktech/articles/f72d63e90f398e
  title: 意外とシンプル！FastMCPでMCPサーバを解説
  date: '2026-05-06'
- url: https://zenn.dev/aoi___ei/articles/claude-mcp-pdf-4-2-moya5def
  title: Claude MCPサーバー自作キット｜日本語PDF＋雛形4種【無料サンプル2個公開】
  date: '2026-05-09'
- url: https://zenn.dev/miharu_tools/articles/f21c642db3fb3d
  title: 自作MCPサーバーを書いて公開するまで ― Claude × GPT 相互レビューを題材に
  date: '2026-05-24'
- url: https://qiita.com/kaz_meishibako/items/da62798724a7cda01332
  title: Cloudflare WorkersでステートレスMCPサーバーを作る：設計判断とハマりどころ【AI名刺管理「めいしばこ」開発記】
  date: '2026-08-14'
- url: https://qiita.com/iswk/items/51c1db23cef26b83fdd5
  title: MCPって何？状態からClaudeCodeと一緒にMCPサーバーを実装してみた
  date: '2026-09-09'
- url: https://zenn.dev/tranxision_miku/articles/mcp-oauth-dcr-to-cimd
  title: MCP の OAuth は DCR から CIMD へ——2026 年改定で実装がどう変わるか
  date: '2026-12-11'
- url: https://zenn.dev/penguin_2026/articles/05bbfa0ded00e6
  title: 生データを返さなくても、出力から元データが推定され得る ―― 地理統計MCPの本番配備を見送った設計記録
  date: '2026-12-20'
- url: https://zenn.dev/junleebuild/articles/5d1050d369c63e
  title: 認証なし・Zero-RetentionのRemote MCPサーバー（Streamable HTTP）を設計して運用したメモ
  date: '2026-12-23'
- url: https://zenn.dev/henteko/articles/56616ff59f869b
  title: リモートMCPを実装したらAIエージェントから操作できて便利すぎた
  date: '2026-12-23'
- url: https://zenn.dev/numekudi/articles/mcp-oauth-chatgpt-claude
  title: ChatGPTとClaudeからつながるカスタムMCPの認証を自前で作った。CIMD対応と、許可したのに接続できなかった話
  date: '2026-12-27'
- url: https://zenn.dev/rakuichi/articles/e5c3d0eb63ee59
  title: VueとFastMCPでMCP Appsを実装する
  date: '2026-12-27'
- url: https://zenn.dev/masayan1126/articles/skills-over-mcp-tool-skill-roles
  title: MCPのツールは単純な関数、手順はスキル。Skills over MCPの役割分担と最小実装
  date: '2026-12-28'
- url: https://zenn.dev/suna/articles/1273a6794094db
  title: 個人開発のMCPサーバーに対するセキュリティ自己評価 ― 4つの基準・180項目の評価と改善の記録
  date: '2026-12-30'
- url: https://dev.classmethod.jp/articles/k3s-remote-mcp-server-oauth-openiddict
  title: スマホのClaudeでレシートを撮って家計簿に登録したいので、自宅k3sのMCPサーバーをOAuthに対応させた
  date: '2027-01-01'
- url: https://zenn.dev/hideokamoto/books/build-your-own-mcp-server
  title: WordPressの記事をClaudeから管理する、MCPサーバーの作り方
  date: '2027-01-01'
- url: https://zenn.dev/4geru/books/mcp-server-typescript-handson
  title: 自作MCPサーバーの作り方 - TypeScriptで作って公開、Claudeにつなぐ
  date: '2027-01-02'
- url: https://zenn.dev/zhao_xinyou/articles/1cf96d2127ff2d
  title: 人間向けAPIとMCPの設計は何が違うのか？｜AIエージェント時代のインターフェース設計指針
  date: '2027-01-02'
---














# Mcp Server Development

---

## 2027-01-02

### 自作MCPサーバーの作り方 - TypeScriptで作って公開、Claudeにつなぐ

TypeScriptでMCPサーバーを自作し、Claudeから自作関数を呼び出せるようにするハンズオン本。手元での動作確認後、Supabaseに公開して認証をかけ、スマホのClaudeからも利用できるようにする。後半では会話内に画面を表示するMCP Appsと、回答方法を配布するMCP Skillsも実装し、1つのサーバーに統合する。題材は誕生日までの日数を答えるtool、ゆで卵タイマー、単語メモSkillで、MCP初心者のTypeScript開発者向け。

- **ソース**: [Zenn claude](https://zenn.dev/4geru/books/mcp-server-typescript-handson)
- **重要度**: 5/10
- **タグ**: mcp, claude-api, setup

---

### 人間向けAPIとMCPの設計は何が違うのか？｜AIエージェント時代のインターフェース設計指針

既存のREST APIをOpenAPIから自動変換してMCPサーバー化する際、そのままAIエージェントに公開するのではなく、ツール定義・入力スキーマ・出力・エラー応答・安全性を再設計すべきだと解説する記事。注文管理を例に、業務目的が明確なツール粒度（check_order_cancellation、preview_order_status_updateなど）、structuredContentとoutputSchemaによる出力の絞り込み、isError: trueを使った業務エラーと、プロトコルエラーの区別を具体的に示している。あわせて冪等性、後方互換性、最小権限と監査といった基盤API側の課題はMCP化では解決しない点も指摘している。

- **ソース**: [Zenn mcp](https://zenn.dev/zhao_xinyou/articles/1cf96d2127ff2d)
- **重要度**: 6/10
- **タグ**: mcp, claude-api, prompt

---

## 2027-01-01

### スマホのClaudeでレシートを撮って家計簿に登録したいので、自宅k3sのMCPサーバーをOAuthに対応させた

自宅のRaspberry Pi 5上のk3sクラスタで動く家計簿アプリのMCPサーバーを、stdio方式のローカルコンテナからクラスタ常駐のリモートMCPサーバーへ移行し、OAuth 2.1に対応させた事例。claude.aiやスマホのClaudeアプリ、Claude Codeの全クライアントから同じ公開URLで利用できるようになった。認可サーバーの配置は3案を比較し、バックエンド側にOpenIddictで認可サーバーを実装する案を採用した。MCP認可仕様の「トークン転送禁止」と「宛先検証」を満たすため、Claudeが持つトークンとAPI呼び出し用トークンを分けるトークン交換方式にし、MCPサーバーは薄く保っている。

- **ソース**: [DevelopersIO claude-code](https://dev.classmethod.jp/articles/k3s-remote-mcp-server-oauth-openiddict)
- **重要度**: 5/10
- **タグ**: mcp, claude-code, setup

---

### WordPressの記事をClaudeから管理する、MCPサーバーの作り方

Zennの書籍「WordPressの記事をClaudeから管理する、MCPサーバーの作り方」に関する記事で、ClaudeからWordPressの記事を管理するための独自MCPサーバーの構築方法を扱っている。提供された本文は著者プロフィールと章の副題（ツールを使えない場合の調査、Claude以外のAIからの接続）のみで、詳細な手順は確認できない。ツールが利用できない場合の原因調査や、Claude以外のAIクライアントからMCPサーバーへ接続する方法もカバーしていると推測される。著者は元Stripe Developer Advocateで、Alexa Champion / AWS Samurai 2017の経歴を持つ。

- **ソース**: [Zenn claude](https://zenn.dev/hideokamoto/books/build-your-own-mcp-server)
- **重要度**: 5/10
- **タグ**: mcp, claude-code, setup

---

## 2026-12-30

### 個人開発のMCPサーバーに対するセキュリティ自己評価 ― 4つの基準・180項目の評価と改善の記録

個人開発の防災備蓄サービス「おすそぐら」のMCPサーバーを、OWASP ASVS等では扱えないMCP固有の要件も含む4つの基準・180項目で自己評価した記録。判定は適合・不適合・未確認・対象外の4種で、コード確認(12月27日)から本番・AIアプリでの検証(27〜29日)までを実施した。コード上は適合でも本番確認で判定が変わった項目があり、不適合と未確認37件を12の対策のロードマップにまとめている。Origin検証では、ChatGPTやClaudeがOriginを付けない実態を本番ログで確認し、「付いていなければ通し、許可リスト外の値とnullは拒否する」方針を採った。

- **ソース**: [Zenn mcp](https://zenn.dev/suna/articles/1273a6794094db)
- **重要度**: 5/10
- **タグ**: mcp, claude-api, setup

---

## 2026-12-28

### MCPのツールは単純な関数、手順はスキル。Skills over MCPの役割分担と最小実装

MCPサーバーがツールと一緒に「使い方の手順書（スキル）」を配布できる Skills over MCP（SEP-2640）の役割分担を解説した記事。ツールは単純な関数として短い説明に留め、業務ルールや手順、数字の見方は SKILL.md を中心としたスキルに持たせることで、基準変更時にツールのコードを触らずに済むと述べる。Python 公式 SDK の mcp 2.4.0 以降で暫定的に対応した最小実装（ツール1つ＋週次報告スキル）と、skills/list・skills/get の仕組み、Claude Code への追加方法（/shop:weekly-report のような呼び出し）も紹介している。

- **ソース**: [Zenn mcp](https://zenn.dev/masayan1126/articles/skills-over-mcp-tool-skill-roles)
- **重要度**: 6/10
- **タグ**: mcp, claude-code, 新機能

---

## 2026-12-27

### ChatGPTとClaudeからつながるカスタムMCPの認証を自前で作った。CIMD対応と、許可したのに接続できなかった話

自作Webサービス（TierSpectrum）をChatGPTやClaudeから操作できるカスタムMCPサーバーにするため、OAuth認可サーバー側を自前実装した体験記。MCP仕様2026-07-28を参照し、401からのresource_metadata案内、Firebase Hosting＋Cloud Run構成でのURL不一致の回避、DCRが非推奨になっていたことからCIMD（URL形式のclient_id）対応へ移行した経緯を解説している。ChatGPT・Claude・Claude CodeのCIMDメタデータの違いや、token_endpoint_auth_methodの単数形と複数形の注意点も扱う。許可しても接続できない問題の原因にも触れているが、本文は途中で終わっている。

- **ソース**: [Zenn claude](https://zenn.dev/numekudi/articles/mcp-oauth-chatgpt-claude)
- **重要度**: 6/10
- **タグ**: mcp, claude-api, setup

---

### VueとFastMCPでMCP Appsを実装する

Vue（Tailwind CSS）とPython製のFastMCPを使い、MCP Appsを実装する方法を解説したZenn記事。ViteプラグインのvPite-plugin-singlefileでVueアプリのJS/CSSを1つのindex.htmlにまとめ、FastMCPからUIリソース（ui://のURI）として配信する。ツール定義のAppConfigとUIリソース登録に同じURIを指定することで、ツールと画面を紐づける。題材はF1のタイヤ戦略で、画面からchange_tiresツールを呼び出して動的に操作する。また、画面専用ツールがチャットからLLMに直接呼ばれないよう、visibilityでツールの公開先を制御する方法にも触れている。

- **ソース**: [Zenn mcp](https://zenn.dev/rakuichi/articles/e5c3d0eb63ee59)
- **重要度**: 5/10
- **タグ**: mcp, setup, 新機能

---

## 2026-12-23

### 認証なし・Zero-RetentionのRemote MCPサーバー（Streamable HTTP）を設計して運用したメモ

認証なしの Remote MCP サーバー（Streamable HTTP）を2種類公開・運用して得た実務上の知見をまとめた記事。公開データのみを扱う用途では OAuth を省くことで初回テストの離脱を減らせること、Streamable HTTP は単一エンドポイントのためリバースプロキシ配下でもトラブルが少ないことを説明している。画像は Base64 ではなく1時間で自動失効する一時 PNG の URL で返す設計とし、TTL 境界秒の扱いや案内文と実装の一致、個人情報の入力防止を注意点として挙げる。また、掲示板 MCP では推薦ロジックで返信の偏りを避ける工夫と、CSP の style-src 'self' でインラインスタイルがブロックされた事例も紹介している。

- **ソース**: [Zenn mcp](https://zenn.dev/junleebuild/articles/5d1050d369c63e)
- **重要度**: 5/10
- **タグ**: mcp, claude-api, setup

---

### リモートMCPを実装したらAIエージェントから操作できて便利すぎた

Cloudflare Workers上の自作サービス（Podcast編集ツール Maycast Station）にリモートMCPを実装し、Claude Duetにカスタムコネクタとして登録してチャットから操作できるようにした事例。取り込みや編集開始、チャプター生成の確認・修正など約6割の操作をチャット指示で代替でき、AIと相談しながら編集できる点が大きな利点だったとしている。Cloudflare Accessで保護された/mcpにはサービストークンで認証を通し、成果物のダウンロードはget_download_urlツールで発行するR2の署名URL経由にしている。公開Podcastサイトでも認証なしのリモートMCPを実装して全エピソードの内容を検索可能にし、実装はOSSとして公開している。

- **ソース**: [Zenn mcp](https://zenn.dev/henteko/articles/56616ff59f869b)
- **重要度**: 5/10
- **タグ**: mcp, claude-api, setup

---

## 2026-12-20

### 生データを返さなくても、出力から元データが推定され得る ―― 地理統計MCPの本番配備を見送った設計記録

個人開発の地理情報MCPサーバー「そらとちMLIT」で、高齢者の鉄道アクセス分析機能の初期案を本番配備しなかった設計記録。原典の座標や人口メッシュを本番側に置かず、利用者も本人限定にしていても、返す集計値が少数メッシュの寄与に偏ると、平均・中央値・90パーセンタイルが同じ値になるなど入力の地理的特徴を強く反映してしまう問題が配備前の監査で見つかった。著者は、集計だけを返す設計でも出力の情報量を評価する必要があると論じている。将来の公開やクラウド・AI経由の意図せぬ共有、外部文書による指示注入などの脅威も考慮し、本人限定という条件だけで評価を省略しない方針を取った。本文は途中で終わっており、改善候補や安全性を重視した代償の詳細は確認できない。

- **ソース**: [Zenn mcp](https://zenn.dev/penguin_2026/articles/05bbfa0ded00e6)
- **重要度**: 4/10
- **タグ**: mcp, claude-api, setup

---

## 2026-12-11

### MCP の OAuth は DCR から CIMD へ——2026 年改定で実装がどう変わるか

MCP の認可仕様の 2026-07-28 改定で、従来のクライアント登録方式 DCR（RFC 7591）が非推奨となり、CIMD（Client ID Metadata Documents）が推奨方式になったことを解説する記事。CIMD ではクライアントが自分のドメインの HTTPS URL にメタデータ JSON を公開し、その URL が client_id となる。認可サーバーが任意の URL をフェッチするため SSRF 経路になりやすく、https 限定、プライベート IP・リンクローカル・ループバックの拒否（リダイレクト先でも再判定）、client_id の完全一致検証、有効期限つきキャッシュなどの対策が必要と述べている。実装面では当面「CIMD 優先、DCR フォールバック」の二段構えが現実的としている。著者の自作 MCP ゲートウェイ MCP Forge の実装経験に基づくが、末尾には自社製品の宣伝も含まれる。

- **ソース**: [Zenn mcp](https://zenn.dev/tranxision_miku/articles/mcp-oauth-dcr-to-cimd)
- **重要度**: 6/10
- **タグ**: mcp, 新機能, setup

---

## 2026-09-09

### MCPって何？状態からClaudeCodeと一緒にMCPサーバーを実装してみた

MCP初心者が ClaudeCode と対話しながら PostgreSQL のテーブルスキーマ情報を返す MCP サーバーを Rust で実装した体験記。MCP の基本概念、ツール設計の考え方、JSON Schema による引数定義、Docker 構成など、実装時の工夫とつまずきポイントを中心に解説。言語非依存の設計思想も参考になる内容。

- **ソース**: [Qiita claudecode](https://qiita.com/iswk/items/51c1db23cef26b83fdd5)
- **重要度**: 6/10
- **タグ**: mcp, claude-code, setup

---

## 2026-08-14

### Cloudflare WorkersでステートレスMCPサーバーを作る：設計判断とハマりどころ【AI名刺管理「めいしばこ」開発記】

Cloudflare Workers上でリモートMCPサーバーを構築する際、Durable Object（DO）を使ったMcpAgentの実装から、ステートレスなStreamable HTTP実装への移行事例を解説。サーバー発通知やセッション状態が不要な場合、DOを使わないステートレス構成により課金対象と障害点を削減できることを、実際の名刺管理サービス「めいしばこ」の開発経験から示す。@hono/mcpを使ったWeb標準/fetchネイティブなトランスポート実装の具体的な手順と、DO migration累積式などのハマりどころについても詳述。

- **ソース**: [Qiita claude](https://qiita.com/kaz_meishibako/items/da62798724a7cda01332)
- **重要度**: 7/10
- **タグ**: mcp, setup, performance

---

## 2026-05-24

### 自作MCPサーバーを書いて公開するまで ― Claude × GPT 相互レビューを題材に

Model Context Protocol（MCP）を使った自作サーバーの作成・公開方法を解説。Python用のMCP SDKを用いて、ClaudeとGPT-4oによる相互レビューサーバー「mutual-review-mcp」を題材に、最小実装からツール設計、環境変数管理、uvx経由での配布まで実践的に説明。標準入出力でJSON-RPCをやり取りするstdio版の実装パターンと、複数LLM連携の設計判断を具体的なコード例とともに紹介している。

- **ソース**: [Zenn claude](https://zenn.dev/miharu_tools/articles/f21c642db3fb3d)
- **重要度**: 7/10
- **タグ**: mcp, claude-code, setup

---

## 2026-05-09

### Claude MCPサーバー自作キット｜日本語PDF＋雛形4種【無料サンプル2個公開】

Claude MCP（Model Context Protocol）サーバーを自作するためのキット紹介記事。Node.js + TypeScriptでMCPサーバーを構築する最小構成の雛形コード（hello-tool）や環境セットアップ手順を無料サンプルとして公開。Claudeにカスタムツールを呼ばせる方法を解説し、完全版PDFキットではNotion連携やDB参照などの実装例も収録。日本語の実装ドキュメントが少ない中、初心者でも動かせる環境構築を重視した内容となっている。

- **ソース**: [Zenn claude](https://zenn.dev/aoi___ei/articles/claude-mcp-pdf-4-2-moya5def)
- **重要度**: 6/10
- **タグ**: mcp, setup, claude-code

---

## 2026-05-06

### 意外とシンプル！FastMCPでMCPサーバを解説

FastMCPフレームワークを使ったMCPサーバーの実装方法を解説。YouTube動画の字幕取得を例に、わずか25行のコードでMCPサーバーを構築できることを実証。.mcp.jsonでの設定方法や、Claude Codeとの通信フロー（初期化、ツールリスト取得、実行）まで、実装から裏側の仕組みまで丁寧に説明している。

- **ソース**: [Zenn claude](https://zenn.dev/dktech/articles/f72d63e90f398e)
- **重要度**: 6/10
- **タグ**: mcp, claude-code, setup

---

## 2026-04-07

### MCPサーバーの作り方2026年完全ガイド：TypeScript・Python両対応チュートリアル

Model Context Protocol（MCP）サーバーの構築方法を解説した実践的なガイド。TypeScriptとPythonの両方のSDKを使い、ファイル操作、データベース連携、外部API連携の3つの実例を通じてゼロから開発手順を説明。Claude Code、Cursor、VS Code Copilotなど主要AIツールへの設定方法と、セキュリティ対策やSSEトランスポートによるリモートデプロイも網羅している。2026年4月時点でGitHub Star 83,000超を集める注目プロトコルの包括的チュートリアル。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/mcp-server-build-guide)
- **重要度**: 8/10
- **タグ**: mcp, claude-code, setup

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-07 | 自動生成 |
