---
title: Claude Code Customization
category: guides
subcategory: claude-code-customization
tags:
- claude-code
- cowork
- mac
- mcp
- prompt
- setup
- vscode
- 新機能
date: '2026-03-29'
updated: '2026-12-21'
sources:
- url: https://zenn.dev/noprogllama/articles/d6a34cce09b66d
  title: AIに人格と記憶を与えたら、常につながる手段が欲しくなって自前のWeb UIを作ることになった
  date: '2026-03-29'
- url: https://qiita.com/kiyotaman/items/d2a277b00acad4e1a3c5
  title: Claude Code の statusLine を自作する ― モデル / コンテキスト / レート制限を 2〜3 行で全部見せる
  date: '2026-04-06'
- url: https://qiita.com/s_hiroki/items/307e39f9ed763cb28d6f
  title: Claude Codeが付けるCo-Authored-ByとGenerated with Claude Codeを非表示にする
  date: '2026-04-09'
- url: https://zenn.dev/ren21/articles/e5eb47c2789b0a
  title: Claude Code のステータスラインをカスタマイズしてみた
  date: '2026-04-18'
- url: https://qiita.com/hiranuma/items/793b49360d5d814a686f
  title: Claude Codeのセッション使用率をターミナルに常時表示するstatusLineスクリプトの作り方
  date: '2026-04-22'
- url: https://zenn.dev/hrmtz/articles/8fb837b9cfac57
  title: Claude Code に自分の癖を治させる — Hook + 会話ログ mining で N=1 alignment
  date: '2026-04-26'
- url: https://qiita.com/QUANON/items/3497296a1a353374815f
  title: Claude Code の statusline は Ruby でも書ける
  date: '2026-05-28'
- url: https://qiita.com/devex12/items/6d5dab6ec0613afa0c43
  title: 公式ドキュメントゼロ。Claude Codeの秘密テーマ機能を、grep -a十数回・10分のバイナリ解析だけで解明した話
  date: '2026-08-01'
- url: https://zenn.dev/tatsu_tanu/articles/af627e835f3905
  title: 3ヶ月使ってたskill・Claude Codeのカスタマイズ公開
  date: '2026-09-15'
- url: https://zenn.dev/nogu66/articles/claude-code-function-hooks-claude-mods
  title: Claude Mods 入門 | Claude Codeを自由にカスタマイズする
  date: '2026-09-18'
- url: https://qiita.com/yureki_lab/items/8d478dea02ffe2db85f4
  title: Claude Code のステータスライン(statusLine)を自作してコンテキスト使用率とセッションコストを常時表示する実装手順 — used_percentage
    が null・tput cols が効かない・git status で重くなる、3つのハマりどころ【2026】
  date: '2026-09-26'
- url: https://zenn.dev/nogu66/articles/claude-mods-complete-guide
  title: 完全版 Claude Mods 入門 | Claude Codeを自由にカスタマイズする
  date: '2026-10-02'
- url: https://zenn.dev/shimo4228/articles/harness-scope-writing-harness
  title: Claude ModsとOutput Styleで、Claude Codeを執筆用のハーネスにする
  date: '2026-10-04'
- url: https://zenn.dev/sarukani/articles/claude-code-butler-memory
  title: Claude Code に、経緯を覚えている「専属バトラー」を作る
  date: '2026-10-29'
- url: https://zenn.dev/kisaburo_y/articles/jibundev-overview
  title: JibunDev の全体像 ―― AI に「指示」ではなく「憲法」を渡す
  date: '2026-12-21'
---















# Claude Code Customization

---

## 2026-12-21

### JibunDev の全体像 ―― AI に「指示」ではなく「憲法」を渡す

JibunDev は、Claude Code に自分の考え方・規則・判断を「憲法」（規則と理由）と「判例」（判断記録）として渡し、自分専用の道具を育てていく環境の全体像を紹介する記事である。憲法は S 式の正本から CLAUDE.md を生成し、1 行ごとに人が「認めた」印を付け、ずれはプログラムで検知し、更新しても利用者の修正が残る。手順はスクリプト化して AI の利用料を抑え、判断だけを AI に任せる設計になっている。「不満を言うのは人、案を書くのは AI、比べて認めるのは人」という運用で、返答が39%短くなった事例も示される。

- **ソース**: [Zenn claudecode](https://zenn.dev/kisaburo_y/articles/jibundev-overview)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, 新機能

---

## 2026-10-29

### Claude Code に、経緯を覚えている「専属バトラー」を作る

Claude Codeに「専属バトラー」機能を実装する方法を解説。CLAUDE.mdとサブエージェント、Gitを活用し、セッションやPC間で記憶を保持する仕組みを構築。profile.md、journal、private/などのファイル構造と、サブエージェントのomitClaudeMd設定により、作業履歴の管理と専門タスクの分離を実現。追加ツール不要で、GitHubの非公開リポジトリで記憶を同期できる。

- **ソース**: [Zenn claude](https://zenn.dev/sarukani/articles/claude-code-butler-memory)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-10-04

### Claude ModsとOutput Styleで、Claude Codeを執筆用のハーネスにする

Claude Codeで執筆作業を行う際、コード用のハーネスと執筆規約が衝突する問題に対し、Claude ModsとOutput Styleを組み合わせた解決策を紹介。harness-scopeというModを作成し、リポジトリごとにClaudeに見せるスキルやエージェントを柔軟に選択できるようにした。これにより98件26,252字あったスキル一覧を49件まで削減し、タスクに特化したハーネスを構築可能になった。

- **ソース**: [Zenn claude](https://zenn.dev/shimo4228/articles/harness-scope-writing-harness)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, prompt

---

## 2026-10-02

### 完全版 Claude Mods 入門 | Claude Codeを自由にカスタマイズする

Claude Codeの公式拡張機能「Claude Mods」の完全ガイド。TypeScript関数でClaude Codeの機能や見た目を自由にカスタマイズでき、従来のHooksと異なりエンジンプロセスに直接組み込まれる。公式の/diffコマンドやAGENTS.mdもMod実装されており、標準機能自体を拡張可能。2.1.287以降で利用可能で、--plugin-dirで試用できる。

- **ソース**: [Zenn claude](https://zenn.dev/nogu66/articles/claude-mods-complete-guide)
- **重要度**: 8/10
- **タグ**: claude-code, 新機能, setup

---

## 2026-09-26

### Claude Code のステータスライン(statusLine)を自作してコンテキスト使用率とセッションコストを常時表示する実装手順 — used_percentage が null・tput cols が効かない・git status で重くなる、3つのハマりどころ【2026】

Claude Codeのステータスラインをカスタマイズし、コンテキスト使用率とセッションコストを常時表示する実装手順を解説。~/.claude/settings.jsonにstatusLine.commandを設定し、stdin経由で渡されるJSONからモデル名や使用率を取得して表示する。used_percentageがnullになる問題、tput colsが使えない環境変数の取り扱い、git statusの重い処理対策という3つの実装上の落とし穴と解決策を詳述。

- **ソース**: [Qiita claude](https://qiita.com/yureki_lab/items/8d478dea02ffe2db85f4)
- **重要度**: 6/10
- **タグ**: claude-code, setup

---

## 2026-09-18

### Claude Mods 入門 | Claude Codeを自由にカスタマイズする

Claude Code に新しく追加された Claude Mods という拡張機能の仕組みについて解説。従来の Hooks とは異なり、TypeScript の関数として Claude Code 本体に直接組み込まれ、画面表示の変更やツール追加まで可能になる。Function Hooks という仕組みを使い、プロセスをまたがずに同じメモリ空間で動作するため、より深いカスタマイズが実現できる。現在は early access 機能で、環境変数の設定が必要。

- **ソース**: [Zenn claude](https://zenn.dev/nogu66/articles/claude-code-function-hooks-claude-mods)
- **重要度**: 7/10
- **タグ**: claude-code, 新機能, setup

---

## 2026-09-15

### 3ヶ月使ってたskill・Claude Codeのカスタマイズ公開

Claude Code を3ヶ月運用した実践的なカスタマイズ事例。レビュー用スキルとして /review-all スラッシュコマンドを作成し、checklist.md で手順・観点を管理。settings.json の statusLine カスタマイズで「現在の状態」と「次のアクション」を常時表示し、複数セッション管理を改善。Stop hook による OS 通知機能で処理完了を見逃さない工夫も紹介。Orca Editor への乗り換え体験にも言及。

- **ソース**: [Zenn claude](https://zenn.dev/tatsu_tanu/articles/af627e835f3905)
- **重要度**: 6/10
- **タグ**: claude-code, vscode, setup

---

## 2026-08-01

### 公式ドキュメントゼロ。Claude Codeの秘密テーマ機能を、grep -a十数回・10分のバイナリ解析だけで解明した話

Claude Code CLIの非公開カスタムテーマ機能を、grep -aによるバイナリ解析で10分で解明。~/.claude/themes/<slug>.jsonにbase継承とoverridesを記述する仕様を逆算。ドキュメントなしでも実行バイナリから仕様を再現できることを実証した技術記事。

- **ソース**: [Qiita claude](https://qiita.com/devex12/items/6d5dab6ec0613afa0c43)
- **重要度**: 6/10
- **タグ**: claude-code, setup, prompt

---

## 2026-05-28

### Claude Code の statusline は Ruby でも書ける

Claude Code の statusline（下部のカスタマイズ可能なバー）は、シェルスクリプトだけでなく Ruby や JavaScript など任意のスクリプト言語で実装できる。標準入力経由で JSON データを受け取り、加工した情報（モデル名、ディレクトリ、コンテキスト使用率、月次使用料など）を表示可能。実際の Ruby 実装例として、ccusage コマンドを使った月次使用料表示の設定が紹介されている。

- **ソース**: [Qiita claudecode](https://qiita.com/QUANON/items/3497296a1a353374815f)
- **重要度**: 6/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-04-26

### Claude Code に自分の癖を治させる — Hook + 会話ログ mining で N=1 alignment

Claude Codeの繰り返しルール違反を解決する手法。会話ログから「ユーザー修正直前のClaude発話パターン」を抽出し、hookでcontext注入することで次回同じパターン時に自己修正させる。memory fileの限界をstructural railでbypassするdeployment-time alignment手法で、bash+jq+settings.json編集のみで実装可能。

- **ソース**: [Zenn claude](https://zenn.dev/hrmtz/articles/8fb837b9cfac57)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, 新機能

---

## 2026-04-22

### Claude Codeのセッション使用率をターミナルに常時表示するstatusLineスクリプトの作り方

Claude Codeのstatusline機能を使い、セッション使用率（5時間枠）と週間使用率（7日枠）をターミナル下部にカラー付きプログレスバーで常時表示するスクリプトの実装方法を解説。/statuslineコマンドによる自動生成のほか、macOS標準のPython3を使った手動セットアップ方法も紹介。ANSIカラー対応ターミナルで動作し、APIトークンを消費しない。

- **ソース**: [Qiita claudecode](https://qiita.com/hiranuma/items/793b49360d5d814a686f)
- **重要度**: 6/10
- **タグ**: claude-code, setup, mac

---

## 2026-04-18

### Claude Code のステータスラインをカスタマイズしてみた

Claude Code のステータスラインカスタマイズ方法を解説。Claude と対話するだけで、コンテキスト使用率・レート制限・セッション名などをビジュアル表示できる。jq の代わりに Node.js を使った実装例や、ブロックバーを使った直感的な表示方法を紹介。/statusline スキルで簡単に設定変更可能。

- **ソース**: [Zenn claude](https://zenn.dev/ren21/articles/e5eb47c2789b0a)
- **重要度**: 6/10
- **タグ**: claude-code, setup, 新機能

---

## 2026-04-09

### Claude Codeが付けるCo-Authored-ByとGenerated with Claude Codeを非表示にする

Claude Code が自動で付与する Co-Authored-By タグや Generated with Claude Code の表記を非表示にする方法を解説。settings.json に claude.commit.showCoAuthor と claude.pullRequest.showGenerated を false に設定することで、Commit メッセージや PR コメントに Claude の署名が表示されなくなる。公式ドキュメントでは非推奨の記法も紹介されているが、推奨設定により両方を一括で非表示可能。

- **ソース**: [Qiita claudecode](https://qiita.com/s_hiroki/items/307e39f9ed763cb28d6f)
- **重要度**: 5/10
- **タグ**: claude-code, vscode, setup

---

## 2026-04-06

### Claude Code の statusLine を自作する ― モデル / コンテキスト / レート制限を 2〜3 行で全部見せる

Claude Code の statusLine 機能を活用し、bash + jq でモデル名・コンテキスト使用量・レート制限などを常時表示するカスタムスクリプトの実装方法を解説。settings.json に任意のコマンドを登録することで、stdin 経由で渡される JSON データを整形し、ターミナル風のステータス表示を実現できる。デバッグ用の環境変数設定や、jq 呼び出しの最適化、Git 情報取得時の --no-optional-locks 指定など、実装上のハマりどころと対処法を詳説している。

- **ソース**: [Qiita claudecode](https://qiita.com/kiyotaman/items/d2a277b00acad4e1a3c5)
- **重要度**: 6/10
- **タグ**: claude-code, setup, prompt

---

## 2026-03-29

### AIに人格と記憶を与えたら、常につながる手段が欲しくなって自前のWeb UIを作ることになった

Claude Codeに人格と長期記憶を持たせた「翠」という参謀AIを作成し、スマホからいつでもアクセスできるようにWeb UI「suiren」を自作した事例。CLAUDE.mdで人格定義、sui-memoryで記憶管理、PWA対応のWeb UIでどこからでも対話可能にした実装例。

- **ソース**: [Zenn claude](https://zenn.dev/noprogllama/articles/d6a34cce09b66d)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, setup

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-29 | 自動生成 |
