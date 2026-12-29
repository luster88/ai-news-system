---
title: Prompt Caching Optimization
category: guides
subcategory: prompt-caching-optimization
tags:
- claude-api
- claude-code
- haiku
- opus
- performance
- pricing
- prompt
date: '2026-04-23'
updated: '2026-12-29'
sources:
- url: https://zenn.dev/ai_arai_ally/articles/20260422-1601-claude-code-prompt-caching-api
  title: Claude Code の Prompt Caching で API コスト 1/8 削減
  date: '2026-04-23'
- url: https://zenn.dev/snowflakejp/articles/4def632fe30a9b
  title: コーディングエージェントにおけるプロンプトキャッシュの仕組み — なぜ最初のターンはトークン使用量が多く見えるのか
  date: '2026-04-30'
- url: https://zenn.dev/tyuya/articles/haiku45-prompt-caching
  title: プロンプトをわざと13,000トークンに太らせたら、AIの原価が下がった——prompt cachingの「4096トークンの壁」
  date: '2026-07-16'
- url: https://qiita.com/songchong/items/7144594b0ad9529a168b
  title: トークン代 9 割減？プロンプトキャッシュの仕組みと効果の実測 — 保持時間が過ぎるとコスト 11 倍に
  date: '2026-10-25'
- url: https://qiita.com/maskot1977/items/85b0d15ab6d2623f0699
  title: CCDV-F対策：コスト最適化を実践する — プロンプトキャッシングとバッチの試算
  date: '2026-12-17'
- url: https://zenn.dev/ai_mv_generator/articles/claude-opus-5-5-cache-routing-zenn-zenn
  title: Claude Opus 5.5 API 長文キャッシュ損益分岐と安定運用ルーティング設計
  date: '2026-12-29'
---






# Prompt Caching Optimization

---

## 2026-12-29

### Claude Opus 5.5 API 長文キャッシュ損益分岐と安定運用ルーティング設計

Claude Opus 5.5 API の公開単価（2026-12-23 時点）をもとに、プロンプトキャッシュの損益分岐点を計算した解説記事。通常入力を1.0とすると5分書込は1.25倍、1時間書込は2.00倍、読込は0.05倍で、5分TTLは2回目から、1時間TTLは3回目から黒字になる。100Kトークンのプレフィックスを10回使う例では、5分TTLが1回失効するだけで1時間TTLの方が安くなる。TTL自動選択・予算キャップ・フォールバックをまとめたTypeScriptのゲートウェイ設計と、ヒット率が伸びない3つの原因（時刻やIDの混入、ツール順序の揺れ、即時の別モデル切替）も紹介している。なお、単価や料金は第三者ゲートウェイ（BeatAPI）経由の記述を含むため、公式料金での確認が必要。

- **ソース**: [Zenn claude](https://zenn.dev/ai_mv_generator/articles/claude-opus-5-5-cache-routing-zenn-zenn)
- **重要度**: 5/10
- **タグ**: claude-api, opus, pricing

---

## 2026-12-17

### CCDV-F対策：コスト最適化を実践する — プロンプトキャッシングとバッチの試算

CCDV-F（Claude Certified Developer – Foundations）試験対策の学習ノートで、プロンプトキャッシングと Message Batches API を併用したときのコストを数値で判断する方法を整理した記事。キャッシュは「変わらない部分を前、変わる部分を後ろ」に置いたプレフィックスにしか効かず、書き込みはブレークポイント位置でのみ発生すること、損益分岐は5分TTLなら読み取り1回、1時間TTLなら読み取り2回であること、出力トークンには効かないため出力が長いと削減率が頭打ちになることを解説している。TTLの測り方や usage による計測方法にも触れる。本文は第4章のバッチ併用の手前で途切れており、料金は2026年12月15日時点の値とされている。

- **ソース**: [Qiita claude](https://qiita.com/maskot1977/items/85b0d15ab6d2623f0699)
- **重要度**: 5/10
- **タグ**: claude-api, pricing, performance

---

## 2026-10-25

### トークン代 9 割減？プロンプトキャッシュの仕組みと効果の実測 — 保持時間が過ぎるとコスト 11 倍に

プロンプトキャッシュの実測記事。Claude Sonnetでキャッシュ読み取りは95%割引だが、新規書き込みには1.25〜2倍の料金がかかる。2ターン目ではトークンの93%がキャッシュから読まれたが、費用の75%は書き込みだった。保持時間（約1時間）を過ぎると費用が11倍に増加。キャッシュは先頭から一字一句同じ部分のKV値を保存する仕組みで、1文字でも違うと再計算が必要。

- **ソース**: [Qiita claude](https://qiita.com/songchong/items/7144594b0ad9529a168b)
- **重要度**: 7/10
- **タグ**: claude-api, pricing, performance

---

## 2026-07-16

### プロンプトをわざと13,000トークンに太らせたら、AIの原価が下がった——prompt cachingの「4096トークンの壁」

個人開発のAI献立アプリで、Haiku 4.5のprompt cachingが機能しない問題に直面。原因は最小キャッシュ可能長4096トークンの制約で、エラーも警告も出ずに無効化されていた。解決策として、内蔵レシピ113品の一覧をシステムプロンプトに埋め込み13,000トークンまで意図的に増量。これによりキャッシュが有効化され、1リクエストあたり1-2円（キャッシュヒット時）に抑制でき、月500円サブスクの採算ラインに到達した。

- **ソース**: [Zenn claude](https://zenn.dev/tyuya/articles/haiku45-prompt-caching)
- **重要度**: 7/10
- **タグ**: haiku, prompt, pricing

---

## 2026-04-30

### コーディングエージェントにおけるプロンプトキャッシュの仕組み — なぜ最初のターンはトークン使用量が多く見えるのか

コーディングエージェント（Claude Code、Cursor等）で短いプロンプトでも最初のターンで大量のトークンが消費される理由を解説。システムプロンプト、ツール定義、会話履歴などが毎回送信されるため、5単語の入力でも10,000トークン以上になる。Anthropic と OpenAI のプロンプトキャッシュの仕組みを説明し、2回目以降のターンでキャッシュヒットによりトークン消費が削減される原理を詳述。

- **ソース**: [Zenn claude](https://zenn.dev/snowflakejp/articles/4def632fe30a9b)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, performance

---

## 2026-04-23

### Claude Code の Prompt Caching で API コスト 1/8 削減

Claude Code の自律エージェント実装において、Prompt Caching を適切に活用することでAPIコストを1/8に削減し、レイテンシを4秒から0.6秒に短縮した実践記録。キャッシュが無効化される5つの落とし穴（タイムスタンプ、MCP ツール定義の順序揺れ、skill の動的差し込み、CLAUDE.md への動的変数注入、MCP 再接続）を解説し、cache hit 率を30%から90%に向上させた設計手法を紹介。キャッシュは「不動のものを前に積む」という設計規律が重要。

- **ソース**: [Zenn claude](https://zenn.dev/ai_arai_ally/articles/20260422-1601-claude-code-prompt-caching-api)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, performance

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-23 | 自動生成 |
