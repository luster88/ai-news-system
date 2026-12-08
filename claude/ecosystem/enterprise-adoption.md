---
title: Enterprise Adoption
category: ecosystem
subcategory: enterprise-adoption
tags:
- claude-api
- claude-code
- cowork
- performance
- pricing
- 新機能
date: '2026-07-20'
updated: '2026-12-08'
sources:
- url: https://www.anthropic.com/news/ust-claude
  title: Jul 9, 2026 Case Study UST is bringing Claude to physical AI
  date: '2026-07-20'
- url: https://qiita.com/TheGateBreaker/items/e4091a0e9f30e548de90
  title: Anthropicは「安全性」を、企業導入の差別化に変えられたのか
  date: '2026-08-04'
- url: https://www.anthropic.com/news/barclays-scales-claude
  title: Oct 1, 2026 Announcements Barclays scales Claude to upgrade operations and
    improve client experience
  date: '2026-10-03'
- url: https://qiita.com/Sidejob/items/efb40704f8fa337ff636
  title: GPT-6・Gemini 3.8・Claude 5.1が出揃った2026年秋——企業AI基盤の選定で変えた4つの評価軸
  date: '2026-11-03'
- url: https://the-decoder.com/goldman-sachs-pulls-ai-coding-tools-from-traders-and-bankers
  title: Goldman Sachs pulls AI coding tools from traders and bankers
  date: '2026-11-03'
- url: https://the-decoder.com/anthropic-study-shows-the-hardest-part-of-adopting-ai-at-work-has-little-to-do-with-learning-the-tools
  title: Anthropic study shows the hardest part of adopting AI at work has little
    to do with learning the tools
  date: '2026-11-26'
- url: https://www.anthropic.com/research/redesigning-source-control
  title: Redesigning source control at Anthropic
  date: '2026-12-08'
---






# Enterprise Adoption

---

## 2026-12-08

### Redesigning source control at Anthropic

Anthropic は社内で Claude がコードを書く速度が飛躍的に向上した結果、ボトルネックがソース管理・ビルド・CI などの人間規模向け開発基盤に移ったと説明している。1日あたりのマージ数は2026年5月の約2,500件から9月には3万件超へ増加した。これに対応するため、独自のバージョン管理システム Scion を構築し、5か月でモノレポを git から完全移行した。あわせてコードレビュー画面 Antique、コード検索、ソース管理向け IAM なども提供している。本記事では特に Scion の構築過程に焦点を当てており、AI コーディングが普及した組織が将来直面する課題の先行事例として位置づけられている。

- **ソース**: [Anthropic Engineering](https://www.anthropic.com/research/redesigning-source-control)
- **重要度**: 6/10
- **タグ**: claude-code, performance, 新機能

---

## 2026-11-26

### Anthropic study shows the hardest part of adopting AI at work has little to do with learning the tools

Anthropic の経済チームが58社66件のインタビューを通じて約300のAI活用事例を調査した「Working with AI」レポートを公開。55%のケースで生産性や品質向上が見られた一方、19%は明確なビジネス価値を生んでいない。最大の障壁は技術習得ではなく、AIの出力をレビューする人的リソース不足（49件）、従業員の抵抗（43件）、専門家レビューの必要性（42件）など組織内部の課題であることが判明。外部の規制や顧客の懐疑よりも、社内のボトルネックが実導入の最大の壁となっている。

- **ソース**: [The Decoder Claude](https://the-decoder.com/anthropic-study-shows-the-hardest-part-of-adopting-ai-at-work-has-little-to-do-with-learning-the-tools)
- **重要度**: 7/10
- **タグ**: cowork, performance

---

## 2026-11-03

### GPT-6・Gemini 3.8・Claude 5.1が出揃った2026年秋——企業AI基盤の選定で変えた4つの評価軸

2026年9月に Claude 5.1、Gemini 3.8、GPT-6 が連続リリースされた状況を受け、大企業での AI 基盤選定の評価軸が変化。従来の「最高性能」から「業務適合性」へシフトし、ガバナンス（バージョン管理・影響範囲把握）とマルチモデル前提の設計が重要になった。Claude 5.1 は Dify や Claude Code と統合され、コード生成では Anthropic 系の安定性が評価されている。

- **ソース**: [Qiita claude](https://qiita.com/Sidejob/items/efb40704f8fa337ff636)
- **重要度**: 7/10
- **タグ**: claude-code, pricing, cowork

---

### Goldman Sachs pulls AI coding tools from traders and bankers

Goldman Sachsが、Anthropic の Claude Code や GitHub Copilot などの AI コーディングツールを、トレーダーや銀行員から取り上げ、エンジニアのみに利用を制限しました。7月には CIO がノンテクニカルスタッフによる「vibe coding」を称賛していましたが、生産性とリスク管理を理由に方針を転換。実験段階は終了し、長期的に活用できる専門職に限定する方針です。

- **ソース**: [The Decoder Claude](https://the-decoder.com/goldman-sachs-pulls-ai-coding-tools-from-traders-and-bankers)
- **重要度**: 7/10
- **タグ**: claude-code, cowork, 新機能

---

## 2026-10-03

### Oct 1, 2026 Announcements Barclays scales Claude to upgrade operations and improve client experience

英国の大手銀行バークレイズが、Anthropic との戦略的提携を拡大し、Claude を全社的に展開すると発表。ソフトウェア開発の加速、レガシーシステムの近代化、業務効率化を目的とし、2026年末までに開発者の50%が Claude Code を採用、2027年には過半数のエンジニアが利用する見込み。高度に規制された金融機関における責任あるAI導入の事例として、顧客サービスの向上と業務プロセスの変革を目指す。

- **ソース**: [Anthropic News](https://www.anthropic.com/news/barclays-scales-claude)
- **重要度**: 8/10
- **タグ**: claude-code, 新機能, cowork

---

## 2026-08-04

### Anthropicは「安全性」を、企業導入の差別化に変えられたのか

Anthropicが国防総省の契約条件変更要求を倫理的理由で拒否した事例と、2026年の企業導入シェアがOpenAIを逆転した観測結果を基に、「安全性を差別化要因とする戦略」の有効性を検証。ただしシェア拡大の理由はコーディング性能など他の要因でも説明可能であり、安全性単独の効果は依然として明確には測定できていない。Ramp社のデータでは企業導入シェアが34.4%に達し、コーディング用途では54%のシェアを獲得。

- **ソース**: [Qiita claude](https://qiita.com/TheGateBreaker/items/e4091a0e9f30e548de90)
- **重要度**: 7/10
- **タグ**: pricing, performance, claude-api

---

## 2026-07-20

### Jul 9, 2026 Case Study UST is bringing Claude to physical AI

USTがClaudeを物理AI領域に導入し、半導体や自動車、製造業の設計検証・チップ検証・工場運用プロセスに活用。Claude Codeが回路図を読み取りテストを自動生成し、設計上の欠陥を早期発見することで、製造コストの削減を実現。USTは全世界で2万人のエンジニアにClaude研修を実施中。

- **ソース**: [Anthropic News](https://www.anthropic.com/news/ust-claude)
- **重要度**: 7/10
- **タグ**: claude-code, 新機能, cowork

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-07-20 | 自動生成 |
