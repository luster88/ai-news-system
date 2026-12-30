---
title: Claude Code Analytics
category: guides
subcategory: claude-code-analytics
tags:
- claude-api
- claude-code
- cowork
- opus
- performance
- setup
date: '2026-07-15'
updated: '2026-12-30'
sources:
- url: https://zenn.dev/mskbhd/articles/lab-102-claude
  title: Claudeのプロジェクト履歴を解析して、自分の作業パターンを可視化してみた
  date: '2026-07-15'
- url: https://qiita.com/chiisanasoft/items/de047ac451a8b49c740c
  title: Claude Code のログでブランチ運用を数えたら、git_branch の "HEAD" が2つの意味を持っていた
  date: '2026-08-24'
- url: https://zenn.dev/web_benriya/articles/claude-code-ga4-event-tracking-gap-detection
  title: Claude CodeでGA4のイベント計測漏れを自動検知・修正提案する仕組み
  date: '2026-09-07'
- url: https://zenn.dev/miyan/articles/claude-code-otel-cost-context-failures
  title: Claude CodeをOTelで観測する：コスト・文脈・失敗の見方と、記録しない設計
  date: '2026-12-28'
- url: https://zenn.dev/xblacktea/articles/488d548ee56204
  title: 「Opus 5.6 は断る」は本当か。ふつうの開発で6日間数えた
  date: '2026-12-30'
---





# Claude Code Analytics

---

## 2026-12-30

### 「Opus 5.6 は断る」は本当か。ふつうの開発で6日間数えた

Claude Code の会話記録（38,932応答、12/22〜12/28）を集計し、「Opus 5.6 は危なくない頼みまで断る」という噂を検証した個人検証記事。通常の開発（Webアプリ、ゲーム、自動化スクリプト、記事下書き）では断られた記録は見つからず、セキュリティ検証のような怪しく見える依頼も止まらなかったという。Opus 5.6 は危険と判定した依頼を他の Opus に引き継ぐか停止する仕組みで、判定は入力文だけでなく読み込んだファイルや CLAUDE.md、git の状態にも及ぶ。~/.claude/projects のログにある stop_reason=refusal、model_refusal 行、モデル名の3点から断りを数える Python スクリプトも公開している。

- **ソース**: [Zenn claude](https://zenn.dev/xblacktea/articles/488d548ee56204)
- **重要度**: 5/10
- **タグ**: claude-code, opus, performance

---

## 2026-12-28

### Claude CodeをOTelで観測する：コスト・文脈・失敗の見方と、記録しない設計

Claude Code の利用状況を OpenTelemetry（OTel）で自前バックエンドへ出力し、コスト・文脈・失敗を観測する方法を整理した Zenn 記事。対象はチームへ配布する担当者と SRE／プラットフォーム担当者で、メトリクス・ログ・トレースの3シグナルを独立に選べること、トレーシングは beta でスパン名や属性が変わり得るため土台はメトリクスとイベントにすべきことを解説している。あわせて、内容フラグを使わない「記録しない設計」、managed 設定による OTEL_* 変数の固定と優先順位、リポジトリ側設定が無視される仕様、疎通確認の手順や [3P telemetry] エラーの見方、導入チェックも扱う。「OTelの数字＝請求額」ではない点にも注意を促している。

- **ソース**: [Zenn claudecode](https://zenn.dev/miyan/articles/claude-code-otel-cost-context-failures)
- **重要度**: 6/10
- **タグ**: claude-code, setup, performance

---

## 2026-09-07

### Claude CodeでGA4のイベント計測漏れを自動検知・修正提案する仕組み

Claude CodeとGA4のBigQueryエクスポートデータを組み合わせて、イベント計測の漏れを自動検知し修正提案する実装方法を解説。日次のイベント発火件数集計SQLや流入元別の計測状況比較、PythonでのBigQueryデータ取得とClaude API連携、Slack通知による自動アラート化までを含む。GTMのタグ・トリガー修正提案も可能で、非エンジニアでも計測異常を早期発見できる体制を構築できる。

- **ソース**: [Zenn claude](https://zenn.dev/web_benriya/articles/claude-code-ga4-event-tracking-gap-detection)
- **重要度**: 6/10
- **タグ**: claude-code, claude-api, cowork

---

## 2026-08-24

### Claude Code のログでブランチ運用を数えたら、git_branch の "HEAD" が2つの意味を持っていた

Claude Codeの4ヶ月分436セッションのログを分析した結果、名前付きブランチでの作業は12セッション(2.8%)のみだった。git_branchに記録される「HEAD」には、detached HEADとリポジトリ外の2つの意味があり、198件のうち66件が前者、132件が後者だった。集計では、ターンが0件のセッション除外、cwdの多数決による.git判定、母数の定義などに注意が必要。

- **ソース**: [Qiita claude](https://qiita.com/chiisanasoft/items/de047ac451a8b49c740c)
- **重要度**: 5/10
- **タグ**: claude-code

---

## 2026-07-15

### Claudeのプロジェクト履歴を解析して、自分の作業パターンを可視化してみた

Claudeのプロジェクト履歴（~/.claude/projects/）を解析し、自分の作業パターンを可視化する手法を紹介。68セッションの分析から、Bash実行が59.5%を占めるなど「書くより実行している」傾向が判明。Read呼び出し過多やユーザー往復過多などの非効率パターンを特定し、改善の余地を発見。元ツイートの「全履歴をLLMに丸投げ」主張は誇張だが、ツール使用パターンの可視化による自己改善は有用。200行のPython解析スクリプト付き。

- **ソース**: [Zenn claude](https://zenn.dev/mskbhd/articles/lab-102-claude)
- **重要度**: 6/10
- **タグ**: claude-code, setup, performance

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-07-15 | 自動生成 |
