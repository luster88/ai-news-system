---
title: Pricing Comparison
category: ecosystem
subcategory: pricing-comparison
tags:
- claude-api
- claude-code
- claude-console
- copilot
- cowork
- cursor
- opus
- pricing
- sonnet
date: '2026-04-16'
updated: '2026-12-20'
sources:
- url: https://ai-heartland.com/explain/claude-api-pricing-calculator-2026
  title: Claude API 料金を徹底比較｜Anthropic全モデル月額コスト計算シミュレーター【2026年版】
  date: '2026-04-16'
- url: https://zenn.dev/t_tokunaga/articles/2026-01-01-ai-model-stack-cost-breakdown-2025-12
  title: 個人開発のAI API利用構成と2025年12月の課金額を公開する（サブスク＋API連携）
  date: '2026-05-02'
- url: https://qiita.com/ochtum/items/8fd5952e920da136dd94
  title: 【第一回】2026年5月時点のAIコーディングエージェントまとめ
  date: '2026-05-23'
- url: https://www.reddit.com/r/ClaudeAI/comments/1uj22cw/have_i_been_lighting_1kmonth_on_fire_buying
  title: Have I been lighting ~$1k/month on fire buying Claude API credits instead
    of just getting Max?
  date: '2026-06-29'
- url: https://www.reddit.com/r/ClaudeAI/comments/1wbux15/chatgpt_20_plan_vs_claude_20_plan
  title: Chatgpt $20 plan VS Claude $20 plan
  date: '2026-09-09'
- url: https://zenn.dev/sakidori/articles/20261011-chatgpt-gemini-claude-price-and-data
  title: ChatGPT・Gemini・Claude の料金とデータの扱い：チャットとAPIの比較表
  date: '2026-10-14'
- url: https://zenn.dev/cauchye_asia/articles/e99a1a03fdcad5
  title: 月1億トークンの試算で$20〜$2,000の100倍差｜モデル7構成の月額をPythonで比較して分かった節約の順番
  date: '2026-10-14'
- url: https://www.reddit.com/r/ClaudeAI/comments/1xhp4o7/is_claude_pro_actually_worth_it_or_is_the_free
  title: Is Claude Pro actually worth it, or is the free plan enough? (As a student
    on a tight budget)
  date: '2026-10-29'
- url: https://zenn.dev/sunsiyuan/articles/coding-plan-comparison-jp
  title: コーディング月額プランを比較する（GLM、Kimi、Claude、DeepSeek）
  date: '2026-12-13'
- url: https://qiita.com/whitemarshall/items/60ae30141c113e95d731
  title: GPT-6.3 AstraとClaude Fable 5.2を比較する：長文入力とコード修正で変わるAPI費用
  date: '2026-12-14'
- url: https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html
  title: Don't Pay Claude API Rates
  date: '2026-12-20'
---










# Pricing Comparison

---

## 2026-12-20

### Don't Pay Claude API Rates

筆者が Claude API の料金は性能に見合わず割高だと主張するブログ記事。Artificial Analysis の Intelligence Index を使い、同等の知能水準でタスクあたりのコストを比較すると、Anthropic の API は他社モデルより大きく高く、プラットフォームとして使われる価格設定になっていないと指摘している。筆者は自身のベンチマーク分析から Claude を外したとしている。ベンチマークの限界や価格・モデルが変わりうる点にも触れているが、結論としては API 利用を避けるよう勧めている。

- **ソース**: [Hacker News Claude](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html)
- **重要度**: 4/10
- **タグ**: claude-api, pricing, opus

---

## 2026-12-14

### GPT-6.3 AstraとClaude Fable 5.2を比較する：長文入力とコード修正で変わるAPI費用

GPT-6.3 AstraとClaude Fable 5.2のAPI費用を、長文入力としきい値の観点から比較した記事。通常単価は両モデルとも入力8ドル・出力40ドル（100万トークンあたり）だが、Astraは入力が272,000トークンを超えるとリクエスト全体に入力16ドル・出力60ドルが適用される。Fableは100万トークンのコンテキスト内なら通常単価のまま。20万トークンの依頼9件と30万トークンの依頼1件の例では、平均で見るとどちらも20.80ドルだが、1件ずつ計算するとFableは20.80ドル、Astraは23.40ドルになる。対策として、利用記録に単価区分の列を追加して行ごとに費用を出してから集計すること、トークン数はモデルごとに実測すること、長いファイルを機械的に分割しないことを挙げている。外部ゲートウェイの接続手順への誘導を含み、本文は途中で終わっている。

- **ソース**: [Qiita claude](https://qiita.com/whitemarshall/items/60ae30141c113e95d731)
- **重要度**: 4/10
- **タグ**: pricing, claude-api, claude-code

---

## 2026-12-13

### コーディング月額プランを比較する（GLM、Kimi、Claude、DeepSeek）

GLM、Kimi、MiniMax、Claude、ChatGPT (Codex) のコーディング月額プランについて、対応ツールと課金方式の違いを整理した比較記事。Kimi と Claude は Claude Code 向け、ChatGPT Plus/Pro は Codex 向けで、両方に対応する月額プランは GLM と MiniMax のみとしている。DeepSeek は月額プランがなく従量課金のみで、ピーク時間帯は単価が2倍になる。代替として、DeepSeek を公式価格の55%オフで使える HaryAI という外部サービスも紹介しているが、記事には自社サービスへの誘導の性格がある。月額プランは上限近くまで使うなら割安だが、5時間や週ごとの上限がある点がトレードオフとされる。

- **ソース**: [Zenn claudecode](https://zenn.dev/sunsiyuan/articles/coding-plan-comparison-jp)
- **重要度**: 4/10
- **タグ**: claude-code, pricing, cursor

---

## 2026-10-29

### Is Claude Pro actually worth it, or is the free plan enough? (As a student on a tight budget)

チリの大学生が、スペイン語教師を目指して学習資料作成やエッセイ執筆にClaudeを利用しており、無料プランからClaude Proへのアップグレードを検討中。月20ドルは発展途上国の学生にとって大きな出費であり、無料プランの週次利用制限がProよりも有利という4ヶ月前の情報が今も有効かを確認したいと質問。学術目的での両プラン利用経験者からのアドバイスを求めている。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1xhp4o7/is_claude_pro_actually_worth_it_or_is_the_free)
- **重要度**: 4/10
- **タグ**: pricing, claude-console, cowork

---

## 2026-10-14

### ChatGPT・Gemini・Claude の料金とデータの扱い：チャットとAPIの比較表

ChatGPT、Gemini、Claudeの3社について、チャット月額プランとAPI従量課金の料金体系とデータ利用ポリシーを2026年10月時点で比較。個人向けチャットは月20ドル前後で横並びだが、データの扱いはChatGPT・Geminiが既定で学習利用、Claudeは許可制。API価格は同世代モデルでほぼ一致し、gpt-6.1-solとSonnet 5.5が入力2ドル・出力10ドル、Gemini 3.1 Proのみ入力2ドル・出力12ドルでやや安価。法人向けはChatGPT BusinessとClaude Teamが月25ドル（年払い20ドル）で完全一致している。

- **ソース**: [Zenn claude](https://zenn.dev/sakidori/articles/20261011-chatgpt-gemini-claude-price-and-data)
- **重要度**: 7/10
- **タグ**: pricing, claude-api, claude-console

---

### 月1億トークンの試算で$20〜$2,000の100倍差｜モデル7構成の月額をPythonで比較して分かった節約の順番

月1億トークンの利用を想定した7つのAIモデルの料金比較記事。最安のGPT-6 Lunaが$20、最高のClaude Fable 5.1が$2,000と100倍の差。Claude Sonnet 5.5は$400、Opus 5.5は$800。Gemini 3.8 Flashは導入価格$150だが2027年1月から$300に値上げ。単価だけでなく1タスクあたりのトークン消費量も考慮が必要で、節約は「モデル選び→トークン削減→キャッシュ活用」の順に検討すべきと解説。

- **ソース**: [Zenn claude](https://zenn.dev/cauchye_asia/articles/e99a1a03fdcad5)
- **重要度**: 6/10
- **タグ**: pricing, sonnet, opus

---

## 2026-09-09

### Chatgpt $20 plan VS Claude $20 plan

コンピュータサイエンス専攻の学生が、ChatGPT と Claude の月額20ドルプランのどちらを選ぶべきか Reddit で質問している。主にコーディング用途で、より多くの使用量と高品質な作業を求めており、予算の制約から1つしか選べない状況。コミュニティからのアドバイスを求める典型的な比較相談スレッド。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1wbux15/chatgpt_20_plan_vs_claude_20_plan)
- **重要度**: 4/10
- **タグ**: pricing, copilot, claude-code

---

## 2026-06-29

### Have I been lighting ~$1k/month on fire buying Claude API credits instead of just getting Max?

月額1000ドル相当のClaude API クレジットを購入しているユーザーが、Claude Max（月額200ドル）への切り替えを検討している。コーディング用途での利用において、API直接購入とMaxサブスクリプションのコスト比較を議論。5時間ウィンドウや週次制限がヘビーユーザーに与える影響や、どちらが実際にコスト効率が良いかをコミュニティに問いかけている。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1uj22cw/have_i_been_lighting_1kmonth_on_fire_buying)
- **重要度**: 6/10
- **タグ**: pricing, claude-api, claude-code

---

## 2026-05-23

### 【第一回】2026年5月時点のAIコーディングエージェントまとめ

2026年5月時点でのAIコーディングエージェント導入検討者向けに、OpenAI API、Claude API、GitHub Copilotの料金体系を比較した記事。単純な料金比較ではなく、作業内容や使い分けによって実質コストが変わることを解説し、トークン単位での課金の仕組みやAI creditsの概念を説明している。セキュリティ懸念層にも導入検討の動きが広がっている状況を背景として取り上げている。

- **ソース**: [Qiita claude](https://qiita.com/ochtum/items/8fd5952e920da136dd94)
- **重要度**: 6/10
- **タグ**: pricing, claude-api, copilot

---

## 2026-05-02

### 個人開発のAI API利用構成と2025年12月の課金額を公開する（サブスク＋API連携）

個人開発者が2025年12月のAI API利用状況を公開。OpenAI APIで約6.52億トークン・$184.85（約27,700円）を使用し、前月比$12.92減。基本はChatGPT PlusやClaude Proのサブスクを使い、制限時や自動化時のみAPIを利用するハイブリッド運用を実践。研究室プロジェクト、レポート確認、個人制作が主な用途で、サブスクとAPIの切り分けを意識し始めている。

- **ソース**: [Zenn claude](https://zenn.dev/t_tokunaga/articles/2026-01-01-ai-model-stack-cost-breakdown-2025-12)
- **重要度**: 4/10
- **タグ**: pricing, claude-api, cowork

---

## 2026-04-16

### Claude API 料金を徹底比較｜Anthropic全モデル月額コスト計算シミュレーター【2026年版】

Claude APIの2026年版料金体系を解説し、全12モデルの価格比較と月額コスト計算シミュレーターを提供。プロンプトキャッシュやBatch APIを活用することで最大90%のコスト削減が可能。Sonnet 4.6をベースに、タスク難易度に応じたモデルルーティング戦略が推奨されている。チャットボット、コード生成、文書処理など実際のユースケース別のコスト試算も掲載。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/claude-api-pricing-calculator-2026)
- **重要度**: 7/10
- **タグ**: pricing, claude-api, sonnet

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-16 | 自動生成 |
