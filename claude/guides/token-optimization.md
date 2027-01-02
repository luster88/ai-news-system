---
title: Token Optimization
category: guides
subcategory: token-optimization
tags:
- claude-api
- claude-code
- cowork
- mcp
- opus
- performance
- pricing
- prompt
- vscode
date: '2026-03-22'
updated: '2027-01-02'
sources:
- url: https://qiita.com/shockpan-web/items/852e962e14bdd2b98e70
  title: バイブコーディングでトークンを溶かさないための2つの工夫
  date: '2026-03-22'
- url: https://zenn.dev/yamato_snow/articles/8eff833984b842
  title: Claude Codeのトークン消費を半減させる5フェーズ運用術
  date: '2026-04-05'
- url: https://qiita.com/sohei56/items/e3a1e38f4a0eb7918b2e
  title: Claude Max 20xプランでも足りないので、トークン節約のためにやったこと8選
  date: '2026-04-12'
- url: https://www.reddit.com/r/ClaudeAI/comments/1tqx8q5/spent_1156308524_input_tokens_in_may_sharing_what
  title: Spent 1,156,308,524 input tokens in May 🫣 Sharing what I learned
  date: '2026-05-29'
- url: https://qiita.com/Rapls/items/df5a5dcff403343ad9c4
  title: Claude Code のコンテキストとトークン代を節約する実践ガイド。何が毎ターン乗っているかを測ってから減らす【2026年6月版】
  date: '2026-06-18'
- url: https://qiita.com/yitaya/items/f1130fc860b33ef37016
  title: Claude Code の「作業言語」を英語に切り替えるとトークンは本当に減るのか？ A/B 実測してみた
  date: '2026-07-02'
- url: https://qiita.com/Nana_777/items/1766dd6bbd308222f71b
  title: 【ClaudeCode】コスト発生要因から考えるトークン消費最適化術【トークン】
  date: '2026-07-27'
- url: https://qiita.com/yml024/items/b1ef287eadd7f551f371
  title: '*【ポエム】 Claude トークン消費を制御する — 「長く使う」ためのコツ'
  date: '2026-09-01'
- url: https://zenn.dev/arithan/articles/claude-code-subagent-context-split
  title: Claude Codeのサブエージェントを作業の種類ごとに分けてトークン消費を抑えた
  date: '2026-09-29'
- url: https://qiita.com/yunany90/items/c1b7aea0108d71e37d52
  title: Claude Codeは質問する前に何トークン送っているのか：2025年7月から今週まで58バージョンを実測
  date: '2026-10-24'
- url: https://zenn.dev/shinai/books/claude-code-saving-automation
  title: Claude Codeの枠がすぐ尽きる人の節約術：実物の設定と、無人実行を98回試してやめた記録
  date: '2026-11-17'
- url: https://qiita.com/yamadagenki/items/69575945df3003371c9d
  title: 「少ない言葉で足りるなら、多い言葉はいらない」— Claudeのトークン節約テクニック集（caveman ほか）
  date: '2026-12-12'
- url: https://zenn.dev/student_blog/articles/mcp-tool-group-token-cost
  title: MCPのツール定義、分け方で216から687トークンに
  date: '2026-12-17'
- url: https://zenn.dev/dmorita/articles/086470d452c73e
  title: harnesstax で Claude Code と Codex のトークン費用の内訳を測った
  date: '2026-12-20'
- url: https://zenn.dev/a_nkt/articles/claude-code-usage-breakdown-30days
  title: Claude Code の枠を何が食っていたのか、30日・3.6万回の応答をログで分解した
  date: '2026-12-21'
- url: https://zenn.dev/tomonari01/articles/94346d209817fd
  title: Claude Code の会話1本で、週の枠の半分を使っていた話
  date: '2026-12-21'
- url: https://zenn.dev/itoken_lab/articles/skill-token-cost-39-skills
  title: Skill は使わなくても費用がかかる。39本の一覧と、開いた1本の比較
  date: '2026-12-25'
- url: https://zenn.dev/mimet/articles/claude-code-token-benchmark
  title: Claude Codeのトークン節約を273回検証した。安くなった設定と、黙って失敗した設定
  date: '2026-12-26'
- url: https://zenn.dev/warifu_dev/articles/4c36006be851c7
  title: Claude Code / Antigravity ですぐ利用上限に達する 3 つの原因と、コンテキストを長持ちさせる実践対策
  date: '2026-12-27'
- url: https://zenn.dev/semjin/articles/d545ef8e1360de
  title: MCPの出力全文をLLMに読ませない：固定手順JSON＋要約返却のシーケンスランナーを作った
  date: '2027-01-02'
---



















# Token Optimization

---

## 2027-01-02

### MCPの出力全文をLLMに読ませない：固定手順JSON＋要約返却のシーケンスランナーを作った

MCP経由でブラウザ等を操作する際、LLMが毎回スナップショット全文を読むことがコストの本質だと指摘し、固定手順をJSON化して非LLMのランナー（mcp-seq-runner）で直列実行し、要約のみを返す方式を紹介している。旧版の同一8ステップ比較では呼び出し側への返却量が68,428バイトから8,639バイト（約1/8）に減少したが、これは当時の記録値で現行版の再測定ではなく、トークン数や請求額でもない。極小ページでは要約JSONの固定費が本文を上回り逆転する点や、要約は実行前の権限制限にならない点、終了コード0は目的達成の証拠にならない点など、限界と監査結果も率直に記載されている。

- **ソース**: [Zenn mcp](https://zenn.dev/semjin/articles/d545ef8e1360de)
- **重要度**: 5/10
- **タグ**: mcp, performance, claude-api

---

## 2026-12-27

### Claude Code / Antigravity ですぐ利用上限に達する 3 つの原因と、コンテキストを長持ちさせる実践対策

Claude Code や Antigravity で利用上限にすぐ達する原因を、5言語のOSSで取った266回分のエージェント実行ログから分析した記事。原因は、grepによる広範な探索で約400行がコンテキストに流れ込むこと、同名メソッドの混同、存在しない機能を問われたときの類義語検索の繰り返しの3パターンとされる。ツールを追加せずにできる対策として、依頼文にファイルパスか関数名を1つ添える、影響箇所の一覧だけを先に出させる、タスクごとに /compact か新スレッドに切り替えるの3つを紹介している。著者自作のMCPツール NanoVec で自動化を検証した結果も載せているが、単純な1単語検索は通常のgrepの方が速いという弱点も報告している。

- **ソース**: [Zenn mcp](https://zenn.dev/warifu_dev/articles/4c36006be851c7)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, performance

---

## 2026-12-26

### Claude Codeのトークン節約を273回検証した。安くなった設定と、黙って失敗した設定

Claude Code 2.1.346 と Sonnet 5.5 を使い、トークン節約設定を273回検証した記事。使わないツール・スキル・MCPを起動時に読み込まない設定では、短いタスクでトークンが63%、費用が37%減った。一方で、決まりがスキルにだけ書かれた課題では、スキルを外すと12回すべてが警告なしに黙って失敗した。コマンド出力の圧縮ツール RTK は、追加10回の検証では差が再現しなかった。また --tools だけを付けるとキャッシュ書き込みが増えて費用が11%高くなる場合があり、--strict-mcp-config の併用が必要とされる。

- **ソース**: [Zenn claude](https://zenn.dev/mimet/articles/claude-code-token-benchmark)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, performance

---

## 2026-12-25

### Skill は使わなくても費用がかかる。39本の一覧と、開いた1本の比較

日本語の仕事向けSkill 39本をClaude Codeに導入し、使わなくても費用がかかるかを測定した記事。Skillの名前と説明の一覧は1本あたり約275トークン（公式目安の約100トークンより多い）で、39本で10,738トークンとなり、Skillを使わない短い質問でもOpus 5.6の会話費用は0.04ドルから0.13ドルへ約3倍になった。一方、Skillを1本開いて作業した場合の増分は中央値0.02ドルで、キャッシュ読み出しは保存時の1/40のため、長い会話では影響が目立たず、短い会話を何度も新規に始める使い方で響く。数本程度なら費用を理由に減らす必要はないと結論づけている。

- **ソース**: [Zenn claude](https://zenn.dev/itoken_lab/articles/skill-token-cost-39-skills)
- **重要度**: 6/10
- **タグ**: claude-code, opus, performance

---

## 2026-12-21

### Claude Code の枠を何が食っていたのか、30日・3.6万回の応答をログで分解した

Claude Code の直近30日分のログ（36,402回の応答、API換算約3,400ドル）を集計し、5時間枠の消費要因を分解した記事。403セッションのうち13セッションで全体の半分を占め、最大の作業1つで23%、その81%がサブエージェントによる消費だった。金額内訳はキャッシュ書き込み38%・読み込み36%・出力26%で、席を外した後のキャッシュ切れは書き込み全体の5%にとどまり、75%は作業中の細かな書き込みの積み重ねだった。上限に達した日は平常日の2〜3.4倍使っており、「今日の平常比ペース」を見れば上限到達を予測できると指摘している。ログの集計用スクリプトや ccusage の利用方法にも触れている。

- **ソース**: [Zenn claude](https://zenn.dev/a_nkt/articles/claude-code-usage-breakdown-30days)
- **重要度**: 6/10
- **タグ**: claude-code, performance, pricing

---

### Claude Code の会話1本で、週の枠の半分を使っていた話

Claude Code のデスクトップアプリで1本の会話を何日も続けた結果、文脈が約44万トークンまで膨らみ、週の使用量枠の約53%（前週は約51%）をその1会話だけで消費していた事例の報告記事。公式の Manage costs effectively ページにある通り、Claude Code は毎回のやり取りで会話全体を送信するため、長い会話では短い質問でも使用量が大きくなる。対策として、話題が変わったら /clear で新規に開始し、覚えておきたい内容は話題ごとのメモに書き出して次回読ませる運用に変更した。あわせて /usage と /context での確認、会話が長くなったら通知するフックの自作、CLAUDE.md を4,022字から2,744字へ約3割削減した点も紹介している。

- **ソース**: [Zenn claude](https://zenn.dev/tomonari01/articles/94346d209817fd)
- **重要度**: 6/10
- **タグ**: claude-code, performance, pricing

---

## 2026-12-20

### harnesstax で Claude Code と Codex のトークン費用の内訳を測った

Claude Code と Codex のトークン費用の内訳を出すツール「harnesstax」を、著者が自分の Mac で 7 か月分・7,770 件の記録に対して実行した記事。1 行のコマンドで動き、モデルを呼ばないため分析に追加費用はかからない。換算額は 7,158 セッションで $50,041.19 で、そのうち 73% は毎回送り直している入力（Prefix と Accumulated context）、新しく書かせた出力は 15%、自分が打った文は 2% だった。ccusage や CodeBurn など既存ツールとの違いや、単価表の上書き方法、数字の読み方も解説している。

- **ソース**: [Zenn claudecode](https://zenn.dev/dmorita/articles/086470d452c73e)
- **重要度**: 5/10
- **タグ**: claude-code, pricing, performance

---

## 2026-12-17

### MCPのツール定義、分け方で216から687トークンに

MCPツール16個（通販問い合わせ用）を例に、ツール定義を一括で渡す場合と、名前一覧だけ先に見せて必要なグループの定義を後から読み込む場合のトークン数を、tiktoken（o200k_base）で実測した記事。同じ4個のツールを使う場合でも、業務別に分ければ216トークン、確認項目別に分ければ687トークンとなり、一括の632トークンを上回ることがある。つまり、分け方が仕事の形に合わないと、名前一覧の分だけ一括より長くなる。グループを誰が選ぶか（アプリ側かモデルか）によっても数えるべき入力は変わり、必要なツールが縦横に散らばる場合は個別に取り出す工夫が必要になると述べている。

- **ソース**: [Zenn mcp](https://zenn.dev/student_blog/articles/mcp-tool-group-token-cost)
- **重要度**: 5/10
- **タグ**: mcp, performance, prompt

---

## 2026-12-12

### 「少ない言葉で足りるなら、多い言葉はいらない」— Claudeのトークン節約テクニック集（caveman ほか）

Claude Code のトークン消費とレート制限を抑えるテクニック集。中心となるのは、返答を原始人のような短文にするスキル caveman（作者公表値で出力トークン平均約65%削減）と、CLAUDE.md を圧縮する caveman-compress（入力側で約46%削減）。短くなるのは文章部分だけで、コード・コマンド・エラーメッセージや入力・思考トークンは減らない。併せて /context や ccusage での消費の可視化、未使用 MCP サーバーの無効化、CLAUDE.md の軽量化とスキルへの分離、サブエージェントへの調査委任、不要ファイルの読み込み禁止、ログ出力の絞り込みなど実践的な節約策もまとめている。

- **ソース**: [Qiita claude](https://qiita.com/yamadagenki/items/69575945df3003371c9d)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, performance

---

## 2026-11-17

### Claude Codeの枠がすぐ尽きる人の節約術：実物の設定と、無人実行を98回試してやめた記録

Claude Codeのトークン消費を抑えるための実践的な節約術を解説。CLAUDE.mdや索引の分割、サブエージェントによるモデルの3段分けなど、実際の設定と98回の無人実行試行の経験を共有。AIでアプリ開発を行う開発者向けの具体的なワークフロー改善Tips。

- **ソース**: [Zenn claude](https://zenn.dev/shinai/books/claude-code-saving-automation)
- **重要度**: 7/10
- **タグ**: claude-code, performance, prompt

---

## 2026-10-24

### Claude Codeは質問する前に何トークン送っているのか：2025年7月から今週まで58バージョンを実測

Claude Codeが各リクエストで送信する固定トークン数を、2025年7月から2026年10月までの58バージョンで実測した調査。10か月で19,498から36,309トークンへ86%増加したが、10月のアップデートで39%削減され18,055トークンに。システムプロンプトと組み込みツール定義がコストに影響し、短いセッションやサブエージェントで特に重要。プロンプトキャッシュ利用で通常は1/10以下のコストだが、キャッシュ切れ時は全額負担となる。

- **ソース**: [Qiita claude](https://qiita.com/yunany90/items/c1b7aea0108d71e37d52)
- **重要度**: 7/10
- **タグ**: claude-code, performance

---

## 2026-09-29

### Claude Codeのサブエージェントを作業の種類ごとに分けてトークン消費を抑えた

Claude Codeでサブエージェントのトークン消費を分析した実例記事。80セッション分のデータから、サブエージェントが親の3倍のトークンを消費していることを発見。UI確認役の定義が壊れて汎用エージェントが代替していた結果、37万トークン・260回の応答が発生していた事例を紹介。YAML定義の修正やスクリーンショット圧縮により、14万トークンまで削減に成功。

- **ソース**: [Zenn claude](https://zenn.dev/arithan/articles/claude-code-subagent-context-split)
- **重要度**: 6/10
- **タグ**: claude-code, performance, vscode

---

## 2026-09-01

### *【ポエム】 Claude トークン消費を制御する — 「長く使う」ためのコツ

Claude のトークン消費を抑えるための実践的なコツをまとめた記事。日本語は英語より1.5〜2倍トークンを消費すること、チャット履歴が毎回入力として再計上される仕組み、スレッドを分けることで消費が桁単位で減ること、出力トークンが入力の4〜5倍高いこと、プロンプトキャッシュやバッチAPIの活用法などを解説。「モデルを安くする」より「文脈を短く保つ」方が効果的と結論づけている。

- **ソース**: [Qiita claude](https://qiita.com/yml024/items/b1ef287eadd7f551f371)
- **重要度**: 6/10
- **タグ**: claude-api, pricing, performance

---

## 2026-07-27

### 【ClaudeCode】コスト発生要因から考えるトークン消費最適化術【トークン】

Claude Codeのトークン消費を削減するための体系的なアプローチを解説。Anthropic公式ドキュメントとAWS実例を根拠に、コスト発生要因を5つのカテゴリに分類し、それぞれに対する具体的な最適化手法を提示している。CLAUDE.mdの200行以内への絞り込み、MCPツールの遅延ロード活用、/clearによる会話リセットなど、実践的なTipsを優先順位付けして紹介。

- **ソース**: [Qiita claudecode](https://qiita.com/Nana_777/items/1766dd6bbd308222f71b)
- **重要度**: 7/10
- **タグ**: claude-code, performance, prompt

---

## 2026-07-02

### Claude Code の「作業言語」を英語に切り替えるとトークンは本当に減るのか？ A/B 実測してみた

日本語は英語より1.5〜3倍のトークンを消費するため、Claude Codeの作業言語を英語に切り替えるスキル「work-in-english」を開発し実測検証。短タスク（1分程度）では翻訳オーバーヘッドで逆に60%増加したが、長タスク（数分・多ファイル調査）では総トークン約16%削減、キャッシュ読み取りは38%削減を達成。最軽量モデルHaikuで翻訳し、思考・中間メモを英語化することでコスト削減を実現する手法を提案。

- **ソース**: [Qiita claudecode](https://qiita.com/yitaya/items/f1130fc860b33ef37016)
- **重要度**: 6/10
- **タグ**: claude-code, performance, prompt

---

## 2026-06-18

### Claude Code のコンテキストとトークン代を節約する実践ガイド。何が毎ターン乗っているかを測ってから減らす【2026年6月版】

Claude Code のコンテキストとトークン使用量を削減する実践的なガイド。/context コマンドで実際の使用状況を測定した結果、最大の原因は MCP ではなく会話履歴だったことが判明。/clear や /compact による履歴管理、CLAUDE.md と Skills の適切な振り分け、不要な MCP サーバーの削除など、測定結果に基づいた具体的な削減手法を解説。

- **ソース**: [Qiita claudecode](https://qiita.com/Rapls/items/df5a5dcff403343ad9c4)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, mcp

---

## 2026-05-29

### Spent 1,156,308,524 input tokens in May 🫣 Sharing what I learned

Reddit ユーザーが5月に11.5億トークンを消費した経験から、トークンの仕組みと節約方法を共有。トークンは言語の LEGO ピースのようなもので、1トークン≈4文字（英語）、100トークン≈75単語が目安。JSONは括弧や記号で多くのトークンを消費するため注意が必要。Claude トークナイザーツールでプロンプトを事前チェックすることを推奨。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1tqx8q5/spent_1156308524_input_tokens_in_may_sharing_what)
- **重要度**: 6/10
- **タグ**: claude-api, performance, pricing

---

## 2026-04-12

### Claude Max 20xプランでも足りないので、トークン節約のためにやったこと8選

Claude Max 20xプランでトークン使用枠を5時間以内に使い切ってしまう問題に対し、8つの節約施策を実施した事例。プラグイン・MCP・rules/agents/skillsの断捨離、コンテキスト圧縮、JupyterNotebookを.pyファイルに変換してjupytextで同期、セッションのこまめなリセットなどを実践。結果として使用枠を時間内に使い切らなくなった。トークン節約は単なるコスト削減でなく、Claudeのアウトプット品質向上にも寄与するコンテキストエンジニアリング・ハーネスエンジニアリングの実践例。

- **ソース**: [Qiita claude](https://qiita.com/sohei56/items/e3a1e38f4a0eb7918b2e)
- **重要度**: 7/10
- **タグ**: claude-code, performance, prompt

---

## 2026-04-05

### Claude Codeのトークン消費を半減させる5フェーズ運用術

Claude Codeのトークン消費を削減する実践的な5フェーズ運用術を解説。コンテキストを小さく保つことが重要で、/clearコマンドの活用、CLAUDE.mdの最適化、プランモードやサブエージェント機能の効果的な使用により、月間コストを大幅に削減できる。Sonnetファースト戦略や/btwコマンドによる履歴汚染防止など、具体的なテクニックを紹介。

- **ソース**: [Zenn claude](https://zenn.dev/yamato_snow/articles/8eff833984b842)
- **重要度**: 7/10
- **タグ**: claude-code

---

## 2026-03-22

### バイブコーディングでトークンを溶かさないための2つの工夫

Claude ProとGoogle AI Proを契約しバイブコーディングを始めた開発者が、トークン消費を抑える2つの工夫を紹介。1つ目は仕様書（spec.md）を作成してコンテキスト共有を効率化し、毎回のコードベース全体の読み込みを回避。2つ目は上位モデルを思考に、下位モデルを実装に使い分けることで、使用制限到達を防ぎつつ品質を維持。仕様書と明確な指示により、下位モデルでもコードを壊されるリスクが減少した。

- **ソース**: [Qiita claudecode](https://qiita.com/shockpan-web/items/852e962e14bdd2b98e70)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-22 | 自動生成 |
