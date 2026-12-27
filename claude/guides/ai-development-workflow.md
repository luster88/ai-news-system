---
title: Ai Development Workflow
category: guides
subcategory: ai-development-workflow
tags:
- claude-code
- cowork
- cursor
- performance
- prompt
- 新機能
date: '2026-04-25'
updated: '2026-12-27'
sources:
- url: https://zenn.dev/m_525/articles/3556bee089853f
  title: AI を活用した2つの開発フロー エージェント駆動開発 × ドキュメントファースト開発
  date: '2026-04-25'
- url: https://qiita.com/mellowlaunch/items/6470d11a34a2ef027d59
  title: CodexとClaude Codeが変える開発速度
  date: '2026-05-12'
- url: https://zenn.dev/toshiyuki_wwm/articles/58eeb45148fc6e
  title: IT部門の品質管理（QA）担当が、筋トレログをAIに「Markdown」で渡せるiOSアプリをリリースした話
  date: '2026-08-29'
- url: https://qiita.com/sud/items/6ac33bc05c1898ffaa03
  title: Claude Code で電子機器を作る（8）基板：配置を AI に任せ、自動配線がうまくいかず、道具を自作した
  date: '2026-12-27'
---




# Ai Development Workflow

---

## 2026-12-27

### Claude Code で電子機器を作る（8）基板：配置を AI に任せ、自動配線がうまくいかず、道具を自作した

Claude Code で電子機器を設計する連載の第8回。基板の初期配置をAIに任せ、データシート準拠のIC別雛形（Python）を作らせて build_pcb.py で組み合わせる手法を紹介している。コネクタの鏡像によるピン反転、ESP32アンテナ周辺の禁止領域違反などをAI自作の検査ツール（check_mate.py、check_antenna.py）で検出した。FPGAのBGAピン引き出し検討で6層から4層へ変更し、JLCPCBの製造規則も set_rules.py で自動設定した。後半は自動配線がうまくいかず、道具を自作した話だが、本文は途中で終わっている。

- **ソース**: [Qiita claudecode](https://qiita.com/sud/items/6ac33bc05c1898ffaa03)
- **重要度**: 4/10
- **タグ**: claude-code, 新機能

---

## 2026-08-29

### IT部門の品質管理（QA）担当が、筋トレログをAIに「Markdown」で渡せるiOSアプリをリリースした話

IT部門のQA担当者が、筋トレログをMarkdown形式でエクスポートしてAIに渡せるiOSアプリを開発・リリースした事例。CursorやClaude、GPT、Geminiを「プロジェクトチーム」として役割分担させ、191件の単体テストを含むQAプロセスを適用。AIが理解しやすいMarkdownテーブル形式でのデータ出力に特化し、既存アプリのOCR誤認識問題を解決した。

- **ソース**: [Zenn claude](https://zenn.dev/toshiyuki_wwm/articles/58eeb45148fc6e)
- **重要度**: 6/10
- **タグ**: cursor, cowork, prompt

---

## 2026-05-12

### CodexとClaude Codeが変える開発速度

CodexとClaude Codeが開発速度を変革する仕組みを解説。実装・失敗・修正の試行錯誤サイクルが圧倒的に短縮され、非同期・並列開発によりチーム全体のリードタイムが削減される。AIが生成したコード成果物を見抜く審美眼が、これからのエンジニアに求められる開発力となる。

- **ソース**: [Qiita claudecode](https://qiita.com/mellowlaunch/items/6470d11a34a2ef027d59)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, performance

---

## 2026-04-25

### AI を活用した2つの開発フロー エージェント駆動開発 × ドキュメントファースト開発

Claude Code や Cursor を活用した開発手法として、0→1フェーズでは PM/Dev/QA の3エージェントが保守性のある MVP を高速構築する「エージェント駆動開発」、1→N フェーズでは実装前にドキュメントを更新する「ドキュメントファースト開発」を使い分けるアプローチを提案。Multi-Agent Development や Spec-Driven Development の方向性に基づき、品質を担保しながら AI を活用する実践的な開発フローを解説。

- **ソース**: [Zenn claude](https://zenn.dev/m_525/articles/3556bee089853f)
- **重要度**: 6/10
- **タグ**: claude-code, cursor, cowork

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-25 | 自動生成 |
