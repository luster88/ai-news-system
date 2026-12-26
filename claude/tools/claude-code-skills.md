---
title: Claude Code Skills
category: tools
subcategory: claude-code-skills
tags:
- claude-code
- cowork
- cursor
- mcp
- performance
- prompt
- setup
- sonnet
- 新機能
date: '2026-07-11'
updated: '2026-12-26'
sources:
- url: https://ai-heartland.com/explain/ponytail-lazy-senior-dev
  title: Ponytail解説｜AIエージェントに『怠惰なシニア』を憑依させコードを54%削るClaude Codeスキル
  date: '2026-07-11'
- url: https://zenn.dev/neotechpark/articles/6084cfe677d223
  title: 'last30days: The Claude Code Skill That Fixes AI Search'
  date: '2026-08-03'
- url: https://zenn.dev/nanakusataro/articles/9417aa2b568c20
  title: grill-me / grilling をローカルLLM向けに改変してみた
  date: '2026-08-20'
- url: https://ai-heartland.com/explain/eli5-skill-claude-code
  title: ELI5スキルとは｜Anthropic社員が公開した/eli5の中身は全文3行、導入手順と同名スキルの見分け方
  date: '2026-08-22'
- url: https://qiita.com/r-hirayama/items/6509f98d213fb6f3dde2
  title: Claude Codeの締めに使うスキルを作った
  date: '2026-09-12'
- url: https://ai-heartland.com/agent/claude-code-manga
  title: Claude Codeで漫画を生成するmanga-forge｜ネーム設計からcodex作画・検品までを実測
  date: '2026-10-16'
- url: https://ai-heartland.com/tool/imozuru-claude-code
  title: imozuru｜知らない分野を要約せず原典まで芋づる式に掘るClaude Code向けスキルを実測レビュー
  date: '2026-10-21'
- url: https://ai-heartland.com/tool/stick-scene
  title: stick-scene｜棒人間アニメでプロダクトを見せるClaude Codeスキルを実機で描いて検証
  date: '2026-11-18'
- url: https://qiita.com/KingHAL0/items/92314e95e5f0385cc0bc
  title: AIが書いた日本語を yomiyasu で推敲する：Claude Code への導入と使い方
  date: '2026-11-23'
- url: https://ai-heartland.com/tool/gsap-skills
  title: GSAP Skillsとは｜AIにGSAPの正しい書き方を教える公式スキル8本の中身と導入
  date: '2026-12-14'
- url: https://zenn.dev/yukurash/articles/44d7d59d71a85f
  title: GitHub版「今年のハイライト」を出してくれるClaude Code Skillを作った
  date: '2026-12-17'
- url: https://ai-heartland.com/agent/naruhodo-skill
  title: AIの説明ページを図解多めに｜naruhodo スキルを同じ依頼で比べた
  date: '2026-12-26'
---












# Claude Code Skills

---

## 2026-12-26

### AIの説明ページを図解多めに｜naruhodo スキルを同じ依頼で比べた

AI が作る説明ページを図解中心に変える無料（MIT）スキル「naruhodo」を、Claude Code 2.1.340・Sonnet 5.5 で「パスキーの仕組み」という同じ依頼を使い、スキルなしと比較した検証記事。スキルは約20行の SKILL.md のみでプログラムは含まない。図は1つから5つに増え、最初の画面から図で説明が始まり、数字に出典リンクが付いた。一方で時間は約6倍、API換算費用は約5倍に増え、生成ページには誤りが3つ（数字の母数2つ、ロゴの取得元1つ）あったため、公開前の確認が必要としている。導入は npx のコマンド1つ、またはプラグイン（/plugin marketplace add）で行える。

- **ソース**: [AI Heartland](https://ai-heartland.com/agent/naruhodo-skill)
- **重要度**: 5/10
- **タグ**: claude-code, sonnet, setup

---

## 2026-12-17

### GitHub版「今年のハイライト」を出してくれるClaude Code Skillを作った

GitHubの一年分のアクティビティを集計し、Claudeが各スライドに一言コメントを添えたHTMLの「今年のハイライト」を生成するClaude Code Skill（kotoshi）の紹介記事。Node.js 20以上とログイン済みのgh CLIがあれば、プラグインとして2行で導入できる。Zennのユーザー名を渡すと、記事数やいいね数と月別コントリビューションを重ねた「コードと言葉の一年」も表示される。数値集計はスクリプトで行い、Claudeには数字をJSONにあるものだけに限ってつなぎ方と言い方を書かせる設計で、根拠のないコメントを防いでいる。Co-Authored-ByでAI共作者も判定する。

- **ソース**: [Zenn claude](https://zenn.dev/yukurash/articles/44d7d59d71a85f)
- **重要度**: 4/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-12-14

### GSAP Skillsとは｜AIにGSAPの正しい書き方を教える公式スキル8本の中身と導入

GSAP の開発元 GreenSock が公式に配布する、AI エージェント向け Agent Skills「GSAP Skills」8本（core・timeline・scrolltrigger・plugins・utils・react・performance・frameworks）を解説した記事。各 SKILL.md に GSAP の正しい書き方と「Do Not」の禁止事項がまとまっており、会員用レジストリを使う古い手順や ScrollTrigger の誤った付け方を防ぐ。npx skills で Claude Code に導入すると、常時コンテキストに載る説明文は約650トークン、本文は最大約5,652トークン（cl100k_base の参考値）だった。一方で4本のスキルが「ライブラリ指定が無ければ GSAP を勧めて」と書いている点や、既定ブランチの最終コミットが 2026-04-21 である点には注意が必要。

- **ソース**: [AI Heartland](https://ai-heartland.com/tool/gsap-skills)
- **重要度**: 5/10
- **タグ**: claude-code, setup, performance

---

## 2026-11-23

### AIが書いた日本語を yomiyasu で推敲する：Claude Code への導入と使い方

AIが生成した日本語文章を推敲するツール「yomiyasu」をClaude Codeに導入する手順と使い方を解説。標準ライブラリのみを使用する安全性を確認し、個人用スキルフォルダに配置。lint機能で文章の癖を検出し、diff機能で意味の変化リスクを警告。実際の記事に適用した結果、読点の使い方や箇条書きの過多などの改善点を機械的に抽出できることを確認した。

- **ソース**: [Qiita claudecode](https://qiita.com/KingHAL0/items/92314e95e5f0385cc0bc)
- **重要度**: 6/10
- **タグ**: claude-code, 新機能, prompt

---

## 2026-11-18

### stick-scene｜棒人間アニメでプロダクトを見せるClaude Codeスキルを実機で描いて検証

stick-sceneは、プロダクトの機能を棒人間アニメーションで視覚的に説明するClaude Codeスキル。Kamran Ahmed氏が開発し、エージェントが比喩を提案してcanvasベースのアニメを生成・検証する。npx skills addで導入し、/stick-sceneコマンドで使用。ライブラリ依存なしで動作し、ランディングページの動的な機能紹介に活用できる。

- **ソース**: [AI Heartland](https://ai-heartland.com/tool/stick-scene)
- **重要度**: 6/10
- **タグ**: claude-code, 新機能, mcp

---

## 2026-10-21

### imozuru｜知らない分野を要約せず原典まで芋づる式に掘るClaude Code向けスキルを実測レビュー

imozuruは、Claude Codeで知らない分野を調査する際に、要約に頼らず原典まで芋づる式に掘り下げるスキル/プラグイン。用語・人・場を地図化し、引用や著者をたどって原文を要約せず保存、主張ごとに出典（file:行）を付ける。図書館情報学の情報探索研究を基にした設計で、MITライセンスで公開されている。

- **ソース**: [AI Heartland](https://ai-heartland.com/tool/imozuru-claude-code)
- **重要度**: 6/10
- **タグ**: claude-code, mcp

---

## 2026-10-16

### Claude Codeで漫画を生成するmanga-forge｜ネーム設計からcodex作画・検品までを実測

Claude Codeで漫画を生成するスキル「manga-forge」の実装解説。YAMLでネームを設計し、codex CLIで作画する分業フローを採用。宣言だけで終わる・絵柄が変わる・コマ位置ずれなど画像生成AIの典型的失敗をbashスクリプトとスキル定義で防ぐ仕組みを持つ。clone直後の実行権限エラーからスタブ差し替えまで実測され、ライセンスはMIT。

- **ソース**: [AI Heartland](https://ai-heartland.com/agent/claude-code-manga)
- **重要度**: 6/10
- **タグ**: claude-code, 新機能, cowork

---

## 2026-09-12

### Claude Codeの締めに使うスキルを作った

Claude Code のセッション終了時に使うスキル「close-out-retro」の紹介。セッション中の学びを Claude の記憶またはプロジェクトドキュメントに振り分け、未解決のバグや課題を issue トラッカーと突き合わせて起票を提案する。既存の類似スキルとの違いは、issue トラッカー側からの棚卸し機能を持つ点。MIT ライセンスで公開されており、/close-out-retro コマンドで実行可能。

- **ソース**: [Qiita claudecode](https://qiita.com/r-hirayama/items/6509f98d213fb6f3dde2)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, cowork

---

## 2026-08-22

### ELI5スキルとは｜Anthropic社員が公開した/eli5の中身は全文3行、導入手順と同名スキルの見分け方

Anthropic社員が公開したClaude CodeスキルELI5の詳細解説。スキル本体はわずか3行・321バイトで、大きな絵と少ない言葉でHTMLアーティファクトを生成する。公式スキル集ではなくコミュニティマーケットプレイスに登録されたプラグインであることを明確化。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/eli5-skill-claude-code)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, 新機能

---

## 2026-08-20

### grill-me / grilling をローカルLLM向けに改変してみた

Claude Code の壁打ちスキル「grill-me」をローカルLLM環境向けに改変した記事。オリジナルは「grilling」スキルを呼び出す仕様だが、メモリ制約のあるローカル環境（24GB Mac mini等）でサブエージェント呼び出しによるメモリ不足を避けるため、サブエージェント使用可否を選択できるトグル機能を追加。重要度順の質問順序指定も改良し、ローカルLLM向けとクラウドAI向けの2バージョンを公開。

- **ソース**: [Zenn claude](https://zenn.dev/nanakusataro/articles/9417aa2b568c20)
- **重要度**: 5/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-08-03

### last30days: The Claude Code Skill That Fixes AI Search

last30daysは、Claude Codeが最新のコミュニティ意見を収集できるスキル。Reddit、X、YouTube、Hacker Newsなど複数のプラットフォームを並列検索し、SEO記事ではなく実際のユーザーの声を分析。従来のWeb検索やDeep Researchの弱点（古い情報・時間がかかる）を補完する。

- **ソース**: [Zenn claude](https://zenn.dev/neotechpark/articles/6084cfe677d223)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, cursor

---

## 2026-07-11

### Ponytail解説｜AIエージェントに『怠惰なシニア』を憑依させコードを54%削るClaude Codeスキル

PonytailはAIエージェントに「怠惰なシニア開発者」のペルソナを与え、over-engineering（過剰実装）を防ぐClaude Code向けのAgent Skillです。7段階の意思決定フローを通じて「本当に書く必要があるか」を判定し、コード量を削減します。公開1か月でGitHub Stars 8万を超え、MIT LicenseでClaude Codeをはじめ20以上のエージェントに対応しています。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/ponytail-lazy-senior-dev)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, 新機能

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-07-11 | 自動生成 |
