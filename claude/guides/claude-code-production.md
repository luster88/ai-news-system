---
title: Claude Code Production
category: guides
subcategory: claude-code-production
tags:
- claude-code
- cowork
- prompt
- setup
- 新機能
date: '2026-05-22'
updated: '2026-11-29'
sources:
- url: https://ai-heartland.com/agent/omni-agentic-analytics-harness
  title: OmniのAIアナリティクス：Claude専用ハーネスでBlobbyを本番に届けた18ヶ月の設計判断
  date: '2026-05-22'
- url: https://qiita.com/suzuderu/items/b9eff35251d76292f3f9
  title: Claude Codeで個人アプリを量産して分かった、実務で効く小さなコツ
  date: '2026-08-02'
- url: https://ai-heartland.com/agent/claude-code-production
  title: Claude Code 本番運用｜PR運用をチームに入れる順番、/ship・承認ポリシーと信頼の境界
  date: '2026-11-29'
---



# Claude Code Production

---

## 2026-11-29

### Claude Code 本番運用｜PR運用をチームに入れる順番、/ship・承認ポリシーと信頼の境界

Claude Code 本番運用では、PR作業をエージェントに任せる範囲を手元から段階的に広げる。最初は push 前に /code-review で自分のブランチをレビューし、次に /ship でPR作成・レビュー・見張りを自動化する。チーム運用では承認ポリシーを observe モードで1〜2週間試してから強制化し、CLAUDE.md にルールを記載する。

- **ソース**: [AI Heartland](https://ai-heartland.com/agent/claude-code-production)
- **重要度**: 7/10
- **タグ**: claude-code, setup, cowork

---

## 2026-08-02

### Claude Codeで個人アプリを量産して分かった、実務で効く小さなコツ

個人開発者が Claude Code を使って90本以上のモバイルアプリを量産する中で得た実践的なノウハウ。ビルド成果物の検証不足、並列実行時のファイルシステム競合、ルールファイルの設計ミス、サブエージェントへの情報伝達不足など、実際にハマった落とし穴と対処法を具体的に解説。AI エージェントは実装速度を上げるが、運用面での設計が重要という知見をまとめている。

- **ソース**: [Qiita claudecode](https://qiita.com/suzuderu/items/b9eff35251d76292f3f9)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-05-22

### OmniのAIアナリティクス：Claude専用ハーネスでBlobbyを本番に届けた18ヶ月の設計判断

OmniのCTOが2026年5月のAnthropic「Code with Claude」イベントで、アジェンティック分析プラットフォーム「Blobby」の18ヶ月にわたる設計判断を公開。99%のコードをClaude Codeで記述し、月間1033億トークンを消費する本番システムの進化過程と、セマンティック層を用いたClaude中心のアーキテクチャ設計について詳述。自然言語からSQLへの変換においてセマンティック層がキュレーション・コンテキスト・パーミッション・フィードバックループの4つの役割を果たし、Claudeのコンテキスト問題を解決している。

- **ソース**: [AI Heartland](https://ai-heartland.com/agent/omni-agentic-analytics-harness)
- **重要度**: 7/10
- **タグ**: claude-code, 新機能, cowork

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-05-22 | 自動生成 |
