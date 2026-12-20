---
title: Workflow Optimization
category: guides
subcategory: workflow-optimization
tags:
- claude-code
- cowork
- cursor
- mac
- mcp
- opus
- performance
- prompt
- setup
- sonnet
- 新機能
date: '2026-05-05'
updated: '2026-12-20'
sources:
- url: https://zenn.dev/bentenweb_fumi/articles/fxyojdsgcwap
  title: AIで「手を動かす時間」を減らす：技術者のための時間投資戦略
  date: '2026-05-05'
- url: https://zenn.dev/jun_eng/articles/322442e33841e7
  title: Claude Opus 4.7とSonnet 4.6の"二刀流"設計でnote執筆のコストと時間を半減させた話
  date: '2026-05-25'
- url: https://qiita.com/ryokwkm/items/c3100715000591af723f
  title: AIに毎回「現状を教えて」と聞かれていませんか？ Warm Boot Protocol という解決策
  date: '2026-06-04'
- url: https://qiita.com/goki602/items/4a44eceb28c5cbbcbab6
  title: Claude Code × tmux でバックグラウンド実行とエージェント管理を整理する
  date: '2026-06-07'
- url: https://zenn.dev/pekopugu/articles/agent01-b7-progress-driven
  title: 【Claude Code活用】PROGRESS.md駆動開発でセッションをまたいで開発する
  date: '2026-06-19'
- url: https://qiita.com/TaichiEndoh/items/ad15d1fcf838decc3c8a
  title: 1人で8プロジェクトを並列開発する「業務OS」— Claude Code worktree × Skill × 公開前ゲート × Obsidianミラーvault
  date: '2026-07-06'
- url: https://qiita.com/sinzy0925/items/7bfe17702cb31ccc9fed
  title: AI社員に仕事を任せたら10点中6点。スキル化で8点、アプリ化で10点 あなたは、どれにする？
  date: '2026-07-18'
- url: https://qiita.com/kskg4/items/cff7fbb3bda053c1f9ca
  title: Claude Codeで実装が爆速になった結果、PRレビューが追いつかなくなったので「全行読むレビュー」をやめることにした
  date: '2026-08-28'
- url: https://zenn.dev/kentaro_tak/articles/ai-suggestion-hit-rate-measured
  title: AIの提案を3.7ヶ月ぶん分類したら、「推します」の的中率が場面で12倍違った
  date: '2026-09-06'
- url: https://www.reddit.com/r/ClaudeAI/comments/1wkvqxc/what_is_the_best_way_to_use_llmss_in_2026_i_feel
  title: What is the best way to use LLMS's in 2026? I feel like a caveman with the
    way I use them?
  date: '2026-09-19'
- url: https://qiita.com/NekoByte/items/173e96d65eeca4c743dc
  title: CLAUDE.mdに書いておくと開発が劇的に楽になる10の習慣
  date: '2026-11-28'
- url: https://zenn.dev/genda_jp/articles/7c5facb879b9a1
  title: Claudeとの記事推敲の高速化：人とAIが同じ原稿ファイルを直すことで得られる多くの副次効果
  date: '2026-12-20'
---












# Workflow Optimization

---

## 2026-12-20

### Claudeとの記事推敲の高速化：人とAIが同じ原稿ファイルを直すことで得られる多くの副次効果

技術記事の推敲で、AIが返す修正案を人が読み比べて原稿に書き写す往復に時間がかかり、会話と手元の原稿もずれていく問題があった。著者はこれを解消するため、Claudeに Desktop Commander 経由で Markdown 原稿ファイルを直接書き換えさせ、修正ごとに Git へコミット・push させている。原稿が常に一つになり、指示は行番号と一言で済み、コミット履歴で全ての直しを追跡できるという副次効果が得られた。記事全体の事実確認やタイトル決定、Zenn への保存までまとめて依頼するワークフローも紹介されている。

- **ソース**: [Zenn claude](https://zenn.dev/genda_jp/articles/7c5facb879b9a1)
- **重要度**: 5/10
- **タグ**: mcp, prompt, mac

---

## 2026-11-28

### CLAUDE.mdに書いておくと開発が劇的に楽になる10の習慣

プロジェクトルートにCLAUDE.mdファイルを置き、プロジェクト構造やよく使うコマンドなどの定型情報を記載することで、Claudeへの質問回数を減らし開発効率を上げる手法を紹介。ディレクトリ構造の記載例など、実践的な10の習慣をまとめている。

- **ソース**: [Qiita claude](https://qiita.com/NekoByte/items/173e96d65eeca4c743dc)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, setup

---

## 2026-09-19

### What is the best way to use LLMS's in 2026? I feel like a caveman with the way I use them?

RedditユーザーがLLMの使い方について質問。2022/23年スタイルの手動コピペ方式から脱却したいと考えており、エージェント型の使い方やアプリケーション連携、自動化された効率的なLLM活用方法について知りたいとしている。コーディングだけでなく、リサーチ、ライティング、デザインタスクでの活用方法も求めている。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1wkvqxc/what_is_the_best_way_to_use_llmss_in_2026_i_feel)
- **重要度**: 4/10
- **タグ**: cowork, prompt, 新機能

---

## 2026-09-06

### AIの提案を3.7ヶ月ぶん分類したら、「推します」の的中率が場面で12倍違った

3.7ヶ月分のClaude Codeとの対話ログ（361件の提案）を分析した結果、「推します」の的中率が場面で最大12倍異なることが判明。技術判断では73%的中するが、アイデア出しでは6%しか当たらない。却下の最多パターンは「リストを丸ごと出し直させる」が44%で、明示的な「要らない」はわずか7件。分析から、アイデア出しでの推奨は不要、1ラウンドの提案数を絞る、却下時は軸を聞くという運用改善策を導出。

- **ソース**: [Zenn claude](https://zenn.dev/kentaro_tak/articles/ai-suggestion-hit-rate-measured)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-08-28

### Claude Codeで実装が爆速になった結果、PRレビューが追いつかなくなったので「全行読むレビュー」をやめることにした

Claude Code GitHub ActionsとBacklog MCPを活用し、PRレビューを3段階のリスクレベルに分類する運用を導入。AIによる一次レビューで規約・仕様チェックを自動化し、人間は設計判断とマージ責任に集中。typo修正など低リスクPRは全行レビューを廃止し、重要な実装のみ人間が深く確認する体制に移行した事例。

- **ソース**: [Qiita claudecode](https://qiita.com/kskg4/items/cff7fbb3bda053c1f9ca)
- **重要度**: 7/10
- **タグ**: claude-code, mcp, cowork

---

## 2026-07-18

### AI社員に仕事を任せたら10点中6点。スキル化で8点、アプリ化で10点 あなたは、どれにする？

YouTube動画要約タスクを「まるなげ」「スキル化」「アプリ化」の3方式×2モデル（Composer/Claude Opus）で18回測定比較した実験記事。Composerのアプリ化が品質・時間・コストで最良（10点/約18秒/$0.0062）。Claude+スキルも品質10点だが時間約5倍・コスト約12倍。まるなげは品質6-7点で検証コストが別途必要。スキル化・アプリ化用のプロンプト例も提供し、明日から試せる実践ガイドとして公開。

- **ソース**: [Qiita claude](https://qiita.com/sinzy0925/items/7bfe17702cb31ccc9fed)
- **重要度**: 7/10
- **タグ**: cursor, prompt, performance

---

## 2026-07-06

### 1人で8プロジェクトを並列開発する「業務OS」— Claude Code worktree × Skill × 公開前ゲート × Obsidianミラーvault

医療系エンジニアが8つのプロジェクトを並列開発するために構築した「業務OS」の紹介。git worktreeで案件ごとにClaude Codeのセッションを分離し、守秘情報の混入を防ぐ公開前ゲートスクリプトを実装。モデルの使い分けを自動化し、Obsidianミラーvaultでモバイル参照も安全に実現している。

- **ソース**: [Qiita claudecode](https://qiita.com/TaichiEndoh/items/ad15d1fcf838decc3c8a)
- **重要度**: 7/10
- **タグ**: claude-code, setup, cowork

---

## 2026-06-19

### 【Claude Code活用】PROGRESS.md駆動開発でセッションをまたいで開発する

Claude Codeはセッション間で記憶を保持しないため、PROGRESS.md駆動開発という手法を考案。完了済みStep、次Stepの作業内容、気づき・躓いた点の3セクションで構成し、CLAUDE.mdに更新ルールを明記することで、セッションをまたいだ開発を効率化。開発ログが記事素材としても活用でき、コミット履歴以上に意思決定の背景を残せる利点がある。

- **ソース**: [Zenn claude](https://zenn.dev/pekopugu/articles/agent01-b7-progress-driven)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-06-07

### Claude Code × tmux でバックグラウンド実行とエージェント管理を整理する

Claude Codeとtmuxのターミナルマルチプレクサを組み合わせることで、長時間AIエージェントタスクの管理を効率化する方法を解説。tmuxのセッション継続性や並列可視化機能により、エージェントを走らせたまま離席したり、複数エージェントを同時監視できる。Claude Codeの--teammate-modeオプションを使うことで、役割分担した複数エージェントをtmuxペインで管理可能。個人開発者向けに、Agent Viewとtmuxの補完的な使い方と導入判断の材料を提供。

- **ソース**: [Qiita claudecode](https://qiita.com/goki602/items/4a44eceb28c5cbbcbab6)
- **重要度**: 6/10
- **タグ**: claude-code, setup

---

## 2026-06-04

### AIに毎回「現状を教えて」と聞かれていませんか？ Warm Boot Protocol という解決策

Claude CodeやCursorなどのAIエージェントが毎回セッションをリセットする「コールドスタート問題」に対処するため、3層構造のドキュメント設計パターン「Warm Boot Protocol」を提案。AI設定ファイル（CLAUDE.md/.cursorrules）は参照先のみ記載し、ai-context.md（資料インデックス）とprogress.md（現在の文脈バッファ）を分離することで、AIが即座にプロジェクト状況を把握できる状態を実現する実践的な手法。

- **ソース**: [Qiita claudecode](https://qiita.com/ryokwkm/items/c3100715000591af723f)
- **重要度**: 7/10
- **タグ**: claude-code, cursor, prompt

---

## 2026-05-25

### Claude Opus 4.7とSonnet 4.6の"二刀流"設計でnote執筆のコストと時間を半減させた話

Claude Opus 4.7とSonnet 4.6を役割分担させる「二刀流」設計により、note執筆を最適化。Sonnetで骨組み生成、Opusで仕上げという工程分離で、執筆時間39%減、API課金41%減、有料購入数325%増を実現。最上位モデルへの一極集中ではなく、各モデルの強みに役割を割り当て、人間は判断に集中する設計が重要という知見。

- **ソース**: [Zenn claude](https://zenn.dev/jun_eng/articles/322442e33841e7)
- **重要度**: 7/10
- **タグ**: opus, sonnet, prompt

---

## 2026-05-05

### AIで「手を動かす時間」を減らす：技術者のための時間投資戦略

AIツールの利用を「消費」から「投資」へ転換する戦略を提案。プロンプトテンプレート化、CI/CD組み込み、再利用回数の計測など、仕組み化による時間削減効果を定量的に測定する手法を紹介。週次で5-10%の手動作業時間削減を目標とし、3年で数百時間の差が生まれると説く。

- **ソース**: [Zenn claude](https://zenn.dev/bentenweb_fumi/articles/fxyojdsgcwap)
- **重要度**: 6/10
- **タグ**: prompt, cowork, claude-code

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-05-05 | 自動生成 |
