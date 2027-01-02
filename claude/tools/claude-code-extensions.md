---
title: Claude Code Extensions
category: tools
subcategory: claude-code-extensions
tags:
- claude-code
- cursor
- mcp
- setup
- vscode
- 新機能
date: '2026-07-22'
updated: '2027-01-02'
sources:
- url: https://ai-heartland.com/explain/hallmark-anti-ai-slop-design-skill
  title: Hallmark デザインスキル解説｜AI slopを拒みClaude Code・Cursorで使う
  date: '2026-07-22'
- url: https://zenn.dev/z_maruhira/articles/claude-code-mod-copy-blocks
  title: Claude Codeの引用・コードブロックにコピーボタンを付けるmod
  date: '2026-10-10'
- url: https://ai-heartland.com/agent/claude-mem
  title: claude-mem完全ガイド｜Claude Codeにセッションを跨ぐ永続記憶を足すOSS
  date: '2026-11-05'
- url: https://zenn.dev/k_saiki/articles/9416484d8545c1
  title: Claude Code をいくつも並べると誰が自分を待っているか分からなくなるので、Claude Desktop の中に管制塔を作った
  date: '2026-12-28'
- url: https://qiita.com/manina_ai/items/90bbaca802615eebf869
  title: Claude Codeに本物のスマホを渡す：Manina CLI / MCPとlocate・act API
  date: '2026-12-30'
- url: https://www.docker.com/ja-jp/blog/best-tools-claude-code
  title: Claude Codeと組み合わせるおすすめツール6選 | Docker
  date: '2027-01-02'
---






# Claude Code Extensions

---

## 2027-01-02

### Claude Codeと組み合わせるおすすめツール6選 | Docker

Docker Captainによる、Claude Codeと組み合わせるおすすめツール6選の紹介記事。分離環境のDocker Sandboxes、最新ライブラリドキュメントを取得するContext7、型エラーを検出する公式言語サーバープラグイン、ブラウザー確認用のPlaywright MCP、PR作成用のGitHub CLI、コスト管理用のccusageを挙げている。特にDocker SandboxesはmicroVM内でClaude Codeを実行するため、権限確認プロンプトを無効にしても安全に任せられる点を強調している。Sandboxは~/.claudeを読み取らないため設定をプロジェクト内で管理し、MCPサーバーはホスト側でsbx mcp addにより登録する、といった実用的な注意点も記載されている。

- **ソース**: [Hatena Bookmark Claude](https://www.docker.com/ja-jp/blog/best-tools-claude-code)
- **重要度**: 6/10
- **タグ**: claude-code, mcp, setup

---

## 2026-12-30

### Claude Codeに本物のスマホを渡す：Manina CLI / MCPとlocate・act API

Manina CLI を導入すると、Claude Code が Mac/Windows PC に接続した実機の iPhone（脱獄不要、iPhone 側へのインストール不要）や Android（adb 接続、root 不要）を見て、タップ・入力・スワイプできるようになる。Claude Code からの利用方法は2通り（スキル導入とプラグイン導入）で、両方入れるとスキルが二重に見える点に注意が必要。送信・投稿・支払い・削除などの操作前には確認で止まるモード（ask/auto/always）がある。自作エージェント向けに HTTP API の /v1/locate（タップ位置の特定）と /v1/act（次の操作と座標の返却）も提供され、料金は1回 $0.0003、処理時間は100〜300msとされる。

- **ソース**: [Qiita claudecode](https://qiita.com/manina_ai/items/90bbaca802615eebf869)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, setup

---

## 2026-12-28

### Claude Code をいくつも並べると誰が自分を待っているか分からなくなるので、Claude Desktop の中に管制塔を作った

Claude Desktop のコードタブ内に、複数の Claude Code セッションの状況を一覧表示するパネル「Claude Tower」を mod（プラグイン）として作った事例の紹介記事。承認待ち・回答待ち・エラーのセッションを待ち時間順に並べ、パネルから返事の送信やセッション切り替えができ、「止まっているものは?」といった自然言語での一括依頼にも対応する。当初は別アプリとフック 11 件で構成していたが、ウィンドウ管理や仲介セッション増加などの問題から mod 1 つに作り直した。通知が出せない、回答待ちは推定が混ざる、承認待ちでは直前のツールまでしか分からない、といった制約も明記されている。他セッションの文を「指示」として扱わない安全面の配慮にも触れている。

- **ソース**: [Zenn claude](https://zenn.dev/k_saiki/articles/9416484d8545c1)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, 新機能

---

## 2026-11-05

### claude-mem完全ガイド｜Claude Codeにセッションを跨ぐ永続記憶を足すOSS

claude-memはClaude Codeにセッション永続記憶を追加するOSS。ツール使用をフックで自動観測し、AI要約で圧縮してSQLite/Chromaに保存、次回セッション時に関連文脈を注入する。Apache-2.0ライセンスで約11万スター、Claude Code以外にもOpenCode・Codex等に対応。ただし既定設定ではローカル完結でなく、観測モデルやCloud Sync経由で外部送信される可能性があり、プライバシー設定の確認が必要。

- **ソース**: [AI Heartland](https://ai-heartland.com/agent/claude-mem)
- **重要度**: 7/10
- **タグ**: claude-code, mcp, 新機能

---

## 2026-10-10

### Claude Codeの引用・コードブロックにコピーボタンを付けるmod

Claude Codeの引用ブロックやコードブロックに、ワンクリックでコピーできるボタンを追加するmod。Slackへの返信作成時に、行頭の記号や不要な改行を自動除去してコピー可能。modのAssistantMessage機能を使い、回答内に罫線とコピーボタンを配置。設定で表示位置を切り替え可能。

- **ソース**: [Zenn claude](https://zenn.dev/z_maruhira/articles/claude-code-mod-copy-blocks)
- **重要度**: 5/10
- **タグ**: claude-code, vscode

---

## 2026-07-22

### Hallmark デザインスキル解説｜AI slopを拒みClaude Code・Cursorで使う

Nutlope（Together AI）が公開したClaude Code・Cursor向けのデザインスキル「Hallmark」の解説記事。「AI slop（AIっぽい生成物）」を回避し、色ではなく構造から作り分けることを目的とする。build（新規生成）に加え、audit（採点）、redesign（再設計）、study（デザインDNA抽出）の4操作を提供し、57のスロップ検査ゲートと6軸採点でAIの既定値UIを避ける仕組みを持つ。GitHubスター14,933でMITライセンス。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/hallmark-anti-ai-slop-design-skill)
- **重要度**: 6/10
- **タグ**: claude-code, cursor, 新機能

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-07-22 | 自動生成 |
