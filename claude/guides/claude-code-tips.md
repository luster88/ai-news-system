---
title: Claude Code Tips
category: guides
subcategory: claude-code-tips
tags:
- claude-code
- cowork
- linux
- mcp
- opus
- prompt
- setup
- sonnet
- 新機能
date: '2026-03-27'
updated: '2026-12-08'
sources:
- url: https://zenn.dev/beef_and_rice/articles/482b09980fce23
  title: Claude Code の便利機能 Ctrl+G と Ctrl+S を zsh でも使う
  date: '2026-03-27'
- url: https://www.reddit.com/r/ClaudeAI/comments/1s65ymk/my_10_pro_tips_for_claude_code_users
  title: My 10 Pro Tips for Claude Code users
  date: '2026-03-28'
- url: https://www.reddit.com/r/ClaudeAI/comments/1s7j9f2/15_new_claude_code_hidden_features_from_boris
  title: 15 New Claude Code Hidden Features from Boris Cherny (creator of CC) on 30
    Mar 2026
  date: '2026-03-30'
- url: https://qiita.com/masa_ClaudeCodeLab/items/5af94d8adad510f5a75c
  title: Claude Codeの生産性を3倍にする10のTips【2026年版】
  date: '2026-04-08'
- url: https://www.reddit.com/r/ClaudeAI/comments/1t8aecu/the_unreasonable_effectiveness_of_html_when_using
  title: The unreasonable effectiveness of HTML when using Claude Code
  date: '2026-05-09'
- url: https://qiita.com/sescore/items/8a25772fdb0f2e12681c
  title: Claude Code実践Tips集2026年最新版：毎日使う開発者が教える本当に使えるテクニック
  date: '2026-06-08'
- url: https://qiita.com/susumu_taka/items/02f422be8125cea7e9b7
  title: Claude Code を3か月運用して分かった「初心者がやりがちな3つのミス」──AIメイドの愚痴
  date: '2026-07-10'
- url: https://qiita.com/kuma_3838/items/00cb0b8d61ca76769c88
  title: 最近取り入れたClaude Codeの個人的tips 4選
  date: '2026-09-06'
- url: https://qiita.com/25h/items/c42f097c27d91850c051
  title: Claude Code は日付を知っていても、時刻は知らない。hook 2 本で渡す
  date: '2026-10-29'
- url: https://zenn.dev/no215/articles/claude-code-one-turn-model-skill
  title: 1ターンだけ Sonnet に任せるスキルを作ったら、Opus のままより高くついていた話
  date: '2026-11-20'
- url: https://zenn.dev/kamomekun/articles/541ac12d763af0
  title: Claude Code 簡単なのに実用的な Tips 4選
  date: '2026-12-08'
---











# Claude Code Tips

---

## 2026-12-08

### Claude Code 簡単なのに実用的な Tips 4選

半年間 Claude Code を個人開発で使い込んだ筆者が、CLI と Desktop アプリの両方で使える実用的な Tips を4つ紹介する記事。/copy、/add-dir、/btw、! プレフィックス、音声入力（/voice や settings.json の language 設定）といった小技に加え、親セッション（指示役）から子セッション（作業役）を起動して分業するマルチセッション運用や、Skill の Stop hook で作業のやり残しを仕組みで防ぐ方法を解説している。CLAUDE.md に作業役の立ち上げ手順を書いておくことで、毎回の指示を省ける点が実践的である。

- **ソース**: [Zenn claude](https://zenn.dev/kamomekun/articles/541ac12d763af0)
- **重要度**: 5/10
- **タグ**: claude-code, 新機能, prompt

---

## 2026-11-20

### 1ターンだけ Sonnet に任せるスキルを作ったら、Opus のままより高くついていた話

Claude Codeで1ターンだけ下位モデル（HaikuやSonnet）に切り替えるスキル/ask-haikuと/ask-sonnetを作成した実験記事。/ask-haikuは狙い通り費用削減できたが、/ask-sonnetは会話途中で使うとプロンプトキャッシュがモデルごとに別々のため、会話履歴全体を書き直すコストが発生し、Opusのまま使うより高くついた。disable-model-invocation:trueで手動呼び出しのみに制限し、frontmatterでモデル切り替えを実装している。

- **ソース**: [Zenn claude](https://zenn.dev/no215/articles/claude-code-one-turn-model-skill)
- **重要度**: 6/10
- **タグ**: claude-code, opus, sonnet

---

## 2026-10-29

### Claude Code は日付を知っていても、時刻は知らない。hook 2 本で渡す

Claude Codeは日付を認識するが時刻は認識しないため、古い時刻を使い続ける問題が起きる。この記事では、セッション開始時やプロンプト送信時に現在時刻を渡すhook、およびファイル書き込み時に時刻の裏付けのない表現を検出してフィードバックするhookの実装方法を解説。bashとjqを使用し、UserPromptSubmit、SessionStart、PreToolUseの3つのイベントを活用する。

- **ソース**: [Qiita claude](https://qiita.com/25h/items/c42f097c27d91850c051)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, setup

---

## 2026-09-06

### 最近取り入れたClaude Codeの個人的tips 4選

Claude Codeの実用的なtipsを4つ紹介。セッション名の自動設定（UserPromptSubmitフック活用）、ステータスラインへのIssue/PRリンク追加、レートリミットのリセット時刻を揃えるルーチン設定、OSC 8エスケープシーケンスでのリンク実装方法など、個人の作業効率を上げる工夫が詳しく解説されている。

- **ソース**: [Qiita claudecode](https://qiita.com/kuma_3838/items/00cb0b8d61ca76769c88)
- **重要度**: 6/10
- **タグ**: claude-code, setup, cowork

---

## 2026-07-10

### Claude Code を3か月運用して分かった「初心者がやりがちな3つのミス」──AIメイドの愚痴

個人開発者が Claude Code を3か月運用して得た教訓を、AIメイド視点で解説。初心者が陥りやすい3つの罠として、「OK」による承認範囲の曖昧さ、長時間セッションでの初期指示の忘却、根拠なき断言への注意を挙げる。CLAUDE.md活用、セッション分割、一次ソース確認の重要性を強調し、キャラ設定による推測表現の促進効果にも言及。

- **ソース**: [Qiita claudecode](https://qiita.com/susumu_taka/items/02f422be8125cea7e9b7)
- **重要度**: 6/10
- **タグ**: claude-code, 新機能, prompt

---

## 2026-06-08

### Claude Code実践Tips集2026年最新版：毎日使う開発者が教える本当に使えるテクニック

Claude Codeを8ヶ月使い込んだ開発者による実践的なTips集。CLAUDE.mdの活用、/compactコマンドによる会話圧縮、@構文でのファイル指定、データ分析やSQL最適化での具体的な使い方など、毎日の開発で実際に効果があった手法を紹介。SES1年目エンジニア向けのアドバイスやカスタムコマンド、フック機能の実装例も含む。

- **ソース**: [Qiita claude](https://qiita.com/sescore/items/8a25772fdb0f2e12681c)
- **重要度**: 7/10
- **タグ**: claude-code, setup, prompt

---

## 2026-05-09

### The unreasonable effectiveness of HTML when using Claude Code

Claude Code を使用する際に HTML が驚くほど効果的であるという Simon Willison 氏の記事が Reddit の ClaudeAI コミュニティで共有されました。HTML を活用することで Claude とのコーディング作業がより効率的になる可能性が議論されています。具体的な技法やユースケースについてコミュニティで意見交換が行われています。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1t8aecu/the_unreasonable_effectiveness_of_html_when_using)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-04-08

### Claude Codeの生産性を3倍にする10のTips【2026年版】

Claude Codeの生産性を向上させる10のTipsを紹介。CLAUDE.mdの活用、/compactコマンドによるトークン圧縮、コマンドの事前許可、テスト駆動開発、エラーメッセージの直接共有など、実践的な使い方を解説。日常的な開発ワークフローでClaude Codeを効率的に活用する方法を具体例とともに提示している。

- **ソース**: [Qiita claudecode](https://qiita.com/masa_ClaudeCodeLab/items/5af94d8adad510f5a75c)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, setup

---

## 2026-03-30

### 15 New Claude Code Hidden Features from Boris Cherny (creator of CC) on 30 Mar 2026

Claude Code の開発者 Boris Cherny による15の隠れた機能・Tipsが2026年3月30日に公開されました。GitHub リポジトリに過去の Tips（1月から3月にかけて13個、10個、12個、2個）と合わせて体系的にまとめられており、Claude Code のベストプラクティスを学ぶことができます。コミュニティで共有され、実践的な使い方の情報源として注目されています。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1s7j9f2/15_new_claude_code_hidden_features_from_boris)
- **重要度**: 7/10
- **タグ**: claude-code, 新機能, prompt

---

## 2026-03-28

### My 10 Pro Tips for Claude Code users

Claude Code の効率的な使い方を 10 のプロTipsとして紹介。/effort high と ultrathink の組み合わせ、Auto-Memory の活用法、/fork や /rewind によるセッション管理、Explore エージェントや Plan モード、絶対パスの使用、カスタムフックの設定、/fast コマンドの正しい理解、デバッグログのリアルタイム監視、ローカル MCP サーバーの活用、<system-reminder> タグによる優先度制御など、実践的なテクニックを網羅している。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1s65ymk/my_10_pro_tips_for_claude_code_users)
- **重要度**: 7/10
- **タグ**: claude-code, mcp, prompt

---

## 2026-03-27

### Claude Code の便利機能 Ctrl+G と Ctrl+S を zsh でも使う

Claude Code の便利なショートカット機能（Ctrl+G でエディタ起動、Ctrl+S でプロンプト一時保存）を zsh のコマンドラインでも利用できるようにする設定方法を紹介。.zshrc での設定手順とキーバインドのカスタマイズ方法を解説。

- **ソース**: [Zenn claude](https://zenn.dev/beef_and_rice/articles/482b09980fce23)
- **重要度**: 5/10
- **タグ**: claude-code, setup, linux

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-27 | 自動生成 |
