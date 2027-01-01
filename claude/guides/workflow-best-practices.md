---
title: Workflow Best Practices
category: guides
subcategory: workflow-best-practices
tags:
- claude-api
- claude-code
- cowork
- cursor
- opus
- performance
- prompt
- setup
- sonnet
- 新機能
date: '2026-05-24'
updated: '2027-01-01'
sources:
- url: https://qiita.com/y_tsubasa/items/a0213eaad3402d00ed0a
  title: AI と毎日開発していて定着した、地味だけど効く工夫の棚卸し
  date: '2026-05-24'
- url: https://qiita.com/nrEngineer/items/b1abd81ca2a9f74f30b6
  title: AI時代の開発ワークフロー実践ロードマップ ― 78バグから10本の記事を書いて見えたこと
  date: '2026-05-31'
- url: https://qiita.com/rikiza1989/items/9948daf97fb221da78c2
  title: AIエージェントを"暴走"させない仕組み ― ドキュメントを憲法にしたら、コードより先にルールが育った話
  date: '2026-07-11'
- url: https://zenn.dev/u_taaaaan/articles/ai-skills-in-dev-process
  title: AI を「コードを書かせる道具」にしないために開発プロセスにスキルを組み込んだ話
  date: '2026-08-12'
- url: https://qiita.com/Rai_050902/items/442d1d6b03c9a0e0150f
  title: AIと3つのシステムを作って、全部捨てた。既に社内にあった「良いファイル」に乗り換えた話
  date: '2026-08-21'
- url: https://zenn.dev/peyangu485/articles/jibun-os-playbook
  title: 外部調査を、あとから答え合わせに使う——game-dev-playbookの運用実例
  date: '2026-09-09'
- url: https://zenn.dev/joo_hashi/articles/f71c83f7530d70
  title: Claude Code の worktree は、PR の前に main へ rebase する
  date: '2026-10-04'
- url: https://qiita.com/sumitsuke/items/e0e33861fb0a3ed4ed05
  title: 結論を書く前の 1 問「これを無効にする既決があるか」——全部を探させず、いまの既決だけを置く
  date: '2026-10-08'
- url: https://zenn.dev/aiforall/articles/7707e0f3630414
  title: 爆速のAI駆動開発に脳が追いつかない！現場で起きた「脳疲労」を防ぐ実践TIPS
  date: '2026-12-09'
- url: https://claude.dev/blog/getting-the-most-out-of-opus-5-6
  title: Getting the most out of Opus 5.6 / claude.dev Blog
  date: '2026-12-23'
- url: https://zenn.dev/temairazu/articles/114bb6cd91414f
  title: 何日も続く仕事をAIに任せるとき、plan.mdに書いている5つのこと
  date: '2026-12-28'
- url: https://qiita.com/AiRaku/items/9179a73554f2b654dbcb
  title: 業務でChatGPT・Claudeを使うなら残しておきたい、AI呼び出しのログを1行で付けるPythonデコレータ
  date: '2027-01-01'
---












# Workflow Best Practices

---

## 2027-01-01

### 業務でChatGPT・Claudeを使うなら残しておきたい、AI呼び出しのログを1行で付けるPythonデコレータ

業務でChatGPTやClaudeなどのAIを呼び出す際に、Pythonデコレータを1行付けるだけで呼び出しログをJSONLに記録する仕組みを紹介した記事。時刻・用途・プロンプト版（ひな形のハッシュ）・結果・所要時間を、成功・失敗を問わず finally で必ず1行記録する。個人情報保護のため入力は文字数のみ記録し、出力に個人情報が含まれる場合はマスキングするか文字数のみにする。改行コードの違いによるハッシュ変動への対策や、月ごとのファイル分割といった運用上の注意点も解説している。

- **ソース**: [Qiita claude](https://qiita.com/AiRaku/items/9179a73554f2b654dbcb)
- **重要度**: 4/10
- **タグ**: claude-api, prompt, setup

---

## 2026-12-28

### 何日も続く仕事をAIに任せるとき、plan.mdに書いている5つのこと

AIに長期間の仕事を任せる際、会話が切り替わるたびに前の決定事項が失われる問題に対し、担当ごとの会話を1枚の plan.md でつなぐ運用方法を紹介している。plan.md には、頼まれた条件（書き換え禁止）、理由付きの決定事項、禁止操作と見直し条件、「未・進行・完了」の短い状態表記、そして確認していない「まだのこと」の5つの欄を設ける。複数担当が同時に書き込むと内容が消える問題には、書く直前の読み直しと書いた後の確認、正本の場所を毎回指示に明記することで対処している。

- **ソース**: [Zenn claudecode](https://zenn.dev/temairazu/articles/114bb6cd91414f)
- **重要度**: 4/10
- **タグ**: claude-code, prompt

---

## 2026-12-23

### Getting the most out of Opus 5.6 / claude.dev Blog

claude.dev ブログが、新モデル Opus 5.6 を使いこなすための要点を紹介した記事です。Opus 5.5 と比べて、図面やスクリーンショットの読み取り、3D・アニメーション・ゲームなどの視覚系タスク、マウス操作の精度が向上したと述べています。事例として、12枚の修繕図面から入札可能な1ページを作成した例（31項目すべて5回中5回正解）、独自のニューラルネットを訓練して Opus 5.5 製のチェスエンジンに100戦中98勝した例、回路基板の設計変更への対応、144ピースのパズルを5回中5回完走した例を挙げています。一方で確認作業が増えるため、タスクによっては Opus 5.5 より時間がかかり、記事ではその抑え方にも触れています。

- **ソース**: [Hatena Bookmark Claude](https://claude.dev/blog/getting-the-most-out-of-opus-5-6)
- **重要度**: 7/10
- **タグ**: opus, 新機能, performance

---

## 2026-12-09

### 爆速のAI駆動開発に脳が追いつかない！現場で起きた「脳疲労」を防ぐ実践TIPS

AI駆動開発（設計〜開発を約3ヶ月）の現場で、Slack・Google Drive・リポジトリをClaudeに連携して進めた結果、メンバーのほぼ全員が「脳疲労」を起こしたという体験談。原因は、タイトな納期、未確定要素のままのAI爆速生成、AIの長文出力、判断回数の多さ、ハルシネーションへの警戒コスト、並列エージェント運用によるマルチタスクの4点と整理している。対策として、図解・アーティファクト化や「絵本で説明して」といった要約依頼、変更差分の色付け、Slackメンションやタスクの自動抽出、回答根拠の明示の必須化、手元メモや物理的な休憩といったアナログ作業を紹介している。

- **ソース**: [Zenn claude](https://zenn.dev/aiforall/articles/7707e0f3630414)
- **重要度**: 4/10
- **タグ**: claude-api, prompt, 新機能

---

## 2026-10-08

### 結論を書く前の 1 問「これを無効にする既決があるか」——全部を探させず、いまの既決だけを置く

Claude Code で過去の決定事項（既決）に反する提案を防ぐため、字句検索・予告語彙・全量注入の3手法を検証したが実用性がなかった（正解率50位、予告語彙9%、予算52倍超過）。最終的に「探す」のではなく、有効な既決23件を1行ずつ入口文書に常時配置し、結論前に「この結論を無効にする既決があるか」と1問問う形式が有効だった。RAGや埋め込み検索は未検証。

- **ソース**: [Qiita claudecode](https://qiita.com/sumitsuke/items/e0e33861fb0a3ed4ed05)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-10-04

### Claude Code の worktree は、PR の前に main へ rebase する

Claude Code の worktree を使ったチーム開発運用について解説。worktree は同じリポジトリを別ディレクトリで開く仕組みで、並行作業を可能にするが、PR 前に必ず main への rebase が必要。特にマイグレーションファイルなど番号が重複する場合は、Git は通っても CI が落ちるため、skill に手順を明記して運用ルールを守ることが重要。

- **ソース**: [Zenn claude](https://zenn.dev/joo_hashi/articles/f71c83f7530d70)
- **重要度**: 6/10
- **タグ**: claude-code, setup, cowork

---

## 2026-09-09

### 外部調査を、あとから答え合わせに使う——game-dev-playbookの運用実例

ゲーム開発において、Claude Sonnetのサブエージェントが外部調査した資料（game-dev-playbook）を「事前の設計指針」ではなく「事後の検算ツール」として活用する実例。プレステージシステムの調整を自身の手触りで決定した後、外部理論と照合して妥当性を確認。確度マーク付きの一次資料だからこそ信頼できる検算が可能になる。内→外の順番で判断することで、外部知見に引きずられず自分の核を守る設計が実現する。

- **ソース**: [Zenn claude](https://zenn.dev/peyangu485/articles/jibun-os-playbook)
- **重要度**: 6/10
- **タグ**: sonnet, cowork, prompt

---

## 2026-08-21

### AIと3つのシステムを作って、全部捨てた。既に社内にあった「良いファイル」に乗り換えた話

Claude Codeで成績処理システムを3バージョン作成したが、最終的に既存の社内Excelファイルの方が優れていたため全て破棄した事例。AIによる開発コスト低下により「作る前に既存を調べる」手順が省略されやすくなる副作用と、作らない判断の重要性を示す。業務の入口から出口まで設計された既存ファイルには、実運用で培われた汎用性があり、自作では「最後の一手間」が残っていた。

- **ソース**: [Qiita claudecode](https://qiita.com/Rai_050902/items/442d1d6b03c9a0e0150f)
- **重要度**: 6/10
- **タグ**: claude-code

---

## 2026-08-12

### AI を「コードを書かせる道具」にしないために開発プロセスにスキルを組み込んだ話

Claude Code を使った開発プロセスにおいて、コードを書く速度だけでなく、設計レビュー段階とセルフレビュー段階にスキルを配置することで品質を向上させた実践例。受入条件の確認、設計の鮮度チェック、レビュー観点の統一、汎用手順のプラグイン化により、AI を単なるコーディングツールではなく開発プロセス全体に組み込んだ取り組みを紹介している。

- **ソース**: [Zenn claude](https://zenn.dev/u_taaaaan/articles/ai-skills-in-dev-process)
- **重要度**: 7/10
- **タグ**: claude-code, cowork, setup

---

## 2026-07-11

### AIエージェントを"暴走"させない仕組み ― ドキュメントを憲法にしたら、コードより先にルールが育った話

Claude Code等のAIエージェントに長期開発を任せる際、「ドキュメントがコードより上位」という憲法(CLAUDE.md)で制御する個人プロジェクトapp_generatorの紹介。自然言語の指示ではなく、機械的な検証スクリプト(doc_lint.ps1/check_trace.ps1)とゲート機構でドキュメント更新を強制し、タスクライフサイクル管理(REQ/ADR/TASK-ID体系)と権限分離したエージェント設計で「暴走」を防ぐ。言語非依存の設計思想で、コードより先にルールを育てるアプローチを実践している。

- **ソース**: [Qiita claudecode](https://qiita.com/rikiza1989/items/9948daf97fb221da78c2)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-05-31

### AI時代の開発ワークフロー実践ロードマップ ― 78バグから10本の記事を書いて見えたこと

78件のバグ分析から生まれた実践的なAI開発ワークフロー「SFAD（Spec-First AI Development）」の完全ガイド。lint strictで45%のバグが防止可能だったことを発見し、Example MappingとDouble-Loop TDDを組み合わせた6つのClaude Codeコマンド（init, cycle, spec, test, impl, reverse）として体系化。初心者向けの3段階実践ロードマップ付き。

- **ソース**: [Qiita claudecode](https://qiita.com/nrEngineer/items/b1abd81ca2a9f74f30b6)
- **重要度**: 7/10
- **タグ**: claude-code, setup, prompt

---

## 2026-05-24

### AI と毎日開発していて定着した、地味だけど効く工夫の棚卸し

Claude CodeやCursor等のAI開発ツールを日常的に使う中で効果的だった実践的な工夫を棚卸しした記事。「AIとの認識ズレを減らす」「繰り返しを仕組み化」「文脈を外部保存」の3つが軸。プランモードの活用、grill-meスキルによる質問攻めで設計段階の曖昧さを潰す、スコープと入出力を事前明示するなど、地味だが確実に手戻りを減らす運用Tips集。

- **ソース**: [Qiita claude](https://qiita.com/y_tsubasa/items/a0213eaad3402d00ed0a)
- **重要度**: 6/10
- **タグ**: claude-code, cursor, prompt

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-05-24 | 自動生成 |
