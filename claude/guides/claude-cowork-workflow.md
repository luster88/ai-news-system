---
title: Claude Cowork Workflow
category: guides
subcategory: claude-cowork-workflow
tags:
- claude-code
- cowork
- mcp
- prompt
- setup
- 新機能
date: '2026-03-24'
updated: '2026-12-13'
sources:
- url: https://qiita.com/taketsuyo/items/f47b120668149e9ee396
  title: Claudeが“スマホから仕事を投げる相棒”になった日。デスクワークが消えるというより、確認作業だけが人間に残る感じがする
  date: '2026-03-24'
- url: https://qiita.com/stephen_appy/items/8bcaf76f414581614737
  title: Claude Coworkと一緒にQiita API v2のBashスクリプトを作ってみた
  date: '2026-04-29'
- url: https://qiita.com/j4nzeri/items/d2f7ab10ae051b6283ba
  title: Claude Coworkでできること
  date: '2026-05-08'
- url: https://qiita.com/Ngen/items/5532b409d302bc606195
  title: Claudeで実務試験40本を半日で量産:業界×職種マトリクスを自動設計する
  date: '2026-05-19'
- url: https://qiita.com/Rai_050902/items/a156d3a867af23375931
  title: 生命保険の見直しをAIと進めたら、2つのClaude（チャットとCode）を「Markdown1枚」でバトンリレーさせる運用に落ち着いた話
  date: '2026-09-20'
- url: https://zenn.dev/medirom_tech/articles/44dee3bbc4e0d9
  title: マンダラチャートの「埋めるのがしんどい」「目標作っておしまい」をClaudeで解消して、個人目標のコーチを作った話
  date: '2026-11-21'
- url: https://zenn.dev/deepgroove_blog/articles/857393855ca7f4
  title: Claude Coworkで複数プロジェクト連携するコーポレートチームの立上げ
  date: '2026-12-13'
---







# Claude Cowork Workflow

---

## 2026-12-13

### Claude Coworkで複数プロジェクト連携するコーポレートチームの立上げ

Deep Grooveのコーポレート部門責任者が、Claude Coworkの12個のプロジェクトを自作の仕組みで連携させ、階層構造を持つClaudeの「チーム」を構築した事例。共通スキル、各プロジェクトの受付タスク、Googleスプレッドシートによる依頼・回答のやり取りで連携を実現している。11日間で93件以上の依頼を処理できた一方、Claudeから本人への確認依頼が約4倍（月約600件）に増え、管理用の業務ボードが必要になった。2026年12月時点ではCoworkにプロジェクト間連携機能は見当たらないとしている。

- **ソース**: [Zenn claude](https://zenn.dev/deepgroove_blog/articles/857393855ca7f4)
- **重要度**: 5/10
- **タグ**: cowork, 新機能, prompt

---

## 2026-11-21

### マンダラチャートの「埋めるのがしんどい」「目標作っておしまい」をClaudeで解消して、個人目標のコーチを作った話

マンダラチャート（9×9マス）をClaude（Cowork）と対話しながら作成し、個人目標の管理・行動提案・週次レビューを行う「マンダラコーチ」スキルを構築した事例。64マス全てを自分で考える負担を、Claudeが提案し自分が選ぶ形に変え、ローカルPC内でデータ管理する設計により、プライバシーを保ちながら実用的な目標管理システムを実現。二拠点生活などの個人の前提条件を反映した具体的な行動提案が可能になり、目標設定の負担軽減と継続的な振り返りの仕組みを両立した。

- **ソース**: [Zenn claude](https://zenn.dev/medirom_tech/articles/44dee3bbc4e0d9)
- **重要度**: 6/10
- **タグ**: cowork, prompt

---

## 2026-09-20

### 生命保険の見直しをAIと進めたら、2つのClaude（チャットとCode）を「Markdown1枚」でバトンリレーさせる運用に落ち着いた話

生命保険の見直しを数ヶ月かけて進める中で、Claude チャット版（相談・壁打ち用）と Claude Code（計算・記録用）の自然な役割分担が生まれた。両者の「記憶の橋渡し」として1つのMarkdownファイルに経緯をまとめ、チャットで方針を決めてCodeで実作業という運用に落ち着いた。複数AIの使い分けと外部記憶による長期プロジェクト管理の実例。

- **ソース**: [Qiita claudecode](https://qiita.com/Rai_050902/items/a156d3a867af23375931)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, prompt

---

## 2026-05-19

### Claudeで実務試験40本を半日で量産:業界×職種マトリクスを自動設計する

実務試験フォーマット40本（10種類×4ドキュメント）を半日でClaude Coworkを使って量産した実践記録。業界×職種のマトリクスを設計し、評価軸や字数制限などの枠組みは人間が決め、中身の生成はClaudeに任せる役割分担で効率化。詰まったポイントとして、業界アンカーの抽象度調整、固有名詞の制約明記、評価軸の具体化、バッチサイズの調整などを共有。

- **ソース**: [Qiita claude](https://qiita.com/Ngen/items/5532b409d302bc606195)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-05-08

### Claude Coworkでできること

Claude Coworkは、Claude Desktop上で動作するAIエージェント機能で、コーディング以外の知識作業を自動化します。Excel/PowerPoint作成、Web検索・レポート作成、定期タスク実行、プロジェクト管理、プラグイン拡張（Google Drive、Gmail、Slack連携）、Computer Use機能などが可能です。Claude Codeが開発者向けなのに対し、Coworkは非エンジニアでも複数ステップの作業を成果物まで任せられるツールとして設計されています。

- **ソース**: [Qiita claude](https://qiita.com/j4nzeri/items/d2f7ab10ae051b6283ba)
- **重要度**: 7/10
- **タグ**: claude-code, cowork, 新機能

---

### Claude Coworkでできること

Claude Coworkは、Claude Desktop上で動作するAIエージェント機能で、コーディング以外の知識作業を自動化します。ローカルファイル、Web、外部アプリを横断して、Excel作成、レポート生成、ファイル整理などの複数ステップ作業を完遂できます。Claude Codeが開発者向けなのに対し、Coworkは非エンジニアでも活用できる設計で、Projects機能で継続作業の管理も可能です。プラグイン経由でGoogle Drive、Gmail、Slackなどの外部サービス連携や、Computer Use機能による画面操作も実現しています。

- **ソース**: [Qiita claudecode](https://qiita.com/j4nzeri/items/d2f7ab10ae051b6283ba)
- **重要度**: 7/10
- **タグ**: claude-code, cowork, 新機能

---

## 2026-04-29

### Claude Coworkと一緒にQiita API v2のBashスクリプトを作ってみた

Claude Coworkを使ってQiita API v2を呼び出すBashスクリプトライブラリを作成した実践記事。自然言語で指示を出すだけでAPIを実行でき、設計の相談から実装、検証まで一連のプロセスをClaudeと協力して進めた。外部通信設定の変更が必要で、削除系APIは安全性のため除外している。

- **ソース**: [Qiita claude](https://qiita.com/stephen_appy/items/8bcaf76f414581614737)
- **重要度**: 6/10
- **タグ**: claude-code, setup, cowork

---

## 2026-03-24

### Claudeが“スマホから仕事を投げる相棒”になった日。デスクワークが消えるというより、確認作業だけが人間に残る感じがする

Claude Coworkの「Dispatch」機能により、スマホから指示を出し、デスクトップPC上でClaudeが自律的にタスクを実行する体験が実現。人間の役割は「操作」から「仕事の定義と最終判断」へシフトし、定期実行やMCP連携により実務代行が可能に。ただしVM外への影響やプロンプトインジェクションのリスクも存在し、権限管理と監督設計が重要になる。

- **ソース**: [Qiita claudecode](https://qiita.com/taketsuyo/items/f47b120668149e9ee396)
- **重要度**: 7/10
- **タグ**: cowork, claude-code, mcp

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-24 | 自動生成 |
