---
title: Claude Code Setup
category: guides
subcategory: claude-code-setup
tags:
- claude-code
- cowork
- pricing
- prompt
- setup
- vscode
- windows
- 新機能
date: '2026-04-04'
updated: '2026-12-30'
sources:
- url: https://qiita.com/taiki_i/items/2d75a882e0f3187f6bb8
  title: あなたの CLAUDE.md、ちゃんと機能してますか？作り方から公式プラグインで採点するまでの道のり
  date: '2026-04-04'
- url: https://qiita.com/naokami/items/47b73c5d39bd5650d2b0
  title: AIエージェント向け指示書（CLAUDE.md / AGENTS.md）の書き方 — 「毎回読まれるファイル」だからこそ削るべきもの
  date: '2026-04-04'
- url: https://qiita.com/taiki_i/items/2d75a882e0f3187f6bb8
  title: あなたの CLAUDE.md、ちゃんと機能してますか？作り方から公式プラグインで採点するまでの道のり
  date: '2026-04-04'
- url: https://zenn.dev/miyan/articles/ai-driven-dev-claude-md-context
  title: AI駆動開発の実践（1）CLAUDE.mdとコンテキスト戦略 — AIに「現場」を伝える技術
  date: '2026-04-05'
- url: https://qiita.com/Geek-3340/items/974b02ac3b606a0569ed
  title: '【Claude Code 学習記録 #１】Claude Codeを使ってみた！'
  date: '2026-04-11'
- url: https://qiita.com/moha0918_/items/72d4d32fce1b585ddbad
  title: CLAUDE.mdを「とりあえず」で済ませてる人に知ってほしい、指示精度が上がる7つの書き方
  date: '2026-04-14'
- url: https://ai-heartland.com/explain/what-is-claude-code-2026
  title: Claude Codeとは？Anthropic公式AIツールの使い方・インストール・料金を完全解説【2026年版】
  date: '2026-04-16'
- url: https://zenn.dev/linkedge/articles/27c38cdd9bedc6
  title: 【Claude Code】CLAUDE.md・skills・agents を整備して開発体験が劇的に変わった話
  date: '2026-04-29'
- url: https://qiita.com/manchan/items/63745b9198f1989c2a15
  title: Claude Codeを120%使いこなす設定3選【ECC・Memory.md・Obsidian連携】
  date: '2026-05-03'
- url: https://zenn.dev/yt8220/articles/f0465e79d0abd9
  title: Claude Codeの設定を育てた話 — permission・hooks・CLAUDE.md・subagentで「任せられる環境」を作る
  date: '2026-05-03'
- url: https://qiita.com/pizzy-pz/items/2c2cff464b49fb266a7a
  title: 初心者なりのCLAUDE.mdの内容
  date: '2026-05-14'
- url: https://zenn.dev/secondselection/articles/claude_code_tips
  title: 「Claude Code」を使ってみた：環境構築から基本の操作まで初心者向けに解説
  date: '2026-05-17'
- url: https://qiita.com/Higemal/items/2d7afa6024d2f23b6482
  title: ClaudeCodeにCLAUDE.md・SKILL.md・スクリプト作成をブン投げる「initプロンプト」
  date: '2026-06-03'
- url: https://qiita.com/ujunja/items/05a2c163921ab3e1ea96
  title: 【Claude Code入門 W1】セットアップ完全版 — 最短で動かす（ネイティブインストーラー対応）
  date: '2026-06-27'
- url: https://zenn.dev/kaihatsu_biyori/articles/claude-code-claudemd-md
  title: Claude Codeをもっと使いこなす③｜CLAUDE.mdの書き方と運用
  date: '2026-06-29'
- url: https://ai-heartland.com/explain/agents-md-claude-code-bridge
  title: AGENTS.mdをClaude Codeに読ませる｜symlinkと@importの違いとCodex 32KiB上限
  date: '2026-08-05'
- url: https://zenn.dev/eggdolphin/articles/9ad96bf226c394
  title: 【初心者向け】Claude Codeの利用方法｜Claude Desktopのインストールから利用開始まで
  date: '2026-08-12'
- url: https://ai-heartland.com/explain/claude-code-vscode-guide
  title: Claude Code VSCode拡張の使い方｜インストールからCLI版との機能差まで【2026年版】
  date: '2026-08-13'
- url: https://zenn.dev/mingw/articles/d76fdd1e899ad7
  title: Claude Code入門：インストールから最初の自動化まで全部やる
  date: '2026-08-17'
- url: https://qiita.com/locallab/items/837c90ae56e6e58cbecc
  title: Claude Code を導入して分かった10の実践ポイント — AI ペアプロを最大活用するための設定・運用ガイド
  date: '2026-08-25'
- url: https://qiita.com/locallab/items/aee8caafe6103f4b812d
  title: Claude Code × OpenRouter で月額ほぼ $0 のコーディング AI 環境を5ステップで構築する
  date: '2026-08-29'
- url: https://qiita.com/okadada/items/0d64d24b12214e85ecdc
  title: Windows miniPC に Claude Code を 3 セッション常駐させ、ノートPCから Remote Control で任せる
  date: '2026-11-05'
- url: https://qiita.com/fantatchi/items/abe2abe269ca29f3a36f
  title: 私の私による私のための Claude Code
  date: '2026-11-19'
- url: https://qiita.com/EIJI_at_FujiwaaaLand/items/511ded63ede15c0fedb0
  title: ClaudeCodeデスクトップアプリからCodex連携する手順まとめ
  date: '2026-11-24'
- url: https://qiita.com/FPT_Oshima/items/f911d0e7fc0f67e7b575
  title: 【Day 4】使い始める前に「フォルダ構成」を決めよう。IPアドレス設計と同じ話です
  date: '2026-11-24'
- url: https://qiita.com/kisozaki/items/c03f9f4c775d6f123679
  title: Claude Code Self-Hosted EnvironmentsをEKSで試す：安全に使うために気にしたいこと
  date: '2026-12-09'
- url: https://qiita.com/y-odagaki/items/660dc08693264112714d
  title: 愉快なdevcontainerのコンテナに乗るclaudeたちの会話記録をホスト側にまとめる
  date: '2026-12-17'
- url: https://zenn.dev/aew2sbee/articles/claude-code-init
  title: Claude Code] CLAUDE.mdは/initで作る？手書きで作る？違いと使い分け
  date: '2026-12-30'
---
























# Claude Code Setup

---

## 2026-12-30

### Claude Code] CLAUDE.mdは/initで作る？手書きで作る？違いと使い分け

Claude Code の CLAUDE.md を /init コマンドで生成する方法と手書きで作る方法の違い、使い分けを解説した Zenn 記事。/init はコードを分析してビルドやテスト手順を書き出し、既存の CLAUDE.md があっても上書きせず改善案を提示する。環境変数 CLAUDE_CODE_NEW_INIT=1 で対話形式になる。コードがあるなら /init で作って手で直し、200行未満を目安に不要な行を削る（/doctor で削減提案も可能）。AGENTS.md は CLAUDE.md がない場合のみ直接読まれるため、併用時は @AGENTS.md で取り込む点や、確実に実行したい処理はフックに設定する点も補足している。

- **ソース**: [Zenn claude](https://zenn.dev/aew2sbee/articles/claude-code-init)
- **重要度**: 5/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-12-17

### 愉快なdevcontainerのコンテナに乗るclaudeたちの会話記録をホスト側にまとめる

VS Code の Dev Containers で複数の devcontainer を同時利用する際に、各コンテナ内の Claude Code の会話ログ（~/.claude）をホスト側の ~/.claude-containers にマウントして一箇所に集約する方法の紹介記事。.claude.json の保存先は環境変数 CLAUDE_CONFIG_DIR で .claude 配下にまとめ、projects 配下にコンテナごとの名前が重ならないディレクトリを用意する。これでコンテナを rebuild しても会話ログが消えず、エージェント同士が他コンテナの記録を参照しやすくなる。プロジェクト情報が共有されても問題ない同一企業の案件や個人開発向けの手法である。

- **ソース**: [Qiita claudecode](https://qiita.com/y-odagaki/items/660dc08693264112714d)
- **重要度**: 5/10
- **タグ**: claude-code, setup, vscode

---

## 2026-12-09

### Claude Code Self-Hosted EnvironmentsをEKSで試す：安全に使うために気にしたいこと

Claude Code の Self-Hosted Environments（Team / Enterprise 向け public beta、既定オフ）を AWS の EKS で検証した体験記。Web 版の画面を使いながら実行場所だけを自社 VPC に移せるため、社内 API やプライベート DB に到達でき、利用者ごとの VM やインバウンド開放が不要で、サブスク枠で動かせる点が利点として挙げられている。一方で会話内容は api.anthropic.com に送られ Anthropic が保存し、Zero Data Retention や HIPAA 構成では使えない。そのため、会話を社外に出せない要件なら Bedrock 経由の CLI 構成が適する。権限の分け方など安全面の注意点も解説している。

- **ソース**: [Qiita claudecode](https://qiita.com/kisozaki/items/c03f9f4c775d6f123679)
- **重要度**: 6/10
- **タグ**: claude-code, 新機能, setup

---

## 2026-11-24

### ClaudeCodeデスクトップアプリからCodex連携する手順まとめ

Claude Code デスクトップアプリ（Windows）から OpenAI Codex プラグインを連携させる手順を詳細に解説。CLI版でプラグインをインストールすればデスクトップアプリにも自動反映される仕組みを、画面キャプチャ付きで説明。PATH設定、認証、プラグインインストールの各ステップを丁寧にガイドしている。

- **ソース**: [Qiita claude](https://qiita.com/EIJI_at_FujiwaaaLand/items/511ded63ede15c0fedb0)
- **重要度**: 6/10
- **タグ**: claude-code, setup, windows

---

### 【Day 4】使い始める前に「フォルダ構成」を決めよう。IPアドレス設計と同じ話です

Claude Code の実運用に向けたフォルダ構成設計のベストプラクティスを解説。CLAUDE.md の階層的なルール継承、機密度に応じたフォルダ分離、ネットワーク設計におけるIPアドレス設計・VLAN分離との類似性を説明し、エージェントごとの作業範囲と権限管理の重要性を強調。

- **ソース**: [Qiita claudecode](https://qiita.com/FPT_Oshima/items/f911d0e7fc0f67e7b575)
- **重要度**: 6/10
- **タグ**: claude-code, setup, cowork

---

## 2026-11-19

### 私の私による私のための Claude Code

個人が構築したClaude Codeの運用環境についての詳細な事例紹介。指示書（CLAUDE.md）での振る舞い制御、確認が必要な操作の明確化、作業記録の自動化など、記憶力を補うための工夫が中心。WSL環境での利用、chezmoi・Obsidianとの連携、コミット時の自動保存など、実践的なセットアップ手法を共有。

- **ソース**: [Qiita claudecode](https://qiita.com/fantatchi/items/abe2abe269ca29f3a36f)
- **重要度**: 6/10
- **タグ**: claude-code, setup, prompt

---

## 2026-11-05

### Windows miniPC に Claude Code を 3 セッション常駐させ、ノートPCから Remote Control で任せる

Windows miniPCにClaude Codeを3セッション常駐させ、ノートPCからRemote Control経由で作業を依頼する運用方法を紹介。タスクスケジューラによる自動起動、レビュー用サブエージェント、devcontainerを使った開発環境分離などの工夫を解説。脆弱性影響調査やMR作成といった実用例も示す。

- **ソース**: [Qiita claudecode](https://qiita.com/okadada/items/0d64d24b12214e85ecdc)
- **重要度**: 6/10
- **タグ**: claude-code, setup, windows

---

## 2026-08-29

### Claude Code × OpenRouter で月額ほぼ $0 のコーディング AI 環境を5ステップで構築する

Claude CodeをOpenRouterの無料モデル（:freeサフィックス）と組み合わせて、月額ほぼ$0のコーディングAI環境を構築する方法を解説。環境変数の設定でAnthropicのAPIエンドポイントをOpenRouterに切り替え、Qwen3-235B-A22BやDeepSeek-V3などの実用的な無料モデルを利用可能。RPM制限はあるものの、個人開発や学習用途には十分実用的で、必要に応じて有料モデルへのフォールバックも容易。

- **ソース**: [Qiita claude](https://qiita.com/locallab/items/aee8caafe6103f4b812d)
- **重要度**: 7/10
- **タグ**: claude-code, setup, pricing

---

## 2026-08-25

### Claude Code を導入して分かった10の実践ポイント — AI ペアプロを最大活用するための設定・運用ガイド

Claude Codeの実践的な10の運用ポイントを解説。CLAUDE.mdによるコンテキスト管理、スラッシュコマンド活用、許可ルール整備、git worktreeとの組み合わせなど、AI支援開発を最大限活用するための設定・運用ガイド。特に--dangerously-skip-permissionsを避け、適切な許可ルール設計を推奨している。

- **ソース**: [Qiita claude](https://qiita.com/locallab/items/837c90ae56e6e58cbecc)
- **重要度**: 7/10
- **タグ**: claude-code, setup, prompt

---

## 2026-08-17

### Claude Code入門：インストールから最初の自動化まで全部やる

Claude Code の初心者向けインストールガイド。プログラミング未経験者でも Windows/Mac でセットアップし、フォルダ整理などの自動化タスクを実行できるよう、具体的な手順を日本語で解説。API 従量課金と Claude Pro/Max の選択肢、トラブルシューティングも網羅。

- **ソース**: [Zenn claude](https://zenn.dev/mingw/articles/d76fdd1e899ad7)
- **重要度**: 6/10
- **タグ**: claude-code, setup

---

## 2026-08-13

### Claude Code VSCode拡張の使い方｜インストールからCLI版との機能差まで【2026年版】

Claude Code VS Code拡張の公式インストール手順と、ターミナル版CLIとの機能差を解説した2026年版ガイド。拡張はCLIを内包するが、PATHには追加されないため、両者は別インストール扱い。拡張ならではの機能として、diffビュー、プランレビュー、@メンション、checkpointsのFork/Rewindなどがあり、MCPフル対応やTab補完が必要な場合はCLI、エディタ内完結を優先するなら拡張を選ぶべきとしている。VS Code本体だけでなく、Cursor・Devin Desktop・Kiroなどのフォーク系エディタにも対応する。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/claude-code-vscode-guide)
- **重要度**: 6/10
- **タグ**: claude-code, vscode, setup

---

## 2026-08-12

### 【初心者向け】Claude Codeの利用方法｜Claude Desktopのインストールから利用開始まで

Claude Code初心者向けの導入ガイド。Claudeアカウントの作成からClaude Desktopのインストールまでを画像付きで解説。Claude CodeはProプラン以上で利用可能で、無料プランでは利用できないことを明記。ターミナル版ではなくClaude Desktopから始めることを推奨している。

- **ソース**: [Zenn claude](https://zenn.dev/eggdolphin/articles/9ad96bf226c394)
- **重要度**: 6/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-08-05

### AGENTS.mdをClaude Codeに読ませる｜symlinkと@importの違いとCodex 32KiB上限

Claude CodeはAGENTS.mdを直接読まず、CLAUDE.mdのみを参照する。この記事では、CLAUDE.mdから@importでAGENTS.mdを取り込む方法と、CLAUDE.mdをAGENTS.mdへのsymlinkにする2つの橋渡し手法を、公式ドキュメントと実例をもとに解説している。AGENTS.mdはLinux Foundation傘下で中立標準化され、17万超のファイルで採用されている。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/agents-md-claude-code-bridge)
- **重要度**: 6/10
- **タグ**: claude-code, setup, cowork

---

## 2026-06-29

### Claude Codeをもっと使いこなす③｜CLAUDE.mdの書き方と運用

Claude CodeにおけるCLAUDE.mdファイルの役割と運用方法を解説。グローバル設定（~/.claude/CLAUDE.md）とプロジェクト固有設定の使い分け、/initコマンドでの自動生成、「毎回説明すること」を書く原則、育てていく運用スタイルなど実践的なTipsをまとめている。

- **ソース**: [Zenn claude](https://zenn.dev/kaihatsu_biyori/articles/claude-code-claudemd-md)
- **重要度**: 6/10
- **タグ**: claude-code, setup, prompt

---

## 2026-06-27

### 【Claude Code入門 W1】セットアップ完全版 — 最短で動かす（ネイティブインストーラー対応）

Claude Codeを初めて使う入門者向けに、macOS/Windows/Linux各環境でのインストールから初回起動までを10分で完了できる手順を解説。ネイティブインストーラーを使った最短セットアップ方法を提供し、有料プラン（Pro/Max/Team/Enterprise）またはConsoleアカウントが必要であることと、2026年4月から日本では消費税10%が追加される点に注意喚起している。

- **ソース**: [Qiita claude](https://qiita.com/ujunja/items/05a2c163921ab3e1ea96)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-06-03

### ClaudeCodeにCLAUDE.md・SKILL.md・スクリプト作成をブン投げる「initプロンプト」

ClaudeCode利用時のCLAUDE.mdやSKILL.mdの作成を自動化する「initプロンプト」の提案。空のディレクトリからClaudeコマンドを起動し、業務内容とタスク構成を共有することで、AI側が初期ファイル群とスクリプトを自動生成する手法を紹介。非プログラム開発用途でも活用できる初期設定の効率化手法として、具体的かつ簡素な指示のバランスが重要と説いている。

- **ソース**: [Qiita claude](https://qiita.com/Higemal/items/2d7afa6024d2f23b6482)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, setup

---

## 2026-05-17

### 「Claude Code」を使ってみた：環境構築から基本の操作まで初心者向けに解説

Claude Code の環境構築から基本操作までを初心者向けに解説した記事。Node.js v18以上が必要で、CLI経由でセットアップ。ソースコード解析、ドキュメント生成、リファクタリングなどの実例を紹介。サブエージェント機能により大規模タスクを並列処理できる点が特徴。APIコスト管理とGitでの変更確認が注意点として挙げられている。

- **ソース**: [Zenn claude](https://zenn.dev/secondselection/articles/claude_code_tips)
- **重要度**: 6/10
- **タグ**: claude-code, setup

---

## 2026-05-14

### 初心者なりのCLAUDE.mdの内容

個人開発者がClaude利用時に設定しているCLAUDE.mdの内容を紹介。理解度チェックの質問を必須化、TDD原則、ルールファイルの参照設定、RTK（Rust Token Killer）による冗長ログのフィルタリングなど、100行程度のカスタムルールを公開している。

- **ソース**: [Qiita claude](https://qiita.com/pizzy-pz/items/2c2cff464b49fb266a7a)
- **重要度**: 5/10
- **タグ**: claude-code, setup, prompt

---

## 2026-05-03

### Claude Codeを120%使いこなす設定3選【ECC・Memory.md・Obsidian連携】

Claude Codeを実務で活用するための3つの設定を解説。ECC（Everything Claude Code）で専門家エージェントを追加し、CLAUDE.md/Memory.mdでセッション間の文脈を保持し、Obsidian連携で調査内容を永続化する方法を、実際のコード例とともに紹介。フリーランスエンジニアがX投稿自動化・YouTube投稿パイプライン構築で実践した具体的なTipsを共有。

- **ソース**: [Qiita claude](https://qiita.com/manchan/items/63745b9198f1989c2a15)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

### Claude Codeの設定を育てた話 — permission・hooks・CLAUDE.md・subagentで「任せられる環境」を作る

Claude Codeの実運用で直面した課題（確認ダイアログ過多、テスト漏れ、コスト増）に対し、permission設計・hooks・CLAUDE.md・subagentの4つの仕組みを段階的に導入して解決した知見を紹介。安全性とスムーズな作業フローを両立させる設定育成の実践例。

- **ソース**: [Zenn claude](https://zenn.dev/yt8220/articles/f0465e79d0abd9)
- **重要度**: 7/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-04-29

### 【Claude Code】CLAUDE.md・skills・agents を整備して開発体験が劇的に変わった話

Claude Code の開発体験を向上させるため、CLAUDE.md・skills・agents などのファイル・ディレクトリを整備した実践記事。プロジェクト環境や技術スタックを事前に定義することで、的外れな提案や毎回の説明が不要になり、開発効率が劇的に改善。新入社員のオンボーディングと同様、Claude Code にも「育成」が必要だという知見を共有している。

- **ソース**: [Zenn claude](https://zenn.dev/linkedge/articles/27c38cdd9bedc6)
- **重要度**: 7/10
- **タグ**: claude-code, setup, vscode

---

## 2026-04-16

### Claude Codeとは？Anthropic公式AIツールの使い方・インストール・料金を完全解説【2026年版】

Claude Codeは、Anthropic公式のターミナルベースAIコーディングツールで、自然言語でコード生成・編集・Git操作・テスト実行を一気通貫で実行できる。従来の補完ツールと異なり「AIとペアプログラミング」するアプローチを採用し、パーミッションシステムで安全性を確保。インストールはnpmで1コマンド、Claude Pro（$20/月）から利用可能で、CLAUDE.md・Hooks・Skillsなどの主要機能を備える。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/what-is-claude-code-2026)
- **重要度**: 6/10
- **タグ**: claude-code, setup, pricing

---

## 2026-04-14

### CLAUDE.mdを「とりあえず」で済ませてる人に知ってほしい、指示精度が上がる7つの書き方

Claude CodeのCLAUDE.mdファイルの効果的な書き方を7つ紹介。/initコマンドによる自動生成、@importによる外部ファイル取り込み、.claude/rules/ディレクトリでのパス指定ルール、CLAUDE.local.mdによる個人設定の分離など、コンテキスト管理とトークン効率化のベストプラクティスを解説。長すぎるCLAUDE.mdは指示遵守率を下げるため、ファイル分割が重要。

- **ソース**: [Qiita claude](https://qiita.com/moha0918_/items/72d4d32fce1b585ddbad)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, setup

---

## 2026-04-11

### 【Claude Code 学習記録 #１】Claude Codeを使ってみた！

Claude Codeの概要、始め方、セットアップ手順を解説した初心者向けガイド。ターミナル上で動作するAIコーディングエージェントとして、コマンド実行やファイル操作を自然言語で指示できる点が特徴。有料プラン（Pro $20/月〜）が必要で、WSL上のCursorターミナルでのインストール手順を詳しく紹介している。

- **ソース**: [Qiita claudecode](https://qiita.com/Geek-3340/items/974b02ac3b606a0569ed)
- **重要度**: 6/10
- **タグ**: claude-code, setup, windows

---

## 2026-04-05

### AI駆動開発の実践（1）CLAUDE.mdとコンテキスト戦略 — AIに「現場」を伝える技術

CLAUDE.mdの効果的な設計手法を解説。肥大化を避け、階層構造（グローバル/プロジェクト/ディレクトリ）を活用し、現場の暗黙知を必要最小限に言語化する方法を提示。200Kトークンのコンテキストウィンドウの2-3%に収め、@import機能やYAMLフロントマターでスコープを限定する実践的戦略を紹介。

- **ソース**: [Zenn claude](https://zenn.dev/miyan/articles/ai-driven-dev-claude-md-context)
- **重要度**: 7/10
- **タグ**: claude-code, setup, prompt

---

## 2026-04-04

### あなたの CLAUDE.md、ちゃんと機能してますか？作り方から公式プラグインで採点するまでの道のり

Claude Code の CLAUDE.md ファイルの作成方法と活用法を解説。CLAUDE.md はプロジェクト固有のルールやコーディング規約を Claude に伝える説明書で、/init コマンドで自動生成できる。100行以内に抑えることが推奨され、公式プラグイン claude-md-improver を使って品質を採点・改善できる。

- **ソース**: [Qiita claude](https://qiita.com/taiki_i/items/2d75a882e0f3187f6bb8)
- **重要度**: 6/10
- **タグ**: claude-code, setup, 新機能

---

### AIエージェント向け指示書（CLAUDE.md / AGENTS.md）の書き方 — 「毎回読まれるファイル」だからこそ削るべきもの

AIコーディングエージェント向けの指示書ファイル（AGENTS.md / CLAUDE.md）の書き方を解説。毎セッション読まれるため、コンテキスト消費を抑える「引き算思考」が重要。Anthropic推奨は60〜200行で、350行を超えるとパフォーマンス悪化。ビルドコマンド、コードから読み取れない制約（DLL競合など）、プロジェクト概要のみに絞り、設定ファイルで読める内容は除外すべき。

- **ソース**: [Qiita claudecode](https://qiita.com/naokami/items/47b73c5d39bd5650d2b0)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, setup

---

### あなたの CLAUDE.md、ちゃんと機能してますか？作り方から公式プラグインで採点するまでの道のり

Claude Code における CLAUDE.md ファイルの作成方法と活用法を解説。CLAUDE.md はプロジェクトごとのルールや規約を Claude に伝える説明書で、/init コマンドで自動生成可能。100行以内に抑えることが推奨され、公式プラグイン claude-md-improver で品質を採点・改善できる。

- **ソース**: [Qiita claudecode](https://qiita.com/taiki_i/items/2d75a882e0f3187f6bb8)
- **重要度**: 6/10
- **タグ**: claude-code, setup, 新機能

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-04 | 自動生成 |
