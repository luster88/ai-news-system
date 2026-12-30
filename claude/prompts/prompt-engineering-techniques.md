---
title: Prompt Engineering Techniques
category: prompts
subcategory: prompt-engineering-techniques
tags:
- claude-api
- claude-code
- cowork
- opus
- prompt
- 新機能
date: '2026-03-27'
updated: '2026-12-30'
sources:
- url: https://www.reddit.com/r/ClaudeAI/comments/1s4zqeq/one_sentence_that_instantly_improves_any_claude
  title: One sentence that instantly improves any Claude conversation — borrowed from
    how GANs work
  date: '2026-03-27'
- url: https://www.reddit.com/r/ClaudeAI/comments/1s5wp0g/ive_been_gaslighting_my_ai_models_and_its
  title: I've been "gaslighting" my AI models and it's producing insanely better results
    with simple prompt injection
  date: '2026-03-28'
- url: https://qiita.com/coreloopworks/items/334277793cd88bc15db1
  title: 「ChatGPTにうまく答えてもらえない」を解決する5つのプロンプト技術【実例・コピペOK】
  date: '2026-05-11'
- url: https://qiita.com/juyun2490/items/1cde02f8d26199420741
  title: 【特集】エンジニアがAIから"欲しいもの"を確実に得るための実践ガイド 2026
  date: '2026-05-12'
- url: https://zenn.dev/aitools_jp/articles/1d04fab4aa289f
  title: Claude APIで個人開発を加速するプロンプト設計のコツ5選
  date: '2026-05-12'
- url: https://qiita.com/qOpenDev/items/a88643770430b5e25cc8
  title: GPTとClaudeで「きのこたけのこ論争」をさせたら性格が出た
  date: '2026-05-14'
- url: https://ai-heartland.com/explain/anthropic-prompting-playbook-eval-agent
  title: Anthropicエンジニアが教えるプロンプト設計の実践手法 — eval駆動デバッグからエージェントループまで
  date: '2026-05-24'
- url: https://the-decoder.com/how-to-prompt-claude-opus-5-6-according-to-anthropics-new-guide
  title: How to prompt Claude Opus 5.6 according to Anthropic's new guide
  date: '2026-12-23'
- url: https://ai-heartland.com/explain/claude-explainer-video
  title: Claude 解説動画に足す3文｜専門用語が減り、短くなるかを比べた
  date: '2026-12-26'
- url: https://qiita.com/AiRaku/items/9d582698151e43ed9622
  title: 同じプロンプトを顧客ごとに使い回すときの、CSV差し込みテンプレート(Python・日本語の列名対応)
  date: '2026-12-30'
---









# Prompt Engineering Techniques

---

## 2026-12-30

### 同じプロンプトを顧客ごとに使い回すときの、CSV差し込みテンプレート(Python・日本語の列名対応)

同じ依頼文を顧客ごとに変えてChatGPTやClaudeに送る際の、会社名の差し替え漏れや前の顧客名の残りを防ぐため、プロンプトのひな形とCSVから行ごとのプロンプトを一括生成するPythonスクリプトを紹介する記事。標準ライブラリのみ（Python 3.11以上、Template.get_identifiers()使用）で、ひな形の列名がCSVになければ最初に停止し、結果はprompts.jsonlに出力する。string.Templateはidpatternを上書きしたサブクラスで日本語の列名に対応させ、JSONの波かっこを含むプロンプトでも扱いやすい点から format ではなく $ 記法を採用している。空欄の行は出力せず要確認として扱う。

- **ソース**: [Qiita claude](https://qiita.com/AiRaku/items/9d582698151e43ed9622)
- **重要度**: 4/10
- **タグ**: prompt, claude-api

---

## 2026-12-26

### Claude 解説動画に足す3文｜専門用語が減り、短くなるかを比べた

Alex Albert（Anthropic）が X で紹介した、Claude に解説動画を作らせる際に依頼文へ足す3文（視聴者は予備知識なし・1回だけ見る、伝える要点は2〜3個、決めぜりふは数か所だけ）の効果を、AI Heartland 編集部が DNS と RAG の題材で検証した記事。足した4本は足さない動画より11〜36%短くなり、専門用語が減って話しかける口調になった。一方で、TTL を短くする手順や RAG の準備工程など、詳しい人向けの説明も消えた。省いてほしくない用語や工程を名前で指定して書き足すと、用語を残したまま102秒の動画ができた。各題材1本ずつの結果なので、再現性には注意が必要。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/claude-explainer-video)
- **重要度**: 4/10
- **タグ**: prompt, opus, 新機能

---

## 2026-12-23

### How to prompt Claude Opus 5.6 according to Anthropic's new guide

Anthropicは Claude Opus 5.6 のリリースに合わせて、サンプルプロンプト付きの公式プロンプトガイドを公開した。ガイドでは、成功基準（テスト合格や性能目標など）を明示した大きめのタスクを一度に任せ、達成方法はモデルに委ねることを推奨している。Opus 5.6 は前モデルより作業中の確認を頻繁に行うため、CLAUDE.md に「変更箇所のテストは1回、フルスイートは最後に1回、依頼がない限り再実行やベンチマークはしない」という趣旨のルールを入れて無駄なテスト実行を抑える方法が紹介されている。また、「約60分を目標に」といった時間目標は長いタスクを大幅に高速化するが途中で打ち切られる場合があること、effort 設定はデフォルトの Medium から始め、すぐ検証できるタスクでは Low でも足りること、視覚タスクやコーディングで API を使う開発者にはスケッチやスクリーンショットの直接添付と大きめのトークン予算が推奨されている。

- **ソース**: [The Decoder Claude](https://the-decoder.com/how-to-prompt-claude-opus-5-6-according-to-anthropics-new-guide)
- **重要度**: 6/10
- **タグ**: opus, prompt, claude-code

---

## 2026-05-24

### Anthropicエンジニアが教えるプロンプト設計の実践手法 — eval駆動デバッグからエージェントループまで

Anthropic のエンジニアが「Code w/ Claude」イベントで公開したプロンプト設計の実践手法を解説。既存プロンプトのデバッグと新規エージェント構築の2つのシナリオを通じて、eval駆動のプロンプト改善サイクル、テストケース設計（コントロール・エッジ・境界ケース）、XMLタグによる構造化、ストップシーケンスの活用など、測定可能な基準でプロンプトを体系的に改善する手法を詳述している。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/anthropic-prompting-playbook-eval-agent)
- **重要度**: 7/10
- **タグ**: prompt, claude-code, 新機能

---

## 2026-05-14

### GPTとClaudeで「きのこたけのこ論争」をさせたら性格が出た

GPT-4とClaude Haikuに「きのこたけのこ論争」をさせる実験記事。PythonでOpenAIとAnthropicのAPIを呼び出し、システムプロンプトでそれぞれを「きのこ派」「たけのこ派」に設定し、相互に会話させた結果、AIの性格の違いが表れた。実装ではチャット履歴管理やシステムメッセージの扱いに違いがあり、プロンプト設計で建設的な議論を促す工夫が必要だった。

- **ソース**: [Qiita claude](https://qiita.com/qOpenDev/items/a88643770430b5e25cc8)
- **重要度**: 4/10
- **タグ**: prompt, claude-api, cowork

---

## 2026-05-12

### 【特集】エンジニアがAIから"欲しいもの"を確実に得るための実践ガイド 2026

AIコーディングツール（Claude Code、GitHub Copilot、Gemini CLI等）で確実に期待通りの結果を得るための実践ガイド。5段階公式（役割・ゴール・制約・文脈・出力形式）を基礎とし、Few-shot、Chain of Thought、作業分割、コンテキスト管理の4つの応用テクニックを解説。さらに計画→実装→検証の3フェーズからなるワークフロー設計を提案し、AIツールを「確実に使いこなす」ための体系的な方法論を示している。

- **ソース**: [Qiita claude](https://qiita.com/juyun2490/items/1cde02f8d26199420741)
- **重要度**: 7/10
- **タグ**: prompt, claude-code, cowork

---

### Claude APIで個人開発を加速するプロンプト設計のコツ5選

Claude APIを使った個人開発で効果的なプロンプト設計のコツを5つ紹介。役割の明示、出力形式の指定、テンプレート化、開発フェーズに応じた使い分け、検証の重要性を解説。実践的なプロンプト集の紹介も含む。

- **ソース**: [Zenn claude](https://zenn.dev/aitools_jp/articles/1d04fab4aa289f)
- **重要度**: 6/10
- **タグ**: claude-api, prompt

---

## 2026-05-11

### 「ChatGPTにうまく答えてもらえない」を解決する5つのプロンプト技術【実例・コピペOK】

ChatGPT/Claude向けのプロンプト改善技術を5つ紹介。役割宣言・出力形式指定・制約条件の明示・段階的深掘り・反論要求などの基本テクニックを実例付きで解説。有料プロンプトパック（36本・1,980円）の販売記事でもある。

- **ソース**: [Qiita claude](https://qiita.com/coreloopworks/items/334277793cd88bc15db1)
- **重要度**: 4/10
- **タグ**: prompt, claude-api, cowork

---

## 2026-03-28

### I've been "gaslighting" my AI models and it's producing insanely better results with simple prompt injection

Reddit ユーザーが Claude に対する「ガスライティング」的なプロンプト技法を共有。「昨日説明した」と偽る、IQ スコアを割り当てる、架空の聴衆を設定するなど、AI の応答品質を意図的に向上させる6つの手法を紹介。これらは AI の一貫性維持や役割演技の傾向を利用した、実験的なプロンプトエンジニアリング技法。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1s5wp0g/ive_been_gaslighting_my_ai_models_and_its)
- **重要度**: 6/10
- **タグ**: prompt, claude-api, cowork

---

## 2026-03-27

### One sentence that instantly improves any Claude conversation — borrowed from how GANs work

GANの仕組みを応用した効果的なプロンプトテクニックを紹介。「GAN-style thinking frameworkを使って具体的な批判と提案をして」という一文を会話に追加することで、Claudeが単なる同意者ではなく、対立する視点から深い分析を行うようになる。GeneratorとDiscriminatorの対立関係を模倣し、表面的な賛否両論リストではなく、より鋭い洞察を引き出せる。特にPlan Modeで効果的。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1s4zqeq/one_sentence_that_instantly_improves_any_claude)
- **重要度**: 6/10
- **タグ**: prompt, claude-code, cowork

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-27 | 自動生成 |
