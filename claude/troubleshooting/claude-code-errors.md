---
title: Claude Code Errors
category: troubleshooting
subcategory: claude-code-errors
tags:
- bugfix
- claude-code
- cowork
- mac
- mcp
- opus
- setup
- vscode
date: '2026-06-05'
updated: '2026-12-21'
sources:
- url: https://qiita.com/natume_nat/items/76fe608d570caebb4f4c
  title: Claude Codeで「The model's tool call could not be parsed」エラーを回避する方法
  date: '2026-06-05'
- url: https://qiita.com/homhom44/items/abfa28096475adba1def
  title: Claude Code でつまずいたときの切り分けメモ（2026-08-12）
  date: '2026-08-11'
- url: https://qiita.com/homhom44/items/572977c7ad8226fa2274
  title: Claude Code でつまずいたときの切り分けメモ（2026-08-20）
  date: '2026-08-19'
- url: https://qiita.com/homhom44/items/ea8ba5ebf89a77778180
  title: Claude Code でつまずいたときの切り分けメモ（2026-08-28）
  date: '2026-08-28'
- url: https://qiita.com/homhom44/items/5d873d2481aca0525e8c
  title: Claude Code でつまずいたときの切り分けメモ（2026-09-01）
  date: '2026-09-01'
- url: https://qiita.com/homhom44/items/2b40a1a58505485c8f70
  title: Claude Code でつまずいたときの切り分けメモ（2026-09-08）
  date: '2026-09-07'
- url: https://qiita.com/homhom44/items/747428748c3e183eacf4
  title: モデル指定が原因で400エラーになる時の確認ポイントとは！Claude Code でつまずいたときの切り分けメモ（2026-09-16）
  date: '2026-09-16'
- url: https://qiita.com/homhom44/items/5eb42ab1d158765bd3d2
  title: メッセージ一覧のキーと件数がズレて落ちる時の確認ポイント！Claude Code でつまずいたときの切り分けメモ（2026-09-17）
  date: '2026-09-17'
- url: https://qiita.com/homhom44/items/3f4c7dcc9ea8aa85b610
  title: 起動直後にクラッシュするのに、まず確認するべきポイントまとめ！Claude Code でつまずいたときの切り分けメモ（2026-09-23）
  date: '2026-09-23'
- url: https://qiita.com/homhom44/items/8b165492adc33668ad2c
  title: 接続直後にメッセージ数がズレるときの切り分けポイント！Claude Code でつまずいたときの切り分けメモ（2026-09-24）
  date: '2026-09-24'
- url: https://qiita.com/homhom44/items/b26e253ef46e18db0d4b
  title: Claude Codeのネイティブバイナリ参照エラー原因と対処を整理！Claude Code でつまずいたときの切り分けメモ（2026-09-26）
  date: '2026-09-26'
- url: https://qiita.com/homhom44/items/e9916dd9ff6753f2eecd
  title: 'Claude Code で "API Error: Rate limit reached" と "Usage credits required
    for 1M context" が出たときの直し方（使用率が低いのに止まる場合）'
  date: '2026-11-01'
- url: https://qiita.com/homhom44/items/9d35b8c4aa0461043200
  title: Claude Code で "Claude's response exceeded the 32000 output token maximum"
    が出たときの直し方(CLAUDE_CODE_MAX_OUTPUT_TOKENS と分割指示)
  date: '2026-11-09'
- url: https://qiita.com/oaoage/items/994f720e3db272f88c3b
  title: Claude Code の MCP が「Failed to connect」になるとき、切り分ける順番（claude mcp get から curl・MCP_TIMEOUT
    まで）
  date: '2026-12-10'
- url: https://zenn.dev/starken/articles/claude-code-sandbox-git-curl-fails
  title: Claude Codeのサンドボックスでgitやcurlが失敗する2つの原因
  date: '2026-12-19'
- url: https://qiita.com/masamitsu_sera/items/9009ad8b83a1a18bff10
  title: Claude Code と launchd が Drive のファイルを読めない ― 親から受け継ぐ「取りに行かない」I/O ポリシー
  date: '2026-12-21'
---
















# Claude Code Errors

---

## 2026-12-21

### Claude Code と launchd が Drive のファイルを読めない ― 親から受け継ぐ「取りに行かない」I/O ポリシー

Mac の Google Drive for desktop 配下のファイルを Claude Code の Bash や launchd ジョブから読む・書くと、Resource deadlock avoided (EDEADLK) で即失敗し、cp では 0 バイトのファイルが残る問題の記録。macOS にはプロセスやスレッドごとに「未ダウンロードのファイルを読み出し時に取りに行くか」を決める I/O ポリシーがあり、子プロセスは親の値を継承するため、launchd 起動のジョブでは OFF になり失敗する。著者は値の測定方法、OFF での再現、子プロセス内だけで setiopolicy_np により実体化を許可する対処、launchd ジョブでの設定方法を紹介している。当初の「Claude Code が OFF にしている」という診断が再測で言い切れなくなった経緯も記録している。

- **ソース**: [Qiita claudecode](https://qiita.com/masamitsu_sera/items/9009ad8b83a1a18bff10)
- **重要度**: 4/10
- **タグ**: claude-code, mac, bugfix

---

## 2026-12-19

### Claude Codeのサンドボックスでgitやcurlが失敗する2つの原因

Claude Code のサンドボックス付き Bash で git や curl が失敗する原因が2つあると整理した記事。1つは HTTPS_PROXY の中継（127.0.0.1 のポート）が接続を断る通信失敗で、エラーは after 0 ms と出て、curl -w '%{http_code}' が 000 を返すことで確認できる。もう1つは書き込み許可に .git/config が含まれず config.lock を作れない設定失敗で、git checkout -b では枝が作られたのに切り替わらず、git branch -d では枝が消えても設定の節が残る。後者は git status -sb で現在の枝を確認して気づくのがよい。中継が断る理由は未解明で、通る日と落ちる日があった。

- **ソース**: [Zenn claudecode](https://zenn.dev/starken/articles/claude-code-sandbox-git-curl-fails)
- **重要度**: 5/10
- **タグ**: claude-code, bugfix, mac

---

## 2026-12-10

### Claude Code の MCP が「Failed to connect」になるとき、切り分ける順番（claude mcp get から curl・MCP_TIMEOUT まで）

Claude Code で MCP サーバーが「Failed to connect」と表示されたときの切り分け手順を、公式のトラブルシューティングを元に順番を並べ直して解説した記事。claude mcp get で失敗の詳細を確認し、一覧の警告（設定値の前後の空白）を見て、HTTP サーバーは curl（PowerShell では curl.exe）で応答を確認し、stdio サーバーは設定コマンドを端末で直接実行する流れを示す。起動が遅い場合は MCP_TIMEOUT（ミリ秒）で待ち時間を延ばし、404 の場合は URL のパスを確認して remove して追加し直す。筆者は自環境での再現は行っていないと明記している。

- **ソース**: [Qiita claudecode](https://qiita.com/oaoage/items/994f720e3db272f88c3b)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, setup

---

## 2026-11-09

### Claude Code で "Claude's response exceeded the 32000 output token maximum" が出たときの直し方(CLAUDE_CODE_MAX_OUTPUT_TOKENS と分割指示)

Claude Code で「32000 出力トークン上限超過」エラーが発生した際の対処法を解説。まず `continue` で続きを出力させ、繰り返す場合は環境変数 `CLAUDE_CODE_MAX_OUTPUT_TOKENS` を上げるか、出力を小さな単位に分割して指示する方法を紹介。思考トークンも上限にカウントされる点や、モデルごとの上限値、非ストリーミング時の制限についても説明している。

- **ソース**: [Qiita claudecode](https://qiita.com/homhom44/items/9d35b8c4aa0461043200)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, setup

---

## 2026-11-01

### Claude Code で "API Error: Rate limit reached" と "Usage credits required for 1M context" が出たときの直し方（使用率が低いのに止まる場合）

Claude Codeで使用率が低いのに「API Error: Rate limit reached」や「Usage credits required for 1M context」エラーが出る問題の対処法を解説。原因は1Mコンテキストモデル（opus[1m]など）の選択にあり、/modelコマンドで[1m]なしのモデルに切り替えることで解決できる。v2.1.311以降では200K超過時の自動圧縮機能が追加され、古いバージョンでの/compactエラーも修正された。

- **ソース**: [Qiita claude](https://qiita.com/homhom44/items/e9916dd9ff6753f2eecd)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, setup

---

## 2026-09-26

### Claude Codeのネイティブバイナリ参照エラー原因と対処を整理！Claude Code でつまずいたときの切り分けメモ（2026-09-26）

Claude Code の起動エラーやネイティブバイナリ参照エラーに関するトラブルシューティング記事。CLI実行直後の失敗、メッセージ一覧の不整合、ESC操作後の表示崩れ、起動できない症状など、GitHub Issues で報告されている実際の問題を手元で再現確認し、原因の切り分け方法と対処手順を整理している。

- **ソース**: [Qiita claudecode](https://qiita.com/homhom44/items/b26e253ef46e18db0d4b)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, setup

---

## 2026-09-24

### 接続直後にメッセージ数がズレるときの切り分けポイント！Claude Code でつまずいたときの切り分けメモ（2026-09-24）

Claude Code 利用時に発生する典型的なトラブルについて、GitHub Issues で報告された実例をもとに切り分け手順を整理。認証エラー、パラメータ不足、メッセージ数不一致など、複数人が遭遇する問題の確認ポイントを実際のコマンド実行結果とともに解説している。

- **ソース**: [Qiita claudecode](https://qiita.com/homhom44/items/8b165492adc33668ad2c)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, setup

---

## 2026-09-23

### 起動直後にクラッシュするのに、まず確認するべきポイントまとめ！Claude Code でつまずいたときの切り分けメモ（2026-09-23）

Claude Code の起動クラッシュやエラー時のトラブルシューティングをまとめた実践的なガイド。GitHub Issues の報告を基に、起動失敗、OAuth認証エラー、処理停止、接続拒否、メッセージ表示ずれ、自動更新失敗、Base64復号エラーなど7つの主要な問題について、実際に検証した切り分け手順を日本語で解説している。

- **ソース**: [Qiita claudecode](https://qiita.com/homhom44/items/3f4c7dcc9ea8aa85b610)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, setup

---

## 2026-09-17

### メッセージ一覧のキーと件数がズレて落ちる時の確認ポイント！Claude Code でつまずいたときの切り分けメモ（2026-09-17）

Claude Code 利用中に「メッセージ一覧のキーと件数がズレて落ちる」症状が発生した際の切り分け手順をまとめた記事。GitHub Issues で報告されている複数の事例を基に、実際にコマンドを実行して確認した範囲の対処法を整理している。発生条件の切り分けに役立つ実践的なトラブルシューティングガイド。

- **ソース**: [Qiita claude](https://qiita.com/homhom44/items/5eb42ab1d158765bd3d2)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, cowork

---

### メッセージ一覧のキーと件数がズレて落ちる時の確認ポイント！Claude Code でつまずいたときの切り分けメモ（2026-09-17）

Claude Code 使用時に発生するメッセージ数とキー数のズレによるクラッシュ問題について、GitHub Issues の報告を基に実際に検証した切り分け手順をまとめた記事。複数ユーザーが遭遇している既知の問題に対する確認ポイントと、発生条件の特定方法を具体的なコマンド実行結果とともに解説している。

- **ソース**: [Qiita claudecode](https://qiita.com/homhom44/items/5eb42ab1d158765bd3d2)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix

---

## 2026-09-16

### モデル指定が原因で400エラーになる時の確認ポイントとは！Claude Code でつまずいたときの切り分けメモ（2026-09-16）

Claude Code 使用時に発生する400エラーやセッション生成失敗などの典型的なトラブルについて、GitHub Issues の報告を基に実際に検証した切り分け方法をまとめたトラブルシューティングガイド。モデル指定の不整合、大容量ファイル読み込み、セッション生成エラー、会話履歴参照失敗など、複数人が遭遇している問題の確認ポイントと対処法を整理している。

- **ソース**: [Qiita claude](https://qiita.com/homhom44/items/747428748c3e183eacf4)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, setup

---

### モデル指定が原因で400エラーになる時の確認ポイントとは！Claude Code でつまずいたときの切り分けメモ（2026-09-16）

Claude Code 利用時に発生する 400 エラーやその他トラブルの切り分け方法をまとめた実践的なトラブルシューティングガイド。モデル指定の不整合、大容量ファイル読み込み時の処理停止、セッション生成失敗、会話履歴参照エラーなど、GitHub Issues で複数報告されている実例を基に、手元で再現確認した結果を整理。設定確認のポイントや再試行前のチェック項目を具体的に提示している。

- **ソース**: [Qiita claudecode](https://qiita.com/homhom44/items/747428748c3e183eacf4)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, setup

---

## 2026-09-07

### Claude Code でつまずいたときの切り分けメモ（2026-09-08）

Claude Code使用時のトラブルシューティング集。GitHub Issuesで複数報告がある症状を実際に検証し、Bash/Edit無応答、VS Code拡張機能インストール失敗、API呼び出しでのJSON形式エラー、ロック解放後の処理継続問題、GitHub連携の認証問題、メッセージ件数不一致、HTTP 200での空応答、シンボリックリンク循環など9つの具体的な切り分け手順を日本語で解説。

- **ソース**: [Qiita claude](https://qiita.com/homhom44/items/2b40a1a58505485c8f70)
- **重要度**: 7/10
- **タグ**: claude-code, bugfix, vscode

---

## 2026-09-01

### Claude Code でつまずいたときの切り分けメモ（2026-09-01）

Claude Code 利用時によく報告されるトラブル（private リポジトリアクセス失敗、終了コード 143、モデル出力の解釈エラー、セッション作成失敗、socket 切断、大きなファイルの部分表示問題）について、GitHub Issues の実例をもとに手元で検証した切り分け手順をまとめた記事。各症状ごとに確認ポイントと対処の糸口を整理している。

- **ソース**: [Qiita claude](https://qiita.com/homhom44/items/5d873d2481aca0525e8c)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, setup

---

## 2026-08-28

### Claude Code でつまずいたときの切り分けメモ（2026-08-28）

Claude Code 利用時に発生する代表的なエラー（権限不足、データ不一致、Drive スコープ不足）について、GitHub Issues の報告事例と実機検証に基づいた切り分け手順を整理したトラブルシューティングガイド。具体的なコマンド実行結果を交えながら、原因特定の観点を解説している。

- **ソース**: [Qiita claude](https://qiita.com/homhom44/items/ea8ba5ebf89a77778180)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, setup

---

## 2026-08-19

### Claude Code でつまずいたときの切り分けメモ（2026-08-20）

Claude Code 利用時のトラブルシューティング手順をまとめた記事。GitHub Issues で複数報告されている症状について、実際にコマンドを実行して確認した切り分け方法を解説。利用不可エラーや起動直後のクラッシュなど、よくある問題の原因特定手順を整理している。

- **ソース**: [Qiita claude](https://qiita.com/homhom44/items/572977c7ad8226fa2274)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, setup

---

### Claude Code でつまずいたときの切り分けメモ（2026-08-20）

Claude Code 利用時のトラブルシューティング手順をまとめた記事。利用不可の案内が出る場合の設定確認手順と、起動後すぐに落ちる・途中終了するケースの切り分け方法を、GitHub Issues の報告内容と実際の検証結果に基づいて整理している。

- **ソース**: [Qiita claudecode](https://qiita.com/homhom44/items/572977c7ad8226fa2274)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, setup

---

## 2026-08-11

### Claude Code でつまずいたときの切り分けメモ（2026-08-12）

Claude Code利用時のトラブルシューティング集。GitHub Issuesで複数報告がある問題を実際に検証し、OAuth認証エラー、ネットワーク接続障害、起動時の異常終了の3つの主要な問題について、切り分け手順と確認ポイントを整理。設定・権限・環境依存の問題を中心に、実践的な対処方法を提供している。

- **ソース**: [Qiita claude](https://qiita.com/homhom44/items/abfa28096475adba1def)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, setup

---

## 2026-06-05

### Claude Codeで「The model's tool call could not be parsed」エラーを回避する方法

Claude Code（特にOpus 4.8）で日本語環境使用時に発生する「tool call could not be parsed」エラーの回避方法を解説。CLAUDE.mdに「Think in English, interact with the user in Japanese」を追加することで、内部思考を英語化してマルチバイト文字密度を下げ、XMLタグ構造の崩壊を防ぐ。エラー発生時は「Restore conversation」で即座にロールバック可能。

- **ソース**: [Qiita claudecode](https://qiita.com/natume_nat/items/76fe608d570caebb4f4c)
- **重要度**: 7/10
- **タグ**: claude-code, bugfix, opus

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-06-05 | 自動生成 |
