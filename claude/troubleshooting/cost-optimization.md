---
title: Cost Optimization
category: troubleshooting
subcategory: cost-optimization
tags:
- claude-api
- claude-code
- haiku
- performance
- pricing
date: '2026-06-03'
updated: '2026-12-11'
sources:
- url: https://qiita.com/yurukusa/items/fb434ab7d0cb72bc3af2
  title: Claude Codeのスキルを95個入れていたのに、実際に動いていたのは数個だった——使われないスキルの見つけ方
  date: '2026-06-03'
- url: https://www.reddit.com/r/ClaudeAI/comments/1wm8adm/psa_claude_code_turn_off_prompt_suggestions_save
  title: 'PSA - Claude Code: Turn off Prompt Suggestions, save ~10% of your limits/spend'
  date: '2026-09-22'
- url: https://qiita.com/suwa_nobu/items/be41c19295ef0e58e7f2
  title: Claude Code の Explore は、いつの間にか Haiku から本体と同じモデルに変わっていた。戻すと費用は21〜35%減
  date: '2026-10-07'
- url: https://zenn.dev/hiroyamayu/articles/workflow-loop-api-balance
  title: 書類 1 枚で、AI の API 残高 5 ドルを使い切った（ワークフローのループ）
  date: '2026-12-11'
---




# Cost Optimization

---

## 2026-12-11

### 書類 1 枚で、AI の API 残高 5 ドルを使い切った（ワークフローのループ）

Paperless-ngx と AI（Gemini・Claude）で書類のタイトルやタグを自動付与する仕組みで、「更新時」トリガーのワークフローがループし、書類1枚で Claude API の残高5ドルを使い切った事例の報告。AI 自身がタグを書き換えて書類が更新され、それがまたトリガーになることが原因だった。対策として、1回しか動かない「追加時」トリガーへの一本化、通信せずに収束を確かめる自己テスト、見張りスクリプトによる停止と通知を導入した。最終的に効いたのは API の自動チャージをオフにしていたことで、月の支出上限やプリペイドカードの利用も勧めている。

- **ソース**: [Zenn claude](https://zenn.dev/hiroyamayu/articles/workflow-loop-api-balance)
- **重要度**: 4/10
- **タグ**: claude-api, pricing

---

## 2026-10-07

### Claude Code の Explore は、いつの間にか Haiku から本体と同じモデルに変わっていた。戻すと費用は21〜35%減

Claude Code の Explore サブエージェントは、リリース当初は Haiku で動作していたが、バージョン 2.1.198 から本体と同じモデル（上限 Opus）を使用するように変更された。Opus で Explore を使うと費用の約45%を占める場合があり、サブエージェント定義で Haiku に戻すことで21〜35%のコスト削減が可能。実験では express プロジェクトを題材に、軽い検索と重い検索（6,656ファイル）で検証し、Haiku 版は念入りに動作するが時間がかかる傾向が確認された。

- **ソース**: [Qiita claude](https://qiita.com/suwa_nobu/items/be41c19295ef0e58e7f2)
- **重要度**: 7/10
- **タグ**: claude-code, haiku, pricing

---

## 2026-09-22

### PSA - Claude Code: Turn off Prompt Suggestions, save ~10% of your limits/spend

Claude Code のプロンプト提案機能（Prompt Suggestions）は、コンテキスト全体のキャッシュ読み取りを行うため、週間使用制限の最大10%を消費する可能性がある。ユーザーの実測では、提案機能のコストが通常のプロンプトコストの91%に達するケースも確認された。この機能をオフにすることで、大幅なコスト削減が可能。高コンテキスト長の状況では特に影響が大きく、実際のプロンプトと同等のコストがかかることもある。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1wm8adm/psa_claude_code_turn_off_prompt_suggestions_save)
- **重要度**: 7/10
- **タグ**: claude-code, performance, pricing

---

## 2026-06-03

### Claude Codeのスキルを95個入れていたのに、実際に動いていたのは数個だった——使われないスキルの見つけ方

Claude Codeで95個のスキルを登録していたが、実際に使われていたのは数個だけだった事例。スキルは呼ばれなくても説明文が毎セッションのコンテキストに読み込まれるため、未使用スキルが固定費として蓄積する。セッションログ（JSONL）をjqで解析することで実際の起動回数を調査でき、使われないスキルを「中核/退避/削除」に分類して整理することで、コンテキストと費用を削減できる。6月15日の課金分離前の棚卸しを推奨。

- **ソース**: [Qiita claudecode](https://qiita.com/yurukusa/items/fb434ab7d0cb72bc3af2)
- **重要度**: 7/10
- **タグ**: claude-code, performance, pricing

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-06-03 | 自動生成 |
