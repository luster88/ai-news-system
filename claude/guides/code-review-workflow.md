---
title: Code Review Workflow
category: guides
subcategory: code-review-workflow
tags:
- bugfix
- claude-code
- cowork
- mcp
- opus
- prompt
- setup
- sonnet
- 新機能
date: '2026-03-31'
updated: '2027-01-01'
sources:
- url: https://zenn.dev/whipea/articles/e63135d29f8e1f
  title: Claude Codeに課金してみたので、無料プランのAIで作った日記アプリのコードを本気レビューしてもらった
  date: '2026-03-31'
- url: https://zenn.dev/penpeen/articles/844f0773d5e018
  title: AIレビューの精度を上げたいなら、批判的観点でセルフレビューさせよ
  date: '2026-04-20'
- url: https://qiita.com/ussu_ussu_ussu/items/13caf48c5ad9d9c0d9e2
  title: 個人開発の日記アプリ「Daily Diary」を Claude Fable 5 でレビューしてもらった記録 — 見つかったバグと所感
  date: '2026-06-15'
- url: https://zenn.dev/omnia_mirari/articles/12d4dffe13fef0
  title: ClaudeとCodexに同じdiffを8ラウンド見せ続けたら、指摘件数より先に『指摘の引っ越し』が起きた
  date: '2026-07-27'
- url: https://zenn.dev/tukiyubi/articles/289ddb13e112b9
  title: 実装したAIにレビューさせない——Claude Codeの3パス独立レビューと機械判定
  date: '2026-08-03'
- url: https://zenn.dev/k_motoki/articles/98ace2595164cf
  title: コードレビューが全文で回らなくなったので、AIにはdiffだけ渡すことにした
  date: '2026-08-20'
- url: https://qiita.com/NaokiIshimura/items/0a79a9daf29ae7553f14
  title: 【要約】How the Claude Code team does code review ― 「人間のレビュー時間を最小化」する7層の仕組み 🔍
  date: '2026-10-17'
- url: https://qiita.com/kawagoe6884/items/25d559e90fa522cd1572
  title: AIが書いたコードを CodeRabbit にレビューさせて 3 ヶ月経過した話
  date: '2026-12-12'
- url: https://qiita.com/andygrave/items/49b0f9102042b35587b5
  title: 【Claude Codeチームに学ぶコードレビュー 3/5】AIレビューの雑音と往復を減らす
  date: '2026-12-14'
- url: https://speakerdeck.com/tonkotsuboy_com/index-024f6081-d8bb-42a4-9b5c-49b2815a5868
  title: Claude Codeが作る大量のPRを人間が理解しレビューするための試行錯誤
  date: '2026-12-14'
- url: https://qiita.com/murzim/items/4e31dc829a676eaf8c63
  title: 名探偵Codex〜Claude Codeが書いたコードをレビューさせるたびに、事件が起きる〜
  date: '2026-12-25'
- url: https://zenn.dev/localai_lab/articles/ai-review-chain-browser-game
  title: AIどうしのレビューで不具合はどこまで減るか：ブラウザゲーム7条件の比較で17件→2件
  date: '2026-12-27'
- url: https://qiita.com/istb16/items/e116228a6f2bf195b59c
  title: AI コードレビューを 2 回流すなら、どのモデルの組み合わせがよいか実測で比較
  date: '2026-12-31'
- url: https://qiita.com/steiley4106/items/fba45deb489ba9c4898f
  title: Claude Codeが書いたコードを、どこまでレビューするか — Rails開発での線引き
  date: '2026-12-31'
- url: https://zenn.dev/sk8jp/articles/baea906ebb8f50
  title: AI がレビューしているからバグは無い、と思っていた。コード全体から不具合を探す Claude Code のスキルを作った
  date: '2027-01-01'
---













# Code Review Workflow

---

## 2027-01-01

### AI がレビューしているからバグは無い、と思っていた。コード全体から不具合を探す Claude Code のスキルを作った

Claude Code と CodeRabbit によるレビューを通していてもバグが残っていた経験から、コード全体を診断して不具合や機能の不備を探す Claude Code のスキルを作成した事例。リポを区画に分け、観点別の探索エージェント（Opus）が候補を出し、別モデル（Fable）が探索側の自信度を渡されずに疑い直す構成とした。2つのリポで70件を一覧化し、重大なものは0件、49件を修正対象とした。同じ範囲でも1回では全件を拾えず、差分レビューと全体診断では見えるものが違うという知見が得られた。

- **ソース**: [Zenn claude](https://zenn.dev/sk8jp/articles/baea906ebb8f50)
- **重要度**: 5/10
- **タグ**: claude-code, opus, prompt

---

## 2026-12-31

### AI コードレビューを 2 回流すなら、どのモデルの組み合わせがよいか実測で比較

過去の PR 5 本（Python、既知の不具合 12 件）を使い、AI コードレビューを 2 回流す場合のモデルの組み合わせを実測で比較した記事。Claude Opus 5.6 を 2 回流すと 7.0 件、Opus と GPT-6.2-Sol high の組み合わせでは 9.25 件を検出し、PR 1 本あたりの費用も $1.42 と $0.96 で組み合わせのほうが安かった。Sol high は単独 2 回でも 9.0 件と差は誤差の範囲だが、ささいな指摘・誤りが 22.0 件に増え、読む手間がかかる。Sonnet は余計な指摘が最少だが検出は 3.5 件にとどまった。1 リポジトリ・2 巡のみで、採点も Claude が行ったため Claude に有利な偏りが残る可能性がある。

- **ソース**: [Qiita claudecode](https://qiita.com/istb16/items/e116228a6f2bf195b59c)
- **重要度**: 5/10
- **タグ**: claude-code, opus, sonnet

---

### Claude Codeが書いたコードを、どこまでレビューするか — Rails開発での線引き

Claude Codeなどが生成したRailsコードを、どこまで・どの密度でレビューするかの線引きを整理した記事。文言修正など低リスクな変更は全体を流し読みし、認可・課金・削除・外部API連携は1行ずつ読むなど、影響範囲でレビュー密度を変える方針を示す。確認ポイントとして、認可チェックの漏れ、N+1や過剰なeager loading、マイグレーションのデプロイ順序の安全性、存在しないgemメソッドの幻覚、実装をなぞっただけのテストを挙げる。正常系より異常系や境界値のテストが含まれているかを重視する。

- **ソース**: [Qiita claudecode](https://qiita.com/steiley4106/items/fba45deb489ba9c4898f)
- **重要度**: 5/10
- **タグ**: claude-code, prompt

---

## 2026-12-27

### AIどうしのレビューで不具合はどこまで減るか：ブラウザゲーム7条件の比較で17件→2件

Claude Codeが作ったブラウザゲーム（1,118行）を別のAIにレビューさせ、作り手のClaudeが修正する「段」を重ねると不具合がどこまで減るかを、レビューなし・1段・2段の7条件で比較した検証記事。台帳17件の不具合は、1段で6〜9件（ローカルLLMの段のみ16件）、2段で2件まで減り、点数は92点から96点になった。「別のAI」と「同じAIの見直し」で件数に差はなく、レビュー役の順番を入れ替えても点と件数は同じだった。ただしClaude自身の「直した」報告が実際には直っていない例もあり、効果は遊べるかどうかではなく細かい不具合の数に表れたという結論である。

- **ソース**: [Zenn claudecode](https://zenn.dev/localai_lab/articles/ai-review-chain-browser-game)
- **重要度**: 5/10
- **タグ**: claude-code, opus, prompt

---

## 2026-12-25

### 名探偵Codex〜Claude Codeが書いたコードをレビューさせるたびに、事件が起きる〜

Claude Codeが書いたコードをOpenAIのCodexにレビューさせる方法と、その実例を探偵物語風に紹介するQiita記事。`codex review --uncommitted` や `--sandbox read-only` の使い方、公式プラグイン `/codex:review` の更新停止状況（Issue 22件中返信は2件）を解説している。実例として、`new Date('2026-12-31')` がUTC解釈になり日本時間の最終日に期限切れになるバグや、Supabaseの insert() に select() を付けるとRLSのSELECTポリシーで42501エラーになる問題を、テストをすり抜けた状態で検出できた。1本のPRで13回呼び、修正コミットが19個になった失敗談も含む。

- **ソース**: [Qiita claude](https://qiita.com/murzim/items/4e31dc829a676eaf8c63)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, setup

---

## 2026-12-14

### 【Claude Codeチームに学ぶコードレビュー 3/5】AIレビューの雑音と往復を減らす

Anthropic公式ブログ「How the Claude Code team does code review」を解説する連載第3回で、全PRにかかるAIレビューとセキュリティレビューを扱っている。AIレビューでは雑音の増加と、AI同士の指摘・修正の往復が一晩で50回超に及んだ失敗談があり、対策として複数AIによる投票での指摘絞り込み、Important/Nit/Pre-existingの重要度ラベル、3回往復で方針見直しを促す仕組みが紹介される。往復の原因は、指摘の約59%が最初のレビュー時点からあったコードだったことにある。公開版Code Reviewは指摘を書き込むだけでマージは止めないため、「Require conversation resolution before merging」の設定でスレッド解決を必須にする運用が提案されている。

- **ソース**: [Qiita claudecode](https://qiita.com/andygrave/items/49b0f9102042b35587b5)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, 新機能

---

### Claude Codeが作る大量のPRを人間が理解しレビューするための試行錯誤

Ubie の Staff Product Engineer である鹿野壮氏が、Zennfes Autumn 2026 で発表した資料。Claude Code により1人で1日数十本のPRが作られる状況で、レビューを諦める「ミートプロキシ」にならずに内容を素早く正しく理解する方法を探っている。解決策は、関心ごとごとにPRを細かく分割して理解しやすくすることと、理解を助ける工夫の2本立て。ツールとして gh stack、gh pr create --attach、pstack、Claude Projects（worktree 活用）を紹介し、自作スキルの explainer-video（ナレーション付き解説動画を生成）と yomiyasu（日本語推敲）も取り上げている。

- **ソース**: [Hatena Bookmark Claude](https://speakerdeck.com/tonkotsuboy_com/index-024f6081-d8bb-42a4-9b5c-49b2815a5868)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, 新機能

---

## 2026-12-12

### AIが書いたコードを CodeRabbit にレビューさせて 3 ヶ月経過した話

Claude Code でコードを書き、Claude Code でレビューした上で、別の AI である CodeRabbit を PR に付けて 3 ヶ月運用した体験記。Claude のレビューでは出なかった指摘を CodeRabbit が拾い、その約 9 割は妥当だったという。PR 提出前に CLI（公式プラグイン /coderabbit:coderabbit-review）で手元レビューすることでレビュー回数を節約し、他者の PR は Triage と Change Stack で効率よく承認している。Learnings 機能でプロジェクト固有のルールを学習させる運用も紹介されている。

- **ソース**: [Qiita claudecode](https://qiita.com/kawagoe6884/items/25d559e90fa522cd1572)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, prompt

---

## 2026-10-17

### 【要約】How the Claude Code team does code review ― 「人間のレビュー時間を最小化」する7層の仕組み 🔍

Claude Code チームのコードレビュープロセスを解説。AIレビュー・セキュリティチェック・CI・段階的人間承認など7層の仕組みで、人間のレビュー時間を最小化しながら品質を保つ。6〜9月でマージPRが2倍増、revert率は40%以上減少。Claude自身がコードの約90%を書き、社内PRの実質的レビューコメント率は16%から54%に向上。

- **ソース**: [Qiita claude](https://qiita.com/NaokiIshimura/items/0a79a9daf29ae7553f14)
- **重要度**: 7/10
- **タグ**: claude-code, cowork, 新機能

---

## 2026-08-20

### コードレビューが全文で回らなくなったので、AIにはdiffだけ渡すことにした

趣味の OSS 開発で Claude を含む AI にコードレビューを依頼する際、プロダクトの肥大化でコンテキスト制限に直面。git diff のみを渡す方法を試したが、新規ファイルには効果が薄く、意味論を伴う変更では呼び出し先の実装も必要と判明。最終的に、変更の性質に応じて diff と全文を使い分けるハイブリッド戦略が有効と結論づけた。

- **ソース**: [Zenn claude](https://zenn.dev/k_motoki/articles/98ace2595164cf)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-08-03

### 実装したAIにレビューさせない——Claude Codeの3パス独立レビューと機械判定

Claude Code による実装後のレビューを、実装担当 AI とは別の独立した AI に任せる手法を紹介。レビューを3パス（Pass1: 仕様なしでコード品質確認、Pass2: 仕様との整合性確認、Pass3: 退行検証）に分割し、JSON形式の出力と機械判定を組み合わせることで、実装時の先入観を排除し検出精度を向上。差分レビュー方式の導入によりトークン消費も最適化した実運用事例。

- **ソース**: [Zenn claude](https://zenn.dev/tukiyubi/articles/289ddb13e112b9)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-07-27

### ClaudeとCodexに同じdiffを8ラウンド見せ続けたら、指摘件数より先に『指摘の引っ越し』が起きた

Claude と OpenAI Codex に同一の diff を 8 ラウンド繰り返しレビューさせた実験。両者の指摘は重ならず（初回の重複は8件中2件）、検出件数は収束せず、修正が新たなバグを4回生成し全て次ラウンドで検出された。単系統レビューの「LGTM」は見ている場所が異なるため保証範囲が狭いことが判明。

- **ソース**: [Zenn claude](https://zenn.dev/omnia_mirari/articles/12d4dffe13fef0)
- **重要度**: 7/10
- **タグ**: claude-code, cowork, prompt

---

## 2026-06-15

### 個人開発の日記アプリ「Daily Diary」を Claude Fable 5 でレビューしてもらった記録 — 見つかったバグと所感

個人開発のFlutter製日記アプリ「Daily Diary」をClaude Fable 5（米商務省の輸出規制で3日で利用停止）でコードレビューした記録。async gapのBuildContext利用バグ、実質テストゼロ状態の発覚、非推奨API 27箇所の修正、依存ライブラリ更新、CI追加など実際のコミット差分を公開。

- **ソース**: [Qiita claude](https://qiita.com/ussu_ussu_ussu/items/13caf48c5ad9d9c0d9e2)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix

---

## 2026-04-20

### AIレビューの精度を上げたいなら、批判的観点でセルフレビューさせよ

Claude による PR レビューで、2パス構成（網羅的レビュー→批判的検証）を導入したが、人間の吟味コストが課題に。LLM は一度出した判断を正当化しやすいため、通常のセルフレビューでは効果が薄い。そこで「批判的観点」でのセルフレビューを実施させ、その結果をコメントに併記することで、指摘の妥当性判断が容易になり、確認時間が大幅に削減された。プロジェクト独自の慣習に関する批判的指摘も得られるようになった。

- **ソース**: [Zenn claude](https://zenn.dev/penpeen/articles/844f0773d5e018)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-03-31

### Claude Codeに課金してみたので、無料プランのAIで作った日記アプリのコードを本気レビューしてもらった

初学者がClaude Code（Sonnet 4.6）に課金し、無料AIで作成した日記アプリのコードレビューを依頼した体験記。詳細な解説や改善提案を得られた一方、AIから適切な回答を引き出すには「具体的な指示を出す力」が重要であることを実感。Notion API連携やLintエラー解決なども含め、課金モデルの丁寧さと深さを確認した。

- **ソース**: [Zenn claude](https://zenn.dev/whipea/articles/e63135d29f8e1f)
- **重要度**: 5/10
- **タグ**: claude-code, sonnet, prompt

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-31 | 自動生成 |
