---
title: Enterprise Adoption
category: guides
subcategory: enterprise-adoption
tags:
- claude-api
- claude-code
- claude-console
- cowork
- cursor
- mcp
- performance
- pricing
- setup
date: '2026-03-28'
updated: '2026-12-18'
sources:
- url: https://zenn.dev/kenji_harada/articles/ai-coding-revolution-2026
  title: AIコーディング革命の実態：スタートアップが先行する理由と大企業の課題
  date: '2026-03-28'
- url: https://ai-heartland.com/explain/spotify-microsoft-claude-enterprise-2026
  title: SpotifyとMicrosoftが語るClaude活用最前線：1日4,500デプロイとAzure AI Foundryエージェント構築の実態
  date: '2026-05-20'
- url: https://zenn.dev/aigakari_jp/articles/6a6bfe91b5ddbd
  title: 説明会のあと、質問が増えた。2回目の説明でまとめて答えたこと
  date: '2026-10-24'
- url: https://qiita.com/_it_/items/3bc61c3a95c1a4cd89cb
  title: 【Claude Enterprise × Entra ID】SCIM 連携で学んだ「誰が使えるか」と「どの部門か」を分けるグループ設計
  date: '2026-12-15'
- url: https://qiita.com/kosuke_miyamoto/items/1ebd91b27b2a50bc58fe
  title: Claude on Amazon Bedrock を組織に配る 3 つの方式を整理する ― ccwb / Claude apps gateway
    / Amazon Bedrock Gateway（2026年12月版）
  date: '2026-12-18'
---





# Enterprise Adoption

---

## 2026-12-18

### Claude on Amazon Bedrock を組織に配る 3 つの方式を整理する ― ccwb / Claude apps gateway / Amazon Bedrock Gateway（2026年12月版）

Claude Code / Claude Desktop を Amazon Bedrock 経由で組織に配る3方式（ccwb、Claude apps gateway、Amazon Bedrock Gateway）を整理した記事。ccwb は IdP のサインイン結果を AWS STS の一時認証情報に交換して端末から Bedrock を直接呼ぶ方式で、「鍵の配り方」にあたる。一方、Claude apps gateway と Bedrock Gateway は通信の経路上に「関所」を置く方式とされる。2026年7月に Anthropic が Claude apps gateway を公開し、ccwb はメンテナンスモードに移行した。12月の re:Invent で AWS が Amazon Bedrock Gateway を gated preview で発表したが、料金・リージョン・対応クライアントは未公開で、他2方式との関係も明記されていない。

- **ソース**: [Qiita claude](https://qiita.com/kosuke_miyamoto/items/1ebd91b27b2a50bc58fe)
- **重要度**: 6/10
- **タグ**: claude-code, claude-api, setup

---

## 2026-12-15

### 【Claude Enterprise × Entra ID】SCIM 連携で学んだ「誰が使えるか」と「どの部門か」を分けるグループ設計

Claude Enterprise を Microsoft Entra ID と SCIM 連携で全社配布する際のグループ設計を解説した記事。部署属性ベースの動的グループをそのまま Claude に同期すると、部内共用アカウントなど利用させたくないアカウントまで追加されてしまう問題が起きた。解決策として、既存の権限グループ（claude-role-*）にだけ Claude のグループマッピングを適用して「利用判定」を担わせ、部署の動的グループは「所属判定」専用に分離した。これにより部門単位のコスト管理、スキルの公開範囲、プロジェクト・チャットの共有にも応用できる。製品仕様は2026年12月時点で、Entra の memberOf プレビュー機能は終了し MemberOf Next への移行が必要という注意も含まれる。

- **ソース**: [Qiita claude](https://qiita.com/_it_/items/3bc61c3a95c1a4cd89cb)
- **重要度**: 5/10
- **タグ**: claude-console, setup, pricing

---

## 2026-10-24

### 説明会のあと、質問が増えた。2回目の説明でまとめて答えたこと

従業員20名台の小企業でClaude導入後、数週間経過して質問が増えたため2回目の説明会を実施。回数制限、モデルの違い、チャットと任せる使い方の違いを説明し、プロジェクト機能でコンテキストの重要性を実演。一度に全て教えるより、使いながら少しずつ教える方が効果的と判明。月1回1時間程度の定期的なフォローアップが有効。

- **ソース**: [Zenn claude](https://zenn.dev/aigakari_jp/articles/6a6bfe91b5ddbd)
- **重要度**: 5/10
- **タグ**: cowork, setup, claude-console

---

## 2026-05-20

### SpotifyとMicrosoftが語るClaude活用最前線：1日4,500デプロイとAzure AI Foundryエージェント構築の実態

2026年5月のAnthropicカンファレンスで、SpotifyとMicrosoftがClaude活用の実態を公開。Spotifyは2,800人のエンジニア組織で99%がAI支援コーディングを使用し、PR頻度が76%増加、全PRの63%がAI支援で作成されている。1日4,500デプロイという生産性を実現し、毎月1,000件超のPRが自動マージされている。MicrosoftはAzure AI Foundry上でClaude Sonnet 4.6を使ったエージェント構築を実演し、1,400以上のMCPツールとの統合を紹介した。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/spotify-microsoft-claude-enterprise-2026)
- **重要度**: 8/10
- **タグ**: claude-code, performance

---

## 2026-03-28

### AIコーディング革命の実態：スタートアップが先行する理由と大企業の課題

AIコーディングツール（Claude Code、Cursor）の導入がスタートアップと大企業で大きく差が開いている実態を報告。スタートアップは90%が導入済みである一方、大企業は30%に留まる。この差は技術的な問題ではなく、セキュリティポリシーや組織の意思決定速度、エンジニアのマインドセットの違いから生まれている。MCPサーバーを活用した自動化システムの構築例や、AIコーディングで必要となる新しいスキルセット（設計力、品質管理）についても解説。

- **ソース**: [Zenn claude](https://zenn.dev/kenji_harada/articles/ai-coding-revolution-2026)
- **重要度**: 6/10
- **タグ**: claude-code, cursor, mcp

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-28 | 自動生成 |
