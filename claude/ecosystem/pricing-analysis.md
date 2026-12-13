---
title: Pricing Analysis
category: ecosystem
subcategory: pricing-analysis
tags:
- claude-api
- claude-code
- mcp
- opus
- performance
- pricing
- sonnet
- 新機能
date: '2026-07-01'
updated: '2026-12-13'
sources:
- url: https://the-decoder.com/claude-sonnet-5-continues-anthropics-pattern-of-hiding-price-increases-behind-unchanged-token-rates
  title: Claude Sonnet 5 continues Anthropic's pattern of hiding price increases behind
    unchanged token rates
  date: '2026-07-01'
- url: https://zenn.dev/ryuka_lucas/articles/fable-token-saving
  title: Fable5はなぜ高額請求になるのか、「節約」は実測で逆効果だった
  date: '2026-07-10'
- url: https://the-decoder.com/anthropics-per-token-cost-runs-4-4-times-the-average-on-vercel-and-developers-keep-paying
  title: Anthropic's per-token cost runs 4.4 times the average on Vercel, and developers
    keep paying
  date: '2026-08-18'
- url: https://zenn.dev/syushy4328/articles/claude-cost-per-call-by-model
  title: Claudeを39日で5,522回呼んで、モデル別の実費を測ったら最大2倍だった
  date: '2026-11-03'
- url: https://zenn.dev/robinmin/articles/cheap-coding-agent-hidden-costs
  title: 安価なコーディング Agent の隠れたコスト：キャッシュ、ターン単位ルーティング、MCP 互換性
  date: '2026-12-12'
- url: https://zenn.dev/kakogenzai/articles/336990e9d8c031
  title: Claude Codeの料金は月$20のProから。上限次第でMax・Ultra
  date: '2026-12-13'
---






# Pricing Analysis

---

## 2026-12-13

### Claude Codeの料金は月$20のProから。上限次第でMax・Ultra

Claude Codeに単体料金はなく、Claudeの有料プラン（Pro / Max / Ultra / Team / Enterprise）に含まれるか、APIの従量課金で使う形になると整理した記事。Freeプランには含まれない。2026年12月12日時点の情報として、Proは月払い$20（年払いは月$17相当）、Maxは月$100、Ultraは月$200で5時間制限がなく週の枠はProの10倍と紹介している。使い方別のプラン選びの目安も示している。注意点として、環境変数 ANTHROPIC_API_KEY が設定されているとサブスクに加入していてもAPI課金になる。サブスクに切り替えるには /login を使う。

- **ソース**: [Zenn claude](https://zenn.dev/kakogenzai/articles/336990e9d8c031)
- **重要度**: 5/10
- **タグ**: claude-code, pricing, claude-api

---

## 2026-12-12

### 安価なコーディング Agent の隠れたコスト：キャッシュ、ターン単位ルーティング、MCP 互換性

Hacker News では Claude Code のサブスクから OpenRouter 経由の従量課金や安価なオープンウェイトモデルへ移行する議論が増えている。この記事は、モデルの単価が下がってもチーム運用では隠れたコストが生じると指摘する。具体的にはプロンプトキャッシュの失効、ターン単位ルーティングによるブラックボックスなコスト、MCP 互換性の断絶の三つである。OpenRouter のデータでは Agentic リクエストは平均 86,200 トークンで、入力のキャッシュ読み込み率は 91% に達した。GitHub は Copilot Fusion で、長いセッション中にモデルを切り替えると履歴全体が再課金されるため、キャッシュ安定性を制約としてルーティングを設計していると説明している。

- **ソース**: [Zenn mcp](https://zenn.dev/robinmin/articles/cheap-coding-agent-hidden-costs)
- **重要度**: 5/10
- **タグ**: pricing, claude-code, mcp

---

## 2026-11-03

### Claudeを39日で5,522回呼んで、モデル別の実費を測ったら最大2倍だった

自宅Botで39日間に5,522回Claudeを呼び出し、モデル別の実費を測定。最も安いモデルを1とすると最大1.6倍の差があり、「新しい=速い」「高い=遅い」という関係は成立しないことが実測で判明。同じ調子なら月$711相当になる計算だが、実際はサブスク枠で運用。モデル選択時は自分の使い方での実測が重要と結論。

- **ソース**: [Zenn claude](https://zenn.dev/syushy4328/articles/claude-cost-per-call-by-model)
- **重要度**: 6/10
- **タグ**: pricing, performance, sonnet

---

## 2026-08-18

### Anthropic's per-token cost runs 4.4 times the average on Vercel, and developers keep paying

Vercel の AI Gateway における Anthropic の利用状況分析。Anthropic は支出の 65.1% を占めるが、トークン使用量は 30% に過ぎず、トークン単価が他プロバイダーの 4.4 倍と高額。Claude Opus 4.8 に次いで Fable 5 が支出の 13.2% を占め、新規顧客の獲得に成功している。全体としてトークン量は 59% 増加したが、安価なモデルへのシフトにより平均単価は 13.6% 下落。

- **ソース**: [The Decoder Claude](https://the-decoder.com/anthropics-per-token-cost-runs-4-4-times-the-average-on-vercel-and-developers-keep-paying)
- **重要度**: 7/10
- **タグ**: pricing, opus, sonnet

---

## 2026-07-10

### Fable5はなぜ高額請求になるのか、「節約」は実測で逆効果だった

Claude Fable 5の高額請求事例を検証。Bun作者が11日間で約2,640万円、日本のCEOが数日で約300万円を消費した実例を紹介。2026年7月13日から完全従量課金へ移行する背景と、節約術が実測では逆効果だったことを明らかにしている。入力$10・出力$50/100万トークンで、Opus 4.8の2倍の料金体系。

- **ソース**: [Zenn claude](https://zenn.dev/ryuka_lucas/articles/fable-token-saving)
- **重要度**: 8/10
- **タグ**: pricing, claude-code, 新機能

---

## 2026-07-01

### Claude Sonnet 5 continues Anthropic's pattern of hiding price increases behind unchanged token rates

Claude Sonnet 5は独立テストでOpus 4.8を上回る性能を示したが、トークン消費量が前モデルの約40%増加し、タスクあたりのコストが1.20ドルから2.29ドルへ倍増。名目上のトークン単価は据え置きだが、実質的な価格上昇となっている。推論タスクでは依然として大規模モデルに劣る結果。

- **ソース**: [The Decoder Claude](https://the-decoder.com/claude-sonnet-5-continues-anthropics-pattern-of-hiding-price-increases-behind-unchanged-token-rates)
- **重要度**: 7/10
- **タグ**: sonnet, pricing, performance

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-07-01 | 自動生成 |
