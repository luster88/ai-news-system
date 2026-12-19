---
title: Ai Driven Development
category: guides
subcategory: ai-driven-development
tags:
- claude-code
- copilot
- cowork
- cursor
- mcp
- prompt
- setup
- sonnet
- 新機能
date: '2026-04-23'
updated: '2026-12-19'
sources:
- url: https://qiita.com/tuvy22686/items/efd5e3ba573abb9914d6
  title: 【個人開発】AI（Claude / Gemini）に設計を任せて、AWS 上に完全自動の競馬予測システムを構築した話【AIDD】
  date: '2026-04-23'
- url: https://qiita.com/shiba_mitue/items/c4ab303d8400f072ff8d
  title: 個人開発で字幕用のアプリ「KAMSK」をAI開発して公開したよ
  date: '2026-05-25'
- url: https://qiita.com/shimanto/items/ea108e0f4030c7a60d08
  title: AI駆動開発とは何か？Claude Code・GitHub Copilot・Cursorの使い分けと導入5ステップを整理してみた
  date: '2026-08-08'
- url: https://zenn.dev/scalar_sol_blog/articles/d65fca56924537
  title: 【チームによるAI駆動開発の勘所：第1回】AI駆動開発の本当のボトルネックは、コードを書く速度ではない
  date: '2026-08-17'
- url: https://qiita.com/usapino/items/cd0e9c6dafdb227d6da9
  title: AI駆動開発は「答え」を外部に求めてはいけない
  date: '2026-08-29'
- url: https://zenn.dev/racco/books/dd23e457e82f10
  title: 医療技術者のためのAI駆動開発（AIDD）完全攻略ハンドブック
  date: '2026-09-02'
- url: https://zenn.dev/rrr068/articles/ad0edb00dc6d35
  title: 仕様駆動開発でE2Eテストを高速自動生成してみる
  date: '2026-10-07'
- url: https://zenn.dev/utengo/articles/ai-yosegaki-feature-overnight
  title: 「1月中旬に公開」の予定だった機能を、オーナーの一言からAIが一晩で作った話
  date: '2026-11-13'
- url: https://zenn.dev/tildesleep/articles/cc-sdd-reading-notes
  title: cc-sdd を使ってみる - 読書記録サービスを題材として設計から実装まで
  date: '2026-12-09'
- url: https://ai-heartland.com/agent/ai-native-sdlc-start
  title: AIネイティブ SDLC の始め方｜全工程でなく1つの詰まりから直す
  date: '2026-12-19'
---










# Ai Driven Development

---

## 2026-12-19

### AIネイティブ SDLC の始め方｜全工程でなく1つの詰まりから直す

Anthropicの手引き「The path to an AI-native SDLC」を解説した記事。全工程を一度に自動化せず、着想から本番までで最も詰まっている工程を1つ選び、1チームだけで直す進め方を紹介している。週次でのエージェント利用、テストとビルドが1コマンドで走る状態、テレメトリの監視連携など6つの前提と、速さと質の指標設定・最長の待ち時間の特定・1チームで1つ直す、という3ステップを整理する。サンドボックスで到達範囲を制限すると許可確認が84%減ったことや、Claude Codeチームの実績（マージPR数が2倍超、revert率が40%以上減）も紹介されているが、いずれも1件の事例の数値である。

- **ソース**: [AI Heartland](https://ai-heartland.com/agent/ai-native-sdlc-start)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, setup

---

## 2026-12-09

### cc-sdd を使ってみる - 読書記録サービスを題材として設計から実装まで

仕様駆動開発ツール cc-sdd を Claude Code で使い、読書記録サービスを題材に、アイデアから仕様作成・実装・最終検証までを実践した Zenn の記事。要件・設計・タスクの 3 文書からなる spec を、アカウント・ノート・公開閲覧の 3 機能について作成し、ローカルの Supabase で実装している。要件は EARS 記法で書かれ、各段階の成果物は .kiro/ 配下の Markdown と spec.json に残り、人間の承認を挟んで次の段階へ進む。/kiro-steering（プロジェクトの前提情報の整備）や /kiro-discovery（進め方の判定）といった 5 つのコマンドの挙動を順に紹介している。導入手順は扱わず、公式リポジトリ gotalab/cc-sdd を参照する形になっている。

- **ソース**: [Zenn claudecode](https://zenn.dev/tildesleep/articles/cc-sdd-reading-notes)
- **重要度**: 5/10
- **タグ**: claude-code, setup, prompt

---

## 2026-11-13

### 「1月中旬に公開」の予定だった機能を、オーナーの一言からAIが一晩で作った話

個人開発の寄せ書きアプリで、AI（Claude）に開発を任せる運用体制において、1月中旬予定の新機能を一晩で実装・提出した事例。オーナーの「今すぐ始めたい」という一言から、サーバー構築・UI実装・ストア申請まで自動化された定期タスクが進行。人間の役割は「気づき」と「判断」に集約され、コード記述時間はゼロ。AI主導の開発では作るコストよりも「何を作るか」の判断が速さを決める鍵になることを示唆。

- **ソース**: [Zenn claude](https://zenn.dev/utengo/articles/ai-yosegaki-feature-overnight)
- **重要度**: 7/10
- **タグ**: claude-code, cowork, 新機能

---

## 2026-10-07

### 仕様駆動開発でE2Eテストを高速自動生成してみる

既存コードから仕様書を逆起こしし、Claude Sonnet 5とGPT-6 Lunaを役割分担させてE2Eテストを自動生成する「AI仕様駆動開発（AI-SDD）」の手法を解説。Sonnet 5で高品質な仕様書・シナリオを作成し、出力トークン単価の安いLunaでPlaywrightコードを大量生成することでコストを最適化。仕様書にDOMセレクターを明記することでLunaのHallucinationを防ぐのがポイント。

- **ソース**: [Zenn claude](https://zenn.dev/rrr068/articles/ad0edb00dc6d35)
- **重要度**: 6/10
- **タグ**: sonnet, prompt, cowork

---

## 2026-09-02

### 医療技術者のためのAI駆動開発（AIDD）完全攻略ハンドブック

医療従事者向けのAI駆動開発（AIDD）実践ガイド。プログラミング未経験の医療技術者が、CursorやClaude Codeを活用して現場のWebツールや自動化スクリプトを開発する方法を解説。プログラミング知識の壁をAIで乗り越え、医療現場の課題解決を実現する手法を提供。

- **ソース**: [Zenn claude](https://zenn.dev/racco/books/dd23e457e82f10)
- **重要度**: 6/10
- **タグ**: claude-code, cursor, cowork

---

## 2026-08-29

### AI駆動開発は「答え」を外部に求めてはいけない

AI駆動開発において、外部の「正解」を求めすぎることの危険性を指摘。既存プロセスの部分置換とVibe Codingの極端な二極化を批判し、重要なのは「AIが安全に書ける構造」を設計すること。DDDやClean Architectureなどの設計思想を理解した上で、プロジェクト固有の正解を作るべきと主張。AI時代には設計判断能力がより重要になる。

- **ソース**: [Qiita claudecode](https://qiita.com/usapino/items/cd0e9c6dafdb227d6da9)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-08-17

### 【チームによるAI駆動開発の勘所：第1回】AI駆動開発の本当のボトルネックは、コードを書く速度ではない

AI駆動開発においてコード生成速度（Inner Loop）が向上しても、人間による評価・統合・修正（Middle Loop）がボトルネックとなり、全体の開発速度が上がらない現象を解説。Supervisory Engineering（監督型エンジニアリング）という概念を導入し、自律停止の仕組み（アンドン）やポカヨケによる省人化で Middle Loop の負荷を下げる方法を提案。

- **ソース**: [Zenn claude](https://zenn.dev/scalar_sol_blog/articles/d65fca56924537)
- **重要度**: 7/10
- **タグ**: claude-code, cowork, prompt

---

## 2026-08-08

### AI駆動開発とは何か？Claude Code・GitHub Copilot・Cursorの使い分けと導入5ステップを整理してみた

AI駆動開発において、Claude Code・GitHub Copilot・Cursorの使い分け基準と、小規模チームが失敗しにくい導入手順を整理した記事。コード補完中心から「AIに作業を委任し、人間が判断する」スタイルへの転換が重要と説く。導入5ステップとして、小規模タスクでの試行、ルール策定、パイロット運用、検証体制の整備、テンプレート化を提示している。

- **ソース**: [Qiita claudecode](https://qiita.com/shimanto/items/ea108e0f4030c7a60d08)
- **重要度**: 6/10
- **タグ**: claude-code, copilot, cursor

---

## 2026-05-25

### 個人開発で字幕用のアプリ「KAMSK」をAI開発して公開したよ

個人開発者が Claude を使って字幕生成アプリ「KAMSK」を約1ヶ月で開発・公開した事例。VanillaJS/HTML/CSS のモックから始め、ChatGPT でデザイン生成、Claude で機能実装を進めた。AI 開発の勘所を掴むため、あえて段階的にモックを作成し、要件定義を明確化しながら進めた点が特徴。エラーや独自解釈への対処など、AI 開発の実践的な課題と対処法が記載されている。

- **ソース**: [Qiita claude](https://qiita.com/shiba_mitue/items/c4ab303d8400f072ff8d)
- **重要度**: 6/10
- **タグ**: claude-code, 新機能, prompt

---

## 2026-04-23

### 【個人開発】AI（Claude / Gemini）に設計を任せて、AWS 上に完全自動の競馬予測システムを構築した話【AIDD】

個人開発者がAI Driven Development（AIDD）の実用性を検証するため、Gemini を設計の整理役、Claude Code を実装役として使い分け、AWS サーバーレス上に競馬予測システムを構築した事例。SQS + Lambda で最大1,000並列のバックテスト処理を実現し、AIに設計書生成・レビュー・品質管理まで任せることで、人間はアーキテクチャ判断に集中できる開発スタイルを実践。設計エージェントと開発エージェントを分離し、CLAUDE.md でルールを統一することで品質を担保している。

- **ソース**: [Qiita claude](https://qiita.com/tuvy22686/items/efd5e3ba573abb9914d6)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-23 | 自動生成 |
