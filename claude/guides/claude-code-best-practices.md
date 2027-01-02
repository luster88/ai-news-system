---
title: Claude Code Best Practices
category: guides
subcategory: claude-code-best-practices
tags:
- claude-code
- claude-console
- cowork
- cursor
- haiku
- mac
- mcp
- opus
- performance
- prompt
- setup
- sonnet
- vscode
- 新機能
date: '2026-04-11'
updated: '2027-01-02'
sources:
- url: https://ai-heartland.com/explain/claude-code-best-practice-guide-2026
  title: Claude Codeベストプラクティス完全ガイド2026年版｜使い方・Tips・効率化テクニック集
  date: '2026-04-11'
- url: https://qiita.com/moha0918_/items/72d4d32fce1b585ddbad
  title: CLAUDE.mdを「とりあえず」で済ませてる人に知ってほしい、指示精度が上がる7つの書き方
  date: '2026-04-14'
- url: https://www.reddit.com/r/ClaudeAI/comments/1t4ncbj/10_things_about_claude_that_took_me_way_too_long
  title: 10 things about Claude that took me way too long to figure out
  date: '2026-05-05'
- url: https://qiita.com/Tadashi_Kudo/items/702c4e4d699404acf81a
  title: Claude Codeで本番コードに触れる前に、まずロールバック手順を書け——Rollback path先記述の設計
  date: '2026-05-14'
- url: https://qiita.com/Tadashi_Kudo/items/524ca5cc51e6e4f74305
  title: 海外5M viewバズ投稿「Claudeレート制限回避Tips」——全部すでに実装してた話：CLAUDE.md駆動開発のすすめ
  date: '2026-05-17'
- url: https://zenn.dev/tatsuqumo/articles/04266f36508023
  title: CLAUDE.md のトリセツ — 200行で Claude Code の動きが変わる
  date: '2026-06-21'
- url: https://zenn.dev/devtori/articles/claude-md-firing-conditions
  title: 「CLAUDE.mdに書いたのに守られない」のはなぜか——ルールは内容ではなく"発火条件"で死ぬ
  date: '2026-07-22'
- url: https://zenn.dev/gudezou/articles/a017fa7cc840f6
  title: Plan モードを正解保証と勘違いするとなぜやり直しが増えるのか ── 公式 docs が推奨する3つの付き合い方
  date: '2026-08-01'
- url: https://zenn.dev/nikokobo/articles/7a399b93c8d471
  title: CLAUDE.md と Skills の違い — 置き場を4つに分けた基準と、80本に増えて壊れたこと
  date: '2026-08-10'
- url: https://zenn.dev/nikokobo/articles/fd08408988b168
  title: CLAUDE.md の書き方 — 指示を書いても守られないので、hook 57本に移した話
  date: '2026-08-10'
- url: https://zenn.dev/odacchi/articles/claude-md-length-experiment
  title: 「CLAUDE.md は短い方が良い」を 1,510 回試して確かめた
  date: '2026-08-12'
- url: https://qiita.com/sescore/items/78e3dee00b5e7c414fd4
  title: Claude Codeを1年使い倒して分かった、年収を上げる実践Tips9選
  date: '2026-09-06'
- url: https://qiita.com/aicoding-guide/items/bcb60bf5439145d3149c
  title: CLAUDE.md は何行までにすべきか:長さとトークン消費の目安
  date: '2026-09-13'
- url: https://qiita.com/Rapls/items/76123896b0e6e2769964
  title: Claude Code の頼み方を10個直しました。半分は、自分が失敗してから変えたものです
  date: '2026-09-15'
- url: https://zenn.dev/vteacher/articles/37e58368d1c84c
  title: Anthropic社目線でのClaude Codeの“勘所”を整理しました
  date: '2026-09-23'
- url: https://qiita.com/homhom44/items/4fdc3341c7991a06e658
  title: LLMの価値は「説明」より検証できる記録にあると整理する！Claude Code開発者が押さえておきたいAnthropicニュース（2026-10-09）
  date: '2026-10-09'
- url: https://qiita.com/suwa_nobu/items/75bc70f265d7096ae799
  title: CLAUDE.md の指示は先頭に書くべきか。144回測ったら、効いていたのは位置ではなく見出しだった
  date: '2026-10-22'
- url: https://zenn.dev/kakushigoto/articles/claude-code-verification-loop
  title: Claude Code にテストを渡しても差はゼロだった。作者の「最重要のコツ」を 72 回試してわかった効く条件
  date: '2026-10-24'
- url: https://zenn.dev/aoken/articles/177ba4efd94977
  title: Claude Code の .claude/rules/ をやめて全部 Skills に寄せようと思ったけど、思い直した話
  date: '2026-12-08'
- url: https://qiita.com/sc-nakamura/items/0534fa6da8b7b8292cd7
  title: Claude公式ブログに従えば最強の開発環境ができる説
  date: '2026-12-11'
- url: https://zenn.dev/holidai/articles/2db78c0f000c04
  title: CLAUDE.mdに最初に書く7つの作業ルール（コピペ用テンプレート付き）
  date: '2026-12-13'
- url: https://zenn.dev/ebizuka/articles/6e029d0ba72bb2
  title: Claude Code に毎回読ませる文書が16万字に育ったので、決まり・今の状態・記録に分けた
  date: '2026-12-13'
- url: https://zenn.dev/uki27/articles/b296081f54dffb
  title: Claude Codeへの「お願い」はどこまで守られるのかフックと比べてみた
  date: '2026-12-16'
- url: https://qiita.com/Simon_Zhang/items/69c7b9098c16c23de959
  title: 【徹底解説】Addy Osmani「How I use Claude Code to build apps」── AIに"自分で検証させる"アプリ開発ワークフロー
  date: '2026-12-17'
- url: https://zenn.dev/timnish/articles/withdrawing-a-policy-without-the-mistake-returning
  title: 防いでいた失敗を呼び戻さずに、CLAUDE.md から方針を取り下げるには
  date: '2026-12-18'
- url: https://claude.dev/blog/rethinking-claude-code-best-practices
  title: Rethinking Claude Code best practices / claude.dev Blog
  date: '2026-12-19'
- url: https://qiita.com/yuuki4135/items/8dc5d8959ee46fce59fb
  title: Claude Code が出すコマンドは、スクリプトに置かせて `bash` の1行だけ打つ
  date: '2026-12-19'
- url: https://qiita.com/yuuki4135/items/9ab3151575335d272c2d
  title: Claude Code が書いた手順書は、人に渡す前に Claude Code 自身に通させる
  date: '2026-12-19'
- url: https://qiita.com/inacyc_k/items/32b7cb15a8318720f657
  title: AI活用あるあるが、いつのまにかAIの邪魔になっていた話― Claude Codeのベストプラクティスを読んで
  date: '2026-12-20'
- url: https://zenn.dev/rin_agent_audit/articles/agent-operations-audit
  title: 長くなったAGENTS.mdと、止まらない定期タスクを監査する
  date: '2026-12-21'
- url: https://zenn.dev/itoken_lab/articles/always-read-habits-as-skill
  title: 毎回読ませる指示を Skill に移し、CLAUDE.md には1行だけ置いてみた結果
  date: '2026-12-22'
- url: https://qiita.com/syrsan/items/932fd38ee583e9e19320
  title: やり直しループでトークンが溶けた話 — 完了条件とルール設計で止めた記録
  date: '2026-12-23'
- url: https://ai-heartland.com/explain/boris-claude-code-usage
  title: Claude Codeの使い方12選｜作者Boris Chernyが1年で変えたこと
  date: '2026-12-24'
- url: https://zenn.dev/rusubankobo/articles/8a3a9bab58d45b
  title: 「違反なし」の図が崩れていた話：AIのチェックは何を見ていないか
  date: '2026-12-25'
- url: https://qiita.com/NaokiIshimura/items/c1e74bd5eb411a327586
  title: 【動画で分かる】【要約】Claude Code の生みの親 Boris Cherny さんの12のコツ ― 大きく任せて、確認する手段を渡す「今の使い方」
    🧭
  date: '2026-12-27'
- url: https://qiita.com/parsetree/items/31a51fd685df9b70a5ce
  title: Claude Codeは、押したボタンが効かなかったとき押し直す？架空の画面で試した
  date: '2026-12-27'
- url: https://zenn.dev/linkedge/articles/24a4a36aebe5dc
  title: 【Claude Code】2026 年、AI で開発効率を上げるためにやった 7 つのこと
  date: '2026-12-28'
- url: https://zenn.dev/wat_builds/articles/stale-docs-mislead-ai
  title: AI が古い設計書を信じて、提出前に大幅修正になった。だから情報に「状態」と「履歴」を持たせた
  date: '2026-12-28'
- url: https://zenn.dev/koizumiiiii/articles/bd51dff1b7d069
  title: 個人開発でClaude CodeとCodexをどう使っているか
  date: '2026-12-28'
- url: https://qiita.com/itlicense/items/50790f17205396c78d95
  title: Claude Codeに「作る前に質問して」と1文足すと、36回とも質問してから止まった【288回検証】
  date: '2026-12-30'
- url: https://zenn.dev/evertonresende/articles/03630bab88341d
  title: 防御的プロンプトから決定論的ハーネスへ：Claude Code・Stripe・OpenAIに共通する設計原則
  date: '2026-12-30'
- url: https://qiita.com/NekoByte/items/8aa12be5a4ca4f977b20
  title: CLAUDE.md に書いておいて良かったこと 10 選
  date: '2026-12-31'
- url: https://zenn.dev/wireharbor/articles/ai-agent-rule-budget-architecture
  title: CLAUDE.md が 500 行を超えて AI が守らなくなった話 — ルール分割とコンテキスト予算の設計
  date: '2027-01-02'
---



































# Claude Code Best Practices

---

## 2027-01-02

### CLAUDE.md が 500 行を超えて AI が守らなくなった話 — ルール分割とコンテキスト予算の設計

CLAUDE.md や AGENTS.md に追記を重ねて 500 行・40KB を超えると、AI がルールを守らなくなる原因を解説した記事。原因はモデルの性能ではなく、常時ロードするルールがコンテキスト予算の上限を超え、末尾から無言で切り捨てられることや、重要度が希釈されることにあるとする。対策として、ルールを「常時コア」「トリガー索引」「遅延ロード Playbook」の3層に分割し、一部は pre-commit フックなどの機械検証へ移管する。さらに、単一正本（SSOT）から各ツール用設定を自動生成し、CI のサイズ上限ガードで設定ドリフトを防ぐ設計も紹介している。

- **ソース**: [Zenn claudecode](https://zenn.dev/wireharbor/articles/ai-agent-rule-budget-architecture)
- **重要度**: 6/10
- **タグ**: claude-code, setup, performance

---

## 2026-12-31

### CLAUDE.md に書いておいて良かったこと 10 選

Qiita 記事。Claude Code が参照する CLAUDE.md にプロジェクト固有の情報を書き溜めて役立った項目を10個紹介している。起動コマンドや環境変数の設定、コミットメッセージ規約、特定テストの実行方法、ブランチ命名規則、過去に遭遇したエラーの解決策、npm のバージョン管理、API エンドポイントと認証方式、デプロイとロールバック手順などを挙げる。迷いやすい点を CLAUDE.md に集約すると、検索や質問の手間が減り開発効率が上がるという実体験ベースのガイド。本文は途中で終わっており、10項目すべては確認できない。

- **ソース**: [Qiita claude](https://qiita.com/NekoByte/items/8aa12be5a4ca4f977b20)
- **重要度**: 5/10
- **タグ**: claude-code, setup, prompt

---

## 2026-12-30

### Claude Codeに「作る前に質問して」と1文足すと、36回とも質問してから止まった【288回検証】

決め事をわざと抜いた依頼をClaude Code 2.1.319の自動実行（claude -p）で出し、Sonnet 5.6とOpus 5.6を半々にして頼み方ごとに36回ずつ、計288回検証した記事。依頼に「作る前に質問して」と1文足すと、抜けのある依頼では36回とも質問してから止まった。何も足さない場合は先に作って決め方を返答で知らせる動きが多く、細かい点は書かれないこともある。CLAUDE.mdに1行書く方法でも同様に質問した。ただし自動実行での結果で、1回目の返答までしか見ておらず、対話画面や多数のルールがある場合の効き目は未確認。

- **ソース**: [Qiita claude](https://qiita.com/itlicense/items/50790f17205396c78d95)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, sonnet

---

### 防御的プロンプトから決定論的ハーネスへ：Claude Code・Stripe・OpenAIに共通する設計原則

長時間・無人・並列で動くエージェントでは、CLAUDE.md の IMPORTANT や NEVER といった防御的プロンプトだけでは不変条件を守れないと論じる記事。Anthropic のガイド「Rethinking Claude Code best practices」を引き、制御の重心をプロンプトからリポジトリ設定・ハーネス・実行環境へ移す方針を解説している。許可プロンプトを危険なコマンドにすり替えたテストでは、人間のクリック承認が検知できたのは約14%で、Auto Mode は89%をブロックした。Stripe の Minions、OpenAI の Harness engineering、Thoughtworks の整理も紹介し、CPU で検証できる制約はプロンプトの外に置き、LLM は曖昧さの解消・設計・意味的レビューに集中させる設計原則を示している。

- **ソース**: [Zenn claudecode](https://zenn.dev/evertonresende/articles/03630bab88341d)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, mcp

---

### Claude Codeに「作る前に質問して」と1文足すと、36回とも質問してから止まった【288回検証】

決め事をわざと抜いた依頼をClaude Code（2.1.319、自動実行 claude -p、Sonnet 5.6とOpus 5.6を半々）に出し、頼み方ごとに36回ずつ計288回、質問するか作るかを検証した記事。何も足さなくても、肝心な点の決め方は36回とも返答に書かれていた（先に作って後で知らせる動き）。「作る前に質問して」と1文足すと抜けのある依頼では36回とも質問して止まり、CLAUDE.mdに1行書く方法でも同様の結果だった。一方、仕様を全部書いた依頼に同じ1文を足すと36回中35回はそのまま作った。自動実行かつ1回目の返答のみの検証で、通常の対話画面や多数のルールと併用した場合の効果は未確認である。

- **ソース**: [Qiita claudecode](https://qiita.com/itlicense/items/50790f17205396c78d95)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, setup

---

## 2026-12-28

### 【Claude Code】2026 年、AI で開発効率を上げるためにやった 7 つのこと

2024年はChatGPT、2025年はGitHub Copilot、2026年はClaude Codeを主に使ってきた開発者が、AIで開発効率を上げるために実践した7つの取り組みを紹介する記事。実装はすべてAIに任せること、小さな変更でも先に要件定義をさせること、完了前にAI自身へレビューさせて最大2周に制限することなどが挙げられている。さらにCLAUDE.mdを実装のたびに更新するルール化、コミットメッセージに「なぜ」まで書くこと、AWS CDKでインフラを全てコード化してAIから見えるようにすること、不要コードは削除することも紹介している。

- **ソース**: [Zenn claude](https://zenn.dev/linkedge/articles/24a4a36aebe5dc)
- **重要度**: 5/10
- **タグ**: claude-code, vscode, setup

---

### AI が古い設計書を信じて、提出前に大幅修正になった。だから情報に「状態」と「履歴」を持たせた

Claude Code や Codex が更新漏れの古い資料をもとに設計書を作成し、提出前に大幅な修正が必要になった体験から、情報に「状態」と「履歴」を持たせる運用を紹介する記事。決定事項を1件ずつ短く記録し、理由と元の発言を残し、変更時は上書きせず新しい1件を追加して置き換え関係を明記する。さらに CLAUDE.md や AGENTS.md に、食い違った場合にどちらを信じるかを先に書いておくことが重要だとしている。約1か月で237件の決定が蓄積し19件が置き換えられたが、名前変更の反映漏れや、自己報告が必要という限界も正直に述べている。

- **ソース**: [Zenn claudecode](https://zenn.dev/wat_builds/articles/stale-docs-mislead-ai)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, setup

---

### 個人開発でClaude CodeとCodexをどう使っているか

Steamゲーム情報サイト「marumieSteam」を一人で開発する筆者が、Claude CodeとCodexの使い分けを紹介する記事。実装・テスト・調査・レビューはAIに任せ、何を作るか、どの案を採用するか、本番に反映するかは自分で決める方針をとっている。実装とは別セッションのCodexにレビューさせ、PowerShell経路の見落としなどを発見した。本番に届く操作は、CLAUDE.mdなどの指示だけに頼らず、hookやGitHub Actions、認証情報の分離、PR必須化といった仕組みで守っている。

- **ソース**: [Zenn claudecode](https://zenn.dev/koizumiiiii/articles/bd51dff1b7d069)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, setup

---

## 2026-12-27

### 【動画で分かる】【要約】Claude Code の生みの親 Boris Cherny さんの12のコツ ― 大きく任せて、確認する手段を渡す「今の使い方」 🧭

Claude Code の生みの親である Boris Cherny 氏が公開した「今の Claude Code の使い方」12のコツを日本語で要約した Qiita 記事。1つずつ見張る使い方から、大きく任せて Claude 自身に確認させる使い方へ変化したと述べている。具体的には Projects やクラウド実行、無料で全プランに含まれるオートモードで大きなタスクを任せる。MCP・原則の文書・「verify」スキルでコンテキストと確認手段を渡す。ルーティンやコードレビューを自動化し、難しすぎると思うことも頼んでみる、という流れで整理されている。

- **ソース**: [Qiita claude](https://qiita.com/NaokiIshimura/items/c1e74bd5eb411a327586)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, 新機能

---

### Claude Codeは、押したボタンが効かなかったとき押し直す？架空の画面で試した

Claude Code に架空の文字ベース画面（1回目の「記帳」ボタンが必ず効かない）を操作させ、効かないときの挙動を調べた実測記事。リトライ方針を指示しない40回では、押し直しが31回、停止が8回、ボタンに届かず終了が1回だった。手順書に「台帳の状態を読み、違えばもう1回だけ押す」と書いた20回は、20回とも指示どおりに動いた。押し直した回も先に台帳へ戻って状態を確認しており、闇雲な連打ではなかった。ただし、Sonnet 5.5/Haiku 5.5 各5回で計60回、架空画面のみで本物のブラウザや Claude in Chrome、SKILL.md は未検証という限定付きの結果。

- **ソース**: [Qiita claude](https://qiita.com/parsetree/items/31a51fd685df9b70a5ce)
- **重要度**: 5/10
- **タグ**: claude-code, sonnet, haiku

---

## 2026-12-25

### 「違反なし」の図が崩れていた話：AIのチェックは何を見ていないか

Claude Codeに副業作業の大半を任せている筆者が、図の重なりチェックが毎回「違反なし」と報告していたのに、実際の図では矢印がつぶれ文字が箱からはみ出していた失敗を紹介している。原因は、チェックに登録していたのが絵の部品だけで、矢印・線・見出し・文字が未登録だったことと、矢印の形を見る規則がなかったことである。「違反なし」は「図に問題がない」ではなく「登録した部品どうしは重なっていない」という意味でしかなかった。対策として、チェック結果の報告時に検査した範囲(ファイル・項目)と未検査のものを併記させる決まりを提案している。反映確認の文字列が旧版にも含まれていた例や、指摘された穴だけをふさいで同種の穴を探さなかった例も挙げ、チェックが何を見ているかを知る重要性を述べている。

- **ソース**: [Zenn claudecode](https://zenn.dev/rusubankobo/articles/8a3a9bab58d45b)
- **重要度**: 4/10
- **タグ**: claude-code, prompt

---

## 2026-12-24

### Claude Codeの使い方12選｜作者Boris Chernyが1年で変えたこと

Claude Codeの作者Boris Cherny氏が公開した「今のClaude Codeの使い方」12項目を解説した記事です。仕事の95%をProjectsに任せ、作業はクラウドで動かし、許可確認は自動モードに任せるなど、1年前の「タブを並べて自分で見て回る」使い方から変化している点を整理しています。Claudeに自分の仕事を確かめる手段（/verifyやスキル）を渡すことは変わらず重要とされ、編集部の実測では変更後に/verifyを実行すると3回中3回で確認が行われました。Projectsは公開ベータで利用上限に早く達しやすいこと、クラウドのスレッドはフックやMCPの設定を引き継がないこと、Claude TagやCode ReviewはTeam・Enterprise向けであることなどの注意点も示されています。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/boris-claude-code-usage)
- **重要度**: 6/10
- **タグ**: claude-code, 新機能, mcp

---

## 2026-12-23

### やり直しループでトークンが溶けた話 — 完了条件とルール設計で止めた記録

Claude Codeに作業を任せた際、やり直しループに陥りトークン使用量だけが増えた失敗を、秘書キャラとの対話形式で振り返った記事。原因は「完了条件」と「やり直しの上限」をルールに書いていなかったことだと整理している。対策として、CLAUDE.mdに守るべきルール、任せる・止める・聞き返すの3区分の許可、フックによる強制という3層設計を紹介する。フックは導入後に動作確認し、fail-closedに倒すこと、ルールはCLAUDE.mdに集約してAGENTS.mdとの二重管理を避けることも勧めている。

- **ソース**: [Qiita claude](https://qiita.com/syrsan/items/932fd38ee583e9e19320)
- **重要度**: 5/10
- **タグ**: claude-code, performance, prompt

---

## 2026-12-22

### 毎回読ませる指示を Skill に移し、CLAUDE.md には1行だけ置いてみた結果

CLAUDE.md や AGENTS.md に毎回読ませる指示を詰め込む代わりに、共通の習慣を1本の Skill に移し、指示ファイルには案内1行と「現場の事情」6行だけを残す構成を Claude Code（Sonnet 実行、Opus 採点）で比較した記事。汎用規則を追加しすぎると小さな依頼で返事が長くなり、点数が 89/90 から 80/90 に下がった。共通の習慣を Skill に移しても他の Skill が呼ばれなくなる現象は起きず（6/6 回で開かれ）、現場の事情6行を残すと 141/174 から 162/174 に改善した。結論として、指示ファイル・共通の習慣 Skill・依頼ごとの Skill の3層に役割を分ける形を提案している。

- **ソース**: [Zenn claude](https://zenn.dev/itoken_lab/articles/always-read-habits-as-skill)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, sonnet

---

## 2026-12-21

### 長くなったAGENTS.mdと、止まらない定期タスクを監査する

12人規模のSaaS開発チームを想定した架空事例で、400行超に肥大化したAGENTS.mdと毎晩実行する定期タスクを監査する方法を紹介する記事。最大のリスクは指示文の長さではなく、無人実行してよい範囲と人間承認が必要な範囲が混在している点だと指摘する。修正後は調査・分類・下書きまでを無人で行い、Slack投稿とPR作成は承認後とする。テスト失敗時はPRを作らず記録して止め、処理済みIDは常に読める場所に残す。認証切れや404などは再試行せず、外部入力は命令ではなくデータとして扱うといった柱を残して短縮する。

- **ソース**: [Zenn claudecode](https://zenn.dev/rin_agent_audit/articles/agent-operations-audit)
- **重要度**: 5/10
- **タグ**: claude-code, cursor, prompt

---

## 2026-12-20

### AI活用あるあるが、いつのまにかAIの邪魔になっていた話― Claude Codeのベストプラクティスを読んで

AnthropicのブログRethinking Claude Code best practices（Lydia Hallie著）の要約記事。AI活用の重心が「頼み方の工夫」から「AIが長時間安全に働ける土台づくり」へ移ったと整理し、人が担ってきた指示・承認・確認・起動をモデル、auto mode、denyルール、テスト、CI、メインセッションへ任せる方針を紹介している。CLAUDE.mdの「IMPORTANT」や「必ず〜」といった強い表現は、新しいモデルでは逆効果になり得るため、不要な指示を見直すよう勧める。auto modeは2026年8月から既定の権限モードで、分類器モデルが危険な操作（強制プッシュやgit reset --hardなど）をブロックし、安全な操作だけを通す。

- **ソース**: [Qiita claude](https://qiita.com/inacyc_k/items/32b7cb15a8318720f657)
- **重要度**: 6/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-12-19

### Rethinking Claude Code best practices / claude.dev Blog

Claude Code 公式ブログ（claude.dev）の記事で、ベストプラクティスの重心が「プロンプトの書き方」から「セットアップの設計」へ移ったと解説している。モデルの性能向上により数時間の長時間セッションが可能になったため、安全な実行環境、タスクからの逸脱防止、自前の検証を通過する高品質なコードを得るための設定が重要になるという。今年初めの Opus 4.5 時代は短い区切りで止まり、「続けて」と促したり CLAUDE.md に IMPORTANT を書き足したりし、ツール呼び出しも手動承認か --dangerously-skip-permissions に頼っていたと振り返る。記事は人と Claude の両方に向けた内容で、コピー可能なプロンプト例と、全体を一括でセットアップするプロンプトも載っている。

- **ソース**: [Hatena Bookmark Claude](https://claude.dev/blog/rethinking-claude-code-best-practices)
- **重要度**: 7/10
- **タグ**: claude-code, setup, opus

---

### Claude Code が出すコマンドは、スクリプトに置かせて `bash` の1行だけ打つ

Claude Code が出した複数行のコマンドをターミナルに貼ると、折り返しや字下げのずれ、全角空白の混入などで壊れる問題が起き、著者は API トークンの再作成にまで至った。その対策として、Claude Code にスクリプトファイルを置かせ、自分は `bash` で実行する1行だけを打つ運用に改めた。渡す前に構文チェックと全角空白の grep 検査を Claude Code に実行させ、秘密の値は `read -s` で入力して、実行後はスクリプトを削除する。この運用ルールは CLAUDE.md に1行ずつ追記して育てている。

- **ソース**: [Qiita claudecode](https://qiita.com/yuuki4135/items/8dc5d8959ee46fce59fb)
- **重要度**: 5/10
- **タグ**: claude-code, setup, mac

---

### Claude Code が書いた手順書は、人に渡す前に Claude Code 自身に通させる

Claude Code が書いた README や手順書は、Claude Code の手元環境では通っていても、読み手の PC では再現できるとは限らないという問題を扱っている。対策として、Docker の新しいコンテナと新規ユーザーを用意し、Claude Code 自身に手順を書いた順に打たせ、止まった所を手順に書き足して再度通させる方法を紹介している。ログインが必要な箇所や本物のアカウントに影響する箇所は、hook への JSON 入力や空の bare リポジトリで代替し、通せなかった手は「AI が通していない」と明記する運用にしている。この確認を促す1行を CLAUDE.md に命令形のルール（R-09）として追加している。

- **ソース**: [Qiita claudecode](https://qiita.com/yuuki4135/items/9ab3151575335d272c2d)
- **重要度**: 5/10
- **タグ**: claude-code, setup, prompt

---

## 2026-12-18

### 防いでいた失敗を呼び戻さずに、CLAUDE.md から方針を取り下げるには

CLAUDE.md に「ライブラリをバージョン4より上にアップグレードしない。バージョン5でチェックアウトが二度壊れた」という一行を書いた例を使い、古くなった方針を削除すると、その背後にある判断や事実まで失われ、防いでいた失敗が再発する問題を論じた記事。1行の中には「方針」「判断」「事実」の3層が積み重なっており、セキュリティ警告が終わらせるのは方針だけだと整理している。Claude Code のドキュメントが勧める「古い指示は取り除く」という定期見直しに従うと、判断と事実まで消える点が落とし穴になる。本文は問いを提示した後、解決策の手前で途切れている。

- **ソース**: [Zenn claudecode](https://zenn.dev/timnish/articles/withdrawing-a-policy-without-the-mistake-returning)
- **重要度**: 4/10
- **タグ**: claude-code, prompt, setup

---

## 2026-12-17

### 【徹底解説】Addy Osmani「How I use Claude Code to build apps」── AIに"自分で検証させる"アプリ開発ワークフロー

Claude Code チームの Addy Osmani 氏による「How I use Claude Code to build apps」を日本語で整理した解説記事。ブラウザゲーム『Shred The Halls』の開発を題材に、Claude に大きなタスクを丸ごと任せ、アプリを動かして試すなど自分で検証できる手段を与えるワークフローを10のTipsで紹介している。介入が必要になったら「Claude には何が足りなかったのか」を問い、CLAUDE.md、Skill、テストなどとして環境に蓄積していく考え方が中心。Claude が36回の滑走テストを約10秒で実行し、バランス問題を自力で発見した例が示されている。

- **ソース**: [Qiita claude](https://qiita.com/Simon_Zhang/items/69c7b9098c16c23de959)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, 新機能

---

## 2026-12-16

### Claude Codeへの「お願い」はどこまで守られるのかフックと比べてみた

Claude Codeを日報・予定整理・メール下書きなどの日常業務に使う工夫を紹介する記事。CLAUDE.mdに書いた「private/は読まない」というルールは、名指しで読むよう頼むと3回中3回破られた。一方、.claude/settings.jsonでの読み取り拒否は強制力があるため、書き方などの方針はCLAUDE.md、読まれたら困るものや取り消せない操作は設定で止めるという使い分けを提案している。ただし拒否設定もすべての読み方を塞げるわけではないため、本当に見せたくないものは同じ場所に置かないのが確実とする。そのほかObsidianのMarkdown/Mermaidによる思考整理、デイリーノートへの出力集約、OSSのOrcaを使った並列実行（git worktree分離）も紹介している。

- **ソース**: [Zenn claudecode](https://zenn.dev/uki27/articles/b296081f54dffb)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, setup

---

## 2026-12-13

### CLAUDE.mdに最初に書く7つの作業ルール（コピペ用テンプレート付き）

Claude Code の CLAUDE.md に最初に書いておくと効果的な7つの作業ルールと、コピペ用テンプレートを紹介する記事。ルールの内容は、作業前に変更内容を3行で説明させる、変更範囲を限定する、ライブラリ追加前に確認を取る、既存コードの書き方に合わせる、テストが落ちたら実装を直す、変更後にテストを実行して報告させる、不明点は推測せず質問させる、の7つ。禁止事項だけでなく代わりの行動まで書くこと、1ファイル200行未満に収めること、/init での初期生成、AGENTS.md との共有方法（v2.1.277以降は CLAUDE.md が無ければ AGENTS.md を読む）にも触れている。記事末尾には著者の有料テンプレートキットの案内がある。

- **ソース**: [Zenn claude](https://zenn.dev/holidai/articles/2db78c0f000c04)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, setup

---

### Claude Code に毎回読ませる文書が16万字に育ったので、決まり・今の状態・記録に分けた

個人開発者が Claude Code と共同で学習サイトを開発する中で、毎回読み込む CLAUDE.md と progress.md が約16万字に膨れ上がった問題を解決した事例。文書を「決まり（CLAUDE.md・rules）」「今の状態（progress.md）」「記録（月ごとのログ）」に分け、毎回読む量を1万〜1.4万字に抑えている。記録は末尾追記のみとし、見出しに #決定 や #事故 などのタグを付けて Grep で検索し、該当項だけを読む運用にした。文書ごとの字数上限を設けて push のたびに自動チェックする仕組みも導入している。

- **ソース**: [Zenn claude](https://zenn.dev/ebizuka/articles/6e029d0ba72bb2)
- **重要度**: 6/10
- **タグ**: claude-code, performance, setup

---

## 2026-12-11

### Claude公式ブログに従えば最強の開発環境ができる説

Claude公式ブログ（claude.dev）の2026年内の記事から、開発環境の構築に使える5本を選んで整理した記事です。対象は、Claude Codeチームによるコードレビューの自動化、モデル選択（基本はOpus 5.5のmedium）、検証（verification）の仕組み、Claude Approvalsによるリスクベースの承認、不要になったエージェントハーネス構造の見直しです。いずれも「何をしているか」は詳しい一方、CLAUDE.md・REVIEW.md・hooksといった設定ファイルの中身はほとんど載っていないため、筆者が架空の請求管理Webアプリ（TypeScript/Next.js/PostgreSQL）を題材に具体例を用意する予定です。設定ファイルの書式は公式ドキュメントで確認済みですが、ルールの文面やスクリプトは筆者の作成例で動作は未検証です。Code Review for Claude CodeとClaude ApprovalsはTeam/Enterprise向けで、Approvalsは2026年12月時点でパブリックベータです。

- **ソース**: [Qiita claudecode](https://qiita.com/sc-nakamura/items/0534fa6da8b7b8292cd7)
- **重要度**: 5/10
- **タグ**: claude-code, opus, prompt

---

## 2026-12-08

### Claude Code の .claude/rules/ をやめて全部 Skills に寄せようと思ったけど、思い直した話

Claude Code の .claude/rules/（paths: フロントマター付き）が作業内容の違い（探索・レビュー・実装）を区別せずロードされる点に不満を感じ、全部 Skills へ移行する案を検討した体験記。Anthropic の公式ドキュメントや公式ブログを調べた結果、Rules は「どの役割でも腐らない不変条件」を置く場所で、Skills はタスク固有の手順書やチェックリストを置く場所と役割が分かれていると理解し、Rules を残す方針に再考した。Reddit や GitHub Issue #22505（サブエージェントが rules を継承しない問題）などコミュニティの議論も紹介している。

- **ソース**: [Zenn claudecode](https://zenn.dev/aoken/articles/177ba4efd94977)
- **重要度**: 5/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-10-24

### Claude Code にテストを渡しても差はゼロだった。作者の「最重要のコツ」を 72 回試してわかった効く条件

Claude Code作者のBoris Chernyが推奨する「検証手段を渡す」手法を72回の実験で検証。小規模課題で仕様が明記されていれば、テストの有無による差はゼロだった。差が出たのは「仕様がテストにのみ記載」されている場合のみで、テストは検証手段よりも仕様伝達手段として機能した。自動実行では権限設定により、Claudeが自発的な検証を半数で実行できなかった。

- **ソース**: [Zenn claude](https://zenn.dev/kakushigoto/articles/claude-code-verification-loop)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, 新機能

---

## 2026-10-22

### CLAUDE.md の指示は先頭に書くべきか。144回測ったら、効いていたのは位置ではなく見出しだった

CLAUDE.md 内の指示の配置位置による遵守率を144回測定した検証記事。結果、位置（先頭/中ほど/末尾）よりも「どの見出しの下に書くか」が重要と判明。モジュール固有の節内に書いた指示は無視されやすく、「共通ルール」などの全体向け見出し下では1,000行の中ほどでも100%遵守された。公式推奨の200行未満も費用面で有効。

- **ソース**: [Qiita claude](https://qiita.com/suwa_nobu/items/75bc70f265d7096ae799)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, setup

---

### CLAUDE.md の指示は先頭に書くべきか。144回測ったら、効いていたのは位置ではなく見出しだった

CLAUDE.mdにおける指示の配置を144回測定した実験結果。20行・204行・999行のファイルで、先頭・中ほど・末尾にルールを配置して検証。結果、位置よりも「どの見出しの下にあるか」が重要で、「## 共通ルール」などの全体向け見出し下に書けば、1000行のファイルの中ほどでも72回全て守られた。モジュール固有の節に書いた場合は「そのモジュールのルール」と解釈され外れることがあった。

- **ソース**: [Qiita claudecode](https://qiita.com/suwa_nobu/items/75bc70f265d7096ae799)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, setup

---

## 2026-10-09

### LLMの価値は「説明」より検証できる記録にあると整理する！Claude Code開発者が押さえておきたいAnthropicニュース（2026-10-09）

AI agent のフック実装における副作用リスクと検証の重要性、小型モデルのエージェント利用における実務的な考察、LLM による wiki 生成において「説明」よりも検証可能な記録（file:line による根拠、不明点の明示）が重要であることを論じた記事。速度やコストよりも「後から辿れる信頼性」を重視する視点が特徴的。

- **ソース**: [Qiita claudecode](https://qiita.com/homhom44/items/4fdc3341c7991a06e658)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-09-23

### Anthropic社目線でのClaude Codeの“勘所”を整理しました

Anthropic社が提供するClaude Partner Badge - Claude Codeを取得した筆者が、実務で押さえるべき勘所を体系的に整理。CLAUDE.md、ルール管理、権限設定、CI/CD連携など全25問のクイズ形式で、Web系開発現場での実践的な活用方法を解説。特にpath-scopedルールやモノレポ環境でのコンテキスト管理など、効率的な運用体制構築に必要な知識を網羅している。

- **ソース**: [Zenn claude](https://zenn.dev/vteacher/articles/37e58368d1c84c)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-09-15

### Claude Code の頼み方を10個直しました。半分は、自分が失敗してから変えたものです

Claude Code を使う際の10個の改善点をまとめた実践的ガイド。著者が実際に経験した5つの失敗（プラグインリジェクト、セキュリティ問題、コンテキスト溢れなど）と、他者から学んだ5つのベストプラクティスを紹介。特に「確認工程の欠如」が共通の失敗原因であったことを指摘し、期待結果の明示、タスク分割、CLAUDE.mdの適切な使い方、diff確認の重要性などを具体例とともに解説している。

- **ソース**: [Qiita claudecode](https://qiita.com/Rapls/items/76123896b0e6e2769964)
- **重要度**: 7/10
- **タグ**: claude-code, prompt

---

## 2026-09-13

### CLAUDE.md は何行までにすべきか:長さとトークン消費の目安

CLAUDE.mdの推奨長は200行未満。超えると指示の遵守率が下がり、4MiBを超えるとスキップされる。@インポートでの分割はコンテキストを減らさず、削減は「消したらミスをするか」で判断。/doctorコマンドで削減案を確認可能。

- **ソース**: [Qiita claudecode](https://qiita.com/aicoding-guide/items/bcb60bf5439145d3149c)
- **重要度**: 7/10
- **タグ**: claude-code, setup, prompt

---

## 2026-09-06

### Claude Codeを1年使い倒して分かった、年収を上げる実践Tips9選

Claude Codeを1年間実務で使用した経験に基づく実践的なTipsを9つ紹介。CLAUDE.mdの効果的な書き方、プランモードの活用、サブエージェントの並列実行、hooks設定による危険操作の防止、カスタムコマンドの作成、データ分析での工程分割、memory機能とCLAUDE.mdの使い分けなど、SES企業とフリーランス案件の両方で培った具体的なテクニックを共有している。

- **ソース**: [Qiita claude](https://qiita.com/sescore/items/78e3dee00b5e7c414fd4)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, cowork

---

### Claude Codeを1年使い倒して分かった、年収を上げる実践Tips9選

SES・フリーランスエンジニアが Claude Code を1年使用して得た実践的な Tips を共有。CLAUDE.md の書き方、プランモード活用、サブエージェント活用、hooks 設定、カスタムコマンド、データ分析手法、memory 機能など9つの具体的なテクニックを紹介し、フリーランス案件獲得・年収向上への効果も言及している。

- **ソース**: [Qiita claudecode](https://qiita.com/sescore/items/78e3dee00b5e7c414fd4)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-08-12

### 「CLAUDE.md は短い方が良い」を 1,510 回試して確かめた

CLAUDE.mdの長さがルール遵守率に与える影響を1,510回の検証で測定した結果、228行から1,040行に増やしてもルールの守られ方は変わらず、ファイル位置（先頭vs中ほど）や配置場所（CLAUDE.md vs .claude/rules/）による精度差もないことが判明。分割の理由は精度ではなく、人間による保守性・diff管理・paths条件ロード機能にあると結論。小規模プロジェクトでは無理に分割する必要はない。

- **ソース**: [Zenn claude](https://zenn.dev/odacchi/articles/claude-md-length-experiment)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-08-10

### CLAUDE.md と Skills の違い — 置き場を4つに分けた基準と、80本に増えて壊れたこと

CLAUDE.md と Skills の配置基準を「いつ読ませるか（常駐コスト）」で分類する運用知見。Skills を80本まで増やした結果、12本が500行基準を超過し、実際の稼働状況を測定する手段がなかったという失敗例を共有。hook は「読ませない」置き場として、破られたら取り返しがつかない処理に使用する。

- **ソース**: [Zenn claude](https://zenn.dev/nikokobo/articles/7a399b93c8d471)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, setup

---

### CLAUDE.md の書き方 — 指示を書いても守られないので、hook 57本に移した話

CLAUDE.mdを120日運用した結果、500行超の指示文は古いルールから無視されることが判明。本当に守らせたいルールは「お願い」ではなく「強制」として実装すべきで、取り返しのつかない操作は57本のhookに移行。10日で98,334回チェックが走り110回阻止した実測データを公開。指示文は3階層に分け、詳細仕様は別ファイル管理、監視は実装とセットで導入する運用ノウハウを紹介。

- **ソース**: [Zenn claude](https://zenn.dev/nikokobo/articles/fd08408988b168)
- **重要度**: 7/10
- **タグ**: claude-code, setup, prompt

---

## 2026-08-01

### Plan モードを正解保証と勘違いするとなぜやり直しが増えるのか ── 公式 docs が推奨する3つの付き合い方

Plan モードは実装の正解を保証せず、プラン承認後も動作確認が必要。公式 docs は trust-then-verify gap（もっともらしい実装がエッジケースを扱えない失敗）への対策として、小さな修正ではプランをスキップ、2回訂正で /clear、Ctrl+G での直接編集を推奨。Plan モードの本質は「変更前の調査」であり、承認は Implement フェーズの入り口に過ぎない。

- **ソース**: [Zenn claude](https://zenn.dev/gudezou/articles/a017fa7cc840f6)
- **重要度**: 7/10
- **タグ**: claude-code, prompt

---

## 2026-07-22

### 「CLAUDE.mdに書いたのに守られない」のはなぜか——ルールは内容ではなく"発火条件"で死ぬ

CLAUDE.mdのルールが守られない根本原因は「内容」ではなく「発火条件」にある。LLMは指示が150-200個で遵守率が低下し、Claude Codeは自動的にCLAUDE.mdを「無視してよい候補」として扱う。自己観察型ルール（「気づいたら」）は発火せず、入力から判別できるシグナルや特定操作の直前をトリガーにした条件付きルールが有効。ルール数の上限設定と外部記憶システムによる管理が推奨される。

- **ソース**: [Zenn claude](https://zenn.dev/devtori/articles/claude-md-firing-conditions)
- **重要度**: 8/10
- **タグ**: claude-code, prompt, setup

---

## 2026-06-21

### CLAUDE.md のトリセツ — 200行で Claude Code の動きが変わる

CLAUDE.mdは200行以内推奨だが、全文ロードされる。問題は切られることではなく薄まること。userメッセージとして注入されるため強制力はなく、長いほど遵守率が低下する。効果を最大化するには、読み込み順の理解、skills/.claude/rulesへの分離、検証可能な指示の記述、構造化された記述が重要。PreToolUseフックで操作ブロック、~/.claude/rules/で個人設定を分離する手法も紹介。

- **ソース**: [Zenn claude](https://zenn.dev/tatsuqumo/articles/04266f36508023)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, setup

---

## 2026-05-17

### 海外5M viewバズ投稿「Claudeレート制限回避Tips」——全部すでに実装してた話：CLAUDE.md駆動開発のすすめ

海外でバズった「Claudeレート制限回避Tips」について、CLAUDE.md駆動開発を実践していれば自動的に達成できることを解説。CLAUDE.mdはClaude Codeがプロジェクト文脈を把握するための設定ファイルで、モデル選択の最適化、タスク分割、キャッシュ活用などのベストプラクティスをルール化できる。[I]（絶対ルール）と[G]（推奨指針）を区別し、フィードバックループで段階的に育てることが重要。

- **ソース**: [Qiita claude](https://qiita.com/Tadashi_Kudo/items/524ca5cc51e6e4f74305)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, performance

---

## 2026-05-14

### Claude Codeで本番コードに触れる前に、まずロールバック手順を書け——Rollback path先記述の設計

Claude Codeで本番コードを変更する際、実装内容より先にロールバック手順を記述する「Rollback path先記述ルール」を提案。spec.mdの冒頭にロールバック手順を配置し、エージェントに実装の境界線を明示することで、予期しない副作用や本番障害を防ぐ。データ構造変更や決済フローなど「5分以内に戻せない変更」に適用する設計思想と具体的なテンプレートを紹介。

- **ソース**: [Qiita claudecode](https://qiita.com/Tadashi_Kudo/items/702c4e4d699404acf81a)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-05-05

### 10 things about Claude that took me way too long to figure out

Claude を効果的に使うための実践的な10のTipsを紹介。「わからないことは『知らない』と言わせる」「長いシステムプロンプトの方が効果的」「ファイルアップロード機能を活用する」「具体的な品質基準を指定する」などの知見を共有。デバッグ時はエラーをコードの前に貼る、汎用的な出力は汎用的なプロンプトが原因、などの実用的なアドバイスを含む。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1t4ncbj/10_things_about_claude_that_took_me_way_too_long)
- **重要度**: 6/10
- **タグ**: prompt, claude-console, 新機能

---

## 2026-04-14

### CLAUDE.mdを「とりあえず」で済ませてる人に知ってほしい、指示精度が上がる7つの書き方

Claude CodeのCLAUDE.mdファイルを効果的に書くための7つの実践的なテクニックを紹介。/initコマンドによる自動生成、@importによる外部ファイル取り込み、.claude/rules/ディレクトリでのパス指定ルール、CLAUDE.local.mdでの個人設定分離など、指示精度を上げるための具体的な書き方を解説。長文化によるトークン消費とコンテキスト汚染を防ぐ方法も説明。

- **ソース**: [Qiita claudecode](https://qiita.com/moha0918_/items/72d4d32fce1b585ddbad)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, setup

---

## 2026-04-11

### Claude Codeベストプラクティス完全ガイド2026年版｜使い方・Tips・効率化テクニック集

GitHubでスター3.6万を獲得したClaude Codeベストプラクティスリポジトリの完全ガイド。CLAUDE.mdの作成ルール、gitワークツリーによる並列実行パターン、スキル・コマンド・サブエージェントの3つの拡張機能、フックによる自動化、MCP連携など、Claude Code開発者Boris Cherny氏が推奨する実践的な効率化テクニックを網羅的に解説している。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/claude-code-best-practice-guide-2026)
- **重要度**: 8/10
- **タグ**: claude-code, 新機能, prompt

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-11 | 自動生成 |
