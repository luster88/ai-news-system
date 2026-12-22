---
title: New Model Release
category: releases
subcategory: new-model-release
tags:
- claude-api
- claude-code
- opus
- pricing
- release
- sonnet
- 新機能
date: '2026-06-12'
updated: '2026-12-22'
sources:
- url: https://www.anthropic.com/news/claude-fable-5-mythos-5
  title: Claude Fable 5 and Claude Mythos 5 Announcements Jun 9, 2026 Our next generation
    of intelligence for the hardest knowledge work and coding problems.
  date: '2026-06-12'
- url: https://www.anthropic.com/claude-fable-and-mythos-5-1
  title: Introducing Claude Fable 5.1 and Claude Mythos 5.1 Announcements Sep 1, 2026
    Our most advanced models for coding and knowledge work. Their research capabilities
    also offer an early glimpse of how AI models will contribute to scientific progress.
  date: '2026-09-10'
- url: https://www.reddit.com/r/ClaudeAI/comments/1wslxzs/introducing_claude_sonnet_55_the_second_model_in
  title: Introducing Claude Sonnet 5.5, the second model in the Claude 5.5 family
  date: '2026-09-29'
- url: https://github.com/anthropics/claude-code/releases/tag/v2.1.354
  title: v2.1.354
  date: '2026-12-22'
- url: https://the-decoder.com/anthropic-launches-claude-opus-5-6-and-sonnet-5-6-with-improved-computer-use-and-spatial-reasoning
  title: Anthropic launches Claude Opus 5.6 and Sonnet 5.6 with improved computer
    use and spatial reasoning
  date: '2026-12-22'
- url: https://techcrunch.com/2026/12/21/anthropic-releases-new-sonnet-and-opus-models-with-enhanced-3d-skills
  title: Anthropic releases new Sonnet and Opus models with enhanced 3D skills
  date: '2026-12-22'
- url: https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf
  title: Claude Opus 5.6 and Claude Sonnet 5.6 System Card [pdf]
  date: '2026-12-22'
- url: https://simonwillison.net/2026/Dec/21/claude-5-6
  title: Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you
  date: '2026-12-22'
---




# New Model Release

---

## 2026-12-22

### v2.1.354

変更点: Claude Opus 5.6（claude-opus-5-6、1Mコンテキスト、$4/$20 per Mtok）とSonnet 5.6（claude-sonnet-5-6、1Mコンテキスト、$2/$10 per Mtok）が追加され、ほとんどのプランとプロバイダーでデフォルトになった。アカウントに保存された5.5の選択は5.6に移行し、effortはmediumから開始となる。Vertex上でOpus 5.6のfast modeが追加され、Microsoft Foundryのデフォルトモデルは Sonnet 5.6 に変更された。
影響: 5.5で保存したeffortやauto-compactの設定は引き継がれない。デフォルトのOpusはデータ保持が必要なモデルになり（ZDR確認済みの組織は除く）、Enterpriseでは管理者が許可するまで5.6はオフでデフォルトは5.5のまま。Bedrock Mantleは5.6未対応で、EU・日本・オーストラリアのBedrockは5.6プロファイルが整うまで旧モデルを使う。Claude apps gatewayは5.5のままで、5.6は管理者がmodelsに追加するまで拒否される。fast modeを有効にした新規セッションはOpus 5.5のままになる。
必要な対応: 5.5に戻すには /model claude-opus-5-5 を使うか、ANTHROPIC_DEFAULT_OPUS_MODEL を設定する。effortとauto-compactは /effort と /autocompact で再設定する。Foundryでは claude-sonnet-5-6 をデプロイするか ANTHROPIC_DEFAULT_SONNET_MODEL を設定する。Bedrockで全モデルをglobalプロファイルに移すには ANTHROPIC_BEDROCK_REGION_PREFIX=global を設定する。Enterprise管理者は5.6を有効にするか判断する。

- **ソース**: [Claude Code Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.354)
- **重要度**: 9/10
- **タグ**: claude-code, opus, sonnet

---

### Anthropic launches Claude Opus 5.6 and Sonnet 5.6 with improved computer use and spatial reasoning

AnthropicはClaude Opus 5.6とSonnet 5.6を、前世代と同じトークン単価のまま公開した。Sonnet 5.6は無料プランの新しいデフォルトモデルとなる。どちらもコーディング・分析・デザインが向上しており、Opus 5.6は空間認識、Computer Use、コードによる可視化の進歩が特に大きいという。Sonnet 5.6は540ページの文書テストで仕込まれたエラーの94%を検出し（前世代は65%）、高負荷下での信頼性も高まった。Artificial Analysisの独立テストでは、Opus 5.6がFable 5.2と同等の性能を1タスクあたり約10%のコストで達成した。OSWorldでは両モデルともGPT-6.3 Astraをわずかに上回った。

- **ソース**: [The Decoder Claude](https://the-decoder.com/anthropic-launches-claude-opus-5-6-and-sonnet-5-6-with-improved-computer-use-and-spatial-reasoning)
- **重要度**: 9/10
- **タグ**: opus, sonnet, 新機能

---

### Anthropic releases new Sonnet and Opus models with enhanced 3D skills

Anthropic は Sonnet と Opus をバージョン 5.6 に更新しました。9月の 5.5 から約3か月ぶりの更新です。コーディングや法務などのビジネス向けタスクで、前世代より大幅に高いベンチマークスコアを記録しました。サイバーセキュリティ、生物学、暗号研究、LLM の事前学習に関するタスクでは、安全対策が強化されています。料金は両モデルとも据え置きです。新たに「3D Build」アーティファクトが加わり、3D モデルを生成・編集・共有でき、スタンドアロンの CAD ソフトへ書き出せます。Unity Technologies は Opus 5.6 の先行版でモントリオールオフィスのリアルタイムモデルを構築しており、3D プリント用の設計や建設計画での活用が見込まれます。Autodesk などの CAD ソフトベンダーへの影響も指摘されています。

- **ソース**: [TechCrunch Claude](https://techcrunch.com/2026/12/21/anthropic-releases-new-sonnet-and-opus-models-with-enhanced-3d-skills)
- **重要度**: 9/10
- **タグ**: sonnet, opus, 新機能

---

### Claude Opus 5.6 and Claude Sonnet 5.6 System Card [pdf]

Claude Opus 5.6 と Claude Sonnet 5.6 のシステムカード（PDF）が Claude 公式の assets.claude.com で公開されたことを示す投稿です。本文は PDF のバイナリが文字化けしており、安全性評価やベンチマークなどの具体的な内容は読み取れませんでした。タイトルと URL から、新世代モデルの公式ドキュメントが出たと推測できます。詳細は原本の PDF で確認が必要です。

- **ソース**: [Hacker News Claude](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf)
- **重要度**: 8/10
- **タグ**: opus, sonnet, release

---

### Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you

Simon Willison の記事によると、Anthropic は Claude Sonnet 5.6 と Claude Opus 5.6 の2モデルを公開した。価格は先代と同じで、能力は大幅に向上したとされる。ホリデー期間中は購読者向けに利用上限が2倍になり、無料のリセットも提供される。一方で同社は、次の Opus モデルから LLM の事前学習に関する研究を制限すると発表した。この方針は再帰的自己改善（RSI）への懸念を理由とするが、外部研究者を締め出す動きだとして強く批判されている。「MIT + NO CLAUDE」を意味する MITNC-1.0 ライセンスも出回り始めている。

- **ソース**: [Hacker News Claude](https://simonwillison.net/2026/Dec/21/claude-5-6)
- **重要度**: 9/10
- **タグ**: sonnet, opus, pricing

---

## 2026-09-29

### Introducing Claude Sonnet 5.5, the second model in the Claude 5.5 family

Anthropic が Claude Sonnet 5.5 を正式発表。Claude 5.5 ファミリーの2番目のモデルとして、Sonnet 5 から30%以上高速化し、同等作業でのコスト削減を実現。バグ修正やドキュメント作成に強く、デザイン面でも優れている。セキュリティ対策も強化され、本日より利用可能。数週間以内に Claude Haiku 5.5 もリリース予定。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1wslxzs/introducing_claude_sonnet_55_the_second_model_in)
- **重要度**: 10/10
- **タグ**: sonnet, release, 新機能

---

## 2026-09-10

### Introducing Claude Fable 5.1 and Claude Mythos 5.1 Announcements Sep 1, 2026 Our most advanced models for coding and knowledge work. Their research capabilities also offer an early glimpse of how AI models will contribute to scientific progress.

Anthropic が Claude Fable 5.1 と Claude Mythos 5.1 を発表。コーディングと知識労働に特化した世界最先端モデル。Fable 5.1 は一般提供され、価格は約25%削減（最大45%）。新しい Enterprise Frontier Safeguards (EFS) により顧客管理のクラウドインフラでデータ保持が可能に。セキュリティ分野での誤検知を60%削減し、脆弱性発見が可能に。Mythos 5.1 はサイバーセキュリティとライフサイエンス向けの信頼アクセスプログラムで提供。

- **ソース**: [Anthropic News](https://www.anthropic.com/claude-fable-and-mythos-5-1)
- **重要度**: 10/10
- **タグ**: release, 新機能, pricing

---

## 2026-06-12

### Claude Fable 5 and Claude Mythos 5 Announcements Jun 9, 2026 Our next generation of intelligence for the hardest knowledge work and coding problems.

Anthropic が新世代モデル Claude Fable 5 と Claude Mythos 5 を発表。Fable 5 は Mythos クラスの最先端モデルで、ソフトウェアエンジニアリングや科学研究で卓越した性能を発揮。サイバーセキュリティの悪用リスクに対処するため、一部クエリは Claude Opus 4.8 にフォールバックする安全対策を実装。Mythos 5 は米国政府との Project Glasswing を通じてサイバー防衛専門家向けに提供され、セーフガードを一部解除した最強のサイバーセキュリティモデル。

- **ソース**: [Anthropic News](https://www.anthropic.com/news/claude-fable-5-mythos-5)
- **重要度**: 10/10
- **タグ**: 新機能, release, claude-api

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-06-12 | 自動生成 |
