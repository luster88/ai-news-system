---
title: Certification Exam
category: guides
subcategory: certification-exam
tags:
- claude-api
- claude-code
- claude-console
- mcp
- prompt
- setup
- 新機能
date: '2026-05-07'
updated: '2026-12-31'
sources:
- url: https://qiita.com/arahata0907/items/6e0f7bf1629cc52bfa53
  title: 【日本語解説付き試験問題集】Claude Certified Architect Foundations (CCA-F)
  date: '2026-05-07'
- url: https://qiita.com/arahata0907/items/6e0f7bf1629cc52bfa53
  title: 【日本語解説付き試験問題集】Claude Certified Architect Foundations (CCA-F)
  date: '2026-05-07'
- url: https://zenn.dev/ray_keymaso/articles/ccaf-official-docs-guide
  title: CCA-F/CCAR-F対策：Exam Guideの次に読む公式ドキュメント
  date: '2026-07-26'
- url: https://qiita.com/alphajinsei/items/b8e54e2c6a860df8808f
  title: Claude certification 全冠した
  date: '2026-08-11'
- url: https://zenn.dev/shino_i/articles/c8641ea1e9c5d5
  title: CCDV-F(Claude Certified Developer – Foundations)に合格しましたので所感を記事にまとめてみた
  date: '2026-08-31'
- url: https://qiita.com/Solbear/items/ad15ec59cc18cf9994c5
  title: Claude Certified Developer – Foundations（CCDV-F）に3日・8時間で970点合格した勉強法
  date: '2026-09-03'
- url: https://qiita.com/shokan/items/d463c0f59e6eae6df6c9
  title: CCAR-F（Claude Certified Architect - Foundations）取ったので感想
  date: '2026-10-29'
- url: https://zenn.dev/aishigoto/articles/cert-claude-exam-checklist-ja
  title: Claude認定資格を日本語で受ける前に確かめる8つのこと（受験資格・申し込み・改訂）
  date: '2026-11-05'
- url: https://qiita.com/Jnhk_8075/items/8ea6f7b5c723fdfa9f4b
  title: 【不合格体験記】Claude歴1週間のSEがCCAO-Fを受けたら594点だった
  date: '2026-12-27'
- url: https://zenn.dev/eric_walker/articles/2bf4bd534c7e34
  title: Claude 認定試験（CCAR-F v1.2 / CCDV-F v1.1）日本語ガイド公開後に確認した変更点と出題範囲外の落とし穴
  date: '2026-12-31'
---









# Certification Exam

---

## 2026-12-31

### Claude 認定試験（CCAR-F v1.2 / CCDV-F v1.1）日本語ガイド公開後に確認した変更点と出題範囲外の落とし穴

2026年12月25日に Anthropic Partner Academy が Claude 認定試験全5トラックの日本語版公式 Exam Guide PDF を公開しました。著者が英語版と日本語版を突き合わせて差分を確認したところ、バージョン・配点・問題数・出題目標はすべて一致しています。旧版（CCAR-F v1.1 や旧4試験体制）の情報がネットに多く残っている点も指摘されています。CCAR-F v1.2 では Domain 3（Claude Code の設定とワークフロー）と Domain 5（コンテキスト管理と信頼性）が実運用寄りに強化されました。具体的には REVIEW.md への分離、claude -p の --max-turns と --max-budget-usd、--append-system-prompt、PreToolUse Hook の使い分けなどが出題対象です。合格ラインは全トラック共通で 720/1,000 です。

- **ソース**: [Zenn claudecode](https://zenn.dev/eric_walker/articles/2bf4bd534c7e34)
- **重要度**: 5/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-12-27

### 【不合格体験記】Claude歴1週間のSEがCCAO-Fを受けたら594点だった

Claude歴1週間のSE（社会人2年目）が、Claude認定試験「CCAO-F（Claude Certified Associate - Foundations）」を約25時間の学習で受験し、594点（合格点720点）で不合格となった体験記。公式講座とUdemyの問題集（420問中解けたのは100問弱）、友人推薦の模試（1回目6割、2回目9割）で対策したが、1問あたり約3分かける演習に慣れ、本番の1問約1.7分（120分で70問）に対応できなかった。敗因は知識不足より、状況を読み取って最適な選択肢を選ぶ力と時間配分の準備不足だと分析している。試験は12月7日に改訂され難化したとされ、暗記中心の資格とは異なり応用情報に近い出題傾向との所感も述べられている。

- **ソース**: [Qiita claude](https://qiita.com/Jnhk_8075/items/8ea6f7b5c723fdfa9f4b)
- **重要度**: 4/10
- **タグ**: claude-console, setup

---

## 2026-11-05

### Claude認定資格を日本語で受ける前に確かめる8つのこと（受験資格・申し込み・改訂）

Claude認定資格を日本語で受験する際の注意点をまとめた記事。Claude Partner Network参加組織の社員のみが受験可能で、個人メールアドレスでは申し込めない。試験は120分の選択式で合格点は720点、結果は試験終了後すぐに表示される。申し込みはAnthropic Partner Academyから行い、Pearson VUEで日時を予約する。身分証明書の名前とプロフィールの完全一致が必須で、不一致の場合は24時間前までに訂正が必要。

- **ソース**: [Zenn claude](https://zenn.dev/aishigoto/articles/cert-claude-exam-checklist-ja)
- **重要度**: 6/10
- **タグ**: claude-api, setup

---

## 2026-10-29

### CCAR-F（Claude Certified Architect - Foundations）取ったので感想

Anthropic の認定資格 CCAR-F（Claude Certified Architect - Foundations）取得者による体験記。AWS SAA 相当の位置づけで、Claude Code の使いこなしは前提とし、適切な判断やトラブルシューティング能力が問われる。受験は認定パートナー企業の社員のみ可能で、2026年9月から日本語試験も提供開始。公式の Exam Guide や FAQ は一般公開されている。

- **ソース**: [Qiita claude](https://qiita.com/shokan/items/d463c0f59e6eae6df6c9)
- **重要度**: 6/10
- **タグ**: claude-code, 新機能

---

## 2026-09-03

### Claude Certified Developer – Foundations（CCDV-F）に3日・8時間で970点合格した勉強法

Claude認定資格CCDV-Fに3日8時間の学習で970点合格した体験記。公式Prep Courseを中心に学習し、特にProduction Engineering・Evals・Securityに注力。合格には公式教材の理解で十分だが、高得点にはAPIの仕組みやトレードオフの理解が必要。Claude Codeだけでなく、アプリケーション設計・実装・運用の幅広い知識が問われる。

- **ソース**: [Qiita claude](https://qiita.com/Solbear/items/ad15ec59cc18cf9994c5)
- **重要度**: 6/10
- **タグ**: claude-api, setup, 新機能

---

## 2026-08-31

### CCDV-F(Claude Certified Developer – Foundations)に合格しましたので所感を記事にまとめてみた

Claude認定資格CCDV-F（Claude Certified Developer – Foundations）の合格体験記。CCAO-Fと比較し、開発者向けで技術的正誤が明確なため、実務経験者にはむしろ取り組みやすい。「Applications and Integration」ドメインが全体の3分の1を占め、API連携・アプリケーション設計の理解が合格の鍵。実務でClaude APIやMCPに触れている開発者には、CCAO-Fより先に受験するのも推奨される。

- **ソース**: [Zenn claude](https://zenn.dev/shino_i/articles/c8641ea1e9c5d5)
- **重要度**: 6/10
- **タグ**: claude-api, 新機能, mcp

---

## 2026-08-11

### Claude certification 全冠した

Anthropic のパートナー企業向け Claude 認定資格4種（CCAR-F、CCAR-P、CCDV-F、CCAO-F）に全合格した体験記。2026年7月に公開されたばかりの新資格を含む。英語試験の難しさ、各資格の難易度差（CCDV-F < CCAR-F, CCAO-F < CCAR-P）、Udemy予想問題集の活用状況などを詳述。特にCCAR-Pは出題形式が複雑で難易度が高かった。

- **ソース**: [Qiita claude](https://qiita.com/alphajinsei/items/b8e54e2c6a860df8808f)
- **重要度**: 6/10
- **タグ**: claude-api, setup, 新機能

---

## 2026-07-26

### CCA-F/CCAR-F対策：Exam Guideの次に読む公式ドキュメント

Claude Certified Architect – Foundations（CCA-F/CCAR-F）試験対策のための公式ドキュメント学習ガイド。Exam Guideの5つのDomainに対応する公式資料の読み方と順番を整理し、特にDomain 1（Agentic Architecture & Orchestration）を中心に、エージェント制御、ツール実行ループ、ワークフローとエージェントの使い分けなど、試験で問われる判断基準を具体的なシナリオ例とともに解説している。

- **ソース**: [Zenn claude](https://zenn.dev/ray_keymaso/articles/ccaf-official-docs-guide)
- **重要度**: 6/10
- **タグ**: claude-api, claude-code, mcp

---

## 2026-05-07

### 【日本語解説付き試験問題集】Claude Certified Architect Foundations (CCA-F)

Anthropic社の公式資格「Claude Certified Architect Foundations (CCA-F)」に関する試験概要と対策を解説。試験はClaude Code、Agent SDK、MCPを活用した実践的なアーキテクト能力を証明するもので、現在はClaudeパートナー経由でのアクセスに限定されているが、近い将来一般公開される見込み。試験は120分60問で合格ラインは約72%、英語のみで実施され、Agenticアーキテクチャ、プロンプトエンジニアリング、MCP統合など5つのドメインから出題される。

- **ソース**: [Qiita claude](https://qiita.com/arahata0907/items/6e0f7bf1629cc52bfa53)
- **重要度**: 7/10
- **タグ**: claude-api, mcp, prompt

---

### 【日本語解説付き試験問題集】Claude Certified Architect Foundations (CCA-F)

Claude公式資格「Claude Certified Architect Foundations (CCA-F)」の日本語解説付き試験問題集がQiitaで公開された。現在はClaudeパートナー企業限定だが、将来の一般公開に備えてAgent SDK、MCP、プロンプト設計など実践的なアーキテクチャ構築スキルを証明できる資格として注目されている。120分60問で約72%の正答率が必要。

- **ソース**: [Qiita claudecode](https://qiita.com/arahata0907/items/6e0f7bf1629cc52bfa53)
- **重要度**: 7/10
- **タグ**: claude-api, mcp, prompt

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-05-07 | 自動生成 |
