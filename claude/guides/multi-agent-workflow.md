---
title: Multi Agent Workflow
category: guides
subcategory: multi-agent-workflow
tags:
- claude-api
- claude-code
- cowork
- cursor
- mcp
- opus
- performance
- prompt
- setup
- sonnet
- 新機能
date: '2026-03-29'
updated: '2026-12-29'
sources:
- url: https://www.reddit.com/r/ClaudeAI/comments/1s6jouf/anthropic_shares_how_to_make_claude_code_better
  title: Anthropic shares how to make Claude code better with a harness
  date: '2026-03-29'
- url: https://qiita.com/Tadashi_Kudo/items/ce29e76f94d3a0b64dac
  title: Claude / Codex / Cursor を「中立層」で束ねる：AI-AGENT.md 設計と adapter pattern
  date: '2026-04-29'
- url: https://zenn.dev/taroh_7/articles/2026-04-18-ai-career-strategy-multiagent
  title: Claude Codeでキャリア戦略レポートの作り方を自動化した話
  date: '2026-05-03'
- url: https://zenn.dev/cutlet_of_pork/articles/three-agent-orchestration
  title: 3つのAIエージェントを連携させて全自動開発パイプラインを構築するアーキテクチャ【Claude / Codex / AGY】
  date: '2026-06-22'
- url: https://zenn.dev/drbobt1122/articles/blog26072001
  title: ソフトウェア開発のAIエージェントを作る(1)
  date: '2026-07-19'
- url: https://zenn.dev/motimotinotch/articles/f24c65c8f38885
  title: ループエンジニアリングじゃない。デイリーノート1枚で回すAIエージェント運用
  date: '2026-08-19'
- url: https://zenn.dev/hachihou_system/articles/multi-agent-billing-design
  title: freee公開完了。3体のAI（Gemini・Claude・ローカルAI）に分担させて課金システムを作った話
  date: '2026-08-29'
- url: https://qiita.com/sescore/items/85da19e77bdad85bbdc4
  title: OpenClawで9体のAIエージェント経営OSを作った話｜Claude Code実践ログ
  date: '2026-09-17'
- url: https://qiita.com/sescore/items/cf57317fffda0ceb88af
  title: OpenClawで9体のAIエージェント経営OSを構築した実践記録｜設定とSES市場分析への活用法
  date: '2026-10-17'
- url: https://qiita.com/BoxBox_JP/items/9e42fb2aeb52f82316d6
  title: AIが書いたコード、レビューで一番困るのは「誰が自分を待っているか分からない」こと
  date: '2026-11-20'
- url: https://zenn.dev/kinotex/articles/867a569d1c13a1
  title: ClaudeサブエージェントとCodexの「合議」で進めるAI開発 ～レビュー役から対等な相手へ、実機付き開発での運用記録～
  date: '2026-12-09'
- url: https://qiita.com/Gaakuu/items/f36e5e8ffc4eb92bf348
  title: 並列実行しているエージェントの管理がしんどいので、AIに任せる
  date: '2026-12-10'
- url: https://zenn.dev/kazeharumichi/articles/78efc2bbd2153e
  title: Claude・GPT・GeminiにUI案を競わせたら、優勝案の目玉機能を4時間半後に消した
  date: '2026-12-13'
- url: https://zenn.dev/maura/articles/f63d534cf0d56a
  title: Opus と Fable の使い分けは「型を直せば済むか」の1問で決める
  date: '2026-12-14'
- url: https://zenn.dev/mappy55/articles/magi-games-devlog-15
  title: '道具の無い AI に「試走する」と3週約束させていた。Claude Code の3体は自分で捨てた（MAGI Games 開発記 #15）'
  date: '2026-12-15'
- url: https://qiita.com/joinclass/items/7e1f18970b14205f8134
  title: Claude Code の /fork と /subtask の違いと使い分け — 会話の複製とサブタスク切り出しを所要時間で比べる
  date: '2026-12-20'
- url: https://zenn.dev/kamomekun/articles/3011fa4f0cfad6
  title: Claude Code でスクラムを参考にした開発チームを作ってみた
  date: '2026-12-24'
- url: https://zenn.dev/week10labo/articles/4743a0a349efde
  title: Claude Codeのサブエージェント、「見る役」には直す道具を渡さない(1つは指示で止めている)
  date: '2026-12-27'
- url: https://zenn.dev/hippo0913/articles/dual-agent-ssot-agents-md-skills-mcp-architecture
  title: 単一規約で両ツールを駆動：AGENTS.md・Skills・MCP 共通化アーキテクチャ
  date: '2026-12-28'
- url: https://zenn.dev/tanashun/articles/ai-game-dev-agent-roles
  title: ゲームを AI と作るなら、役割ごとにエージェントを分ける
  date: '2026-12-29'
---




















# Multi Agent Workflow

---

## 2026-12-29

### ゲームを AI と作るなら、役割ごとにエージェントを分ける

個人開発の和風モンスター育成RPG「テイマーズライフ」をClaude Codeと共に作り、App Storeの有料RPGランキング24位に入った事例から、役割ごとにエージェントを分けるコツを紹介する記事。名付け担当・アートディレクター・サウンドディレクター・ライターなどをサブエージェントとして定義し、作る役と見る役を分けること、点検のタイミングを進行役への指示に明記することを推奨している。「あなたは優秀なエンジニアです」という一文は不要だが、すべきこと・判断基準・担当範囲を書く役割定義には今も価値があると主張し、~/.claude/agents/ にMarkdownで置く具体的な書き方も示している。

- **ソース**: [Zenn claude](https://zenn.dev/tanashun/articles/ai-game-dev-agent-roles)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, 新機能

---

## 2026-12-28

### 単一規約で両ツールを駆動：AGENTS.md・Skills・MCP 共通化アーキテクチャ

Claude Code と Google Antigravity (AGY) を併用するチーム向けに、単一情報源（SSOT）で設定を共通化するアーキテクチャを解説した Zenn の実践記事。業務ロジックは共有コアに集約し、プロトコル差分のみ薄いアダプターで吸収する「Core Once, Thin Adapters Everywhere」を原則とする。AGENTS.md を正本として CLAUDE.md は @ 記法で参照する薄いファイルにし、SKILL.md は段階的開示に対応した共通規約で両ツールに使い回す。Hooks は guard_core.py に --protocol オプションを持たせて両プロトコルに対応し、MCP はマスキング済みテンプレートで管理して、30 行の CI スクリプトで設定のドリフトを検知する。

- **ソース**: [Zenn mcp](https://zenn.dev/hippo0913/articles/dual-agent-ssot-agents-md-skills-mcp-architecture)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, setup

---

## 2026-12-27

### Claude Codeのサブエージェント、「見る役」には直す道具を渡さない(1つは指示で止めている)

Claude Codeのサブエージェントのうち、見直しを担当する「見る役」には、Write・Editなどファイルを直す道具を渡さず、報告だけをさせる運用を紹介した記事。12の担当のうち見る役は3つで、2つは道具で止め、release-checkerだけはBashを持つため指示で書き換えを止めている。配布用ZIP作成時にPDF書き出しの完了前にZIPを作ってしまった不具合を、見る役が重大な指摘として検出した実例が挙がっている。直すかどうかはメインのClaudeか本人が決めることで、ファクトチェックが推測で内容を書き換えるリスクも避けられるとしている。

- **ソース**: [Zenn claudecode](https://zenn.dev/week10labo/articles/4743a0a349efde)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, setup

---

## 2026-12-24

### Claude Code でスクラムを参考にした開発チームを作ってみた

Claude Code でスクラムを参考に、司令塔（Opus）、実装担当・デザイナー（Sonnet）をそれぞれ別セッションに分けた個人開発チームの構成を紹介する記事。タイムボックスやデイリースクラムは省き、着手条件・完了条件（テスト先行、全テスト通過、判断レポート提出）と振り返りによるワークフロー改善だけを残している。リポジトリ直下と ios/・android/ で起動場所を変え、CLAUDE.md の階層読み込みでコンテキストを分離する点や、司令塔が差分を受け入れ条件と照合してレビューし、レポートに追記する運用が具体的に説明されている。実装担当はスプリントごとに新セッションとし、学びはルールやスキル、CLAUDE.md に蓄積する。

- **ソース**: [Zenn claude](https://zenn.dev/kamomekun/articles/3011fa4f0cfad6)
- **重要度**: 5/10
- **タグ**: claude-code, opus, sonnet

---

## 2026-12-20

### Claude Code の /fork と /subtask の違いと使い分け — 会話の複製とサブタスク切り出しを所要時間で比べる

Claude Code の /fork（今の会話を丸ごと複製して引き継ぐ）と /subtask（文脈なしで新しいサブエージェントに作業を切り出す）の違いと使い分けを、実運用の経験から整理した記事。判断基準は「他人に頼むとき説明に5分以上かかるか」で、かかるなら /fork、かからないなら /subtask とする。レビューは先入観のない /subtask に任せるのがよいとし、/fork は見立てまで複製されるので同意に偏りやすいと指摘している。無人ジョブ用ラッパー claude_run の実装例（毎回新しい --session-id、--no-session-persistence、events.jsonl での所要時間計測）や、1回の呼び出しに約41,000トークンの固定費がある点、PIPESTATUS や --bare の落とし穴も紹介している。なおコマンド名や挙動はバージョンで変わるため /help での確認が必要と注記されている。

- **ソース**: [Qiita claudecode](https://qiita.com/joinclass/items/7e1f18970b14205f8134)
- **重要度**: 5/10
- **タグ**: claude-code, performance, setup

---

## 2026-12-15

### 道具の無い AI に「試走する」と3週約束させていた。Claude Code の3体は自分で捨てた（MAGI Games 開発記 #15）

Claude Code を自動実行する「司令」と、性格の違う AI 3体が毎日討論してミニゲームを公開する MAGI Games の第11週（12/7〜12/13）の開発記。3体は道具が無いのに「案を出す前に試走する」と3週続けて約束しており、議事録に「試走」が多い日で18回も出ていた。そこで依頼文に「試走・走らせた・点の幅を数えた」の語を禁止する数行を足し、代わりに「考えずに点を取れる手を1つと、それが最善にならない理由」を100字以内で書く欄を追加した。語は翌日に0回になり、日曜の反省会では3体自身が約束を捨て、7本のゲームも初めて全て別の形になった。口頭の注意より毎朝読む依頼文の変更が効いた、という知見が得られている。

- **ソース**: [Zenn claude](https://zenn.dev/mappy55/articles/magi-games-devlog-15)
- **重要度**: 4/10
- **タグ**: claude-code, prompt

---

## 2026-12-14

### Opus と Fable の使い分けは「型を直せば済むか」の1問で決める

Claude Code で AI 組織「村雨」を運用する筆者が、Opus 5.5 と Fable（5.1/5.2）の使い分けを、箇所ごとに「型（決まった手順・決まりの文・ひな形）を直せば済むか」と1問だけ問い、済まない所を Fable に渡すという基準で整理した記録。Fable は「測り方そのものを疑う」といった発想面で優れる一方、その判定は別セッションの Opus 監査役が点検しており、11/6 の判定では重大0・中5・軽微4、最大の案出し5本でも5本とも指摘が出た。11/10 には1位の仮説の土台が強すぎると指摘された例もあり、Fable の発想を Opus の監査で補う二段運用の実例として参考になる。

- **ソース**: [Zenn claude](https://zenn.dev/maura/articles/f63d534cf0d56a)
- **重要度**: 5/10
- **タグ**: claude-code, opus, prompt

---

## 2026-12-13

### Claude・GPT・GeminiにUI案を競わせたら、優勝案の目玉機能を4時間半後に消した

無料の3Dデッサン人形「KamaeteJP」の画面刷新にあたり、Claude・GPT・Geminiの3つのAIに同じ企画書から計9案のUIを出させ、AI同士の投票でベース案を決めた事例の紹介。優勝したのはClaudeの「指示・履歴列型」で、コンペでは後発AIが先行案を見ないよう成果物をパスワード付きZIPで退避するなどの工夫をしている。しかし優勝案の目玉だった履歴一覧は、「戻るより進めるユーザーが多い」との判断と画面スペース節約のため、投票の約4時間半後に削除された。その空き領域はポーズ選びに回し、クロックポジションや配色の見直しも行っている。

- **ソース**: [Zenn claudecode](https://zenn.dev/kazeharumichi/articles/78efc2bbd2153e)
- **重要度**: 4/10
- **タグ**: claude-code, prompt, 新機能

---

## 2026-12-10

### 並列実行しているエージェントの管理がしんどいので、AIに任せる

Claude Codeのセッションを6つ以上並列で動かすと、承認待ちの仕事が溜まり人間がボトルネックになる問題に対する工夫をまとめた記事。リーン開発の「7つの無駄」（タスク切り替え・作りかけの仕事）に当てはめて原因を分析し、自分で管理していることと戻るたびに背景を思い出す手間を挙げている。対策として、全セッションを管理する「窓口」セッションを1つ立てて子セッションを起動させる構成にし、タスクはObsidianで管理する。進捗はmodsで画面右側にパネル表示し、子セッションの報告は「合格」「自分にしか決められない確認」「止まった」の3種類に絞って、「裏方」エージェントに受けさせる。

- **ソース**: [Qiita claudecode](https://qiita.com/Gaakuu/items/f36e5e8ffc4eb92bf348)
- **重要度**: 5/10
- **タグ**: claude-code, 新機能, mcp

---

## 2026-12-09

### ClaudeサブエージェントとCodexの「合議」で進めるAI開発 ～レビュー役から対等な相手へ、実機付き開発での運用記録～

Claude のメインエージェントを司令塔とし、サブエージェントと Codex（読み取り専用）が独立した案を出し合ってから突き合わせる「合議」方式による AI 開発の運用記録。単独運用では設計ミスのまま局所修正を繰り返し、Codex をレビュー役にすると Claude の案に引きずられ、検査の終わりが決まらない弱点があったため、実装前に独立案を比較する方式へ移行した。合議はフェーズ単位で行い、仕様・構造・アルゴリズム・インターフェース・テスト設計など後戻りコストが高い場面に限定する。外部サービスへ送るデータは最小限にし、機密情報は含めず、ユーザーの承認を得る運用も紹介している。

- **ソース**: [Zenn claude](https://zenn.dev/kinotex/articles/867a569d1c13a1)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, setup

---

## 2026-11-20

### AIが書いたコード、レビューで一番困るのは「誰が自分を待っているか分からない」こと

Claude Code、Codex、Cursor、Geminiの4つのAIコーディングツールを並走させる実践者が、コードレビューで最も困る課題を共有。AI生成コードの品質ではなく「どのツールが承認待ちか分からない」という運用課題に焦点を当て、小さい変更から処理する、実行中は見ない、定型確認は即通すという3つの工夫を紹介。複数AIツール並走時の注意管理の重要性を説く。

- **ソース**: [Qiita claudecode](https://qiita.com/BoxBox_JP/items/9e42fb2aeb52f82316d6)
- **重要度**: 6/10
- **タグ**: claude-code, cursor, cowork

---

## 2026-10-17

### OpenClawで9体のAIエージェント経営OSを構築した実践記録｜設定とSES市場分析への活用法

Claude Codeのサブエージェント機能とcron/PM2を組み合わせた「OpenClaw」という経営OS構築の実践記録。9体のAIエージェント（市場分析、契約レビュー、セキュリティ監視など）を役割別に定義し、日次バッチで業務の監視・判断・レポーティングを自動化。SES市場分析やフリーランス案件探索への活用法、本番レーンと検証レーンの分離設計など実務的なノウハウを公開。

- **ソース**: [Qiita claudecode](https://qiita.com/sescore/items/cf57317fffda0ceb88af)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, prompt

---

## 2026-09-17

### OpenClawで9体のAIエージェント経営OSを作った話｜Claude Code実践ログ

Claude Codeのエージェント基盤「OpenClaw」を使い、CEO・CFO・CTO・COO・CMOなど9体のAIエージェントを役割分担させて経営OSを構築した実践記録。Skillとして役割を定義し、スラッシュコマンドで呼び出せる設計や、cronによる無人実行を実現。一人法人・小規模チームが「経営会議」を開ける状態を作り出した事例で、APIコスト管理や対外発信の承認フロー、死活監視など運用上の注意点も共有。

- **ソース**: [Qiita claude](https://qiita.com/sescore/items/85da19e77bdad85bbdc4)
- **重要度**: 7/10
- **タグ**: claude-code, mcp, cowork

---

## 2026-08-29

### freee公開完了。3体のAI（Gemini・Claude・ローカルAI）に分担させて課金システムを作った話

freee APIを使った督促ツールの課金システム構築において、Gemini・Claude・ローカルAIの3体をMCPで連携させたマルチエージェント体制を採用。本番環境を壊さないよう独立した決済モジュールを外付けで構築し、Human-in-the-loopを挟むことで作業の脱線を防止。景品表示法の二重価格表示リスクや特定商取引法の開示請求対応、Pythonのタイムゾーン処理など、実践的な学びを得た。

- **ソース**: [Zenn claude](https://zenn.dev/hachihou_system/articles/multi-agent-billing-design)
- **重要度**: 6/10
- **タグ**: mcp, cowork, prompt

---

## 2026-08-19

### ループエンジニアリングじゃない。デイリーノート1枚で回すAIエージェント運用

AIエージェント2つ（Claude CodeとAntigravity CLI）を同一環境で併用する運用設計を紹介。自律ループやcronを使わず、デイリーノート1枚と「人格層の判断が必要か否か」という基準でタスクを振り分ける実例。人格は装飾ではなく、蓄積した思想との整合性チェックや摂動機能のために必要と説明。

- **ソース**: [Zenn claude](https://zenn.dev/motimotinotch/articles/f24c65c8f38885)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, prompt

---

## 2026-07-19

### ソフトウェア開発のAIエージェントを作る(1)

Claudeを用いて複数のAIエージェントが役割分担してソフトウェア開発を行うシステムの実装例。PM、アーキテクト、開発者、QAの4つのエージェントをPythonで制御し、要件定義からコーディング、テストまでの全工程を自動化。各エージェントは共通基底クラスを継承し、システムプロンプトで役割を定義。QAで検出されたバグは最大3回まで開発者に差し戻される仕組みを実装した。

- **ソース**: [Zenn claude](https://zenn.dev/drbobt1122/articles/blog26072001)
- **重要度**: 6/10
- **タグ**: claude-api, prompt, cowork

---

## 2026-06-22

### 3つのAIエージェントを連携させて全自動開発パイプラインを構築するアーキテクチャ【Claude / Codex / AGY】

Claude Code、Codex CLI、Antigravity CLIの3つのAIエージェントを連携させた「Agent Triad」アーキテクチャの解説。NotebookLM + Headroomによるコンテキスト管理、YOLOモードでの完全自動承認、エビデンスベースのルール管理により、ハルシネーションやAI Slopを防ぎつつ全自動開発パイプラインを実現する手法を紹介。

- **ソース**: [Zenn claude](https://zenn.dev/cutlet_of_pork/articles/three-agent-orchestration)
- **重要度**: 7/10
- **タグ**: claude-code, cowork, prompt

---

## 2026-05-03

### Claude Codeでキャリア戦略レポートの作り方を自動化した話

Claude Codeで複数のエージェントを並列動作させ、個人向けキャリア戦略レポートを自動生成した事例。調査エージェントと批判専用の検証エージェントを分離し、楽観バイアスを補正する設計が特徴。市場分析、スキルギャップ、キャリアシナリオ（楽観・現実・保守）、学習ロードマップ、リスク分析を含む長文レポートを出力し、意思決定に使える実用的な成果物を作成した。

- **ソース**: [Zenn claude](https://zenn.dev/taroh_7/articles/2026-04-18-ai-career-strategy-multiagent)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-04-29

### Claude / Codex / Cursor を「中立層」で束ねる：AI-AGENT.md 設計と adapter pattern

複数のAIコーディングエージェント（Claude Code、Codex CLI、Cursor）を併用する際に、共通ルールの重複管理問題をAdapter Patternで解決する設計手法を解説。中立層のAI-AGENT.mdを正本とし、各ランタイム固有の差分だけを個別ファイルに記述することで、DRY原則を保ちながらルールの一元管理を実現。Hexagonal Architectureの発想をAIエージェント運用に適用した実践的アプローチ。

- **ソース**: [Qiita claudecode](https://qiita.com/Tadashi_Kudo/items/ce29e76f94d3a0b64dac)
- **重要度**: 7/10
- **タグ**: claude-code, cursor, cowork

---

## 2026-03-29

### Anthropic shares how to make Claude code better with a harness

Anthropic が Claude のコード生成品質を向上させる「ハーネス設計」手法を公式ブログで公開。長時間作業時の「コンテキスト不安」と「自己評価バイアス」を解決するため、GAN にヒントを得た複数エージェント構成（Generator・Evaluator・Planner）を提案。フロントエンド開発では4つの評価基準で5-15回の改訂を行い、フルスタック開発では3エージェント構成を採用することで、単独実行時と比較して大幅に高品質で美しいコードが生成される。将来的により強力なモデル（Opus 4.6など）では不要なハーネス要素を削減すべきとも示唆。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1s6jouf/anthropic_shares_how_to_make_claude_code_better)
- **重要度**: 8/10
- **タグ**: claude-code, prompt, 新機能

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-29 | 自動生成 |
