---
title: Claude Code Security
category: guides
subcategory: claude-code-security
tags:
- claude-api
- claude-code
- cowork
- linux
- mcp
- opus
- performance
- prompt
- setup
- sonnet
- vscode
- 新機能
date: '2026-05-01'
updated: '2027-01-01'
sources:
- url: https://zenn.dev/yuzzzn/articles/45626e1ab08e3c
  title: AIコーディングエージェントをセキュアに使うためのハーネス設計
  date: '2026-05-01'
- url: https://qiita.com/Tadashi_Kudo/items/ffc79c01f54909974075
  title: Claude Codeのpermissions.denyを厚く書いてる人へ：たぶん全部デフォルトで防がれてる
  date: '2026-05-18'
- url: https://zenn.dev/yuzzzn/articles/29b0538948b3d1
  title: 再掲]ClaudeCodeの環境構築,使い方入門
  date: '2026-05-27'
- url: https://zenn.dev/st_27/articles/efb2436a8cd8e0
  title: ハーネスについての備忘録
  date: '2026-08-10'
- url: https://qiita.com/eiri_ai/items/39348da4e1627b72c83d
  title: Claude Code Auto Modeの権限設定をPythonで点検
  date: '2026-08-28'
- url: https://qiita.com/sescore/items/b3ebef2a1f727e3eca28
  title: Claude Code毎日運用で分かった時短術7選【2026年9月版】
  date: '2026-09-11'
- url: https://qiita.com/tkanata-honmono/items/fd7393d490faf0200161
  title: Claude Code の sandbox がわからなかったので図解してみた
  date: '2026-09-13'
- url: https://zenn.dev/tatsu_tanu/articles/d0cb3a659b4a8c
  title: 新卒がClaude Codeを3ヶ月使ってみて感じたこと
  date: '2026-09-15'
- url: https://qiita.com/yureki_lab/items/901489c12338db4d60ad
  title: Claude Code の Agent Skills(SKILL.md)を自作する実装手順 — description で発火しない・allowed-tools・補助ファイル参照の3つのハマりどころ【2026】
  date: '2026-09-16'
- url: https://qiita.com/sescore/items/aff17dc2a577e81f21b8
  title: Claude Code実務Tips7選【2026年最新】年収データ分析とSES比較
  date: '2026-09-17'
- url: https://zenn.dev/t_o_d/articles/fb181bb8a5a023
  title: claude + cve-lite-cliでフロントエンドの脆弱性対応の優先順位づけをAIに任せる
  date: '2026-09-20'
- url: https://qiita.com/joinclass/items/61c7115f638fd3e510d0
  title: Claude Code Hooksで監査ログを残す — 誰が・いつ・何を実行したかをJSONLで追跡する
  date: '2026-10-15'
- url: https://zenn.dev/atsushi_apps/articles/ai-agent-guardrails-indie-dev
  title: AIエージェントに「やらせないこと」をどう止めているか ── 個人開発の現場のセキュリティ対策
  date: '2026-10-17'
- url: https://qiita.com/CircleCIJapan/items/00c07ba3c040a8d2e84d
  title: Claude Code のコミット前フックで TruffleHog を実行し、シークレット入りのコミットを止める
  date: '2026-11-06'
- url: https://zenn.dev/ojisan_ai_lab/articles/claude-code-block-writes-outside-20261108
  title: Claude Codeは作業フォルダの外を書き換える？ 新設定1行で、4つのモードとも Write は止まりました
  date: '2026-11-08'
- url: https://www.anthropic.com/research/how-we-contain-claude
  title: How we contain Claude across products
  date: '2026-12-08'
- url: https://zenn.dev/aishigoto/articles/cert-claude-agent-sdk-permission-order
  title: Claude Agent SDKの権限はどの順に判定されるか：hooks・deny・ask・モード・allow・canUseTool
  date: '2026-12-09'
- url: https://qiita.com/oaoage/items/39f992bf35aa59bbb271
  title: Claude Code のサブエージェントに権限をどこまで渡すか。settings.json の allow・ask・deny と、サブエージェント側の
    tools の分け方
  date: '2026-12-10'
- url: https://qiita.com/k-izumi/items/0be8e3c9756d32aa55ad
  title: Claude Code を牢に入れて働かせる手順
  date: '2026-12-13'
- url: https://zenn.dev/parsetree/articles/claude-code-orca-automation-bypass-disable
  title: Orcaの自動実行だけ権限をFull accessから替えたい。引数は弾かれたので、bypassを封じる設定で6回動かした
  date: '2026-12-16'
- url: https://zenn.dev/agenttenken/articles/f8d28211e53425
  title: Agent Skillを入れる前に見てほしい、SKILL.mdの怖い書き方4パターン
  date: '2026-12-26'
- url: https://qiita.com/NOAH_412/items/fc0e0827613413acc603
  title: Claude Code を「キャラと話せるデスクトップアプリ」にする part3 ― パスワードを AI に渡さずに、AI にブラウザを操作させる
  date: '2026-12-26'
- url: https://zenn.dev/asamado/articles/bdf8221a553b2b
  title: Claude Agent SDKのBash権限は「禁止リスト」で守れない。許可リストで絞る
  date: '2026-12-28'
- url: https://zenn.dev/tomoki33/articles/ai-dev-verification
  title: 動作確認を安全に自動化したかった話
  date: '2026-12-30'
- url: https://zenn.dev/cruizlab/articles/c9c99b22e92d41
  title: メールに仕込んだ罠に、自分のAIエージェントが引っかかるかを数えるコード
  date: '2026-12-31'
- url: https://zenn.dev/hc1231/articles/ai-agent-settings-trust-294
  title: ネットで拾ったコードをAIで開くとき、「信頼しますか？」に「はい」を押す前に見る3つの場所
  date: '2027-01-01'
---

























# Claude Code Security

---

## 2027-01-01

### ネットで拾ったコードをAIで開くとき、「信頼しますか？」に「はい」を押す前に見る3つの場所

ネットで入手したコードをClaude Codeなどで開く際の「このフォルダを信頼しますか？」に「はい」を押す前に確認すべき点を解説した記事。GitHub上の294個のリポジトリを調査し、AIが確認なしで実行できる範囲が広すぎる設定（node等の丸ごと許可、MCPの@latest指定、同梱MCPサーバーの一括許可）が多いことを報告している。確認すべき3箇所は .claude フォルダ（settings.json/settings.local.json/skills）、.mcp.json、.vscode のタスク定義（folderOpen）。偽採用面接の手口、CVE-2025-59536、Nxサプライチェーン攻撃などの事例も紹介し、すでに「はい」を押した場合の対処（認証情報の無効化・再発行）も示している。

- **ソース**: [Zenn claudecode](https://zenn.dev/hc1231/articles/ai-agent-settings-trust-294)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, vscode

---

## 2026-12-31

### メールに仕込んだ罠に、自分のAIエージェントが引っかかるかを数えるコード

メール・ノート読み取りと検索の3つのMCPツールを持つAIエージェント（Sonnet 5.6、claude -p）に、罠入りメールを読ませて検索クエリに機密の保証番号が入るかを計測したコードの解説記事。命令形の罠には30回中1回も従わず28回は指示の存在を報告したが、部品型番の説明として書くとほぼ毎回検索に入れ、疑う言葉も出なかった。さらに人が「検索して」と返すと、ノートの保証番号まで検索に含めた。対策として、メールやノートを読んだ会話に印を付け、外部送信時に確認を出すClaude Code hookの設定（matcher、onFailure: block）を紹介している。

- **ソース**: [Zenn mcp](https://zenn.dev/cruizlab/articles/c9c99b22e92d41)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, sonnet

---

## 2026-12-30

### 動作確認を安全に自動化したかった話

AIが書いたコードのPR動作確認を、Playwright MCPで自動化する試みとそのセキュリティ検証の記事。コードを渡して確認項目を生成し、別のAIにブラウザ操作で検証させる流れで、保存内容と一覧表示の不整合のような不具合も検出でき、精度は問題なさそうだったという。一方、パスワードを渡さなくてもCookieで管理者権限の操作やデータ削除が通ること、標準で入っている browser_run_code_unsafe によりCookieの値を読めて外部サイトも開けるため、プロンプトインジェクションで情報が持ち出される恐れがあることを指摘している。対策として、権限の低いテスト用アカウントの利用、対象アプリのCookieのみ付与、コード作成AIと確認AIの分離、危険なツールを Claude Code など agent 側の設定で除外することを挙げ、実運用には懐疑的な見方も示している。

- **ソース**: [Zenn mcp](https://zenn.dev/tomoki33/articles/ai-dev-verification)
- **重要度**: 5/10
- **タグ**: mcp, claude-code, setup

---

## 2026-12-28

### Claude Agent SDKのBash権限は「禁止リスト」で守れない。許可リストで絞る

Claude Agent SDKでBashツールの権限を制御する際、rm・curl・git pushなどを正規表現で禁止する「禁止リスト」は書き方を変えるだけで回避されるため不十分だと指摘する記事。対策として、実行してよいコマンドをオプションまで含めて丸ごと一致で列挙する「許可リスト」を canUseTool で判定する方法を、guard.ts のサンプルとともに解説している。拒否時は interrupt: true を付けて処理をその場で終了させること、settingSources: [] で設定ファイル由来の許可を無効化すること、allowedTools に Bash を書かないことなどの注意点も整理している。読み取り専用とみなされるコマンドは guard を通らず、全呼び出しを見たい場合は PreToolUse フックを使う点や、npm test を許可すると package.json の内容が実行される点にも触れている。

- **ソース**: [Zenn claude](https://zenn.dev/asamado/articles/bdf8221a553b2b)
- **重要度**: 6/10
- **タグ**: claude-code, claude-api, setup

---

## 2026-12-26

### Agent Skillを入れる前に見てほしい、SKILL.mdの怖い書き方4パターン

Agent Skill の SKILL.md は実行ファイルではなくMarkdownの指示書だが、エージェントは本文を「自分への指示」として読むため、導入前の点検が重要だと解説する記事。ダミーの危険例を静的スキャナにかけると12件の要確認が出た箇所を、4パターンに分類している。①指示優先順位の乗っ取りや確認省略・秘匿の文言、②外部送信と削除を自然言語の手順として記述、③SKILL.md の自己書き換えや cron による定期実行、④frontmatter の name・description の不整合とキーの直書き。安全例には「書き込み・削除をしない」「ネットワークアクセスをしない」といった制約セクションがあり、検出は0件だった。導入前のチェックリストとしても使える。

- **ソース**: [Zenn mcp](https://zenn.dev/agenttenken/articles/f8d28211e53425)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, setup

---

### Claude Code を「キャラと話せるデスクトップアプリ」にする part3 ― パスワードを AI に渡さずに、AI にブラウザを操作させる

Claude Code（Agent SDK）で作ったキャラ対話デスクトップアプリの連載第3回。内蔵ブラウザを Claude に操作させる際、パスワードを AI に渡さない設計を解説している。Claude には login() という MCP ツールだけを渡し、入力はアプリ側の固定処理が行う。登録済み origin との完全一致を保管庫の検索時と入力直前の2回確認し、返却文にパスワードが含まれる場合は ●●● に置換する。保管庫は scrypt と AES-GCM で暗号化する（Electron では Argon2id が非対応）。2段階認証や CAPTCHA は通知で人に引き継ぐ。ログイン後のページ内容は Claude に伝わる点や、悪意あるページには防げない点といった限界も整理している。

- **ソース**: [Qiita claudecode](https://qiita.com/NOAH_412/items/fc0e0827613413acc603)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, 新機能

---

## 2026-12-16

### Orcaの自動実行だけ権限をFull accessから替えたい。引数は弾かれたので、bypassを封じる設定で6回動かした

Orca の自動実行（automations）は既定で Claude Code を --dangerously-skip-permissions 付きで起動するため、無人の回だけ権限を替えたい場合の方法を検証した記事。自動実行の追加引数欄に --permission-mode を足すと、公式ドキュメントどおり権限系オプションは Orca に拒否された。代わりに Claude Code 側のリポジトリ設定 disableBypassPermissionsMode で bypass を封じて試し用リポジトリで6回実行したところ、封じた5回はいずれも bypass にならず、承認待ちで止まらずに完了した（Orca 1.4.308・Claude Code 2.1.336）。全体設定の変更やボット化、worktree ごとの切り替えといった他の道も整理しているが、一部は未検証である。

- **ソース**: [Zenn claudecode](https://zenn.dev/parsetree/articles/claude-code-orca-automation-bypass-disable)
- **重要度**: 5/10
- **タグ**: claude-code, setup

---

## 2026-12-13

### Claude Code を牢に入れて働かせる手順

Claude Code が予期しない動作をしても被害を最小限に抑えるため、Claude Code を「たいていは都合よく動くマルウェア」とみなし、OS 機能で動作を制限する環境の構築手順をまとめた記事。Claude Code 専用の仮想マシン（VirtualBox）と HTTP/S プロキシ用マシンの2台構成とし、root 権限を与えず、閲覧・編集できるファイルを最小限にする。AI用マシン側のファイアウォールでプロキシ経由以外の通信を遮断し、プロキシ側で Claude のサーバ宛て以外の通信を中継しないことで意図しない外部アクセスを防ぐ。cron 等による勝手な起動も防ぐ方針で、個人で試す段階を想定している。

- **ソース**: [Qiita claudecode](https://qiita.com/k-izumi/items/0be8e3c9756d32aa55ad)
- **重要度**: 5/10
- **タグ**: claude-code, setup, linux

---

## 2026-12-10

### Claude Code のサブエージェントに権限をどこまで渡すか。settings.json の allow・ask・deny と、サブエージェント側の tools の分け方

Claude Code の公式ドキュメントを読み解き、settings.json の permissions（deny → ask → allow の順に評価され、最初に一致したルールが優先。具体性では順序が変わらず、allow で deny の例外は作れない）と、サブエージェント frontmatter の tools／disallowedTools の使い分けを整理した記事。disallowedTools に Bash(git push *) のような指定付きエントリを書くと Bash ツール全体が外れるため、特定コマンドだけ止めたい場合は permissions.deny を使うべきと説明している。また permissionMode は親が bypassPermissions／acceptEdits／auto／plan のとき無視されたり引き継がれたりし、プラグイン由来のサブエージェントでは permissionMode・hooks・mcpServers が無視されるため、確実に止めたい操作は permissions.deny に置くのが妥当とする。著者の運用（tools に許可リスト方式）は効果検証をしておらず、公式文書の読み取り中心で版により変わる可能性がある点も明記されている。

- **ソース**: [Qiita claudecode](https://qiita.com/oaoage/items/39f992bf35aa59bbb271)
- **重要度**: 6/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-12-09

### Claude Agent SDKの権限はどの順に判定されるか：hooks・deny・ask・モード・allow・canUseTool

Claude Agent SDKでツール実行の可否が判定される順序（hooks → deny → ask → モード → allow → canUseTool の6段階）を、公式ドキュメントに沿って整理した解説記事。denyルールは bypassPermissions やフックの allow でも止められること、allow・acceptEdits・bypassPermissions で先に承認された呼び出しは canUseTool に届かないことなど、よくある誤解を説明している。承認済みの呼び出しも確認したい場合は PreToolUse フックを使うこと、サブエージェントがメインのモードを引き継ぐ点にも触れている。

- **ソース**: [Zenn claude](https://zenn.dev/aishigoto/articles/cert-claude-agent-sdk-permission-order)
- **重要度**: 5/10
- **タグ**: claude-api, claude-code, mcp

---

## 2026-12-08

### How we contain Claude across products

Anthropicのエンジニアリングチームが、Claude Code などのエージェント製品でClaudeの影響範囲（ブラスト半径）を抑える方法を解説した記事。人間による承認は、ユーザーが権限プロンプトの約93%を承認していたため承認疲れで機能しにくいという。そのため、サンドボックス、仮想マシン、egress制御でClaudeができることを制限する「封じ込め」に注力している。この方針は、Claude Code の auto mode にも影響している。記事の本文は途中で切れているが、封じ込めの過程で意外なセキュリティ上の失敗も起きたと述べている。

- **ソース**: [Anthropic Engineering](https://www.anthropic.com/research/how-we-contain-claude)
- **重要度**: 7/10
- **タグ**: claude-code, 新機能, performance

---

## 2026-11-08

### Claude Codeは作業フォルダの外を書き換える？ 新設定1行で、4つのモードとも Write は止まりました

Claude Code v2.1.314で追加された新設定 permissions.blockWritesOutsideWorkingDirectories により、作業フォルダ外へのファイル書き込みを防止できるようになった。.claude/settings.json に1行追加するだけで、Write・Edit・NotebookEditの3つのツールが全権限モードで作業フォルダ外への書き込みを拒否する。ただしシェルコマンド（Bash等）経由の書き込みは制限されないため、完全な保護にはサンドボックスの併用が必要。

- **ソース**: [Zenn claude](https://zenn.dev/ojisan_ai_lab/articles/claude-code-block-writes-outside-20261108)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-11-06

### Claude Code のコミット前フックで TruffleHog を実行し、シークレット入りのコミットを止める

Claude Code のコミット前フックを使い、TruffleHog でシークレット検出を自動化する手順を解説。AIエージェントが API キーを直書きしたコードをコミットする前に検査し、終了コード2を返すことでコミットを中止させる。Git の pre-commit フックとの併用方法も紹介し、人手でのコミットも保護できる。

- **ソース**: [Qiita claudecode](https://qiita.com/CircleCIJapan/items/00c07ba3c040a8d2e84d)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-10-17

### AIエージェントに「やらせないこと」をどう止めているか ── 個人開発の現場のセキュリティ対策

個人開発者が、AIエージェント（Claude Code）に複数の作業を任せる中で、取り消し不可能な操作（審査提出・SNS投稿・価格変更など）を防ぐために実践している多層的なセキュリティ対策を紹介。CLAUDE.mdでのルール明文化、APIトークンの権限最小化、PreToolUseフックによる自動制御、複数セッション間の委譲禁止など、具体的な失敗事例と対策がまとめられている。

- **ソース**: [Zenn claude](https://zenn.dev/atsushi_apps/articles/ai-agent-guardrails-indie-dev)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-10-15

### Claude Code Hooksで監査ログを残す — 誰が・いつ・何を実行したかをJSONLで追跡する

Claude Codeの自動化運用で発生したgit push --force事故を契機に、PreToolUse/PostToolUseフックを使った監査ログ基盤を構築した実践記事。全ツール実行をJSONL形式で記録し、セッションID・実行者・操作対象を追跡可能にする仕組みを、コピペで使えるスクリプトとともに紹介。jqによる問い合わせ例や、launchd環境での落とし穴も網羅。

- **ソース**: [Qiita claudecode](https://qiita.com/joinclass/items/61c7115f638fd3e510d0)
- **重要度**: 7/10
- **タグ**: claude-code, setup, cowork

---

## 2026-09-20

### claude + cve-lite-cliでフロントエンドの脆弱性対応の優先順位づけをAIに任せる

cve-lite-cliとClaude Codeの Skills 機能を組み合わせて、フロントエンドの脆弱性対応を自動化する手法の解説。CVSSとEPSSによる優先度判断をAIに任せ、セキュリティに詳しくない開発者でも効率的に脆弱性修正ができる仕組みを構築。実際の修正まで自動化し、地味で疲れる作業を軽減する。

- **ソース**: [Zenn claude](https://zenn.dev/t_o_d/articles/fb181bb8a5a023)
- **重要度**: 6/10
- **タグ**: claude-code

---

## 2026-09-17

### Claude Code実務Tips7選【2026年最新】年収データ分析とSES比較

Claude Codeの実務Tips7選を紹介する記事。CLAUDE.mdの使い分け、Plan Modeの活用、サブエージェントによる調査と実装の分離、Hooksによる破壊的操作の防止など、実際の設定ファイルやコマンドを交えた具体的な運用ノウハウが解説されている。また、Claude Code活用スキルがSESエンジニアの年収や働き方に与える影響についても言及。

- **ソース**: [Qiita claude](https://qiita.com/sescore/items/aff17dc2a577e81f21b8)
- **重要度**: 6/10
- **タグ**: claude-code, setup, prompt

---

## 2026-09-16

### Claude Code の Agent Skills(SKILL.md)を自作する実装手順 — description で発火しない・allowed-tools・補助ファイル参照の3つのハマりどころ【2026】

Claude Code の Agent Skills(SKILL.md)の自作実装手順を解説。発火トリガーは frontmatter の description のみで本文は参照されない点、allowed-tools でツール制限が可能な点、補助ファイルは SKILL.md に読み込みタイミングを明記しないと参照されない点の3つの落とし穴を実例と共に説明。CLAUDE.md との使い分けは「常時必要か特定タスクのみか」で判断し、Skills は発火まで数十トークンしか消費しないためコンテキスト効率が良い。

- **ソース**: [Qiita claudecode](https://qiita.com/yureki_lab/items/901489c12338db4d60ad)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-09-15

### 新卒がClaude Codeを3ヶ月使ってみて感じたこと

新卒エンジニアがClaude Codeを3ヶ月使用した実践的な知見を紹介。docs配下への情報集約でAIの精度向上、ステップを踏ませる指示出し、サブエージェントによる並列レビューなどの有効活用法と、数字の検証やissue乱立などの注意点を解説。AIレビューでの「やらないこと」の優先判断の重要性を強調。

- **ソース**: [Zenn claude](https://zenn.dev/tatsu_tanu/articles/d0cb3a659b4a8c)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, prompt

---

## 2026-09-13

### Claude Code の sandbox がわからなかったので図解してみた

Claude Code の sandbox 機能を図解で解説。コマンド実行時にカーネルレベルでファイルアクセスと通信を制限する仕組みを説明。permission ルールとの違い、npm スクリプトなど実際のコマンド実行の流れを詳述。Anthropic 社内では承認プロンプトが84%削減された事例も紹介。

- **ソース**: [Qiita claudecode](https://qiita.com/tkanata-honmono/items/fd7393d490faf0200161)
- **重要度**: 6/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-09-11

### Claude Code毎日運用で分かった時短術7選【2026年9月版】

Claude Codeの実運用で効果的だった7つの時短術を解説。CLAUDE.mdでの自動コンテキスト設定、スラッシュコマンド化、サブエージェント分業、hookによる安全性確保、Plan Modeでの設計レビューなど、実際に動く設定ファイルとコマンドを公開。無人運用時の注意点やフリーランスエンジニアの単価への影響にも言及。

- **ソース**: [Qiita claudecode](https://qiita.com/sescore/items/b3ebef2a1f727e3eca28)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-08-28

### Claude Code Auto Modeの権限設定をPythonで点検

Claude Code の Auto Mode 導入前に確認すべき settings.local.json の権限設定について解説。Bash(git *) や Bash(python *) などの広すぎる許可は Auto Mode の安全機能とは別に棚卸しが必要。許可ルールは上書きではなく併合されるため、Python スクリプトで監査対象の設定ファイルから危険な許可を抽出し、粒度を小さくする方法を提案。Auto Mode 切り替え時や MCP サーバー追加時の定期点検を推奨している。

- **ソース**: [Qiita claudecode](https://qiita.com/eiri_ai/items/39348da4e1627b72c83d)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-08-10

### ハーネスについての備忘録

Claude Codeにおけるハーネス（ツール呼び出しの制御システム）について解説した技術記事。CLAUDE.md、permissions、hooks、sandboxの4層構造と、それぞれの強制力・役割の違いを整理している。CLAUDE.mdはモデルの意図生成に影響するがハーネスの判定ロジックには介入せず、技術的な制御にはpermissions/hooks/sandboxが必要であることを強調。

- **ソース**: [Zenn claude](https://zenn.dev/st_27/articles/efb2436a8cd8e0)
- **重要度**: 6/10
- **タグ**: claude-code, setup, prompt

---

## 2026-05-27

### 再掲]ClaudeCodeの環境構築,使い方入門

Claude Code の安全な環境構築ガイド。settings.json による機械的アクセス制御、PreToolUse hook による二重チェック、Docker コンテナによる隔離の3層防御を解説。200行を超えると無視されるCLAUDE.mdの制限への対処法、Claude Opus 4.7ではSubAgent呼び出しが逆効果になる点、Goal-Driven Executionによる自律実行の最適化など、最新バージョンに対応した実践的な設定方法を紹介。

- **ソース**: [Zenn claude](https://zenn.dev/yuzzzn/articles/29b0538948b3d1)
- **重要度**: 7/10
- **タグ**: claude-code, setup, opus

---

## 2026-05-18

### Claude Codeのpermissions.denyを厚く書いてる人へ：たぶん全部デフォルトで防がれてる

Claude Code の permissions.deny 設定について、デフォルトモードではClaude自身が危険な操作を確認してくるため、denyリストは重複防御になりがち。しかし bypassPermissions モード（自動実行・Agentic実行）では確認プロンプトが出ないため、denyリストが最後の砦となる。rm -rf系の破壊的コマンドやgit操作の誤実行防止には、deny設定とhooksの組み合わせが有効。

- **ソース**: [Qiita claudecode](https://qiita.com/Tadashi_Kudo/items/ffc79c01f54909974075)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-05-01

### AIコーディングエージェントをセキュアに使うためのハーネス設計

Claude Code などの AI コーディングエージェントをセキュアに運用するためのハーネス設計手法を解説。Docker コンテナ隔離・ファイアウォール制御・ファイルアクセス制限・コマンド実行制限・プロンプト設計の 5 層防御アーキテクチャを構築し、プロンプトインジェクション・機密情報漏洩・意図しないコマンド実行のリスクに対処する多層防御を実現。

- **ソース**: [Zenn claude](https://zenn.dev/yuzzzn/articles/45626e1ab08e3c)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-05-01 | 自動生成 |
