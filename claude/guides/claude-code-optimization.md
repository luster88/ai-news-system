---
title: Claude Code Optimization
category: guides
subcategory: claude-code-optimization
tags:
- claude-api
- claude-code
- cowork
- haiku
- mcp
- opus
- performance
- pricing
- prompt
- setup
- sonnet
- 新機能
date: '2026-03-31'
updated: '2026-12-15'
sources:
- url: https://qiita.com/nishiken1118/items/6b16557fcabf784c861e
  title: 過去の session をほしい時に参照する方針で claude-mem のトークン消費を激減させた話
  date: '2026-03-31'
- url: https://qiita.com/masakazuimai/items/4952437e1e5d8c7a8803
  title: Claude CodeのAgent toolでサブエージェントのモデルを切り替えてトークンコストを下げる
  date: '2026-04-11'
- url: https://zenn.dev/northernlearner/articles/49c220b84f91ac
  title: AI駆動開発のための CLAUDE.md 設計パターン — 実運用で磨いた5つの型
  date: '2026-04-24'
- url: https://qiita.com/kkaattoo/items/e92e137f96545e9211cb
  title: Claude Code 使用量を節約する5つの工夫【公式ドキュメントまとめ】
  date: '2026-05-10'
- url: https://qiita.com/Tadashi_Kudo/items/524ca5cc51e6e4f74305
  title: 海外5M viewバズ投稿「Claudeレート制限回避Tips」——全部すでに実装してた話：CLAUDE.md駆動開発のすすめ
  date: '2026-05-17'
- url: https://zenn.dev/kojihq/articles/3ef8b697063323
  title: Claude Code の token を節約する 5 つのコツ (実データで検証)
  date: '2026-05-18'
- url: https://qiita.com/yureki_lab/items/d3faece85a5361e890c7
  title: Claude Code の許可プロンプトを9割減らす settings.json 最適化レシピ — allow / deny の優先順位と Bash
    パターン記法のハマりどころ【2026】
  date: '2026-06-16'
- url: https://qiita.com/bokuwalily/items/42e0f5d1bfa520cf7ba9
  title: 使われないMCPプラグインが静かにコンテキストを食う ― 週次自動 disable で常時軽量化
  date: '2026-06-26'
- url: https://qiita.com/tanimoto-hikari/items/a32319f53e053c6a149b
  title: Claude Code お掃除本舗。最大効率を発揮し続けるための3S
  date: '2026-07-05'
- url: https://qiita.com/ishizakahiroshi/items/8ffdb968963c4e992662
  title: 200 行ルールを疑って、自分の CLAUDE.md を『発火頻度』で仕分け直した話
  date: '2026-07-13'
- url: https://qiita.com/eiji-noguchi/items/ad30cd311f083cd269d0
  title: CLAUDE.mdによるClaude Codeの探索コスト削減を実測
  date: '2026-07-16'
- url: https://zenn.dev/secula/articles/ccd31dd1035417
  title: 【Claude Code】＠ファイル指定はpath指定より速いという事実
  date: '2026-08-17'
- url: https://qiita.com/peipeita/items/6cc695e48183bd773779
  title: Claude Codeのトークン消費量を抑える方法
  date: '2026-09-07'
- url: https://qiita.com/tsks_hal/items/f6fc8c8a69bb636e07b0
  title: Claude Codeのトークンを抑えるために普段やっている3つのこと(初心者向け)
  date: '2026-09-16'
- url: https://zenn.dev/kanta13jp1/articles/claude-md-webinar-transcript-ab-test
  title: ウェビナー字幕をCLAUDE.mdに全文で入れると？ Claude Codeで18回比べたら採点は同点・入力トークン約4割増
  date: '2026-09-26'
- url: https://qiita.com/suwa_nobu/items/837c03e66ba03ee636ea
  title: Claude Code の Explore を Haiku にする設定は、2.1.293 に上げるだけで Haiku 5.5 になった。費用は34〜43%減
  date: '2026-10-09'
- url: https://zenn.dev/atsushi_apps/articles/claude-code-token-saving
  title: Claude Codeを十数セッション並べて使う人の、トークン節約の工夫
  date: '2026-10-29'
- url: https://ai-heartland.com/agent/prompt-audit
  title: prompt-auditとは｜古いCLAUDE.mdとハーネスの「足しすぎ」を見つける監査
  date: '2026-12-09'
- url: https://zenn.dev/miyan/articles/claude-api-harness-audit-guide
  title: claude-api harness-audit入門：古いモデル向け足場コードの見つけ方と直し方
  date: '2026-12-15'
---



















# Claude Code Optimization

---

## 2026-12-15

### claude-api harness-audit入門：古いモデル向け足場コードの見つけ方と直し方

Claude Code v2.1.335（2026年12月3日）で追加された /claude-api harness-audit の入門記事。古いモデル向けに書かれたエージェントハーネスの足場コード（ループ上限、サブエージェント、コンテキスト管理、注入リマインダー、セッション開始処理）を検出し、修正を diff で提案するコマンドを解説している。筆者の実測では、Claude を呼ぶコードがないリポジトリでは Step 0 で停止して検出0件となり、実在の設定では H1〜H4 の4分類と確度付きで指摘が返った。目的は全撤去ではなく、モデル能力の代替だった足場と今も必要な足場の仕分けであり、採否は人間が diff を読んで判断する。姉妹コマンドの prompt-audit も同日に強化されており、別々に回すことが推奨されている。

- **ソース**: [Zenn claude](https://zenn.dev/miyan/articles/claude-api-harness-audit-guide)
- **重要度**: 6/10
- **タグ**: claude-code, claude-api, 新機能

---

## 2026-12-09

### prompt-auditとは｜古いCLAUDE.mdとハーネスの「足しすぎ」を見つける監査

Anthropic公式スキル claude-api に含まれる監査機能 prompt-audit の解説記事。CLAUDE.md、スキル、システムプロンプトに残った古いモデル向けの指示（IMPORTANTの重ねがけ、確認の儀式など）を file:line・型・理由・確度つきで報告し、差分案を出す。ファイルは書き換えない。Anthropic の記事では、古い構造は費用だけを増やしやすいとされ、8つの型を仕込んだ検証で1件あたり費用が約23%下がり、正答率は99.1%から99.9%になった。ただしこれは自社で仕込んだ例示であり、監査の指摘は仮説として、適用前後に評価を走らせて比較する必要がある。

- **ソース**: [AI Heartland](https://ai-heartland.com/agent/prompt-audit)
- **重要度**: 6/10
- **タグ**: claude-code, claude-api, prompt

---

## 2026-10-29

### Claude Codeを十数セッション並べて使う人の、トークン節約の工夫

Claude Codeを十数セッション並行運用する開発者による、実践的なトークン節約テクニック集。長い出力の要約（RTKツール利用）、画像のコンタクトシート化、ファイルのgrep読み込み、コマンドのバッチ実行など、会話履歴に入る情報量を削減する具体的手法を紹介。テスト実行時間も30分超から5〜8分に短縮。

- **ソース**: [Zenn claude](https://zenn.dev/atsushi_apps/articles/claude-code-token-saving)
- **重要度**: 7/10
- **タグ**: claude-code, performance, cowork

---

## 2026-10-09

### Claude Code の Explore を Haiku にする設定は、2.1.293 に上げるだけで Haiku 5.5 になった。費用は34〜43%減

Claude Code 2.1.293へのアップデートにより、Exploreサブエージェントの`model: haiku`設定が自動的にHaiku 5.5を参照するようになった。Haiku 4.5と比較して単価は10分の1（$0.10/$0.50）となり、Explore自体の費用は14分の1〜28分の1に削減。速度も向上し、リクエスト数も減少した。ただし全体コストの99%は本体のOpusが占めており、さらなるコスト削減には本体モデルの見直しが必要。

- **ソース**: [Qiita claude](https://qiita.com/suwa_nobu/items/837c03e66ba03ee636ea)
- **重要度**: 7/10
- **タグ**: claude-code, haiku, pricing

---

## 2026-09-26

### ウェビナー字幕をCLAUDE.mdに全文で入れると？ Claude Codeで18回比べたら採点は同点・入力トークン約4割増

Claude Codeの公式ウェビナー字幕をCLAUDE.mdに全文投入する効果を3種類×3課題×2回の計18試行で検証。品質差は観測されず全試行が満点だったが、字幕全文版は入力トークンが約4割増加。公式推奨の200行未満ガイドラインに従い、全文より実行可能な指示に整理する方が無難との結論。

- **ソース**: [Zenn claude](https://zenn.dev/kanta13jp1/articles/claude-md-webinar-transcript-ab-test)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, performance

---

## 2026-09-16

### Claude Codeのトークンを抑えるために普段やっている3つのこと(初心者向け)

Claude Codeのトークン消費を抑える3つの実践的な方法を紹介。/compactコマンドでセッションを定期的に圧縮し、Markdownで計画書を作成して進捗を管理、セッションが長くなったら/clearで新規セッションに移行する手法を解説。/insightsで利用傾向を分析し改善につなげる運用Tips。

- **ソース**: [Qiita claudecode](https://qiita.com/tsks_hal/items/f6fc8c8a69bb636e07b0)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, performance

---

## 2026-09-07

### Claude Codeのトークン消費量を抑える方法

Claude Codeのトークン消費を抑える実践的な手法をまとめた記事。会話履歴が毎回全て再送信される仕組みを解説し、セッションのリセット（/clear）や要約（/compact）、未使用MCPサーバーの無効化、CLAUDE.mdの最適化（スキルや.claude/rules/への分離）、具体的なプロンプト指示などのベストプラクティスを紹介している。

- **ソース**: [Qiita claudecode](https://qiita.com/peipeita/items/6cc695e48183bd773779)
- **重要度**: 7/10
- **タグ**: claude-code, performance, prompt

---

## 2026-08-17

### 【Claude Code】＠ファイル指定はpath指定より速いという事実

Claude Code で@メンションによるファイル指定はpath指定より高速であることが公式ブログで明言されました。@メンション指定ではファイルが直接添付されるためRead呼び出しが1回節約でき、検索の手間も省けます。例えば「Fix the failing test in @utils.test.ts」はRead呼び出しを消費しませんが、path指定では1回のRead呼び出しが必要になります。

- **ソース**: [Zenn claude](https://zenn.dev/secula/articles/ccd31dd1035417)
- **重要度**: 7/10
- **タグ**: claude-code, performance, 新機能

---

## 2026-07-16

### CLAUDE.mdによるClaude Codeの探索コスト削減を実測

Claude Code で CLAUDE.md を使った場合のトークン消費削減効果を実測検証。FastAPI プロジェクトで「ログイン機能を説明して」という質問に対し、CLAUDE.md なしは14ステップ・Explore サブエージェント起動、ありは6ステップ・直接ファイル読み取りで完了。結果、入力トークンは約54%、出力トークンは約45%削減され、合計では約54%のコスト削減を確認。CLAUDE.md はプロジェクト概要とディレクトリ構成を記載することで、探索経路を最適化しサブエージェント起動を回避できることが実証された。

- **ソース**: [Qiita claude](https://qiita.com/eiji-noguchi/items/ad30cd311f083cd269d0)
- **重要度**: 7/10
- **タグ**: claude-code, performance, prompt

---

## 2026-07-13

### 200 行ルールを疑って、自分の CLAUDE.md を『発火頻度』で仕分け直した話

CLAUDE.mdの最適化において、「200行ルール」という経験則を疑い、行数ではなく「発火頻度」を基準に内容を整理した実践記事。251行から114行に削減したが、トークン消費やキャッシュの観点から行数制限自体は根拠がないことを指摘。常時発火する内容はCLAUDE.mdに残し、特定タスク時のみ必要な内容は別ファイルに分離する方針で再構成した。

- **ソース**: [Qiita claude](https://qiita.com/ishizakahiroshi/items/8ffdb968963c4e992662)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, setup

---

## 2026-07-05

### Claude Code お掃除本舗。最大効率を発揮し続けるための3S

Claude Codeの作業効率を維持するための「3S（整理・整頓・清掃）」習慣を紹介。/contextコマンドでコンテキスト消費を可視化し、未使用のMCPサーバーやスキルを削除、類似スキルを統合、CLAUDE.mdをダイエットすることで、auto compactの遅延や精度向上を実現する方法を解説。増築した環境が逆に効率を下げる問題への実践的な対処法。

- **ソース**: [Qiita claudecode](https://qiita.com/tanimoto-hikari/items/a32319f53e053c6a149b)
- **重要度**: 7/10
- **タグ**: claude-code, mcp, performance

---

## 2026-06-26

### 使われないMCPプラグインが静かにコンテキストを食う ― 週次自動 disable で常時軽量化

Claude Code環境で、有効化したまま放置されたMCPプラグインがコンテキストを消費し続ける問題を解決する自動化パイプラインの紹介。過去30日間の使用ログから休眠プラグインを検出し、週次で自動的にdisableする仕組みを実装。誤検出を防ぐ保護リスト機能とキャッシュアーカイブ機能を含む。

- **ソース**: [Qiita claudecode](https://qiita.com/bokuwalily/items/42e0f5d1bfa520cf7ba9)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, performance

---

## 2026-06-16

### Claude Code の許可プロンプトを9割減らす settings.json 最適化レシピ — allow / deny の優先順位と Bash パターン記法のハマりどころ【2026】

Claude Code で頻発する許可プロンプトを settings.json の最適化で9割削減する方法を解説。Bash ツールのパターン記法（コロン+ワイルドカード必須）、allow/deny の優先順位、プロジェクト別設定の使い分けなど、実運用で陥りやすい落とし穴と対処法を詳述。npm/git/読み取り系ツールの allowlist 化により作業効率が大幅に改善される。

- **ソース**: [Qiita claudecode](https://qiita.com/yureki_lab/items/d3faece85a5361e890c7)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-05-18

### Claude Code の token を節約する 5 つのコツ (実データで検証)

Claude Code の API 利用における token 節約の実践的な 5 つのコツを、18 日間 266 セッションの実データから検証。cache_read が全体の 96.3% を占め、セッション継続による cache 効率化が重要。opus が 98.5% を占める実態から API ユーザーはモデル選択でコスト削減余地あり。tool 呼び出しパターン分析と subagent の適切な利用、定期的なセッションリセットが効果的。ログ分析用の OSS ツール koji-lens も公開。

- **ソース**: [Zenn claude](https://zenn.dev/kojihq/articles/3ef8b697063323)
- **重要度**: 7/10
- **タグ**: claude-code, claude-api, performance

---

## 2026-05-17

### 海外5M viewバズ投稿「Claudeレート制限回避Tips」——全部すでに実装してた話：CLAUDE.md駆動開発のすすめ

海外でバズった「Claudeレート制限回避Tips」は、CLAUDE.md駆動開発を実践していれば自動的に守られるルールだという実践報告。CLAUDE.mdはClaude Codeがプロジェクト文脈を把握するための設定ファイルで、モデルの使い分け、タスク分割、キャッシュ活用などを明示的にルール化できる。[I]（絶対ルール）と[G]（推奨指針）を区別し、フィードバックループで育てることで、コスト最適化とレート制限対策が自動化される。

- **ソース**: [Qiita claudecode](https://qiita.com/Tadashi_Kudo/items/524ca5cc51e6e4f74305)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, performance

---

## 2026-05-10

### Claude Code 使用量を節約する5つの工夫【公式ドキュメントまとめ】

Claude Code の使用量を節約するための実践的な工夫を公式ドキュメントをもとにまとめた記事。会話履歴のリセット（/clear、/compact）、モデルの使い分け（Sonnet/Opus）、ファイル参照の最適化、CLAUDE.md の整理、事前計画による無駄な生成の削減など、5つの具体的な節約テクニックを解説している。

- **ソース**: [Qiita claude](https://qiita.com/kkaattoo/items/e92e137f96545e9211cb)
- **重要度**: 6/10
- **タグ**: claude-code, sonnet, opus

---

## 2026-04-24

### AI駆動開発のための CLAUDE.md 設計パターン — 実運用で磨いた5つの型

Claude Code での実運用を通じて洗練された、CLAUDE.md ファイルの設計パターン5つを紹介。AI の思考プロセスと出力品質を制御するため、「戦略判断前の仮説引き出し」「提案の弱点自己検証」「セッションログの自動 git 記録」「時刻情報の再取得強制」「意思決定ログの主観優先記録」といった具体的なルールを CLAUDE.md に組み込む手法を解説。単なるスタイル指定ではなく、意思決定の順序とタスクフローの設計に焦点を当てている。

- **ソース**: [Zenn claude](https://zenn.dev/northernlearner/articles/49c220b84f91ac)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-04-11

### Claude CodeのAgent toolでサブエージェントのモデルを切り替えてトークンコストを下げる

Claude CodeのAgent toolでサブエージェントのモデルを切り替える方法を解説。メインセッションはOpusのまま、定型的なコード生成だけSonnetに委譲することでトークンコストを削減できる。ただしサブエージェントはコンテキストを共有しないため、プロンプトは自己完結が必須。委譲に向くのは「明確・大量・定型」の3条件が揃ったタスクのみで、迷ったらOpusに倒すのが安全。

- **ソース**: [Qiita claudecode](https://qiita.com/masakazuimai/items/4952437e1e5d8c7a8803)
- **重要度**: 7/10
- **タグ**: claude-code, opus, sonnet

---

## 2026-03-31

### 過去の session をほしい時に参照する方針で claude-mem のトークン消費を激減させた話

Claude Code の永続メモリツール claude-mem のトークン消費を削減する設定方法を解説。セッション開始時の自動注入を最小限に抑え（CONTEXT_OBSERVATIONS=1、FULL_COUNT=0等）、必要な情報は search と get_observations で都度取得する方針に変更。Read/Glob/Grep などのルーティン操作をスキップすることでノイズを削減し、検索精度も向上。デフォルト設定と比較して大幅なトークン削減を実現しつつ、過去情報へのアクセスは維持。

- **ソース**: [Qiita claude](https://qiita.com/nishiken1118/items/6b16557fcabf784c861e)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, performance

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-31 | 自動生成 |
