---
title: Claude Code Permissions
category: troubleshooting
subcategory: claude-code-permissions
tags:
- bugfix
- claude-code
- cowork
- mac
- performance
- setup
- windows
date: '2026-05-09'
updated: '2026-12-22'
sources:
- url: https://qiita.com/enomoso_pm/items/623bd77ce2bb89569e3d
  title: 「設定したのになぜ？」Claude Codeのパーミッションが効かない理由と、今すぐできる対策
  date: '2026-05-09'
- url: https://qiita.com/Tadahiro_Yamamura/items/400de8ecd549db2df7a3
  title: Claude Codeのパーミッションパターン、パスを含むと全滅しちゃう・・・
  date: '2026-05-11'
- url: https://zenn.dev/tsutomusaito/articles/permission-rules-decay-ja
  title: 許可ルールを152件ためこんでいた。完全一致で書かれた92件は、10万9762回の実行で一度も効かなかった
  date: '2026-08-29'
- url: https://qiita.com/syun136_616/items/15af05d2d643f7050144
  title: Claude Codeの制限モードでスキルが消えた原因と直し方
  date: '2026-08-31'
- url: https://qiita.com/suwa_nobu/items/e867493a5cbcdfaa40c9
  title: Write() で拒否しても、Claude Code は12回とも書き込んだ。効いていたのは Edit() だけだった
  date: '2026-09-17'
- url: https://qiita.com/yureki_lab/items/6f9175d70d294840311c
  title: Claude Code の permissions を settings.json に書いたのに効かない3つの理由 — deny が allow
    に勝つ・Write() は参照されない・先頭 / はルートではない【2026】
  date: '2026-09-25'
- url: https://qiita.com/Hideki_Tamae/items/a2058faab47b709c2835
  title: 0。前回の記事が「試していない」と書いた復旧コマンドを今回実行したら、通った回数だった
  date: '2026-10-06'
- url: https://qiita.com/homhom44/items/2786251224ab53c58625
  title: 権限で拒否されたフォルダが原因で読み取りが止まらない瞬間を特定する方法！Claude Code でつまずいたときの切り分けメモ（2026-10-07）
  date: '2026-10-07'
- url: https://zenn.dev/emilk1225/articles/73356c9b0e156d
  title: Claude Code の deny に `../` を書いたら、隣のフォルダへの書き込みが止まらなかった（2.1.296で実測）
  date: '2026-10-12'
- url: https://dev.classmethod.jp/articles/claude-code-sandbox-pem-allowread
  title: Claude Codeで .pem を拒否するならサンドボックスの allowRead で証明書を許可しよう
  date: '2026-12-17'
- url: https://dev.classmethod.jp/articles/claude-code-bash-permission-rule-compound-command
  title: Claude Code の Bash の権限ルールは公式ドキュメントと違う仕組みで照合されている
  date: '2026-12-22'
---











# Claude Code Permissions

---

## 2026-12-22

### Claude Code の Bash の権限ルールは公式ドキュメントと違う仕組みで照合されている

Claude Code の Bash 権限ルールは、公式ドキュメントの説明（複合コマンドをサブコマンドに分割して照合）とは異なる挙動をすることを検証した記事。deny/ask ルールは、行の先頭コマンドがルールのコマンドと一致する場合に、行末までの文字列全体と照合される。このため `rm draft.tmp && git status --short` のように、無関係な `--short` の `-` と `r` に反応して誤って確認が出る。allow ルールはドキュメント通りサブコマンドごとに照合される。対策は、ask 対象のコマンドを他のコマンドと連結せず単独で実行すること。ただしファイル名による誤判定は避けられない。検証環境は macOS の Claude Code v2.1.348。

- **ソース**: [DevelopersIO claude-code](https://dev.classmethod.jp/articles/claude-code-bash-permission-rule-compound-command)
- **重要度**: 5/10
- **タグ**: claude-code, bugfix, mac

---

## 2026-12-17

### Claude Codeで .pem を拒否するならサンドボックスの allowRead で証明書を許可しよう

Claude Codeで秘密鍵保護のためにRead(//**/*.pem)を拒否ルールに入れると、その拒否がBashサンドボックスのdenyReadにも反映されます。macOSではワイルドカードがルート証明書ファイル（/etc/ssl/cert.pemなど）にも一致し、サンドボックス内のcurl、git、Python、AWS CLIが証明書エラーで失敗します。拒否ルールは残したまま、sandbox.filesystem.allowReadに証明書ファイルのパスを6つ個別に追加すると解消します。ワイルドカードのdenyReadは広いallowReadディレクトリ内でも有効なため、ディレクトリ指定ではなくファイル単位で書く必要があります。この現象はmacOSで確認されたもので、LinuxやWSL2では未検証です。

- **ソース**: [DevelopersIO claude-code](https://dev.classmethod.jp/articles/claude-code-sandbox-pem-allowread)
- **重要度**: 5/10
- **タグ**: claude-code, mac, setup

---

## 2026-10-12

### Claude Code の deny に `../` を書いたら、隣のフォルダへの書き込みが止まらなかった（2.1.296で実測）

Claude Code 2.1.296（Windows 10）において、.claude/settings.jsonのdenyに相対パス（../）で作業フォルダ外を指定しても書き込み制限が機能しない問題を報告。絶対パス（//c/...）では一部機能するが、Bash自動許可時はnode経由の書き込みを防げない。公式ドキュメントに記載のない相対パス指定が警告なしに無効化される現象を、再現可能なテストスクリプト付きで解説。

- **ソース**: [Zenn claude](https://zenn.dev/emilk1225/articles/73356c9b0e156d)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, windows

---

## 2026-10-07

### 権限で拒否されたフォルダが原因で読み取りが止まらない瞬間を特定する方法！Claude Code でつまずいたときの切り分けメモ（2026-10-07）

Claude Code 使用時に権限で拒否されたフォルダの読み取りが継続してしまう問題について、GitHub Issues の報告と実際の検証をもとに切り分け方法を解説。権限設定で止まるはずの処理が止まらない現象の境目を整理したトラブルシューティング記事。

- **ソース**: [Qiita claude](https://qiita.com/homhom44/items/2786251224ab53c58625)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, setup

---

### 権限で拒否されたフォルダが原因で読み取りが止まらない瞬間を特定する方法！Claude Code でつまずいたときの切り分けメモ（2026-10-07）

Claude Code使用時に権限で拒否されたフォルダが原因で読み取りが止まらない問題についての切り分けメモ。GitHub Issuesで報告されている実際の症状を基に、手元で確認した範囲で権限設定による読み取り継続現象と境目が曖昧になるポイントを解説している。

- **ソース**: [Qiita claudecode](https://qiita.com/homhom44/items/2786251224ab53c58625)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, setup

---

## 2026-10-06

### 0。前回の記事が「試していない」と書いた復旧コマンドを今回実行したら、通った回数だった

Claude Codeでdetached HEADからの復旧コマンド `git checkout -B main origin/main` を実行したところ、gitの仕様ではなくClaude Code自身の権限システムが「Irreversible Local Destruction」として操作を拒否した。作業ツリーがクリーンでデータ損失の余地がない状況でも、コマンドの形式だけで誤検知による拒否が発生。最終的には `git push` の直接参照形式を使ってdetached HEADのままpushすることで目的を達成した。

- **ソース**: [Qiita claudecode](https://qiita.com/Hideki_Tamae/items/a2058faab47b709c2835)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, cowork

---

## 2026-09-25

### Claude Code の permissions を settings.json に書いたのに効かない3つの理由 — deny が allow に勝つ・Write() は参照されない・先頭 / はルートではない【2026】

Claude Code の permissions 設定で陥りやすい3つの落とし穴を解説。deny が allow より優先されマッチ順で評価されること、Write() や Glob() のパスルールは参照されず Edit() と Read() のみ有効なこと、先頭スラッシュがファイルシステムルートではなく設定ファイルのアンカーを指すことを実例とともに説明。settings.json に書いたルールが意図通り動かない原因と回避策を具体的に示す。

- **ソース**: [Qiita claude](https://qiita.com/yureki_lab/items/6f9175d70d294840311c)
- **重要度**: 7/10
- **タグ**: claude-code, setup, bugfix

---

### Claude Code の permissions を settings.json に書いたのに効かない3つの理由 — deny が allow に勝つ・Write() は参照されない・先頭 / はルートではない【2026】

Claude Code の settings.json に permissions を書いても意図通りに動作しない3つの典型的な問題を解説。deny が allow より優先されるため例外が作れない、Write() や Glob() のパスルールは参照されず Edit() と Read() のみ有効、先頭スラッシュは設定ファイルのアンカーでありルートディレクトリではないため絶対パスには // を使う必要がある。各問題の再現条件と回避策を具体例とともに提示。

- **ソース**: [Qiita claudecode](https://qiita.com/yureki_lab/items/6f9175d70d294840311c)
- **重要度**: 7/10
- **タグ**: claude-code, setup, bugfix

---

## 2026-09-17

### Write() で拒否しても、Claude Code は12回とも書き込んだ。効いていたのは Edit() だけだった

Claude Code 2.1.275で修正されたWrite()権限ルールは実際には機能しておらず、12回のテストすべてで書き込みを許可した。一方、Edit()ルールは3つの経路（Editツール、Writeツールの新規作成、Bashリダイレクト）すべてで正しく機能し、ファイルアクセスを制御できた。/update-configが生成する形式は2.1.275で変更されたが、Write()自体の機能不全は修正されていない。

- **ソース**: [Qiita claudecode](https://qiita.com/suwa_nobu/items/e867493a5cbcdfaa40c9)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, windows

---

## 2026-08-31

### Claude Codeの制限モードでスキルが消えた原因と直し方

Claude Codeで自作スキル47本が認識されなくなった事例を報告。原因は権限設定（permissions）やサンドボックス実行の制限強化と推測される。対処法として、settings.jsonの権限範囲確認、スキル配置場所の見直し、設定優先順位の整理が有効。制限モードは公式名称ではなく、既存の権限管理機能が強化された状態を指す。

- **ソース**: [Qiita claudecode](https://qiita.com/syun136_616/items/15af05d2d643f7050144)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, setup

---

## 2026-08-29

### 許可ルールを152件ためこんでいた。完全一致で書かれた92件は、10万9762回の実行で一度も効かなかった

Claude Code の permissions.allow に自動保存される完全一致の許可ルールは、実際には再利用されない形で蓄積されることが判明。10万9762回のコマンド実行に対して、完全一致形式の92件のルールは0回しか一致しなかった。一方、手動で追加した接頭辞ルール（:*形式）20件は47,559回一致し、実際に機能していた。完全一致ルールは定期的に削除し、必要なものは接頭辞形式で書き直すべきと結論。

- **ソース**: [Zenn claude](https://zenn.dev/tsutomusaito/articles/permission-rules-decay-ja)
- **重要度**: 7/10
- **タグ**: claude-code, setup, performance

---

## 2026-05-11

### Claude Codeのパーミッションパターン、パスを含むと全滅しちゃう・・・

Claude Codeのパーミッション自動承認機能において、ファイルパスを含むパターンが一切機能しないバグが報告されている。Windows環境で様々なパターン（引用符、スラッシュ、起動方法）を検証した結果、パスを含まない場合のみ動作することが判明。GitHub issue #30519で「2025年中頃から壊れている」と報告されており、修正待ちの状態。非インタラクティブモードとTUIで実行環境が異なる点も判明し、検証には手動確認が必要。

- **ソース**: [Qiita claudecode](https://qiita.com/Tadahiro_Yamamura/items/400de8ecd549db2df7a3)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, windows

---

## 2026-05-09

### 「設定したのになぜ？」Claude Codeのパーミッションが効かない理由と、今すぐできる対策

Claude Codeのパーミッション設定が動作しないのは、コマンド全体を文字列マッチしているためで、公式も認識する既知のバグ。GitHub上で30件以上のIssueが報告されている。解決策として、PreToolUse Hooksを使い、PythonスクリプトまたはRust製ライブラリで事前判定する方法が海外コミュニティで定着している。Permissionsは利便性、Hooksは安全確保という使い分けが推奨される。

- **ソース**: [Qiita claude](https://qiita.com/enomoso_pm/items/623bd77ce2bb89569e3d)
- **重要度**: 7/10
- **タグ**: claude-code, bugfix, setup

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-05-09 | 自動生成 |
