---
title: Setup Windows
category: guides
subcategory: setup-windows
tags:
- claude-code
- cowork
- setup
- windows
date: '2026-06-20'
updated: '2027-01-02'
sources:
- url: https://qiita.com/soldierboy/items/beb47801a1c81c5b4e35
  title: Claudeにyosysとopenroad環境構築をお願いした
  date: '2026-06-20'
- url: https://zenn.dev/imaginarygate/articles/46e2514135bc01
  title: Claude Cowork導入前に確認した、Windows側のClaude関連フォルダの棚卸しメモ
  date: '2026-06-30'
- url: https://qiita.com/lumichy/items/4bfde6829df08ee60930
  title: Claude Code完了時に音声通知！Stop Hookを使ったWindows環境での自動化設定ガイド
  date: '2026-07-11'
- url: https://qiita.com/goyle/items/82e0267ddf8128128f1d
  title: 【Windows版】claude-memプラグインのインストールから起動テストまで完全ガイド
  date: '2026-11-26'
- url: https://qiita.com/whitemarshall/items/9dddcd88fea47314ab31
  title: 最新版Claude CodeをWindowsで設定する：外部APIへの接続をログで検証する
  date: '2026-12-15'
- url: https://qiita.com/STUDIO_NINKA/items/e82b6a6e74b2f7933013
  title: Claude Code を終了しても長い計算を止めない方法：Windows で Win32_Process.Create と順番待ちファイルを使う
  date: '2027-01-02'
---






# Setup Windows

---

## 2027-01-02

### Claude Code を終了しても長い計算を止めない方法：Windows で Win32_Process.Create と順番待ちファイルを使う

Claude Code は終了時にバックグラウンドタスクを自動的に片付けるため、11時間かかるような長時間計算が中断される問題への対処法を紹介する記事。Windows で Win32_Process.Create を使うと、ジョブオブジェクトの組に入らず親が WmiPrvSE になるため、Claude Code を閉じても計算が残ることを再現実験で確認している。さらに、切り離すのは「順番待ちファイルを監視する worker.py」1つだけにして、キューに行を足すだけで次の計算が自動的に始まる運用を提案している。ShowWindow=0 の付け忘れ、環境変数の非継承、UTF-8 保存、パスの / 表記などの注意点も載っている。なお、Claude Code 自身の Windows での片付け方法までは検証していない。

- **ソース**: [Qiita claudecode](https://qiita.com/STUDIO_NINKA/items/e82b6a6e74b2f7933013)
- **重要度**: 5/10
- **タグ**: claude-code, windows, setup

---

## 2026-12-15

### 最新版Claude CodeをWindowsで設定する：外部APIへの接続をログで検証する

Windows版Claude Desktopの「Code」機能で、サードパーティのゲートウェイ（Crazyrouter）経由で外部APIに接続する設定手順を解説した記事。Developer Modeを有効にし、Configure Third-Party Inferenceで接続先URL・APIキー・bearer認証・モデルIDを設定する流れを示している。接続テストやモデル探索の成功だけでは推論可否は確認できないため、応答時刻と管理画面のUsage Logsを照合して検証する点が特徴。あわせてPowerShellでのCLI版の設定方法と、OPENAI_API_KEYなどの環境変数が変更される副作用についても注意している。

- **ソース**: [Qiita claude](https://qiita.com/whitemarshall/items/9dddcd88fea47314ab31)
- **重要度**: 5/10
- **タグ**: claude-code, windows, setup

---

## 2026-11-26

### 【Windows版】claude-memプラグインのインストールから起動テストまで完全ガイド

Claude Codeのセッション履歴を永続化・検索できるプラグイン「claude-mem」のWindows環境向けインストールガイド。元記事ではWindows環境で動作しない問題があったため、パス展開の修正（~を%USERPROFILE%に変更）やhooks.jsonによる自動管理など、Windows特有の対処法を含む完全な手順を解説。Web UIでの確認方法やトラブルシューティングも網羅。

- **ソース**: [Qiita claudecode](https://qiita.com/goyle/items/82e0267ddf8128128f1d)
- **重要度**: 6/10
- **タグ**: claude-code, setup, windows

---

## 2026-07-11

### Claude Code完了時に音声通知！Stop Hookを使ったWindows環境での自動化設定ガイド

Claude Codeの回答完了時にWindows環境で音声通知を自動再生する方法を解説。Stop Hookを使い、~/.claude/settings.jsonに音声再生コマンドを設定することで、バックグラウンド処理の完了を見逃さずに通知できる。tts-edgeスキルで日本語音声も生成可能で、Claude Code自身に設定を任せるプロンプト例も紹介。

- **ソース**: [Qiita claude](https://qiita.com/lumichy/items/4bfde6829df08ee60930)
- **重要度**: 6/10
- **タグ**: claude-code, setup, windows

---

## 2026-06-30

### Claude Cowork導入前に確認した、Windows側のClaude関連フォルダの棚卸しメモ

Windows環境でClaude Cowork導入前に、既存のClaude Desktop関連フォルダを確認・整理した記録。WSL/Ubuntu側でCodex CLIとClaude Codeを比較検証していたが、Claude CoworkとDesignの試用期限が迫ったため、Windows側の検証に着手。検証用フォルダを作成し、SECURITY_POLICY.mdで触らせない場所を明文化した上で、既存のClaude Desktop設定やキャッシュの存在を確認し、クリーンな状態から始めるために一度アンインストールを実施。

- **ソース**: [Zenn claude](https://zenn.dev/imaginarygate/articles/46e2514135bc01)
- **重要度**: 4/10
- **タグ**: windows, setup, cowork

---

## 2026-06-20

### Claudeにyosysとopenroad環境構築をお願いした

Claudeを使ってWSL/Ubuntu環境にyosys（論理合成）とOpenROAD（配置配線）の環境構築を実施した記事。WindowsノートPC上でWSLのメモリ割り当て調整、ビルド手順、OpenROAD GUIでのレイアウト確認方法まで、実際の構築プロセスを詳細に記録している。

- **ソース**: [Qiita claude](https://qiita.com/soldierboy/items/beb47801a1c81c5b4e35)
- **重要度**: 4/10
- **タグ**: setup, windows, claude-code

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-06-20 | 自動生成 |
