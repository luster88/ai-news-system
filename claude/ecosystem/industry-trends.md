---
title: Industry Trends
category: ecosystem
subcategory: industry-trends
tags:
- claude-code
- cowork
- mcp
- performance
- pricing
- prompt
- 新機能
date: '2026-05-12'
updated: '2027-01-01'
sources:
- url: https://the-decoder.com/tokenmaxxing-spreads-at-amazon-as-employees-game-internal-ai-leaderboards
  title: '"Tokenmaxxing" spreads at Amazon as employees game internal AI leaderboards'
  date: '2026-05-12'
- url: https://the-decoder.com/nobel-laureates-and-ai-leaders-warn-the-window-to-prepare-for-ais-economic-impact-is-closing-fast
  title: Nobel laureates and AI leaders warn the window to prepare for AI's economic
    impact is closing fast
  date: '2026-07-13'
- url: https://the-decoder.com/top-ai-experts-badly-underestimated-how-fast-the-field-is-moving-study-finds
  title: Top AI experts badly underestimated how fast the field is moving, study finds
  date: '2026-09-25'
- url: https://the-decoder.com/google-drops-gems-for-skills-joining-openai-and-anthropic-in-the-shift-to-agent-ready-prompt-formats
  title: Google drops Gems for Skills, joining OpenAI and Anthropic in the shift to
    agent-ready prompt formats
  date: '2026-10-01'
- url: https://techcrunch.com/2026/11/26/as-anthropic-ipos-grand-theft-auto-vi-proves-why-efficiency-isnt-a-virtue
  title: Grand Theft Auto VI proves why efficiency isn’t a virtue
  date: '2026-11-27'
- url: https://www.anthropic.com/institute/scaling-agents
  title: Evidence from scaling agents at Anthropic
  date: '2026-12-15'
- url: https://the-decoder.com/openai-shows-the-ai-self-optimization-potential-anthropic-warned-about
  title: OpenAI shows the AI self-optimization potential Anthropic warned about
  date: '2026-12-21'
- url: https://zenn.dev/ncdc/articles/07dd2eed07538a
  title: 2026、AIエージェントに関する話。
  date: '2027-01-01'
---








# Industry Trends

---

## 2027-01-01

### 2026、AIエージェントに関する話。

2026年を振り返り、MCPサーバーやAIエージェントアプリの開発経験から、アプリとエージェントの関係の今後を考察した記事。MCP Appsでチャット内に独自画面を出せ、10月のハッカソン製地図アプリはLLMを内蔵せず推論をClaudeに任せる構成だった。11月にはapp tools（プレビュー）とSkills over MCP（ベータ）が使えるようになり、業務アプリの実用性が高まったと述べる。今後は多くのアプリがClaudeやChatGPTのような汎用エージェント内でツールとして動くようになると予想している。

- **ソース**: [Zenn mcp](https://zenn.dev/ncdc/articles/07dd2eed07538a)
- **重要度**: 4/10
- **タグ**: mcp, claude-code, 新機能

---

## 2026-12-21

### OpenAI shows the AI self-optimization potential Anthropic warned about

OpenAIは、Etched社の専用AIチップ「Sohu」向けに、学習データに含まれない技術文書だけを頼りに、AIモデルがKimi K3用の計算カーネルを28時間で書き上げたと発表した。生成コードは当該演算の推定性能上限の97%に達したという。また、専門家とAIが共同で最適化済みのシステムに対しても、Kimi K3の入力処理スループットを30時間で14.2%向上させ、Deepseek-V3.1の出力生成を並列度に応じて27〜116%高速化した。記事は、AIがAI自身の開発を加速するというAnthropicの警告してきたフィードバックループを示す事例だと位置づけている。Anthropicが外部ユーザーによるこの種のタスクを制限していることの是非にも触れているが、Claude自体の機能変更ではなく、競合他社の動向と業界の議論に関する記事である。

- **ソース**: [The Decoder Claude](https://the-decoder.com/openai-shows-the-ai-self-optimization-potential-anthropic-warned-about)
- **重要度**: 4/10
- **タグ**: performance

---

## 2026-12-15

### Evidence from scaling agents at Anthropic

Anthropic が社内でのエージェントチーム運用の実態を公開した研究記事。2026年10月時点で最も利用される社内エージェント基盤では同時に約43,000のエージェントが稼働し、従業員約5,300人を大きく上回る。エージェントの約4分の3が10体以上のチームで動き、人間が1週間以上かかる長時間タスクの割合は3月の4%から10月に約70%へ増加した。チーム規模を拡大すると、わずかな追加計算量で同じ性能にはるかに速く到達できる（「チームスケーリング係数」）ことが示され、AI研究以外の科学分野でも高速化の兆しがあるとしている。

- **ソース**: [Anthropic Research](https://www.anthropic.com/institute/scaling-agents)
- **重要度**: 7/10
- **タグ**: performance, 新機能

---

## 2026-11-27

### Grand Theft Auto VI proves why efficiency isn’t a virtue

Grand Theft Auto VIが生成AI不使用で開発された最後の大作ゲームになる可能性があるという記事。同時期にAnthropicがIPOを達成し、AI時代の転換点を象徴する出来事として対比されている。GTA VIは発売初日に37.9億ドルを売り上げ、史上最大のエンターテインメントイベントとなった。

- **ソース**: [TechCrunch Claude](https://techcrunch.com/2026/11/26/as-anthropic-ipos-grand-theft-auto-vi-proves-why-efficiency-isnt-a-virtue)
- **重要度**: 4/10
- **タグ**: pricing

---

## 2026-10-01

### Google drops Gems for Skills, joining OpenAI and Anthropic in the shift to agent-ready prompt formats

GoogleがGeminiチャットで「Skills」を全世界展開。これはOpenAIやAnthropicに続く、エージェント対応プロンプト形式への移行を示す。SkillsはGems（Custom GPTsに相当）を置き換え、Anthropic発の標準形式を採用。ユーザーは「/」でSkillを呼び出し、複数のSkillを連鎖可能。Gemsは2027年までに段階的に終了し、自動的にSkillsへ変換される。

- **ソース**: [The Decoder Claude](https://the-decoder.com/google-drops-gems-for-skills-joining-openai-and-anthropic-in-the-shift-to-agent-ready-prompt-formats)
- **重要度**: 7/10
- **タグ**: prompt, 新機能, cowork

---

## 2026-09-25

### Top AI experts badly underestimated how fast the field is moving, study finds

FRI（予測研究所）の調査によると、トップAI専門家やスーパー予測者たちは、AIの進歩速度を大幅に過小評価していたことが判明。数学オリンピック金メダルレベル到達は専門家予測より5年早く、スーパー予測者予測より10年早く実現。ウイルス学やサイバーセキュリティ分野でも同様に、実際の進歩は予測を大きく上回った。経済予測も保守的すぎたとされる。

- **ソース**: [The Decoder Claude](https://the-decoder.com/top-ai-experts-badly-underestimated-how-fast-the-field-is-moving-study-finds)
- **重要度**: 7/10
- **タグ**: performance, cowork, 新機能

---

## 2026-07-13

### Nobel laureates and AI leaders warn the window to prepare for AI's economic impact is closing fast

ノーベル賞受賞者と AI リーダー200名以上が、AI の経済的影響に備える時間が急速に失われていると警告する共同声明を発表。AI は今後10年で「産業革命を超える規模の変革」を引き起こす可能性があるが、その時間枠は極めて短い。声明には経済学者や Google、Anthropic、OpenAI の代表者が署名し、大規模な雇用喪失のリスクと生活水準向上の可能性の両面を指摘している。

- **ソース**: [The Decoder Claude](https://the-decoder.com/nobel-laureates-and-ai-leaders-warn-the-window-to-prepare-for-ais-economic-impact-is-closing-fast)
- **重要度**: 4/10
- **タグ**: cowork, pricing, performance

---

## 2026-05-12

### "Tokenmaxxing" spreads at Amazon as employees game internal AI leaderboards

Amazon社内でAIツール「MeshClaw」の利用状況を追跡するリーダーボードが導入された結果、従業員が不必要なタスクを自動化してトークン消費量を人為的に増やす「Tokenmaxxing」行為が広がっている。同社は開発者の80%以上に週次でのAI利用を求めており、トークン消費量が実質的に評価指標化している。Meta社でも同様の問題が発生しており、トークン消費量が実際の生産性向上の指標として不適切であることが指摘されている。

- **ソース**: [The Decoder Claude](https://the-decoder.com/tokenmaxxing-spreads-at-amazon-as-employees-game-internal-ai-leaderboards)
- **重要度**: 6/10
- **タグ**: performance, cowork, 新機能

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-05-12 | 自動生成 |
