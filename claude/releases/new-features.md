---
title: New Features
category: releases
subcategory: new-features
tags:
- claude-api
- claude-code
- claude-console
- cowork
- mcp
- opus
- release
- 新機能
date: '2026-07-21'
updated: '2026-12-10'
sources:
- url: https://www.reddit.com/r/ClaudeAI/comments/1v2qdct/new_teach_claude_a_skill
  title: 'New: Teach Claude a skill'
  date: '2026-07-21'
- url: https://the-decoder.com/claude-can-now-generate-animated-explainer-videos-and-live-data-dashboards-from-text-prompts
  title: Claude can now generate animated explainer videos and live data dashboards
    from text prompts
  date: '2026-10-09'
- url: https://ai-heartland.com/explain/claude-sheets-whiteboards-data
  title: Claude Sheets・Whiteboards・Dataとは｜できること・使えるプラン・ベータの制限を整理
  date: '2026-11-11'
- url: https://www.anthropic.com/research/claude-code-auto-mode
  title: 'How we built Claude Code auto mode: a safer way to skip permissions'
  date: '2026-12-08'
- url: https://the-decoder.com/anthropic-bans-cryptanalysis-with-claude-as-its-own-mathematician-claims-breakthroughs-in-number-theory
  title: Anthropic bans cryptanalysis with Claude as its own mathematician claims
    breakthroughs in number theory
  date: '2026-12-09'
- url: https://claude.com/resources/articles/explore-artifacts
  title: Anthropic announces Explore, a Claude artifacts app store
  date: '2026-12-10'
- url: https://techcrunch.com/2026/12/09/claudes-new-explore-page-will-let-you-find-artifacts-created-by-your-colleagues
  title: Claude’s new explore page will let you find artifacts created by your colleagues
  date: '2026-12-10'
---






# New Features

---

## 2026-12-10

### Anthropic announces Explore, a Claude artifacts app store

Anthropicは、Claudeのアーティファクトを共有・発見できる「Explore」ページをベータ版として発表した。同僚が作ったダッシュボードや計算ツールなどを、そのまま利用することも、「Make your own」で非公開コピーを作って改変することもできる。TeamおよびEnterpriseの組織には専用のExploreページが提供され、誰でも閲覧できる公開ページもある。管理者が有用なアーティファクトをページ上部に固定することも可能。Webとデスクトップで提供され、Enterpriseでは既定でオフ、公開ページはEU・英国では利用できない。派生版には元のファイルや保存データが含まれる場合があるため、共有前の確認が推奨されている。

- **ソース**: [Hacker News Claude](https://claude.com/resources/articles/explore-artifacts)
- **重要度**: 7/10
- **タグ**: 新機能, claude-console, release

---

### Claude’s new explore page will let you find artifacts created by your colleagues

Anthropicは、同僚が作成したアーティファクト（文書、ダッシュボード、小型アプリなど）を探して自分の業務向けに調整できる新しい「Explore」ページを公開した。あわせて、Anthropicの社員やその他のクリエイターがClaudeで作った作品を誰でも閲覧できる公開ページも提供する。会社ページはTeamおよびEnterpriseプランの顧客限定で、Teamではデフォルトで有効、Enterpriseでは所有者が有効化する必要がある。モバイルアプリとHIPAA対応組織では利用できない。OpenAIが終了させるカスタムGPTの公開マーケットプレイスとは異なり、社内に閉じたコレクションで重複作業を防ぐ設計となっている。

- **ソース**: [TechCrunch Claude](https://techcrunch.com/2026/12/09/claudes-new-explore-page-will-let-you-find-artifacts-created-by-your-colleagues)
- **重要度**: 7/10
- **タグ**: 新機能, claude-console, release

---

## 2026-12-09

### Anthropic bans cryptanalysis with Claude as its own mathematician claims breakthroughs in number theory

Anthropic は利用ポリシーを改定し、広く使われている暗号を破る手法の開発や、その安全性を支える数学的問題を解くための Claude の利用を禁止した。背景には、Anthropic と OpenAI のモデルが楕円曲線暗号の弱点を見つけたとする NYT の報道がある。変更履歴によると、拡張フィルターは Claude Opus 5.5、Fable 5.2、Mythos 5.2 ですでに有効で、Opus セッションの 0.006% 未満に影響する見込み。Cyber Verification Program の参加者を含む全顧客が対象で、検知された依頼は「cryptanalysis」カテゴリで表示される。アプリへの暗号の実装、暗号に関わらない量子アルゴリズムの研究、既存の暗号コードのバグ修正は引き続き許可されるが、新しい暗号手法の開発や数論・計算量理論の研究が誤ってブロックされる可能性は Anthropic も認めている。同時期に Anthropic の数学者 Levent Alpöge が、Claude を使った数論の複数の未解決問題への成果と、AI 支援による新たな証明の公開予定を発表した。

- **ソース**: [The Decoder Claude](https://the-decoder.com/anthropic-bans-cryptanalysis-with-claude-as-its-own-mathematician-claims-breakthroughs-in-number-theory)
- **重要度**: 7/10
- **タグ**: claude-api, opus, 新機能

---

## 2026-12-08

### How we built Claude Code auto mode: a safer way to skip permissions

Anthropic Engineering が、Claude Code の新モード「auto mode」の設計背景と仕組みを解説した記事。手動承認ではユーザーが93%を承認してしまう「承認疲れ」が起きており、サンドボックスは保守が大変で、--dangerously-skip-permissions は無防備という課題があった。auto mode は承認をモデルベースの分類器に委任する中間的な方式で、入力層ではサーバー側のプロンプトインジェクション検知プローブがツール出力をスキャンし、行動層でも危険な操作を判定する二層防御を採る。社内インシデントログにある、リモートブランチの誤削除や認証トークンの流出、本番DBへのマイグレーション試行といった、モデルの過剰な自発性による事故の抑止を狙っている。

- **ソース**: [Anthropic Engineering](https://www.anthropic.com/research/claude-code-auto-mode)
- **重要度**: 8/10
- **タグ**: claude-code, 新機能, mcp

---

## 2026-11-11

### Claude Sheets・Whiteboards・Dataとは｜できること・使えるプラン・ベータの制限を整理

Claude の新機能として、チーム編集可能なスプレッドシート（Sheets）、ホワイトボード（Whiteboards）、ダッシュボード（Data）が追加された。Sheets と Whiteboards はベータ版で機能制限があり、Data は旧 Dashboards の正式版。Pro 以上のプランで利用可能だが、Free プランは対象外。会話から直接作成でき、チーム間で共同編集できるアーティファクトとして提供される。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/claude-sheets-whiteboards-data)
- **重要度**: 8/10
- **タグ**: 新機能, claude-console, release

---

## 2026-10-09

### Claude can now generate animated explainer videos and live data dashboards from text prompts

Anthropic が Claude に2つの新機能を追加しました。Dashboards は BigQuery や Snowflake などのデータソースと連携し、テキストプロンプトから自動更新されるダッシュボードを生成します。Motion はテキスト、図、画像からアニメーション解説動画を作成し、MP4 としてエクスポート可能です。Docs、Slides、Design はベータ版を卒業し、無料アカウントを含む全プランで利用可能になりました。Claude Design は12月14日までにメインアプリに統合される予定です。

- **ソース**: [The Decoder Claude](https://the-decoder.com/claude-can-now-generate-animated-explainer-videos-and-live-data-dashboards-from-text-prompts)
- **重要度**: 8/10
- **タグ**: 新機能, claude-console, release

---

## 2026-07-21

### New: Teach Claude a skill

Claude に新機能「Teach Claude a skill」が追加されたことがRedditで報告されています。ユーザーが Claude に特定のスキルを教えることができる機能のようです。コミュニティではトークン使用量などの実用性について議論が始まっています。公式発表ではなくユーザー発見の情報のため、詳細は不明な点が多い状況です。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1v2qdct/new_teach_claude_a_skill)
- **重要度**: 7/10
- **タグ**: 新機能, claude-console, cowork

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-07-21 | 自動生成 |
