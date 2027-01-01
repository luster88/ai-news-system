---
title: Ai Collaboration Workflow
category: guides
subcategory: ai-collaboration-workflow
tags:
- claude-code
- cowork
- prompt
- setup
- sonnet
- 新機能
date: '2026-04-30'
updated: '2027-01-01'
sources:
- url: https://qiita.com/shii__zuk2/items/5136f104d6184e8852a3
  title: 田舎の学習塾のWebサイトをAI 3強（Claude/Gemini/Codex）でフルリニューアルを試みた！
  date: '2026-04-30'
- url: https://qiita.com/JUMP_IN/items/0b912076007d847ac3e0
  title: 私のAI協業の1日 — Claude × Gemini × 自分の3者routingで約2時間で業務効率化ツールを作る
  date: '2026-05-02'
- url: https://zenn.dev/hinaridake/articles/ai-development-boundary
  title: AI に任せた所、自分で握った所 — 個人開発6本で見えた「線引き」 | 意思決定ログ
  date: '2026-09-17'
- url: https://zenn.dev/litalico/articles/524f0c5ddee605
  title: デザイナーとの相談の場を、Claude のアーティファクトにしたら捗った話
  date: '2026-12-24'
- url: https://zenn.dev/haluyuki/articles/dots-duet-slack-20261231
  title: AIの伝言係を降りたい。ChatGPT Dots × Claude Duet で反対意見を引き出す【Slack編】
  date: '2027-01-01'
---





# Ai Collaboration Workflow

---

## 2027-01-01

### AIの伝言係を降りたい。ChatGPT Dots × Claude Duet で反対意見を引き出す【Slack編】

ChatGPT Dots（提案役）とClaude Duet（反対役）にSlackの同じスレッドを読ませ、反対意見を引き出す運用を紹介した記事。会話全文ではなく「案・見送り条件・調べてほしいこと」の短いメモだけを共有するのがコツとされる。事例では、GitHub Projectsの30件取得上限を検出するツールの販売を検討したが、Duetが公式CLIの --limit オプションで解決できると指摘し、開発を見送った。SlackとDots・Duetの接続手順や、Duetがスレッドを読めるかの確認方法、読めない場合に手動でメモを渡す運用も解説している。

- **ソース**: [Zenn claude](https://zenn.dev/haluyuki/articles/dots-duet-slack-20261231)
- **重要度**: 5/10
- **タグ**: setup, prompt, 新機能

---

## 2026-12-24

### デザイナーとの相談の場を、Claude のアーティファクトにしたら捗った話

業務Webシステムの開発で、実装担当者とデザイナーの相談の場を Claude のアーティファクト（社内限定で共有できる HTML ページ）にまとめた事例。200超の相談項目を Storybook 風の左右分割UIで一覧化し、デザイナーの返事状態（OK・要修正など）の確認や #i084 のようなハッシュリンクでの直接遷移を可能にしている。仮の形を見た目付きで載せてたたき台にし、PR や issue にリンクを添えることで散在していた相談を集約できた。デザイナーも Claude Code を使っているため、双方向に提案できる場として機能している。

- **ソース**: [Zenn claude](https://zenn.dev/litalico/articles/524f0c5ddee605)
- **重要度**: 5/10
- **タグ**: claude-code, 新機能, prompt

---

## 2026-09-17

### AI に任せた所、自分で握った所 — 個人開発6本で見えた「線引き」 | 意思決定ログ

個人開発でiOSアプリ6本を制作した著者が、AI（Claude/Gemini）との協働における具体的な役割分担を解説。AIにはボイラープレート、View初稿、テスト生成などの「量・初稿・反復」作業を任せ、アーキテクチャ、セキュリティ要件、ドメイン言語などの「判断・基準・一貫性」は人間が握るという明確な線引きを提示。AI活用で開発の本質が「コードを書く」から「判断・レビュー・検証」へシフトしたという実践知見を共有している。

- **ソース**: [Zenn claude](https://zenn.dev/hinaridake/articles/ai-development-boundary)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, prompt

---

## 2026-05-02

### 私のAI協業の1日 — Claude × Gemini × 自分の3者routingで約2時間で業務効率化ツールを作る

Claude、Gemini、人間の3者協業で業務効率化ツール（監視メール分析→Teams通知）を約2時間で開発した実況記録。事前に1週間のOJTで業務理解を深め、Geminiで要件整理、Claudeで実装設計・コーディングという役割分担を行った。AI丸投げではなく、マスキング設計と運用規律を前提とした効率的なワークフロー事例。

- **ソース**: [Qiita claude](https://qiita.com/JUMP_IN/items/0b912076007d847ac3e0)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, prompt

---

## 2026-04-30

### 田舎の学習塾のWebサイトをAI 3強（Claude/Gemini/Codex）でフルリニューアルを試みた！

クラウドインフラエンジニアが地方の学習塾サイトをAIを活用してリニューアル。Claude 3.5 Sonnet（コーディング）、Gemini（戦略策定）、Codex（UIデザイン）を適材適所で使い分け、最終的にClaudeのコーディング効率の高さを実感。マルチページ構築ではClaudeとGeminiの組み合わせが最も効果的だった。両親からのフィードバックを受け、ブルーグリーンデプロイメントやHeadless CMSの導入を検討中。

- **ソース**: [Qiita claude](https://qiita.com/shii__zuk2/items/5136f104d6184e8852a3)
- **重要度**: 5/10
- **タグ**: sonnet, cowork, prompt

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-30 | 自動生成 |
