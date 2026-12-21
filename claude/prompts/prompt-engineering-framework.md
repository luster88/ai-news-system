---
title: Prompt Engineering Framework
category: prompts
subcategory: prompt-engineering-framework
tags:
- claude-api
- claude-code
- cowork
- haiku
- mcp
- opus
- performance
- prompt
- setup
- sonnet
- 新機能
date: '2026-03-30'
updated: '2026-12-21'
sources:
- url: https://zenn.dev/analysis/articles/prompt-master-thought-analyzer
  title: 「プロンプトを最適化する」とは何か──prompt-masterを3層フレームワークで解剖する
  date: '2026-03-30'
- url: https://zenn.dev/owl7628/articles/3c7fd4da4edcac
  title: Opus 4.6 / 4.8 / GPT 5.5での推奨プロンプトの書き方の違いについて
  date: '2026-06-01'
- url: https://zenn.dev/jun_eng/articles/0ae1fa121377a7
  title: 副業ライターの朝30分を15分に縮める「3段連鎖プロンプト」設計
  date: '2026-06-02'
- url: https://zenn.dev/nttdata_tech/articles/3241a46dca47b2
  title: なぜ LLM に大喜利が難しいのか
  date: '2026-06-23'
- url: https://qiita.com/mguozhen/items/8c11a7005d3983512688
  title: Claude を原始人みたいに喋らせて、トークンを65%削った話（caveman skill）
  date: '2026-07-12'
- url: https://qiita.com/menmen_ailab/items/6b42edc3540c351ee248
  title: Opus 5.5に計画の見直しを頼んで「それっぽい答え」が返ってきたときに使った3つの問い
  date: '2026-09-29'
- url: https://qiita.com/colinnxt/items/3489a234f7b074b4fb5e
  title: ClaudeとChatGPTに同じ依頼文で設計させたら割れた ― 原因は「将来の用途」と「シンプルに」の2行
  date: '2026-10-03'
- url: https://zenn.dev/every_ai_recipe/articles/ai-email-ng-word-cliche-phrase-check
  title: 敬語リライトで紋切り型を防ぐ、禁止ワード指定とone-shot例示の比較
  date: '2026-10-14'
- url: https://qiita.com/songchong/items/542892c6d4c569c9c15f
  title: 重要な指示は最初か最後か？ AI 大手 3 社の助言が異なるので、資料→命令→指示の並び方を 8 通り試してみた
  date: '2026-10-18'
- url: https://qiita.com/songchong/items/351a939e2e1b673c2929
  title: 今日から使える AI との会話術 — Claude・Gemini・Codex に指示を守らせる 6 つの原則【2026年版】
  date: '2026-10-18'
- url: https://qiita.com/kakushigoto/items/7baa88b5e07a858c897e
  title: CLAUDE.md の【重要】や YOU MUST に、効果はあるのか？
  date: '2026-10-31'
- url: https://zenn.dev/tree_and_tree/articles/thoughts-on-claude-fable-5-2
  title: Claude Fable 5.2のプロンプトガイドを読んで正直に思ったことを書く
  date: '2026-11-11'
- url: https://zenn.dev/charge0315/articles/claude-code-prompt-five-items
  title: 「整理して」の一文と5項目の依頼文で、Claude Code の結果を比べた
  date: '2026-12-21'
---












# Prompt Engineering Framework

---

## 2026-12-21

### 「整理して」の一文と5項目の依頼文で、Claude Code の結果を比べた

Claude Code に「memo.txt を整理して」と一文で頼んだ場合と、目的・対象・制約・完了条件・報告の5項目に分けて頼んだ場合の出力を比較した記事。一文では Claude が「整理」を並べ替えと解釈し、並び順も古い順と自分で決めたが、5項目で依頼すると指定どおり新しい順に並び、報告も指定した3つの見出しで返った。完了条件に書いた項目は Claude がそのまま点検して報告した。公式ドキュメントのベストプラクティスを踏まえ、フォルダ構成の説明より「何を作るか・どこまで触ってよいか・何ができたら終わりか」に字数を使うことや、「徹底的に」といった言い回しは考える深さの切り替えにならず effort 設定で変えることも解説している。結果は各1回のみで、同じ依頼でも回により違う返事になりうると断っている。

- **ソース**: [Zenn claude](https://zenn.dev/charge0315/articles/claude-code-prompt-five-items)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, setup

---

## 2026-11-11

### Claude Fable 5.2のプロンプトガイドを読んで正直に思ったことを書く

Claude Fable 5.2のプロンプトエンジニアリングガイドについての所感記事。エフォートレベルはデフォルトのhighで十分で、xhigh/maxとの差は小さい。コードの所有権に関する記述でモデルの振る舞いが変わる（自身のコードと伝えると積極的に修正する）という人間的な配慮が興味深い。長時間エージェント作業後の最終レポート作成では、ローコンテキストな読者向けに自己完結した明確な文章を書くよう指示するプロンプトが有用。

- **ソース**: [Zenn claude](https://zenn.dev/tree_and_tree/articles/thoughts-on-claude-fable-5-2)
- **重要度**: 6/10
- **タグ**: prompt, 新機能

---

## 2026-10-31

### CLAUDE.md の【重要】や YOU MUST に、効果はあるのか？

CLAUDE.mdやプロンプトでの「【重要】」「YOU MUST」などの強調表現の効果を、Claude Code の Sonnet 5.5 と Opus 5.5 で計108回検証。結果、強調による遵守率向上は見られず、むしろ決まりを当てはめすぎる傾向が確認された。Anthropic公式ドキュメントも現行モデルでは強調不要と明記しており、日本語の解説記事で推奨される手法と公式見解に乖離がある。

- **ソース**: [Qiita claude](https://qiita.com/kakushigoto/items/7baa88b5e07a858c897e)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, sonnet

---

## 2026-10-18

### 重要な指示は最初か最後か？ AI 大手 3 社の助言が異なるので、資料→命令→指示の並び方を 8 通り試してみた

長文資料をAIに渡す際の最適な指示配置を検証した実験記事。Anthropic、Google、OpenAIの3社で推奨が異なるため、資料・命令・指示の8通りの配置を試した結果、Claude Opus、Gemini Pro、Gemini Flashは配置に関わらず満点だが、Claude Haikuでは資料を最後に置く方が若干良好。結論として、指示は資料の途中ではなく先頭か末尾に配置すべきとまとめている。

- **ソース**: [Qiita claude](https://qiita.com/songchong/items/542892c6d4c569c9c15f)
- **重要度**: 6/10
- **タグ**: prompt, claude-api, performance

---

### 今日から使える AI との会話術 — Claude・Gemini・Codex に指示を守らせる 6 つの原則【2026年版】

AI エージェント（Claude Code、Gemini Codex、Antigravity）に指示を確実に守らせるための6つの実践原則を解説。AGENTS.md ファイルの活用法、指示と資料の適切な配置、Codexの32KiB制限などを実験結果に基づいて紹介。資料の途中に指示を書くと守られにくいことや、モデル別の挙動の違いを具体的なデータで示す。

- **ソース**: [Qiita claude](https://qiita.com/songchong/items/351a939e2e1b673c2929)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, mcp

---

## 2026-10-14

### 敬語リライトで紋切り型を防ぐ、禁止ワード指定とone-shot例示の比較

Claude を使った敬語リライトにおいて、禁止ワードの明示（negative constraint）は紋切り型の混入を確実に防いだが、one-shot 例示はスタイル転移に効果が薄く、例文がテンプレート的に挿入されるだけだった。3条件（指示なし・禁止ワード明示・one-shot例示）での実験結果を Python で機械的に検証し、明示的制約の有効性とスタイル推定の不良設定問題を技術的に考察。

- **ソース**: [Zenn claude](https://zenn.dev/every_ai_recipe/articles/ai-email-ng-word-cliche-phrase-check)
- **重要度**: 6/10
- **タグ**: prompt, claude-api

---

## 2026-10-03

### ClaudeとChatGPTに同じ依頼文で設計させたら割れた ― 原因は「将来の用途」と「シンプルに」の2行

ClaudeとChatGPTに同じ依頼文でPython関数を設計させた検証実験。「将来の用途」と「シンプルに」という2行の指示が原因で、ChatGPTは最小限の実装、Claudeは拡張性重視の設計を選択し、結果が大きく異なった。AI同士のレビューでは設計判断は収束せず、人間が事前に優先順位を明示する必要があることが判明。

- **ソース**: [Qiita claude](https://qiita.com/colinnxt/items/3489a234f7b074b4fb5e)
- **重要度**: 7/10
- **タグ**: prompt, claude-api, cowork

---

## 2026-09-29

### Opus 5.5に計画の見直しを頼んで「それっぽい答え」が返ってきたときに使った3つの問い

Claude Opus 5.5で計画見直しを依頼した際、最初は「それっぽい答え」しか返ってこなかった経験から、効果的だった3つの問い直し方を紹介。①候補を全部並べさせる、②判断軸を先に決めさせる、③前提を根拠つきで判断し直させる、という「言ったことの範囲の外を見させる」アプローチが有効だった。Opus 5.5は使用上限が約25%増加し、問い直しを前提とした使い方とも相性が良い印象。

- **ソース**: [Qiita claude](https://qiita.com/menmen_ailab/items/6b42edc3540c351ee248)
- **重要度**: 6/10
- **タグ**: opus, prompt

---

## 2026-07-12

### Claude を原始人みたいに喋らせて、トークンを65%削った話（caveman skill）

Claude に「原始人」のように簡潔に回答させるスキル「caveman」の紹介。冗長な社交辞令やヘッジ表現を削除し、出力トークンを平均65%削減（範囲22-87%）。思考トークンには影響せず、コードやエラー文字列は保護。2026年3月の論文では簡潔な回答が正確性を26ポイント向上させたケースも報告。法律・医療などニュアンスが重要な場面では非推奨だが、デバッグやレビューでは有効。

- **ソース**: [Qiita claude](https://qiita.com/mguozhen/items/8c11a7005d3983512688)
- **重要度**: 6/10
- **タグ**: prompt, claude-code, performance

---

## 2026-06-23

### なぜ LLM に大喜利が難しいのか

LLMに大喜利をさせる試みを通じて、Chain of Thought（CoT）の活用やワークフロー設計の難しさを探求した記事。統計的に「それっぽい」答えを出すLLMの特性が笑いには不向きであること、モデルバージョンへの敏感さ、プロンプト設計の試行錯誤が語られている。また、LLMのフィクション創作能力についても言及。

- **ソース**: [Zenn claude](https://zenn.dev/nttdata_tech/articles/3241a46dca47b2)
- **重要度**: 4/10
- **タグ**: prompt, claude-api, opus

---

## 2026-06-02

### 副業ライターの朝30分を15分に縮める「3段連鎖プロンプト」設計

副業ライターが記事執筆時間を45分から15分に短縮した3段階プロンプト設計手法。リサーチ→構成→下書きに分解し、各段階で出力品質を制御することでLLMの「抽象化」と「論理飛躍」を防ぐ。シーン指定・数値制約・紋切り型フレーズ禁止などの具体的なプロンプト設計理由と、モデル使い分け（Haiku/Opus）やワークフロー自動化の実践手法を解説。

- **ソース**: [Zenn claude](https://zenn.dev/jun_eng/articles/0ae1fa121377a7)
- **重要度**: 6/10
- **タグ**: prompt, haiku, opus

---

## 2026-06-01

### Opus 4.6 / 4.8 / GPT 5.5での推奨プロンプトの書き方の違いについて

Claude Opus 4.6以前と4.7/4.8、GPT 5.5では推奨プロンプトの書き方が大きく異なる。Opus 4.6は曖昧な指示でも文脈を推論して補完するが、4.7以降は文字通りの解釈を重視し、詳細な指示が必要。4.7では新トークナイザー採用により最大35%トークン消費が増加。GPT 5.5はoutcome-firstのアプローチを推奨している。

- **ソース**: [Zenn claude](https://zenn.dev/owl7628/articles/3c7fd4da4edcac)
- **重要度**: 7/10
- **タグ**: opus, prompt, 新機能

---

## 2026-03-30

### 「プロンプトを最適化する」とは何か──prompt-masterを3層フレームワークで解剖する

prompt-masterというClaudeスキルを「発想力・構想力・指示力」の3層フレームワークで分析した記事。CO-STARやRISENなど12のテンプレートを備えるが、これは構造化であり思考改善ではないと指摘。アンチパターン検出やツール固有知識の管理は有効だが、ユーザーの指示力そのものを向上させるわけではないと結論づける。プロンプト最適化の本質的な問題提起を行う。

- **ソース**: [Zenn claude](https://zenn.dev/analysis/articles/prompt-master-thought-analyzer)
- **重要度**: 6/10
- **タグ**: prompt, claude-code, 新機能

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-30 | 自動生成 |
