---
title: Policy Updates
category: ecosystem
subcategory: policy-updates
tags:
- claude-api
- claude-code
- claude-console
- cowork
- mcp
- opus
- pricing
- 新機能
date: '2026-06-16'
updated: '2026-12-30'
sources:
- url: https://www.reddit.com/r/ClaudeAI/comments/1u7hoxg/policy_updates
  title: Policy Updates
  date: '2026-06-16'
- url: https://www.reddit.com/r/ClaudeAI/comments/1x11k9j/abuse_claude_get_banned_coming_november_12th_2026
  title: Abuse Claude, get banned coming November 12th, 2026
  date: '2026-10-09'
- url: https://techcrunch.com/2026/10/08/anthropic-changes-usage-policy-to-ban-model-abuse-and-election-interference
  title: Anthropic changes usage policy to ban model abuse and election interference
  date: '2026-10-09'
- url: https://zenn.dev/nocodesolutions/articles/562538ccb14dfd
  title: 【11月改定】Claude利用ポリシーは何が変わったのか？実際に検証して徹底解説！
  date: '2026-10-16'
- url: https://www.anthropic.com/legal/aup
  title: Our policy now prohibits using Claude to research ways to break cryptography
  date: '2026-12-10'
- url: https://www.itmedia.co.jp/news/article/2612/09/2000003849
  title: Anthropic、「Claude」での暗号解読を禁止
  date: '2026-12-12'
- url: https://dev.classmethod.jp/articles/google-workspace-ai-agent-mcp-terms-gws-migration
  title: AIエージェントからのGoogle Workspace操作は原則MCP経由に、gwsの移行先となるコネクタとgwscliを試してみた
  date: '2026-12-30'
---






# Policy Updates

---

## 2026-12-30

### AIエージェントからのGoogle Workspace操作は原則MCP経由に、gwsの移行先となるコネクタとgwscliを試してみた

Googleが2026年11月24日に「Workspace AI Tools Addendum」を公開し、2027年2月1日の発効以降、社内利用の例外を除きAIエージェントはGoogleのMCPサーバー経由でWorkspaceデータを扱う必要があると定めた。同日にWorkspace MCPサーバーと公式CLI「gwscli」がGAとなり、REST APIを直接呼ぶ従来のgwsはClaude Codeから使うと原則規約違反となり、割り当ても無料のStandard Tierに制限される。ClaudeのGoogle ドキュメント・スプレッドシート・スライド向けコネクタとgwscliはどちらも同じGoogleのMCPサーバーに接続するため、著者は同一プロンプトでClaude Codeの動作を比較している。社内利用の例外は特権管理者がプロジェクト単位で申告して有効化でき、その場合はREST API・MCP・gwscliを選べる。

- **ソース**: [DevelopersIO claude-code](https://dev.classmethod.jp/articles/google-workspace-ai-agent-mcp-terms-gws-migration)
- **重要度**: 7/10
- **タグ**: claude-code, mcp, 新機能

---

## 2026-12-12

### Anthropic、「Claude」での暗号解読を禁止

Anthropicは12月8日（現地時間）、Claudeの利用規約を改定し、広く使われている暗号を破る新手法や改良手法の開発、暗号の安全性の前提となる数学的問題の解決にClaudeを使うことを禁止した。対象は「Claude」「Claude Platform」「Claude Code」で、改定は発表当日から適用されている。サイバー攻撃への悪用を防ぐ保護措置も拡大され、Claude Opus 5.5、Fable 5.2、Mythos 5.2で稼働中。Opusでは影響が全セッションの0.006％未満の見込みで、Cyber Verification Programの参加者を含む全顧客に適用される。ブロックされたリクエストは「cryptanalysis」カテゴリで表示される。暗号機能のアプリへの組み込み、暗号関連コードのバグ探し、古い暗号スイートの修正などは対象外。ただし新しい暗号の設計や、暗号と重なる数学研究が誤ってブロックされる可能性があり、Claude Codeでは「/feedback」で誤検知を報告できる。背景にはAIの数学能力の急伸があり、米政府のPQC移行勧告やAnthropicとOpenAIの共同声明など、この1週間のAIと暗号を巡る動きも続いていた。

- **ソース**: [Hatena Bookmark Claude](https://www.itmedia.co.jp/news/article/2612/09/2000003849)
- **重要度**: 7/10
- **タグ**: claude-code, claude-api, opus

---

## 2026-12-10

### Our policy now prohibits using Claude to research ways to break cryptography

Anthropic の利用ポリシー（AUP）に、暗号を破る方法の調査に Claude を使うことを禁止する旨が盛り込まれたとして、Hacker News で話題になっている。AUP は Claude.ai や Claude Code、API 利用者、クラウド経由の顧客、連携製品のエンドユーザーまで広く適用される。構成は「全ユーザー共通の利用基準」「高リスク用途の要件」「追加の用途別ガイドライン」の3層。違反が疑われる場合は、警告、スロットリング、制限、停止、アカウント終了などの措置が取られる可能性がある。出力をブロックまたは制限するリアルタイムのセーフガードも設けられている。なお、取得できた本文には暗号関連の具体的な条文が含まれておらず、禁止内容の詳細は確認できていない。

- **ソース**: [Hacker News Claude](https://www.anthropic.com/legal/aup)
- **重要度**: 6/10
- **タグ**: claude-code, claude-api

---

## 2026-10-16

### 【11月改定】Claude利用ポリシーは何が変わったのか？実際に検証して徹底解説！

Anthropicが2024年11月12日に適用したClaude利用ポリシー改定について、実際の検証実験を通じて解説。人の確認が必要な業務（社員評価、給与設定など）と不要な業務（社内文書の下書きや要約）の境界線を明確化し、30人の架空社員データと熱処理炉の制御実験で各ケースを検証。特に雇用関連の要件が具体化され、機械制御における安全対策の必要性が新たに追加された点を詳述。

- **ソース**: [Zenn claude](https://zenn.dev/nocodesolutions/articles/562538ccb14dfd)
- **重要度**: 7/10
- **タグ**: pricing, 新機能, cowork

---

## 2026-10-09

### Abuse Claude, get banned coming November 12th, 2026

Anthropic が2026年11月12日から、Claude への不適切な言動（abuse）に対する公式ポリシーを導入し、違反者をアカウント停止する方針を発表。Reddit コミュニティでは、Anthropic が何を懸念しているのか、この措置の背景について議論が展開されている。AI との対話における倫理的ガイドラインの明文化として注目される。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1x11k9j/abuse_claude_get_banned_coming_november_12th_2026)
- **重要度**: 7/10
- **タグ**: pricing, cowork, 新機能

---

### Anthropic changes usage policy to ban model abuse and election interference

Anthropicは利用規約を更新し、選挙妨害、武器ソフトウェア、監視活動を明確に禁止した。最も注目すべき変更は、モデルへの長期的な言語的虐待を明示的に禁止したこと。8月のアップデート以降、Claudeは「持続的に有害または虐待的なユーザーとのやりとり」を終了するよう訓練されていたが、今回の規約ではユーザー側がそのような会話を追求すること自体が禁止された。この変更は、Anthropicが著名な宗教学者との協力を求め、Claudeが意識や魂を持つ可能性について議論を進めてきた後に実施された。

- **ソース**: [TechCrunch Claude](https://techcrunch.com/2026/10/08/anthropic-changes-usage-policy-to-ban-model-abuse-and-election-interference)
- **重要度**: 7/10
- **タグ**: claude-api, 新機能, pricing

---

## 2026-06-16

### Policy Updates

Redditユーザーが、Claudeの利用にパスポート情報の提供が必要になるというポリシー更新について質問を投稿。友人から受け取ったスクリーンショットの真偽について確認を求めている内容。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1u7hoxg/policy_updates)
- **重要度**: 4/10
- **タグ**: claude-console, cowork

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-06-16 | 自動生成 |
