---
title: Setup Windows
category: troubleshooting
subcategory: setup-windows
tags:
- bugfix
- claude-code
- cowork
- mcp
- setup
- windows
date: '2026-03-29'
updated: '2026-12-29'
sources:
- url: https://qiita.com/kan2530/items/fbac7254b3375a9fe690
  title: 【実体験】Claude Cowork（Windows）セットアップ時に仮想化が有効にできなかった話とBIOS設定での解決方法
  date: '2026-03-29'
- url: https://qiita.com/yurukusa/items/3fdb95d4eae990615961
  title: AGENTS.mdとCLAUDE.mdをsymlinkで統一したら、Windowsのメンバーだけ指示が消えていた——Git for Windowsの静かな罠
  date: '2026-06-13'
- url: https://qiita.com/kanameShiga/items/9af4d5144dc79fcada54
  title: Claude Code の【Windowsアプリ版】の会話履歴を新PCへ移行したら沼だった話（自作スクリプトで抜け出すまで）
  date: '2026-07-10'
- url: https://qiita.com/daisuke-nagata/items/e9e999584ce69690f92d
  title: Claude Codeのエラー多発、ダウングレードで直ったのに理由が分からない話
  date: '2026-08-09'
- url: https://zenn.dev/ouchidrill/articles/e4254d23cbaf9e
  title: Claude Desktop が「このファイルはほかのプログラムで使われています」で起動しない — 再起動せずに直す
  date: '2026-08-31'
- url: https://qiita.com/takamatt_ai/items/d745c1c432add1d63590
  title: Mac で使っている Claude Code のフックを Windows に持っていくと動かない所(python3・matcher の PowerShell・試しの入力はファイル経由・BOM)
  date: '2026-11-09'
- url: https://zenn.dev/charge0315/articles/windows-claude-code-ship-watch
  title: Windows の Claude Code で /ship を打つと、PR の見守り（ウォッチ）が始まらない
  date: '2026-12-11'
- url: https://zenn.dev/ai_jikatsu_log/articles/windows-ai-cp932-shell-traps
  title: WindowsでAIに作業させて踏んだ文字コードとシェルの罠を、CP932で8つ再現した
  date: '2026-12-29'
---








# Setup Windows

---

## 2026-12-29

### WindowsでAIに作業させて踏んだ文字コードとシェルの罠を、CP932で8つ再現した

Windows 上で Claude などの AI にスクリプトを実行させる際に踏みやすい文字コード（CP932）とシェルの罠を、プロセス単位で 932 に固定した環境で再現した 8 項目のうち主要なものを解説した記事。絵文字の print がリダイレクト時だけ失敗する問題では、python -I が PYTHON* 環境変数を無視するため、python -I -X utf8 と指定するのが有効だとしている。また、UTF-8 が CP932 として誤読されて日本語項目だけが全部「なし」になるエラーなしの文字化けや、BOM なし .ps1 が PowerShell 5.1 で閉じ引用符が消えて実行不能になる問題、PowerShell 7 でも外部コマンドの日本語が化ける点を紹介。対策として、Claude Code のフックで BOM を自動付与する運用例も示している。

- **ソース**: [Zenn claudecode](https://zenn.dev/ai_jikatsu_log/articles/windows-ai-cp932-shell-traps)
- **重要度**: 5/10
- **タグ**: claude-code, windows, bugfix

---

## 2026-12-11

### Windows の Claude Code で /ship を打つと、PR の見守り（ウォッチ）が始まらない

Windows 11 の Claude Code 2.1.336 で /ship low を実行すると、PR は作成されるものの、その後の PR 見守り（ウォッチ）が開始されない現象を報告した記事。公式ドキュメントにも「On native Windows, no watch starts.」と記載されており、native Windows ではレビューのみ実行できる仕様とされている。ウォッチが始まらないと、レビューで見つかった欠陥は手元の作業ツリーでのみ修正され、push 済みの PR には反映されないため、気づかずにマージすると修正前のコードが入る危険がある。詳細な画面キャプチャや点検表は note の記事に掲載されている。

- **ソース**: [Zenn claudecode](https://zenn.dev/charge0315/articles/windows-claude-code-ship-watch)
- **重要度**: 5/10
- **タグ**: claude-code, windows, bugfix

---

## 2026-11-09

### Mac で使っている Claude Code のフックを Windows に持っていくと動かない所(python3・matcher の PowerShell・試しの入力はファイル経由・BOM)

MacのClaude Codeで使用していたPreToolUseフックをWindows環境に移行する際の4つの注意点を解説。python3コマンドの違い、PowerShell対応のためのmatcher設定、標準入力の渡し方、BOMの扱いについて、実際の動作確認結果をもとに具体的な対処法を説明している。フックの失敗は静かに発生するため、設定ミスに気づかず危険なコマンドが実行される可能性がある。

- **ソース**: [Qiita claudecode](https://qiita.com/takamatt_ai/items/d745c1c432add1d63590)
- **重要度**: 6/10
- **タグ**: claude-code, setup, windows

---

## 2026-08-31

### Claude Desktop が「このファイルはほかのプログラムで使われています」で起動しない — 再起動せずに直す

Windows版Claude Desktopで「このファイルはほかのプログラムで使われています」エラーが出て起動できない問題の解決法を解説。Electronアプリの子プロセス（特にMCPサーバー関連のNodeワーカー）が残留してファイルをロックしているのが原因。PowerShellで該当プロセスを強制終了することで再起動なしで解決できる。恒久対策として起動ラッパーの作成方法も提示。

- **ソース**: [Zenn claude](https://zenn.dev/ouchidrill/articles/e4254d23cbaf9e)
- **重要度**: 6/10
- **タグ**: windows, bugfix, mcp

---

## 2026-08-09

### Claude Codeのエラー多発、ダウングレードで直ったのに理由が分からない話

Claude Code で8月にリクエストエラーが多発し、CLI のダウングレードで解決したように見えた事例。しかし原因特定は不十分で、サーバー側障害の可能性も残る。Claude Code には複数のインストール経路（CLI・VS Code 拡張・デスクトップアプリ）があり、それぞれ独立したバージョン管理が必要。自動更新の無効化と stable チャネル利用が推奨される。

- **ソース**: [Qiita claudecode](https://qiita.com/daisuke-nagata/items/e9e999584ce69690f92d)
- **重要度**: 6/10
- **タグ**: claude-code, bugfix, windows

---

## 2026-07-10

### Claude Code の【Windowsアプリ版】の会話履歴を新PCへ移行したら沼だった話（自作スクリプトで抜け出すまで）

Claude Code の Windows デスクトップアプリ版で、会話履歴を新PCに移行する際の落とし穴と解決法を解説。プロジェクトフォルダをコピーしても履歴は引き継がれず、作業フォルダの絶対パスに紐づく管理方式が原因。CLI版とアプリ版で異なる索引が使われており、PowerShell 5.1の罠も踏んだ。最終的に自作スクリプトを公開して移行を実現。

- **ソース**: [Qiita claude](https://qiita.com/kanameShiga/items/9af4d5144dc79fcada54)
- **重要度**: 6/10
- **タグ**: claude-code, windows, setup

---

## 2026-06-13

### AGENTS.mdとCLAUDE.mdをsymlinkで統一したら、Windowsのメンバーだけ指示が消えていた——Git for Windowsの静かな罠

AGENTS.mdとCLAUDE.mdをsymlinkで統一する際、Git for WindowsのデフォルトではCLAUDE.mdがリンク先のパス文字列のみのテキストファイルとして展開され、指示が消失する問題を解説。core.symlinks=falseが原因で、公式推奨は@AGENTS.mdによる取り込み方式。チーム開発では全員の設定統一が必要で、設定漏れは静かに動作を破壊する。

- **ソース**: [Qiita claudecode](https://qiita.com/yurukusa/items/3fdb95d4eae990615961)
- **重要度**: 7/10
- **タグ**: claude-code, windows, setup

---

## 2026-03-29

### 【実体験】Claude Cowork（Windows）セットアップ時に仮想化が有効にできなかった話とBIOS設定での解決方法

Claude CoworkをWindowsでセットアップする際に仮想化が有効にならない問題と、その解決方法を実体験に基づいて解説。Windowsの機能設定（Hyper-V、ハイパーバイザープラットフォーム）に加え、BIOS設定でAMD製CPUの場合はSVM Mode、Intel製CPUの場合はVT-xを有効化する必要がある。両方の設定を行うことで、Coworkが正常に起動できるようになる。

- **ソース**: [Qiita claude](https://qiita.com/kan2530/items/fbac7254b3375a9fe690)
- **重要度**: 6/10
- **タグ**: cowork, setup, windows

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-29 | 自動生成 |
