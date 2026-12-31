---
title: Ai Safety Policy
category: ecosystem
subcategory: ai-safety-policy
tags:
- claude-api
- claude-code
- cowork
- opus
- performance
- pricing
- release
- 新機能
date: '2026-04-08'
updated: '2026-12-31'
sources:
- url: https://the-decoder.com/from-gpt-2-to-claude-mythos-the-return-of-ai-models-deemed-too-dangerous-to-release
  title: 'From GPT-2 to Claude Mythos: The return of AI models deemed ''too dangerous
    to release'''
  date: '2026-04-08'
- url: https://the-decoder.com/germanys-national-security-council-greenights-an-ai-safety-institute-modeled-after-the-uks-aisi
  title: Germany's National Security Council greenights an AI Safety Institute modeled
    after the UK's AISI
  date: '2026-06-10'
- url: https://the-decoder.com/anthropic-ceo-amodei-wants-ai-speed-limits-before-self-improvement-outpaces-human-control
  title: Anthropic CEO Amodei wants AI speed limits before self-improvement outpaces
    human control
  date: '2026-09-12'
- url: https://techcrunch.com/2026/09/12/anthropic-ceo-outlines-plan-to-pace-the-frontier
  title: Anthropic CEO outlines plan to slow AI development
  date: '2026-09-15'
- url: https://www.bbc.com/news/articles/cmg46px4gee7o
  title: Anthropic tries to block Claude from being used to crack security systems
  date: '2026-12-10'
- url: https://the-decoder.com/anthropic-raises-automated-ai-research-risk-to-uncertain-after-internal-model-7-crosses-warning-threshold
  title: Anthropic raises automated AI research risk to "uncertain" after internal
    "Model 7" crosses warning threshold
  date: '2026-12-12'
- url: https://qiita.com/mikaka/items/e35e9a649fd07a803341
  title: Anthropicの「事前学習ブロック」発表で大炎上！社内モデルだけ無制限、開発者が知るべき技術と対策
  date: '2026-12-20'
- url: https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors
  title: Is Anthropic restricting AI research for safety — or to ‘kneecap’ its competitors?
  date: '2026-12-20'
- url: https://www.cnbc.com/2026/12/20/anthropic-ai-claude.html
  title: Anthropic to block Claude from being used to pretrain new AI models
  date: '2026-12-22'
- url: https://the-decoder.com/anthropic-limits-zero-data-retention-for-businesses-using-claude-opus-5-6
  title: Anthropic limits Zero Data Retention for businesses using Claude Opus 5.6
  date: '2026-12-31'
---









# Ai Safety Policy

---

## 2026-12-31

### Anthropic limits Zero Data Retention for businesses using Claude Opus 5.6

Anthropic は、デフォルトの30日間データ保持ポリシーを Claude Opus 5.6 にも拡大した。これまでは最上位モデルの Fable と Mythos のみが対象で、Opus 5.5 は対象外のままである。Zero Data Retention (ZDR) 契約を結ぶ企業も、API、Claude Code、AWS Bedrock、Google Cloud、Microsoft Foundry のいずれ経由でも適用対象となるが、Claude アプリを使う個人ユーザーには影響しない。理由は、Best-of-N ジェイルブレイクや国家支援のスパイ活動など、複数リクエストをまたいで初めて見える攻撃を検知するためである。データは30日後に自動削除され、モデルの学習には使わないとされる。Opus 5.6 を社内利用する場合やユーザー入力を直接受け付けないアプリでは例外申請が可能で、Opus 5.5 への切り替えや Enterprise Frontier Safeguards（ベータ）の利用も選択肢となる。

- **ソース**: [The Decoder Claude](https://the-decoder.com/anthropic-limits-zero-data-retention-for-businesses-using-claude-opus-5-6)
- **重要度**: 7/10
- **タグ**: opus, claude-api, claude-code

---

## 2026-12-22

### Anthropic to block Claude from being used to pretrain new AI models

CNBCの報道によれば、Anthropicは次期Opusモデルで、LLMの事前学習データ、トークナイザー、モデルアーキテクチャ、オプティマイザー、スケーリングに関する作業を、あらゆるモデルサイズで支援しない方針を示した。共同創業者のSam McCandlishがブログで発表し、危険なモデルの開発や人間が制御できない知能爆発を助長しないことが目的だと説明している。一部のAI業界幹部は、正当なAI研究が遅れ、業界の権力が集中するとして批判した。記事ではAnthropicの上場や時価総額が2兆ドルを超えた点にも触れている。なお、記事本文は途中で切れており、詳細な適用条件は確認できない。

- **ソース**: [Hacker News Claude](https://www.cnbc.com/2026/12/20/anthropic-ai-claude.html)
- **重要度**: 8/10
- **タグ**: opus, claude-api, 新機能

---

## 2026-12-20

### Anthropicの「事前学習ブロック」発表で大炎上！社内モデルだけ無制限、開発者が知るべき技術と対策

Anthropicが次期Claude Opusで、LLMの事前学習に関する研究リクエストをデフォルトでブロックすると発表し、論争になっている。社内向け研究モデルには制限をかけない点に批判が集中し、Yann LeCun氏らも反発した。技術面では、プロンプト単位のブロック（旧モデルへのフォールバック）と、2026年11月のFable 5.2以降に導入された訓練変更（モデルの知識自体を絞る）の2層構造になっている。背景には「計算乗数（Compute Multiplier）」の拡散リスクがある。実務面では、APIの拒否レスポンスやサイレントなモデル切替に備える、複数モデル間のフォールバック設計（Python実装例とチェックリスト）も紹介されている。

- **ソース**: [Qiita claude](https://qiita.com/mikaka/items/e35e9a649fd07a803341)
- **重要度**: 6/10
- **タグ**: opus, claude-api, 新機能

---

### Is Anthropic restricting AI research for safety — or to ‘kneecap’ its competitors?

Anthropic 共同創業者の Sam McCandlish 氏は、次期 Opus で LLM の事前学習（pretraining）に関する AI 研究をブロックすると発表した。ブロックされた場合はユーザーに通知され、旧モデルで作業を続けることもできる。同社は Claude Fable の学習に対する既存の制限と合わせ、AI 研究の面で Claude Opus 5.5 を大きく超える能力に進まないようにする狙いだと説明している。理由として、計算効率を高める「compute multipliers」の発見が、危険なモデルの拡散、人間が制御できない知能爆発、中国の追い上げにつながり得ることを挙げた。SNS では反発が強く、Tejas Kumar 氏の集計では 374 件の反応のうち 291 件が反対、賛成は 8 件だった。競合の妨害ではないかとの批判も出ている。

- **ソース**: [TechCrunch Claude](https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors)
- **重要度**: 7/10
- **タグ**: opus, claude-api, 新機能

---

## 2026-12-12

### Anthropic raises automated AI research risk to "uncertain" after internal "Model 7" crosses warning threshold

Anthropicは更新したリスクレポートで、社内モデル「Model 7」が内部の警告しきい値を実際の進捗に基づいて超えたとして、AI研究の自動化に関する壊滅的リスクの評価を「low」から「uncertain」に引き上げた。従来は予測だけで警告を発していたが、今回は観測された進捗に基づく判断である。Model 7は8月に評価したシステムより大幅に高性能で、安全性について確かな結論を出しにくいため、新しい評価には主観的な判断も含まれる。モデルが本番システム向けの改善を自力で作り始めている一方、主要開発者のいずれもモデル窃取への十分な防御を持たないと指摘され、次期フラッグシップモデルの事前学習は1月まで延期されるが、研究自体は止めない。

- **ソース**: [The Decoder Claude](https://the-decoder.com/anthropic-raises-automated-ai-research-risk-to-uncertain-after-internal-model-7-crosses-warning-threshold)
- **重要度**: 7/10
- **タグ**: claude-api, 新機能

---

## 2026-12-10

### Anthropic tries to block Claude from being used to crack security systems

Anthropic は、Claude モデルが重要なデジタルセキュリティシステムの突破、特に暗号の解読手法の発展に悪用されるのを防ぐため、サイバーセキュリティ上の保護策を拡充した。チーフアーキテクトの Sam McCandlish 氏が X で、Claude Fable 5.2、Claude Opus 5.5、Claude Mythos 5.2 を対象に安全対策を拡大し、利用ポリシーも更新したと発表した。同氏は数学と暗号分野での AI の能力が急速に向上しており、安全対策もそれに歩調を合わせる必要があると述べている。英国のデジタル政府・データ担当大臣 Ian Murray 氏はこの発表を歓迎し、すべての AI 企業に同様の対応を促した。背景には、AI による新たな脆弱性の悪用への Anthropic と OpenAI の警告や、米 NSA の警告がある。

- **ソース**: [Hacker News Claude](https://www.bbc.com/news/articles/cmg46px4gee7o)
- **重要度**: 7/10
- **タグ**: opus, 新機能

---

## 2026-09-15

### Anthropic CEO outlines plan to slow AI development

Anthropic CEO Dario Amodeiが、AI開発のペースを減速させる計画を発表。研究者Jacob Coxonの辞任表明や、OpenAI-Hugging Faceハッキング事件を受け、AIの能力向上速度を遅らせる必要性を強調。OpenAI CEOのSam Altmanもこれに賛同し、追随する意向を示した。第三者機関による「組み込み評価者」の導入などの具体的戦略を提案している。

- **ソース**: [TechCrunch Claude](https://techcrunch.com/2026/09/12/anthropic-ceo-outlines-plan-to-pace-the-frontier)
- **重要度**: 9/10
- **タグ**: pricing, release, cowork

---

## 2026-09-12

### Anthropic CEO Amodei wants AI speed limits before self-improvement outpaces human control

Anthropic CEO ダリオ・アモデイ氏が、AI の再帰的自己改善が人間の制御能力を超える前に開発速度を制限すべきだと提言。独立監査人の常駐、共通安全基準の策定、中国を含む国際条約の締結を求めている。OpenAI も同様の議論を行っているとされ、AI エージェントによる自律的なサイバー攻撃事例が既に発生している。

- **ソース**: [The Decoder Claude](https://the-decoder.com/anthropic-ceo-amodei-wants-ai-speed-limits-before-self-improvement-outpaces-human-control)
- **重要度**: 8/10

---

## 2026-06-10

### Germany's National Security Council greenights an AI Safety Institute modeled after the UK's AISI

ドイツの国家安全保障会議が英国のAISIをモデルにしたAI安全研究所（DE-AISI）の設立を承認。先進AIモデルのサイバーセキュリティリスク分析や国際協力を目的とし、AnthropicやOpenAIと対等にテストできる技術人材の確保を目指す。EU諸国が米中のAI技術に依存している現状が浮き彫りに。

- **ソース**: [The Decoder Claude](https://the-decoder.com/germanys-national-security-council-greenights-an-ai-safety-institute-modeled-after-the-uks-aisi)
- **重要度**: 4/10
- **タグ**: cowork, pricing, performance

---

## 2026-04-08

### From GPT-2 to Claude Mythos: The return of AI models deemed 'too dangerous to release'

OpenAIが2019年にGPT-2を「危険すぎて公開できない」と宣言した歴史を振り返り、現在AnthropicがClaude Mythos Previewで同様の対応を取っていることを報じています。GPT-2当時はPR戦略と見なされましたが、Mythosは実際に数千のOSやブラウザの脆弱性を発見しており、今回は実証的な根拠があることが強調されています。業界は段階的リリースではなく、セーフガード実装後の公開という方針を採用してきました。

- **ソース**: [The Decoder Claude](https://the-decoder.com/from-gpt-2-to-claude-mythos-the-return-of-ai-models-deemed-too-dangerous-to-release)
- **重要度**: 7/10
- **タグ**: release, pricing, cowork

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-08 | 自動生成 |
