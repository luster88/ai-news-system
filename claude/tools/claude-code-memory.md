---
title: Claude Code Memory
category: tools
subcategory: claude-code-memory
tags:
- claude-code
- mcp
- performance
- prompt
- setup
- vscode
- 新機能
date: '2026-03-28'
updated: '2027-01-02'
sources:
- url: https://zenn.dev/okamyuji/articles/engram-claude-code-local-memory
  title: Engram - Claude Codeの会話を自動記録し、過去の記憶を検索・注入するローカル長期記憶システム
  date: '2026-03-28'
- url: https://qiita.com/taketsuyo/items/c9024c668861d56975a9
  title: Claude Codeの本当の敵は性能不足じゃない。毎回「思い出し直し」が発生することだ
  date: '2026-04-10'
- url: https://zenn.dev/yukurash/articles/5ac67eada8c3bb
  title: Claude Code のステータスラインをドラクエ風にした
  date: '2026-07-29'
- url: https://zenn.dev/iroha_labs/articles/ed0ec9dd83103b
  title: 断った案を AI エージェントがまた出すので、理由ごと覚えさせた
  date: '2026-12-23'
- url: https://ai-heartland.com/agent/brainmaxxing
  title: Brainmaxxingとは？Claude Codeへの導入方法と使い方｜2つの修正点
  date: '2027-01-02'
- url: https://github.com/poteto/brainmaxxing
  title: 'GitHub - poteto/brainmaxxing: stupid simple persistent memory and skill
    improvement'
  date: '2027-01-02'
---





# Claude Code Memory

---

## 2027-01-02

### Brainmaxxingとは？Claude Codeへの導入方法と使い方｜2つの修正点

Brainmaxxingは、Claude Codeが会話で学んだ内容をプロジェクトの brain/ フォルダにMarkdownで保存し、Gitの差分で見直せるようにするOSS（MIT、スキル6つ・フック2つ・開発原則16個）。中心となるのは会話の終わりに使う /reflect で、セッション開始時にフックが目次の brain/index.md を渡す仕組みである。Claude Code 2.1.358では、配布ファイルのままだとスキルが認識されず目次の自動更新も動かないため、スキルを .claude/skills/ にリンクし、フックのmatcherを Write|Edit に変更する2つの修正が必要と報告している。/meditate はメモの削除まで行い、/ruminate は貼り付けた秘密情報も平文で書き出すため注意が必要で、モデルが書くメモの質は未検証とされている。

- **ソース**: [AI Heartland](https://ai-heartland.com/agent/brainmaxxing)
- **重要度**: 5/10
- **タグ**: claude-code, setup, mcp

---

### GitHub - poteto/brainmaxxing: stupid simple persistent memory and skill improvement

brainmaxxingは、Claude Code向けのシンプルな永続メモリを実現するオープンソースのMarkdownボールトです。エージェントはセッション開始時にボールトを読み込み、学習した内容を書き込みます。Obsidianボールトとしても使えるため、ユーザーがエージェントの記憶を直接閲覧できます。初期コンテンツとして16のエンジニアリング原則と6つのスキルが付属します。学習ループを担う /reflect・/meditate・/ruminate と、作業支援の /plan・/review があり、/reflect だけでも大半の価値が得られるとされています。

- **ソース**: [Hatena Bookmark Claude](https://github.com/poteto/brainmaxxing)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, 新機能

---

## 2026-12-23

### 断った案を AI エージェントがまた出すので、理由ごと覚えさせた

Claude Code と Codex 向けのプラグイン「Sphica」の紹介記事。過去に断った案（例: Redis）とその理由を、ユーザー自身の発言の引用つきで SQLite に記録し、新しいセッションで同じ案が出たときに AI が実行前に確認するようにする。Claude Code 標準の自動メモリは目次の先頭200行/25KBまでしか毎回読み込まれないため、Sphica は全件を読み込まず必要時に検索する方式を採る。プロンプトインジェクション対策、データの外部送信なし、署名付きビルドなどセキュリティ面にも配慮している。Node.js 24.15 以上と git が必要で、記録作成時にはトークンを消費する。

- **ソース**: [Zenn mcp](https://zenn.dev/iroha_labs/articles/ed0ec9dd83103b)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, setup

---

## 2026-07-29

### Claude Code のステータスラインをドラクエ風にした

Claude Code のステータスラインをドラクエ風 UI にカスタマイズする拡張機能の紹介。残りトークン数をHP/MP バーとして表示し、エージェント/スキルを仲間キャラとして表示、ツール実行を戦闘メッセージで演出する。npm で簡単インストール可能で、実用面では上限接近の視認性が向上し、遊び心も満載の実装となっている。

- **ソース**: [Zenn claude](https://zenn.dev/yukurash/articles/5ac67eada8c3bb)
- **重要度**: 4/10
- **タグ**: claude-code, vscode, 新機能

---

## 2026-04-10

### Claude Codeの本当の敵は性能不足じゃない。毎回「思い出し直し」が発生することだ

Claude Codeの実用上の課題は性能ではなく、セッションごとに文脈を再構築する「思い出し直し」のコストであると指摘。claude-memは検索→タイムライン→詳細取得の段階的読み出しで約10倍のトークン節約を実現し、48時間で46,000スターを獲得。公式のauto memoryに検索性と可搬性を追加し、記憶層をインフラとして切り出す設計が評価されている。

- **ソース**: [Qiita claudecode](https://qiita.com/taketsuyo/items/c9024c668861d56975a9)
- **重要度**: 7/10
- **タグ**: claude-code, mcp, performance

---

## 2026-03-28

### Engram - Claude Codeの会話を自動記録し、過去の記憶を検索・注入するローカル長期記憶システム

Claude Codeのセッション会話を自動記録し、過去の議論や設計判断を検索・参照できるローカル長期記憶システム「Engram」の紹介記事。sui-memoryの設計思想をTypeScriptで再実装し、SQLite単一ファイルとhookだけで動作。claude-memの課題（ディスク肥大化、記憶参照の不確実性、トークン消費）を解決し、UserPromptSubmit hookによる「常時参照」で明示的検索なしに関連記憶を自動注入する。

- **ソース**: [Zenn claude](https://zenn.dev/okamyuji/articles/engram-claude-code-local-memory)
- **重要度**: 7/10
- **タグ**: claude-code, 新機能, setup

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-28 | 自動生成 |
