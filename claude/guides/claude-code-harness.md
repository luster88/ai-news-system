---
title: Claude Code Harness
category: guides
subcategory: claude-code-harness
tags:
- claude-api
- claude-code
- cowork
- mcp
- opus
- prompt
- setup
- windows
- 新機能
date: '2026-04-04'
updated: '2026-12-29'
sources:
- url: https://zenn.dev/kosk_t/articles/claude-code-harness-audit-skill
  title: Claude Codeの設定、何から手をつける？ ハーネスエンジニアリングを体系化するスキルを作った
  date: '2026-04-04'
- url: https://qiita.com/daisuke-nagata/items/8f82bb7e2d51343657fd
  title: Claude Codeのハーネスは下から積め——MCPから入って壊した3ヶ月で学んだ積み上げ順
  date: '2026-05-22'
- url: https://www.reddit.com/r/ClaudeAI/comments/1vrjryf/week_3_of_making_my_fishing_game_entirely_with_ai
  title: Week 3 of making my fishing game entirely with AI
  date: '2026-08-18'
- url: https://zenn.dev/itdo/articles/8c62b571b7ec6e
  title: ChatGPT／CodexとClaude／Claude Codeを整理する――製品名ではなく4つの軸で見る
  date: '2026-08-24'
- url: https://zenn.dev/pythona/articles/claude-code-harness-first-setup
  title: Claude Codeにハーネスを導入した — 不変条件はHookで強制する
  date: '2026-10-24'
- url: https://claude.dev/blog/unhobbling-agent-harnesses
  title: Unhobbling agent harnesses / claude.dev Blog
  date: '2026-12-12'
- url: https://qiita.com/shirochan/items/6d79349a479f70d7a5cb
  title: Claude Codeで理解する「ハーネス」入門から設計・実践まで
  date: '2026-12-12'
- url: https://zenn.dev/satoh_y_0323/articles/ef51c85a8b44d4
  title: Claude Code の無人運転ハーネス Okloom は、なぜこの構成なのか
  date: '2026-12-29'
---







# Claude Code Harness

---

## 2026-12-29

### Claude Code の無人運転ハーネス Okloom は、なぜこの構成なのか

Claude Code に Issue を渡して PR 作成まで任せる無人運転ハーネス Okloom（v0.4.4 まで）の設計思想を、構成図を使って解説した記事。実装を担う「作業役」と、編集不可で判定のみ行う「評価役」の2つに分け、型チェック・lint・テスト・E2E をコマンドの終了コードで先に検証し、AI にはコマンドで判定できない完了条件の確認だけを任せる。人に回す PR の条件はスクリプトで判定し、3回直しても不合格なら Issue を人に戻す。状態は Issue と PR のラベルで GitHub 上に残し、途中停止にも備える。

- **ソース**: [Zenn claudecode](https://zenn.dev/satoh_y_0323/articles/ef51c85a8b44d4)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, 新機能

---

## 2026-12-12

### Unhobbling agent harnesses / claude.dev Blog

Claude 公式ブログ（claude.dev）の記事で、エージェントハーネスには構造を加えることと Claude の邪魔をしないことのバランスが必要だと論じている。Claude の性能が上がった結果、「作業をダブルチェックせよ」といった検証儀式の指示や中間段階のレビューなど、以前は有効だった対策がアンチパターンになりコストだけを増やすと指摘する。Opus 5.5 を使った簡易サポートデスクのベンチマークでは、検証儀式の指示により性能向上なしでコストが約23%増加した。こうしたアンチパターンを見つけて修正するため、claude-api スキルに harness-audit と prompt-audit の2つのコマンドが用意されている。

- **ソース**: [Hatena Bookmark Claude](https://claude.dev/blog/unhobbling-agent-harnesses)
- **重要度**: 7/10
- **タグ**: claude-api, opus, prompt

---

### Claude Codeで理解する「ハーネス」入門から設計・実践まで

Anthropic公式ドキュメントとエンジニアリングブログを一次資料に、AIエージェントにおける「ハーネス」の概念を整理した入門記事。Claude Codeはモデル（Claude）を実際に仕事ができるエージェントにする「ハーネス」であり、ツール・コンテキスト管理・実行環境・権限制御・メモリ読み込み・ループ処理を提供する層だと解説している。CLAUDE.md・フック・権限といった自分のハーネスを組む基本、長時間動くエージェントのハーネス設計事例、Claude Code v2.1.314での実践結果へと進む構成。開発者が調整できる部分の大半はハーネス側であり、同じモデルでもハーネスの作り方で結果が大きく変わる点を強調している。

- **ソース**: [Qiita claude](https://qiita.com/shirochan/items/6d79349a479f70d7a5cb)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, mcp

---

## 2026-10-24

### Claude Codeにハーネスを導入した — 不変条件はHookで強制する

Expo/Supabaseアプリ開発でClaude Codeが同じ失敗（ios/android直接編集、components/ui原本改造）を繰り返す問題に対し、OpenAIのハーネスエンジニアリング手法を適用。48行のCLAUDE.md、6本のdocs構造、4本のGit Hook（protect-env/protect-native等）、5個のSkillを導入し、不変条件を強制・実装は指示に分離。Hookはexit 2で停止し代替案をstderrで返す設計により、LLMの自律的な復帰を促進した。

- **ソース**: [Zenn claude](https://zenn.dev/pythona/articles/claude-code-harness-first-setup)
- **重要度**: 7/10
- **タグ**: claude-code, setup, prompt

---

## 2026-08-24

### ChatGPT／CodexとClaude／Claude Codeを整理する――製品名ではなく4つの軸で見る

ChatGPT/CodexとClaude/Claude Codeの違いを製品名ではなく4つの軸（業務/開発、操作IF、実行環境、Windows/WSL2）で整理。デスクトップアプリ利用でも実行場所はLocal/Cloud/Remoteで異なり、製品選択には作業目的・必要資源・継続条件・OS環境を先に決めることが重要と解説。

- **ソース**: [Zenn claude](https://zenn.dev/itdo/articles/8c62b571b7ec6e)
- **重要度**: 6/10
- **タグ**: claude-code, setup, windows

---

## 2026-08-18

### Week 3 of making my fishing game entirely with AI

ユーザーがClaude AIを使って釣りゲームを開発する3週目の進捗報告。Claude Artifactsでの開発からMCPを使用したBlenderとGodot連携へとワークフローを進化させ、ほぼすべての開発をClaudeで実施（画像生成のみChatGPT使用）。Godot 4.7.1エンジンとClaude Code MCPを活用し、コンセプトアート生成から3Dモデリング、実装まで一貫したAI支援開発の実例を紹介。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1vrjryf/week_3_of_making_my_fishing_game_entirely_with_ai)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, cowork

---

## 2026-05-22

### Claude Codeのハーネスは下から積め——MCPから入って壊した3ヶ月で学んだ積み上げ順

Claude Codeの自律性を高めるには、MCPから始めるのではなく、CLAUDE.md/AGENTS.md → hooks → skills → sub-agents → MCPの順に「下から積む」ことが重要。筆者は当初4本のMCPサーバーを同時接続し、ツール選択ミスが31%に達したが、ハーネスを正しい順序で再構築することで問題を解決した。CLAUDE.mdはルートを薄く保ち、hooksで確実な制御を行い、MCPは最後に追加する設計パターンが推奨される。

- **ソース**: [Qiita claudecode](https://qiita.com/daisuke-nagata/items/8f82bb7e2d51343657fd)
- **重要度**: 7/10
- **タグ**: claude-code, mcp, setup

---

## 2026-04-04

### Claude Codeの設定、何から手をつける？ ハーネスエンジニアリングを体系化するスキルを作った

Claude Codeのハーネスエンジニアリング（CLAUDE.md、hooks、permissions、memory等の設定体系）を実践するための診断スキル「harness-audit」を紹介。プロンプトによる「助言」ではなく、環境設計でエージェントの品質を担保する手法を、7つの原則（Instruction Budget、Silent Success等）とともに解説。設定の抜け漏れ確認や優先順位付けを自動化し、Claude Code環境の最適化を支援する。

- **ソース**: [Zenn claude](https://zenn.dev/kosk_t/articles/claude-code-harness-audit-skill)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-04 | 自動生成 |
