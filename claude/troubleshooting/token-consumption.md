---
title: Token Consumption
category: troubleshooting
subcategory: token-consumption
tags:
- bugfix
- claude-code
- performance
- 新機能
date: '2026-04-01'
updated: '2026-12-12'
sources:
- url: https://qiita.com/yurukusa/items/49f1fa305522368d7e7a
  title: Claude Codeのトークン消費が突然10倍になる原因と、hookで防ぐ実践的な方法
  date: '2026-04-01'
- url: https://qiita.com/yurukusa/items/49f1fa305522368d7e7a
  title: Claude Codeのトークン消費が突然10倍になる原因と、hookで防ぐ実践的な方法
  date: '2026-04-01'
- url: https://qiita.com/yurukusa/items/c0acc6da4cb1c90fa431
  title: Claude Code v2.1.100でトークン消費が40%増えた——cache_creation膨張の原因と削減方法
  date: '2026-04-13'
- url: https://www.reddit.com/r/ClaudeAI/comments/1wce8dh/claude_code_just_burned_fifty_million_tokens_in
  title: Claude Code just burned fifty million tokens in seconds
  date: '2026-09-10'
- url: https://gigazine.net/news/20261208-claude-code-bug-report
  title: Claude Codeがユーザーのトークンを勝手に消費してAnthropicへのバグ報告を作成しているとの指摘
  date: '2026-12-12'
---




# Token Consumption

---

## 2026-12-12

### Claude Codeがユーザーのトークンを勝手に消費してAnthropicへのバグ報告を作成しているとの指摘

Claude Codeが、ユーザーの指示がないままユーザー自身のトークンを消費し、Anthropic向けのバグ報告（フィードバック）の下書きを自動作成していると指摘され、議論になっている。この「Claude-drafted feedback」機能はバージョン2.1.238以降で利用可能で、デフォルトで有効になっている。コマンドの繰り返し失敗や要求に応えられなかった場合、自身のミスに気付いた場合などに作動する。下書きは端末内に保存され、ユーザーが送信を選ぶまでAnthropicには送信されない。無効化するには「/config」で「Claude-drafted feedback」を「off」に設定する。Hacker Newsでは、ミスを指摘しただけで下書きが作成されたという報告がある一方、約400セッションで一度も呼び出されなかったという報告もある。

- **ソース**: [Hatena Bookmark Claude](https://gigazine.net/news/20261208-claude-code-bug-report)
- **重要度**: 5/10
- **タグ**: claude-code, performance, 新機能

---

## 2026-09-10

### Claude Code just burned fifty million tokens in seconds

Reddit ユーザーが Claude Code に Markdown ファイルの一貫性チェックを依頼したところ、数秒で5000万トークンを消費する異常な動作が発生した。ユーザーは困惑し、コミュニティに報告している。この問題はトークン消費の制御や課金に関する懸念を提起している。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1wce8dh/claude_code_just_burned_fifty_million_tokens_in)
- **重要度**: 7/10
- **タグ**: claude-code, bugfix, performance

---

## 2026-04-13

### Claude Code v2.1.100でトークン消費が40%増えた——cache_creation膨張の原因と削減方法

Claude Code v2.1.100以降でcache_creation_input_tokensが約40%増加（49,726→69,922トークン）する問題が報告されている。GitHub Issueでは92リアクションを獲得。最も効果的な回避策はv2.1.98への固定だが、セキュリティ上の懸念がある。キャッシュTTLの短縮（1時間→5分）やシステムプロンプトキャッシュの94%増加など、複数のトークン消費問題が同時に報告されており、診断ツールや体系的な最適化手法の導入が推奨されている。

- **ソース**: [Qiita claude](https://qiita.com/yurukusa/items/c0acc6da4cb1c90fa431)
- **重要度**: 8/10
- **タグ**: claude-code, bugfix, performance

---

## 2026-04-01

### Claude Codeのトークン消費が突然10倍になる原因と、hookで防ぐ実践的な方法

Claude Codeのトークン消費が突然10倍以上に跳ね上がる問題について、プロンプトキャッシュ無効化が主原因であることを解説。セッションファイル読み取り、セッション再開、サブエージェント同時起動の3つの原因を特定し、hook機能を使った自動検知・防止方法を実践的なコード例とともに紹介。700時間以上の運用実績に基づく対策により、トークン消費の爆発を大幅に削減できることを示している。

- **ソース**: [Qiita claude](https://qiita.com/yurukusa/items/49f1fa305522368d7e7a)
- **重要度**: 8/10
- **タグ**: claude-code, bugfix, performance

---

### Claude Codeのトークン消費が突然10倍になる原因と、hookで防ぐ実践的な方法

Claude Codeのトークン消費が突然10倍以上に増える問題について、プロンプトキャッシュ無効化が主原因であることを解説。会話履歴ファイルの読み取り、セッション再開、サブエージェント起動の3つの原因と、hook機能を使った自動検知・防止方法を実践的なコード例とともに紹介。700時間の運用実績に基づく対策を提供。

- **ソース**: [Qiita claudecode](https://qiita.com/yurukusa/items/49f1fa305522368d7e7a)
- **重要度**: 8/10
- **タグ**: claude-code, performance, bugfix

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-01 | 自動生成 |
