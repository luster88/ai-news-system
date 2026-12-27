---
title: Claude Code Project
category: guides
subcategory: claude-code-project
tags:
- claude-code
- cowork
- mcp
- opus
- performance
- prompt
- setup
- windows
- 新機能
date: '2026-05-11'
updated: '2026-12-27'
sources:
- url: https://zenn.dev/schhrcat/articles/d2ba511ddf35a1
  title: ClaudeCodeでviライクエディタ「FoxEditor」を作ってみた#1
  date: '2026-05-11'
- url: https://zenn.dev/dash_lab/articles/a37b0ce16f1507
  title: 家計シミュレーターを自分で作って公開した話
  date: '2026-07-19'
- url: https://www.reddit.com/r/ClaudeAI/comments/1wz61i4/i_used_claude_code_to_turn_a_1989_dos_game_i
  title: I used Claude Code to turn a 1989 DOS game I played as a kid into a relativity
    sim
  date: '2026-10-07'
- url: https://www.reddit.com/r/ClaudeAI/comments/1x3cqlv/i_built_a_fake_live_cable_tv_network_out_of_the
  title: I built a fake live cable TV network out of the Internet Archive's ephemeral
    media
  date: '2026-10-12'
- url: https://www.reddit.com/r/ClaudeAI/comments/1xbzlih/i_replaced_my_samsung_tvs_home_screen_with_claude
  title: I replaced my Samsung TV’s home screen with Claude Code
  date: '2026-10-22'
- url: https://www.reddit.com/r/ClaudeAI/comments/1xigpgr/we_used_claude_to_get_a_full_ps2_emulator_running
  title: 'We used Claude to get a full PS2 emulator running in a browser tab: TabStationToo'
  date: '2026-10-30'
- url: https://www.reddit.com/r/ClaudeAI/comments/1xpij9t/i_built_a_sailing_sim_with_claude_code_and_made
  title: I built a sailing sim with Claude Code and made the frontier models race
    each other in it
  date: '2026-11-07'
- url: https://zenn.dev/haruto_miyai/articles/claudemd-entrance-obsidian
  title: CLAUDE.md を「入口」にして、Obsidian の vault を AI に最短で読ませる
  date: '2026-12-14'
- url: https://zenn.dev/gemcook/articles/claude-projects-intro
  title: Claude Projectがアップデートされたので、改めて入門してみた：概要と使い方
  date: '2026-12-27'
---









# Claude Code Project

---

## 2026-12-27

### Claude Projectがアップデートされたので、改めて入門してみた：概要と使い方

Claude Project がアップデートされ、プロジェクトが1つの継続的な会話として動くようになった。頼みたいことを会話に送ると、Claude が作業ごとにスレッドへ振り分け、並行して進める。スレッドは基本的にクラウドで動き、各スレッドが作ったファイルはプロジェクトに共有される。従来型は「classic」として残る。対象は Pro・Max・Ultra・Team・Enterprise プランのベータ版。注意点として、並行実行でプラン使用量の消費が早いこと、クラウドのスレッドでは手元のスキルや MCP サーバー、プラグインを使えないこと、1人専用で共有できないことが挙げられている。著者は個人開発の ToDo アプリでの使い方と、通常のチャットとの使い分けを紹介している。

- **ソース**: [Hatena Bookmark Claude](https://zenn.dev/gemcook/articles/claude-projects-intro)
- **重要度**: 6/10
- **タグ**: claude-code, 新機能, mcp

---

## 2026-12-14

### CLAUDE.md を「入口」にして、Obsidian の vault を AI に最短で読ませる

Obsidian の vault が肥大化すると、Claude Code に全体を読ませたり grep させたりしても、雑音が増えたり、要約と原文が混同されたりする問題を解説する記事。解決策として、起動フォルダの CLAUDE.md を「入口」にし、vault の目的を1行で示すこと、記録の置き場所の規則、「まずこれを読む」表で索引層（summary・concepts を frontmatter に持つ要約や時系列ダイジェスト）へ誘導することを提案している。また CLAUDE.md が長くなると規則が読み落とされるため、毎回守らせたい「やってはいけないこと」の要点と地図だけを残し、詳細は分離する設計を勧めている。関連書籍『Obsidian と Claude Code で作る「AI が最短で正答に辿り着く第二の脳」』の一部を単独で読めるようにした内容である。

- **ソース**: [Zenn claudecode](https://zenn.dev/haruto_miyai/articles/claudemd-entrance-obsidian)
- **重要度**: 5/10
- **タグ**: claude-code, setup, prompt

---

## 2026-11-07

### I built a sailing sim with Claude Code and made the frontier models race each other in it

ユーザーが Claude Code を使用してセーリングシミュレーターを構築し、主要な AI モデル（Opus、GPT-6 Astra、Gemini 4 Argon）を競争させた事例。Claude Code がボート物理演算、風、3D 水面などほぼすべてを実装。レースでは各モデルが5秒ごとに状態データを受け取り操舵を決定する仕組み。Gemini 4 Argon が勝利し、コストも Astra の5分の1（$0.78 vs $3.58）と効率的だった。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1xpij9t/i_built_a_sailing_sim_with_claude_code_and_made)
- **重要度**: 6/10
- **タグ**: claude-code, opus, performance

---

## 2026-10-30

### We used Claude to get a full PS2 emulator running in a browser tab: TabStationToo

開発者が Claude Opus 3.5 を活用して、ブラウザ上で動作する PS2 エミュレータ「TabStationToo」を開発。PCSX2 をベースに WebAssembly で実装し、Guitar Hero や GTA などのゲームで動作確認済み。CLAUDE.md というルールブックを用いて Claude に開発させ、自動テストも実装。ファイルはローカルに保持され、アップロードは不要。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1xigpgr/we_used_claude_to_get_a_full_ps2_emulator_running)
- **重要度**: 7/10
- **タグ**: claude-code, opus, cowork

---

## 2026-10-22

### I replaced my Samsung TV’s home screen with Claude Code

ユーザーが Claude Code を使用して Samsung TV の広告だらけのホーム画面を、シンプルなカスタムランチャーに置き換えた事例。TV API をフェイクして開発環境でブラウザ上で素早く反復開発を行い、CleanFrame アプローチでホームボタンの挙動を上書きした。GitHub にコードと Medium に詳細な記事を公開している。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1xbzlih/i_replaced_my_samsung_tvs_home_screen_with_claude)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, 新機能

---

## 2026-10-12

### I built a fake live cable TV network out of the Internet Archive's ephemeral media

ユーザーがインターネットアーカイブの動画を使い、24時間365日同期配信する疑似ケーブルテレビネットワーク「spelunkr」を構築。8ヶ月で670コミット、87,000行のコードベースを Claude Code でほぼ単独開発。24チャンネル、2,700時間分の動画を Internet Archive から直接ストリーミングし、全視聴者が同じタイミングで視聴する昔のテレビ体験を再現している。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1x3cqlv/i_built_a_fake_live_cable_tv_network_out_of_the)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, 新機能

---

## 2026-10-07

### I used Claude Code to turn a 1989 DOS game I played as a kid into a relativity sim

1989年のDOSゲームをClaude Codeで相対性理論シミュレーションに改造した実例。ブラックホール周辺の軌道歳差運動、重力レンズ効果、時間の遅れなどを実装。Claude Codeでほぼ全コードを生成し、プレーンJavaScript、WebGL、Canvas 2Dで構築。gravwars.comで無料公開中。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1wz61i4/i_used_claude_code_to_turn_a_1989_dos_game_i)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, 新機能

---

## 2026-07-19

### 家計シミュレーターを自分で作って公開した話

Claude Codeを使って、依存ライブラリなしの単一HTMLファイルで動作する家計シミュレーターを開発。転職検討時に必要年収を把握する目的で作成され、入力データの保存・モンテカルロシミュレーション・グラフ描画まで自前実装。13カテゴリの詳細な項目設定が可能で、JSONでの設定保存機能も搭載。オフライン動作可能でデータは外部送信されず、GitHubで公開中。

- **ソース**: [Zenn claude](https://zenn.dev/dash_lab/articles/a37b0ce16f1507)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, 新機能

---

## 2026-05-11

### ClaudeCodeでviライクエディタ「FoxEditor」を作ってみた#1

Windows環境でviライクな操作体系を持つシンプルなテキストエディタ「FoxEditor」をClaude Codeを使って自作した記事。Python + tkinterで実装され、モード（Normal/Insert/Command）を枠線の色で視覚的に区別できる点が特徴。Claude Codeの丁寧なコード出力により、エディタ開発の敷居が下がったことを強調している。

- **ソース**: [Zenn claude](https://zenn.dev/schhrcat/articles/d2ba511ddf35a1)
- **重要度**: 5/10
- **タグ**: claude-code, windows, setup

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-05-11 | 自動生成 |
