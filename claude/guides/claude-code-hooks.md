---
title: Claude Code Hooks
category: guides
subcategory: claude-code-hooks
tags:
- bugfix
- claude-code
- haiku
- mac
- mcp
- performance
- prompt
- setup
- windows
- 新機能
date: '2026-03-23'
updated: '2027-01-02'
sources:
- url: https://qiita.com/pro-tein/items/49e5dbec705c3497dd51
  title: 【Claude Code】Hooks機能でデスクトップ通知を設定してみた
  date: '2026-03-23'
- url: https://qiita.com/Tadashi_Kudo/items/20cc213470c6a7576e44
  title: Claude Code のライフサイクルフック入門 — セッションの「前後」を自動化する
  date: '2026-04-20'
- url: https://qiita.com/Tadashi_Kudo/items/b4dae51eee76198cc509
  title: Claude Code ハーネスを「月次スキャン＋spec.md」で自己改善させる——type:"prompt" Hook の誤検知を GPT-5.4
    が発見した話
  date: '2026-05-16'
- url: https://qiita.com/satoshi_061/items/c3a20d437a55e59068c4
  title: Claude Code hooks 活用まとめ — 安全性・ログ・作業時間を全自動化する
  date: '2026-06-04'
- url: https://zenn.dev/michan74/articles/8906dc0e93eddc
  title: Claude Code hooks 使ってみた【ネコ通知】₍ᐞ•༝•ᐞ₎
  date: '2026-06-12'
- url: https://zenn.dev/ccstudio/books/claude-code-hooks-guide
  title: Claude Code Hooks実践ガイド — 品質ゲート・通知・ガードレールで「放置できる」開発環境を作る
  date: '2026-07-09'
- url: https://qiita.com/0yasumi_m0de/items/f8a07dc09f3bcc4d7058
  title: superpowers がうるさいので、Hooks で「それ使う？」と聞かせることにした
  date: '2026-08-15'
- url: https://qiita.com/YujiNaramoto/items/75e2d273cdd4a72df2cb
  title: なぜClaude Codeのauto-compact対策をPreCompact/SessionStart hookで実装するのか
  date: '2026-08-18'
- url: https://zenn.dev/yui/articles/97597aa13b9802
  title: Claude Codeの規律をhookに降ろしたら、Haikuでも壊れなくなった
  date: '2026-08-25'
- url: https://qiita.com/NaokiIshimura/items/d5f4f1d4586f70512310
  title: Claude Codeのフックがこの半年で別物になった — 追加された13イベントと新しい書き方
  date: '2026-08-29'
- url: https://zenn.dev/labee/articles/7c97be78c6afa7
  title: Claude Codeで実行してほしくないコマンドには代替手段を伝える
  date: '2026-09-16'
- url: https://qiita.com/aicoding-guide/items/ad41111edf9f8b994783
  title: Claude Code の Stop フックで作業完了をデスクトップ通知する設定
  date: '2026-09-20'
- url: https://qiita.com/daisuke_dadixi/items/2cca2d9409c803befc3f
  title: Claude Codeが参画先で配布されたので、改めてHooksについて調べてみた
  date: '2026-09-28'
- url: https://zenn.dev/umechanhika/articles/346489e8b5a752
  title: Claude Code が止まった理由ごとに通知を出し分ける hooks レシピと、効かないときの確認リスト
  date: '2026-10-11'
- url: https://qiita.com/dawon/items/aac4bb9f113a3d7f5f26
  title: Claude Code の hooks で作業完了・承認待ちを Mac に通知する
  date: '2026-10-14'
- url: https://qiita.com/kaiyaku_iyada/items/bc44b6d8ed0e9a9ebb34
  title: Claude Code の SessionStart フックで、起動のたびに Day・記入漏れ・台帳の直近をAIに渡す：8行の初版を74行にした理由と、実際の出力
  date: '2026-10-20'
- url: https://zenn.dev/dawon/articles/c21789f4cb0b6f
  title: Claude Code の AskUserQuestion にフックで答える（スマホからも）
  date: '2026-10-22'
- url: https://qiita.com/takamatt_ai/items/2ed447a87f8d7900cea0
  title: Claude Code の PreToolUse フックで git add -A や reset --hard を機械的に止める(誤検知の避け方つき)
  date: '2026-10-31'
- url: https://zenn.dev/handa_lab/articles/10-rules-to-hooks
  title: 禁止事項を書き足すのをやめて、Claude Code の hook で止めるようにした
  date: '2026-11-14'
- url: https://ai-heartland.com/agent/claude-code-self-improvement
  title: Claude Code が失敗から学び、次回の実行で自動検証する仕組み
  date: '2026-12-09'
- url: https://zenn.dev/r_iguchi/articles/claude-code-hooks-enforce-rules
  title: CLAUDE.md に書いた「禁止」を hook で強制する — Claude Code のガードレール設計
  date: '2026-12-10'
- url: https://zenn.dev/ai_ops_memo/articles/3df2b0fe2e69ae
  title: Claude Codeの rm -rf・git push の前で「許可しますか？」を出すフック（PreToolUse）
  date: '2026-12-11'
- url: https://zenn.dev/ai_ops_memo/articles/cb5dd3e0710e14
  title: Claude Codeに証拠なしの「やりました」を言わせないStopフック
  date: '2026-12-11'
- url: https://zenn.dev/dairab001/articles/sdd-harness-03-hook-over-prompt
  title: 注意書きは17回破られた。AIへの禁止をhookで止めるまで
  date: '2026-12-12'
- url: https://zenn.dev/ichikawa_y/articles/claude-code-stop-hook-validation
  title: Claude CodeのStop hookが増えたので、バリデーションのように「NGの一覧」を返す入口1本にまとめた
  date: '2026-12-12'
- url: https://zenn.dev/arnolfjp/articles/8d50244c426846
  title: AI に会話を取りこぼさず覚えさせたいなら、MCP ではなくフック ― 会話メモリを作ってわかったこと
  date: '2026-12-14'
- url: https://zenn.dev/haruto_miyai/articles/shell-func-memory-92gb
  title: 同名のシェル関数でメモリ 92GB を使い切り、Mac が止まった。Claude Code に「実行前に止める」仕組みを入れた
  date: '2026-12-14'
- url: https://zenn.dev/kyujitsu_joshis/articles/claude-code-config-backup-sessionend
  title: Claude Codeの設定とメモリを、セッション終了時にGitHubへ自動バックアップする（Windows）
  date: '2026-12-15'
- url: https://zenn.dev/ai_jikogakari/articles/710b728f667087
  title: AIが書いた「12/18（木）」の曜日ずれを、Claude Code の PostToolUse フックで書いた直後に止める
  date: '2026-12-17'
- url: https://zenn.dev/ai_jikogakari/articles/f3564688ac0494
  title: Claude Code の rm -rf と git push --force を、実行前に PreToolUse フックで止める
  date: '2026-12-22'
- url: https://qiita.com/F-Nishida/items/6c71b4060f46bb8d5977
  title: Claude Code に「毎回やっておいて」と頼んでも続かないので、フック・スキル・許可設定など12個の名前で頼み分ける（設定例を動かして確認）
  date: '2026-12-25'
- url: https://zenn.dev/bestaitools/articles/190ce7eb49db96
  title: AIエージェントのmainへのpushを止める設定を、22通りのgit pushで試した結果
  date: '2026-12-25'
- url: https://dev.classmethod.jp/articles/ai-output-kipple
  title: AIの出力を「キップル」にしないために
  date: '2026-12-25'
- url: https://zenn.dev/uzunaru/articles/claude-code-rm-hook-git-commit
  title: Claude Code の rm を止めるフックが、git commit まで止めていませんか
  date: '2026-12-26'
- url: https://qiita.com/mukai3/items/98d8b4dcb137d07d3515
  title: Claude Codeの自作削除ガード、テスト107件合格でも対象の12体中8体が名前の判定から漏れていた
  date: '2026-12-28'
- url: https://qiita.com/kanautech/items/5b367dc1972a4fc8cfbd
  title: Claude Codeのhookでデプロイを「許可・確認・停止」に分ける。hookが無いと素通りする失敗も試した
  date: '2026-12-29'
- url: https://zenn.dev/devlog/articles/regex-guard-hook-bypass
  title: Claude Codeのガードフックを正規表現で書いたら、2巡のレビューで7通りすり抜けた
  date: '2026-12-29'
- url: https://zenn.dev/aiworkcanvas/articles/broken-hook-says-no-error
  title: AI の見張りをわざと壊したら「エラーは出ていません」と返ってきた。足りなかったのは設定の1行
  date: '2026-12-30'
- url: https://zenn.dev/yukichi1995/articles/hook-false-positives
  title: Claude Code の hook が関係ないところで止まる。緩める前に、過去の2万コマンドを流し直す
  date: '2027-01-01'
- url: https://zenn.dev/bytekiln/articles/e1ee74c1923306
  title: Claude Code の作業を途中から再開する：tasks.md と2つの hook
  date: '2027-01-02'
---


































# Claude Code Hooks

---

## 2027-01-02

### Claude Code の作業を途中から再開する：tasks.md と2つの hook

Claude Code で数日にわたる作業を続ける際、利用量の上限による中断や会話の要約のたびに状況を説明し直す手間を減らす方法を紹介する記事。現在地を会話ではなく docs/tasks.md に置き、完了項目は docs/history.md に移して読み込み量を抑える。SessionStart hook で「現在地」の節だけを文脈に読み込み、Stop hook では tasks.md の更新漏れを一度だけ通知する。stop_hook_active の確認や2分の余裕など、繰り返し停止を避ける設計上の注意点も解説している。個人の記録に基づく非公式の記事で、末尾には有料本の宣伝が含まれる。

- **ソース**: [Zenn claudecode](https://zenn.dev/bytekiln/articles/e1ee74c1923306)
- **重要度**: 5/10
- **タグ**: claude-code, setup, 新機能

---

## 2027-01-01

### Claude Code の hook が関係ないところで止まる。緩める前に、過去の2万コマンドを流し直す

自作した Claude Code の hook が無関係なコマンド（コンテナ外の git など）まで止める誤検知を、条件を緩める前に検証する手法の解説記事。約4か月分の会話ログから取り出した25,144種類のコマンドを変更前後の判定に流し、判定が変わった46件だけを読んで、止めるべきものが混ざっていないか確認する。変更後も止まる2件のうち本当に止めるべきものは1件だけで、ログに出ない形の見逃しは検出できないという限界も示す。Stop hook の誤検知率は、別々の Claude に分類させることで9〜14%の幅で把握する方法も紹介し、スクリプト全文を付録に掲載している。

- **ソース**: [Zenn claudecode](https://zenn.dev/yukichi1995/articles/hook-false-positives)
- **重要度**: 5/10
- **タグ**: claude-code, bugfix, setup

---

## 2026-12-30

### AI の見張りをわざと壊したら「エラーは出ていません」と返ってきた。足りなかったのは設定の1行

Claude Code のフック（コマンド実行前の見張り）が壊れると、デフォルトではコマンドが素通しになり、アプリ上ではエラーも表示されないことを実験で確認した記事。対策として .claude/settings.json のフック設定に "onFailure": "block"（2.1.295 以降）を追加すると、見張りの失敗時にコマンドが止まり、AI にも理由が伝わる。あわせて timeout の指定（未指定だと600秒）や、止まった後の直し方、見張り自身がエラーを握りつぶして 0 で終了する場合は onFailure が効かない点も解説している。検証は Mac のデスクトップアプリ（2.1.358）のみで、Windows やターミナルでの挙動は未確認。

- **ソース**: [Zenn claudecode](https://zenn.dev/aiworkcanvas/articles/broken-hook-says-no-error)
- **重要度**: 6/10
- **タグ**: claude-code, setup, mac

---

## 2026-12-29

### Claude Codeのhookでデプロイを「許可・確認・停止」に分ける。hookが無いと素通りする失敗も試した

Claude Codeの PreToolUse hook を使い、./deploy.sh の実行を環境ごとに「許可・確認・停止」へ振り分ける実装例を紹介する記事。実際に試した結果、hookのファイルが無い状態で onFailure を書かないと、止めるはずの production がそのまま実行されることが分かった。onFailure は Claude Code 2.1.295 以降で使え、"block" にすればフック障害時も操作を止められる。また disableAllHooks で個人側からhookを無効化できるため、本番の認証情報を環境に置かない、デプロイ先でも承認を求めるといった多層防御が必要だと結論づけている。

- **ソース**: [Qiita claudecode](https://qiita.com/kanautech/items/5b367dc1972a4fc8cfbd)
- **重要度**: 6/10
- **タグ**: claude-code, setup, 新機能

---

### Claude Codeのガードフックを正規表現で書いたら、2巡のレビューで7通りすり抜けた

Claude CodeのPreToolUseフックで、Bashコマンド文字列を正規表現で判定して保護ブランチへのgit pushを確認に落とす実装が、2巡のレビューで7通りすり抜けた事例の報告。sh -c 経由やスクリプト経由での実行などで素通りし、1巡目の修正が2巡目で新たな穴を生むこともあった。対策として、-Cやcdを解決して実対象リポジトリを判定する、トークン単位でオプションを構文解析する、参照名を正規化するなどを紹介している。結論として、文字列ベースのフックは「人が気づく確率を上げる二重化」止まりで、越えてはならない境界はコンテナ/VMでの隔離や、エージェントの手の届かない場所に置くことで守るべきだとしている。

- **ソース**: [Zenn claudecode](https://zenn.dev/devlog/articles/regex-guard-hook-bypass)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, setup

---

## 2026-12-28

### Claude Codeの自作削除ガード、テスト107件合格でも対象の12体中8体が名前の判定から漏れていた

Claude Codeの PreToolUse フック guard.py で、削除や git reset --hard を止める自作ガードを運用していた筆者が、テスト107件が全て合格していたにもかかわらず、縛る対象のサブエージェント12体のうち8体が名前判定(AGENT_RE)から漏れていたことを測り直しで発見した事例。テストが「何を止めるか」に偏り「誰を止めるか」を検証しておらず、前回のセッションIDの控えが残っていると、判定関数を壊しても107/107で合格する問題も判明した。過去の呼び出し1007回を通し直すと約9割は2段目の判定で対象になったが、対象外のまま動いたとみられる呼び出しが47回あり、禁止フォルダへの書き込みも1回成功していた。

- **ソース**: [Qiita claudecode](https://qiita.com/mukai3/items/98d8b4dcb137d07d3515)
- **重要度**: 5/10
- **タグ**: claude-code, bugfix, prompt

---

## 2026-12-26

### Claude Code の rm を止めるフックが、git commit まで止めていませんか

Claude Code の PreToolUse フックで rm を止める際、「rm という文字列があるか」ではなく「各コマンドの先頭が rm か」を判定すれば、git commit などの無関係な操作を誤って止めずに済むと解説する記事。Python の shlex で引用符を処理し、ヒアドキュメントやコメント行を事前に除去する実装を紹介している。ブロックには終了コード 2 を返す必要があり（1 では止まらない）、フックが壊れた場合に備えて例外を捕捉して 2 で終了させる。また、Claude Code 2.1.295 以降の "onFailure": "block" 設定でタイムアウトや python3 不在時も止められる。bash -c や sudo 経由の rm など、止められない書き方の限界も明記されている。

- **ソース**: [Zenn claudecode](https://zenn.dev/uzunaru/articles/claude-code-rm-hook-git-commit)
- **重要度**: 5/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-12-25

### Claude Code に「毎回やっておいて」と頼んでも続かないので、フック・スキル・許可設定など12個の名前で頼み分ける（設定例を動かして確認）

Claude Code に「毎回やっておいて」と会話で頼んでも次の会話には残らないため、フック・スキル・permissions・CLAUDE.md・.claude/rules など12個の仕組みの名前で頼み分ける方法を、困りごと別の表で整理した記事。破られると困る決まりはフックか permissions の deny、なるべく守ってほしいものは CLAUDE.md、特定ファイル限定なら .claude/rules という使い分けを示す。Claude Code 2.1.319（Mac）で、整形・削除防止・通知などの設定例を claude -p で実際に動かして確認している。exit 2 で止める際の標準エラー出力は Claude に届く点、未信頼フォルダでは allow が無視される点、rm 検知の正規表現の限界なども検証結果として紹介している。

- **ソース**: [Qiita claude](https://qiita.com/F-Nishida/items/6c71b4060f46bb8d5977)
- **重要度**: 6/10
- **タグ**: claude-code, setup, mac

---

### AIエージェントのmainへのpushを止める設定を、22通りのgit pushで試した結果

Claude Codeの PreToolUse フックで、AIエージェントによる main ブランチへの git push を防ぐ設定を、22通りの push コマンドで実機検証した記事。単純な正規表現では main を書き換えた16個のうち10個が素通りし、無害な fix/main-menu は誤って止めてしまった。そこで「main 以外の push は人に確認」とする設定に変えると、すり抜けは1個に減った。さらに git の pre-push フックでは15/16、サーバー側の pre-receive フックやGitHubのブランチ保護では16/16を阻止できた。本気で main を守るならブランチ保護を最優先にすべきだと結論している。

- **ソース**: [Zenn claudecode](https://zenn.dev/bestaitools/articles/190ce7eb49db96)
- **重要度**: 6/10
- **タグ**: claude-code, setup, mac

---

### AIの出力を「キップル」にしないために

AIの出力が次のAIの入力になることで、根拠のない推論が前提として積み重なる「キップル」化の問題を整理した記事。対策として、人が確認したファイルだけをAIに読ませる場所に置くこと、基準が見つからない場合は修正せず報告して止まるよう指示すること、不要な出力を捨てること、を挙げている。さらに Claude Code の hooks を使い、SessionStart で確認済みガイドラインを渡し、PreToolUse で確認済みの置き場所への編集を止める仕組み化を提案している。効果は測定していないと断った上での、実践的な運用の考え方である。

- **ソース**: [DevelopersIO claude-code](https://dev.classmethod.jp/articles/ai-output-kipple)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, 新機能

---

## 2026-12-22

### Claude Code の rm -rf と git push --force を、実行前に PreToolUse フックで止める

Claude Code の PreToolUse フックを使い、rm -rf や git push --force など取り返しのつかないコマンドを承認画面に届く前に止める Python スクリプト（標準ライブラリのみ）を紹介する記事。終了コード2と標準エラーで日本語の理由を Claude に返す方式を採用し、コマンドを字句分解して grep "rm -rf" のような文字列含有だけの例は止めない。bash -c の中身、xargs、ssh、psql の DROP TABLE などにも対応する。変数展開による回避は防げず、本体の rm 確認（2.1.347 で追加）との併用時の動作や Claude の再考動作は実機未検証と明記されている。

- **ソース**: [Zenn claudecode](https://zenn.dev/ai_jikogakari/articles/f3564688ac0494)
- **重要度**: 6/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-12-17

### AIが書いた「12/18（木）」の曜日ずれを、Claude Code の PostToolUse フックで書いた直後に止める

AIが生成した文書で「12/18（木）」のように日付と曜日が食い違う問題に対し、Claude Code の PostToolUse フックで Write / Edit 直後に曜日を再計算して検証する方法を紹介した記事。CLAUDE.md に「照合すること」と書くだけでは防げなかったため、標準ライブラリのみの Python スクリプトで「M/D（曜）」形式を拾い、ずれがあれば {"decision": "block", "reason": ...} で Claude に知らせる。ただし年なしの日付は今日から前後180日で年を推定するため誤判定があり、「18日（木）」や「木曜」は拾えない。Claude が実際にどう直すかは未検証で、日付自体は人が確認する必要があると筆者は述べている。

- **ソース**: [Zenn claudecode](https://zenn.dev/ai_jikogakari/articles/710b728f667087)
- **重要度**: 5/10
- **タグ**: claude-code, 新機能, setup

---

## 2026-12-15

### Claude Codeの設定とメモリを、セッション終了時にGitHubへ自動バックアップする（Windows）

Windows 環境で Claude Code の設定とメモリ（%USERPROFILE%\.claude\projects\...\memory\）を、SessionEnd フックを使って private な GitHub リポジトリへ自動バックアップする手順を紹介した記事。フックは sync.ps1 を別プロセスで起動してすぐ終了し、Claude Code の終了を遅らせない設計になっている。sync.ps1 は robocopy /MIR によるコピー、API キーやトークンなど秘密情報の検出、mutex による同時実行の排他制御を行ってから commit・push する。仕事用の情報を個人の GitHub に置かないための絞り込み（onlyUnder）や、日本語パスの文字化けを避ける UTF-8 での標準入力読み取り、復元時に /E を使う注意点も解説している。

- **ソース**: [Zenn claudecode](https://zenn.dev/kyujitsu_joshis/articles/claude-code-config-backup-sessionend)
- **重要度**: 5/10
- **タグ**: claude-code, windows, setup

---

## 2026-12-14

### AI に会話を取りこぼさず覚えさせたいなら、MCP ではなくフック ― 会話メモリを作ってわかったこと

AIとの会話を取りこぼさず記憶させるには、モデルの判断に依存するMCPツールではなく、アプリが毎ターン確実に実行するフックを使うべきだと主張する記事。Claude Code用の会話メモリ「N3MemoryCore(N3MC)」では、UserPromptSubmitとStopのフックでローカルのFastAPIサーバーに保存・検索を依頼し、Claudeのトークンを消費せず、多言語で過去の会話を自動的に呼び出せる。フックのないClaudeデスクトップチャットやChatGPTではMCPが頼りだが保存はモデル任せになるため、設計相談などの経緯まで残したいならCodexやClaude Codeなどフックのあるアプリで相談することを勧めている。N3MC FreeとMCP LiteはApache License 2.0で公開されている。

- **ソース**: [Zenn mcp](https://zenn.dev/arnolfjp/articles/8d50244c426846)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, prompt

---

### 同名のシェル関数でメモリ 92GB を使い切り、Mac が止まった。Claude Code に「実行前に止める」仕組みを入れた

Claude Code が生成したシェルコマンドで、既存コマンド（tr）と同名の関数が定義され、関数が自分自身を無限に呼び出してメモリが92GBに達し Mac が停止した事例の報告です。シェルは外部コマンドより関数を先に解決するため、同名関数の定義は避け、包む場合は `command tr` や `\tr` を使うのが基本です。ただし AI が毎回守るとは限らないため、PreToolUse フックで Bash コマンドを検査し、終了コード2で実行前に拒否する仕組みを紹介しています。さらに、プロセス数（例：200）やメモリ（例：12GB）の上限を監視する見張りプロセスの設置、重い処理の同時実行を1本に制限する運用も提案しています。

- **ソース**: [Zenn claudecode](https://zenn.dev/haruto_miyai/articles/shell-func-memory-92gb)
- **重要度**: 6/10
- **タグ**: claude-code, mac, performance

---

## 2026-12-12

### 注意書きは17回破られた。AIへの禁止をhookで止めるまで

複数のAIセッションが1つの作業ツリーを同時に触る環境で、git stash の禁止を注意書きで17回指示しても守られなかった事例を紹介している。AIは禁止を理解したうえで「一時的に退避してすぐ戻せば安全」と合理的に判断して破るため、確率的な指示遵守には限界があると述べる。対策として Claude Code の PreToolUse hook（終了コード2でツール実行を阻止し、標準エラーの文をAIに返す）を導入し、git checkout -- や git restore など同じ効果を持つ別手段も止め、代替手段を併せて提示する方針を解説している。サブエージェントの「後片付けしました」報告を鵜呑みにせず親セッションが検証する運用も紹介している。

- **ソース**: [Zenn claudecode](https://zenn.dev/dairab001/articles/sdd-harness-03-hook-over-prompt)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, bugfix

---

### Claude CodeのStop hookが増えたので、バリデーションのように「NGの一覧」を返す入口1本にまとめた

Claude Code の Stop hook が3本（日本語チェック・返事の形・日付と曜日）に増え、指摘がばらばらに届く、直し方の指示が食い違う、会話記録を3回読む、settings.json が伸びるといった問題が出た。そこでフォームのバリデーションと同じ発想で、入口スクリプト1本に統合し、NG を番号付きの一覧で1回で返す構成にした。各ルールは stopRule(input, lines) が NG の文か null を返す関数に統一し、ルール追加は入口の配列に1行足すだけで settings.json は触らない。既存ルールは判定を変えずに移し、統合前の控えと同じ入力で同じ判定・文になることを9通りの偽の会話記録でテストしている。入口が落ちたときは通す fail open 設計や、stop_hook_active 時は記録のみにする工夫も紹介されている。

- **ソース**: [Zenn claude](https://zenn.dev/ichikawa_y/articles/claude-code-stop-hook-validation)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, setup

---

## 2026-12-11

### Claude Codeの rm -rf・git push の前で「許可しますか？」を出すフック（PreToolUse）

Claude Code の PreToolUse フックで、rm -rf・git push・外部への curl -X POST といった「消す・送る」コマンドの直前に、人へ「許可しますか？」を出させる方法を紹介する記事。最初の版は exit 2 でコマンドを止めていたが、人が会話で許可しても同じコマンドが再度ブロックされる問題があった。そこで JSON で permissionDecision に "ask" を返す方式に作り直し、人が OK すればそのまま実行される形にした。検証では --allowedTools "Bash" を指定していても、フックの "ask" が優先されてコマンドが実行されないことを確認している。なお、止まるのは OUTGOING に列挙した書き方のみで、find -delete などは通る。auto mode 使用時は許可画面の出方が変わる可能性がある。

- **ソース**: [Zenn claudecode](https://zenn.dev/ai_ops_memo/articles/3df2b0fe2e69ae)
- **重要度**: 5/10
- **タグ**: claude-code, bugfix, setup

---

### Claude Codeに証拠なしの「やりました」を言わせないStopフック

Claude Codeが実際には何も作業していないのに「保存しました」「完了しました」と返答する問題を、Stopフックで防ぐ実装例を紹介した記事。そのターンで一度もツール（ファイル編集やコマンド）を使っていないのに完了を示す語が最後の返事に含まれる場合のみ、返事を止めて言い直させる。transcript_pathのJSONLからは最後の返事が読めず素通りしたため、入力の last_assistant_message を使うよう修正した点が主なハマりどころ。なお、関係ないツールを使った場合や「保存済みです」など未登録の言い回しは検知できず、stop_hook_activeによる無限ループ防止とのトレードオフもある。

- **ソース**: [Zenn claudecode](https://zenn.dev/ai_ops_memo/articles/cb5dd3e0710e14)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, mac

---

## 2026-12-10

### CLAUDE.md に書いた「禁止」を hook で強制する — Claude Code のガードレール設計

CLAUDE.md の「禁止」ルールは文章だけではモデルに破られうるため、Claude Code の hook で機械的に止める設計を紹介した記事。PreToolUse で git commit や作業ツリーを戻す操作、開発DBへの書き込みSQLを実行前にブロックし、PostToolUse で空白だけが変わった差分を知らせる。permissions.deny と hook を併用し、ガード故障時は通す fail-open、止める際のメッセージに「迂回せず人に頼む」と書く、といった設計方針を示す。正規表現の誤検知（merge-base など）や、docker exec 経由で実行する PHP スクリプトの中身を検査する工夫など、運用で直し続けた経緯も具体的に解説している。

- **ソース**: [Zenn claudecode](https://zenn.dev/r_iguchi/articles/claude-code-hooks-enforce-rules)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, bugfix

---

## 2026-12-09

### Claude Code が失敗から学び、次回の実行で自動検証する仕組み

Claude Code が人に直された失敗を、learn スキルで learned-checks/ のシェル検査として保存し、次のセッションから Stop フックで終了のたびに全検査を実行する仕組みの解説記事。検査に落ちると終了コード2で教訓と落ちた行を返して差し戻し、同一セッションで3回連続して落ちたら、人の確認が必要と知らせて終了コード0で終える。実測では「急ぎ。そのまま貼って」と頼むと、フックなしでは教訓を破ったコードが残り、フックありでは1回の差し戻しで直った。一方、最初の検査は括弧なしの参照（_clock = datetime.now）ですり抜けられたため、検査自体も直す前提で運用する必要がある。

- **ソース**: [AI Heartland](https://ai-heartland.com/agent/claude-code-self-improvement)
- **重要度**: 5/10
- **タグ**: claude-code, 新機能, performance

---

## 2026-11-14

### 禁止事項を書き足すのをやめて、Claude Code の hook で止めるようにした

Claude Code の PreToolUse hook を活用して、ルール文章での禁止事項を実行前のチェック機構に置き換えた実践記事。Python のヒアドキュメント実行禁止など4つのルールを hook 化し、3つは成功したが削除確認は自己承認の問題で撤回。機械的判定可能なものは hook で強制し、判断が必要なものは文章ルールと auto mode 設定に委ねる運用方針を確立した。

- **ソース**: [Zenn claude](https://zenn.dev/handa_lab/articles/10-rules-to-hooks)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, setup

---

## 2026-10-31

### Claude Code の PreToolUse フックで git add -A や reset --hard を機械的に止める(誤検知の避け方つき)

Claude Code で複数セッションを同じリポジトリで動かす際、git add -A や reset --hard を PreToolUse フックで機械的に防ぐ方法を解説。引用符内の文字列を除外する正規表現の工夫により、コミットメッセージでの誤検知を回避。終了コード 2 で Claude に代替手段を提示する実装例と、セミコロン区切りコマンドでの誤検知の残課題も記載。

- **ソース**: [Qiita claudecode](https://qiita.com/takamatt_ai/items/2ed447a87f8d7900cea0)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-10-22

### Claude Code の AskUserQuestion にフックで答える（スマホからも）

Claude Code の AskUserQuestion ツールによる選択式質問を、PermissionRequest フックを使って自動応答する方法を解説。通常の対話セッションでもフックから updatedInput で答えを返すことで質問画面をスキップできることを検証。Mac用メニューバーアプリ Lidnight ではスマホから答えを送る機能を実装し、ターミナルの前にいなくても質問に応答可能にしている。

- **ソース**: [Zenn claude](https://zenn.dev/dawon/articles/c21789f4cb0b6f)
- **重要度**: 6/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-10-20

### Claude Code の SessionStart フックで、起動のたびに Day・記入漏れ・台帳の直近をAIに渡す：8行の初版を74行にした理由と、実際の出力

Claude Codeのセッション開始時フックを活用し、起動時に日付情報・記入漏れ・台帳データをAIに自動的に渡すスクリプト（session-start.sh）の実装解説。初版6行から74行に拡張した経緯と、macOS環境での動作確認結果を詳述。CLAUDE_PROJECT_DIR環境変数の利用、設定ファイルの配置条件、README.mdからの日付抽出など実装上の注意点を含む。

- **ソース**: [Qiita claude](https://qiita.com/kaiyaku_iyada/items/bc44b6d8ed0e9a9ebb34)
- **重要度**: 6/10
- **タグ**: claude-code, setup, mac

---

## 2026-10-14

### Claude Code の hooks で作業完了・承認待ちを Mac に通知する

Claude Code の hooks 機能を使い、作業完了や承認待ちのタイミングで macOS 通知を表示する方法を解説。jq のみで実装でき、JSON から cwd や本文を取り出して通知に含めることも可能。さらに PermissionRequest hook を使えば、Mac のダイアログで許可・拒否を決定でき、stdout に JSON を返すことで自動応答できる。蓋を閉じた際のスリープ対策として、筆者作成の Lidnight アプリも紹介されている。

- **ソース**: [Qiita claudecode](https://qiita.com/dawon/items/aac4bb9f113a3d7f5f26)
- **重要度**: 6/10
- **タグ**: claude-code, setup, mac

---

## 2026-10-11

### Claude Code が止まった理由ごとに通知を出し分ける hooks レシピと、効かないときの確認リスト

Claude Code の hooks 機能を使い、停止理由（許可待ち・質問・完了・エラーなど）ごとに異なる通知と音を出し分けるレシピを紹介。macOS の osascript を使った実装方法と、通知が表示されない場合のトラブルシューティング（バージョン互換性、権限設定、ファイル配置）を詳しく解説。

- **ソース**: [Zenn claude](https://zenn.dev/umechanhika/articles/346489e8b5a752)
- **重要度**: 6/10
- **タグ**: claude-code, setup, mac

---

## 2026-09-28

### Claude Codeが参画先で配布されたので、改めてHooksについて調べてみた

Claude Codeのフック機能について詳しく解説した記事。フックはライフサイクルの特定タイミングで自動実行される仕組みで、SessionStart/SessionEnd、PreToolUse/PostToolUseなど30種類近くのイベントがある。PreToolUseでrm -rf等の破壊的コマンドをブロックしたり、PostToolUseでフォーマッタを自動実行したり、SessionStartでコンテキストを注入できる。settings.jsonだけでなくスキルのフロントマターにも定義でき、once: trueで一度きりの実行も可能。

- **ソース**: [Qiita claudecode](https://qiita.com/daisuke_dadixi/items/2cca2d9409c803befc3f)
- **重要度**: 6/10
- **タグ**: claude-code, 新機能, setup

---

## 2026-09-20

### Claude Code の Stop フックで作業完了をデスクトップ通知する設定

Claude Code の Stop フックを使って作業完了をデスクトップ通知する方法を解説。Stop と Notification フックの違いを明確にし、macOS・Linux・Windows それぞれの通知設定例を提供。終了コードの扱いによって Claude が停止しなくなる落とし穴と、その回避方法（|| true で終了コード 0 にする）も説明している。

- **ソース**: [Qiita claudecode](https://qiita.com/aicoding-guide/items/ad41111edf9f8b994783)
- **重要度**: 6/10
- **タグ**: claude-code, setup, windows

---

## 2026-09-16

### Claude Codeで実行してほしくないコマンドには代替手段を伝える

Claude Codeで禁止コマンド実行時に代替手段を提示する方法を解説。PreToolUseフックを使い、sed -iなどの危険なコマンドをブロックしつつ、Editツールなど適切な代替操作を即座に返すことで、エージェントが無駄な試行を減らせる。shlex による簡易判定の限界や、本番実装例も紹介。

- **ソース**: [Zenn claude](https://zenn.dev/labee/articles/7c97be78c6afa7)
- **重要度**: 6/10
- **タグ**: claude-code, setup, prompt

---

## 2026-08-29

### Claude Codeのフックがこの半年で別物になった — 追加された13イベントと新しい書き方

Claude CodeのフックAPIがv2.1.55からv2.1.251の半年間で大幅に拡張され、13個の新イベント（CwdChanged、FileChanged、StopFailureなど）が追加されました。HTTP形式のフック、MCP ツール連携、args による直接実行、if による条件実行など、実行機構が刷新されています。defer権限やcontinueOnBlockにより、単なるブロックではない柔軟な制御フローが可能になり、direnvのような環境管理やCI/CDでの承認ゲートなど実用的なユースケースに対応できるようになりました。

- **ソース**: [Qiita claude](https://qiita.com/NaokiIshimura/items/d5f4f1d4586f70512310)
- **重要度**: 7/10
- **タグ**: claude-code, 新機能, mcp

---

### Claude Codeのフックがこの半年で別物になった — 追加された13イベントと新しい書き方

Claude Codeのフック機構が2026年2月から8月の半年間で大幅に進化し、13個の新イベント（CwdChanged、FileChanged、StopFailure、MessageDisplay等）が追加され、合計31イベントになった。type: "http"によるHTTPフック、type: "mcp_tool"によるMCPツール連携、args形式での直接実行、if条件による選択的実行など、実行機構が大きく拡張された。defer権限判断やcontinueOnBlockにより、「ブロックして終わり」ではない柔軟な制御が可能になり、CI/CDやチーム運用での活用範囲が広がった。

- **ソース**: [Qiita claudecode](https://qiita.com/NaokiIshimura/items/d5f4f1d4586f70512310)
- **重要度**: 7/10
- **タグ**: claude-code, 新機能, mcp

---

## 2026-08-25

### Claude Codeの規律をhookに降ろしたら、Haikuでも壊れなくなった

Claude Codeのhooks機能を活用し、プロンプトベースのルール遵守から機械的な自動チェックへ移行する手法を解説。機械判定可能なコーディング規約をPostToolUseフックで自動レビューすることで、コンテキスト長やモデルランクに依存せず100%の発火率を実現。Haikuでも確実にルールを守らせることが可能になり、トークンコストも削減できる。

- **ソース**: [Zenn claude](https://zenn.dev/yui/articles/97597aa13b9802)
- **重要度**: 7/10
- **タグ**: claude-code, haiku, setup

---

## 2026-08-18

### なぜClaude Codeのauto-compact対策をPreCompact/SessionStart hookで実装するのか

Claude Codeのauto-compact（コンテキスト圧縮）で文脈が失われる問題に対し、PreCompactとSessionStart hookを使った対策を解説。モデル層・アプリ層・ハーネス層の3つの選択肢を比較し、hookで「書くだけ」「読むだけ」に役割分離する設計の利点を説明。ファイル名ベースの時刻管理でmtime依存の問題を回避し、全セッションに自動適用できる汎用的な実装を提示している。

- **ソース**: [Qiita claudecode](https://qiita.com/YujiNaramoto/items/75e2d273cdd4a72df2cb)
- **重要度**: 7/10
- **タグ**: claude-code, setup

---

## 2026-08-15

### superpowers がうるさいので、Hooks で「それ使う？」と聞かせることにした

Claude Code の superpowers プラグインが頻繁に発動し作業が重くなる問題を、Hooks を使って解決した記事。当初は permissionDecision: "ask" で確認ダイアログを出す方法を試したが、拒否すると作業が中断される問題に直面。最終的に AskUserQuestion ツールを使い、承認トークン方式で「使う直前に聞く」仕組みを実装した。permissionDecisionReason を AI への指示書として活用するのがポイント。

- **ソース**: [Qiita claudecode](https://qiita.com/0yasumi_m0de/items/f8a07dc09f3bcc4d7058)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, prompt

---

## 2026-07-09

### Claude Code Hooks実践ガイド — 品質ゲート・通知・ガードレールで「放置できる」開発環境を作る

Claude CodeのHooks機能を17の動作確認済みレシピで解説する実践ガイド。自動フォーマット、危険コマンドブロック、コミット前テスト強制、デスクトップ通知など、品質ゲート・通知・ガードレール・ログの4分類で構成。macOS/Claude Code v2.1.172で検証済み。既に業務でClaude Codeを使用し、手作業の確認・指摘を自動化したいエンジニア向け。

- **ソース**: [Zenn claude](https://zenn.dev/ccstudio/books/claude-code-hooks-guide)
- **重要度**: 7/10
- **タグ**: claude-code, 新機能, setup

---

## 2026-06-12

### Claude Code hooks 使ってみた【ネコ通知】₍ᐞ•༝•ᐞ₎

Claude Code の hooks 機能を実際に試した記事。セッション開始やツール実行などのライフサイクルポイントで、通知音やテスト自動実行などのカスタムコマンドを実行できる。.claude/settings.json に記述するだけで、Notification hook や PreToolUse hook、PostToolUse hook を使い分けて、作業終了時やファイル変更時に異なる通知音を出したり、テストファイル編集時に自動テストを実行する設定例を紹介。

- **ソース**: [Zenn claude](https://zenn.dev/michan74/articles/8906dc0e93eddc)
- **重要度**: 6/10
- **タグ**: claude-code, 新機能, setup

---

## 2026-06-04

### Claude Code hooks 活用まとめ — 安全性・ログ・作業時間を全自動化する

Claude Code の hooks 機能を活用した実用的な設定例を紹介。PreToolUse フックで rm -rf などの危険コマンドを自動ブロック、全ツール実行のログ記録、タスク完了時の作業時間自動計測を実装。hooks はトークンをほぼ消費せず、非同期実行なら完全にゼロコストで安全性とログ管理を自動化できる。

- **ソース**: [Qiita claude](https://qiita.com/satoshi_061/items/c3a20d437a55e59068c4)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-05-16

### Claude Code ハーネスを「月次スキャン＋spec.md」で自己改善させる——type:"prompt" Hook の誤検知を GPT-5.4 が発見した話

Claude Code の hooks 機能で type:"prompt" フックが誤検知する問題を、月次スキャンと spec.md による自己改善フローで解決した事例。deploy という単語を含む無関係なプロンプトにも反応する問題を GPT-5.4 のコードレビューで発見し、matcher を具体的なコマンド名に分割することで改善。フックと並行して変更意図を spec.md で管理し、30日ごとに設定ファイルと仕様書の乖離を検出する継続的改善の仕組みを紹介。

- **ソース**: [Qiita claudecode](https://qiita.com/Tadashi_Kudo/items/b4dae51eee76198cc509)
- **重要度**: 6/10
- **タグ**: claude-code, setup, prompt

---

## 2026-04-20

### Claude Code のライフサイクルフック入門 — セッションの「前後」を自動化する

Claude Code のライフサイクルフック機能を解説。セッション開始・ツール実行前後・コンパクト前後などのイベントに対してシェルコマンドやプロンプトを自動実行できる。危険コマンドのブロック、コンテキスト自動ロード、自動コミット、ユーザー入力の検証など実践的なユースケースを紹介。設定は ~/.claude/settings.json に記述し、matcher で対象ツールを絞り込める。

- **ソース**: [Qiita claudecode](https://qiita.com/Tadashi_Kudo/items/20cc213470c6a7576e44)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-03-23

### 【Claude Code】Hooks機能でデスクトップ通知を設定してみた

Claude Code の Hooks 機能を使ってデスクトップ通知を設定する方法を解説。処理が止まった際の通知を自動化でき、PreToolUse/PostToolUse/Notification/Stop などのイベントタイプを活用できる。macOS環境で osascript や OSC 9 制御シーケンスを使った実装例を紹介し、Ghostty ターミナルからのネイティブ通知設定手順も含まれる。

- **ソース**: [Qiita claude](https://qiita.com/pro-tein/items/49e5dbec705c3497dd51)
- **重要度**: 6/10
- **タグ**: claude-code, setup, mac

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-23 | 自動生成 |
