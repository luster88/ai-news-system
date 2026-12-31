---
title: Cost Optimization
category: guides
subcategory: cost-optimization
tags:
- claude-api
- claude-code
- cowork
- cursor
- haiku
- mcp
- opus
- performance
- pricing
- prompt
- setup
- sonnet
date: '2026-04-03'
updated: '2026-12-31'
sources:
- url: https://zenn.dev/heki1224/articles/b849cc85a330aa
  title: Claude Codeで”トークン破産”しないためのコスト最適化とコンテキスト防衛術
  date: '2026-04-03'
- url: https://zenn.dev/xujfcn/articles/claude-api-cheap-guide-2026
  title: 【2026年】Claude APIを最安で使う方法：サブスク不要で40%以上節約
  date: '2026-04-15'
- url: https://qiita.com/moha0918_/items/b004c2f6070ee1c34d85
  title: Claude Codeのコスト最適化、/costだけで終わる話じゃない。Opus 4.7時代の完全チートシート
  date: '2026-04-16'
- url: https://zenn.dev/ruralwritter/articles/b5e90a4883308e
  title: なぜClaude Codeは「トークンを食いまくる」のか、そしてそれを止める6つの習慣
  date: '2026-04-24'
- url: https://qiita.com/lumichy/items/a920ad8960a517182e88
  title: 1日4000万トークン無料!? AIエージェントの「トークン破産」を防ぐ最強LLMプロバイダー比較
  date: '2026-04-28'
- url: https://qiita.com/tkysi-mi/items/c1d58233a8a7ab8a0959
  title: 「AI に書かせる」から「AI に仕事を振る」へ — Claude Code Status line で Cost per Task を可視化する
  date: '2026-04-30'
- url: https://www.reddit.com/r/ClaudeAI/comments/1t1o43w/i_gave_claude_code_a_002call_coworker_and_stopped
  title: I gave Claude Code a $0.02/call coworker and stopped hitting Pro limits —
    here's the full setup
  date: '2026-05-02'
- url: https://zenn.dev/t_tokunaga/articles/2026-05-01-ai-model-stack-cost-breakdown-2026-04
  title: 個人開発のAI API利用構成と2026年4月の課金額を公開する（サブスク＋API連携）
  date: '2026-06-04'
- url: https://qiita.com/kenji_harada/items/55eaca31d23525b6d03f
  title: Claude Code の請求書に震えた話と、コストを半分にした実践メモ
  date: '2026-06-25'
- url: https://the-decoder.com/anthropics-fix-for-fable-5s-high-cost-is-turning-it-into-a-manager-that-delegates-to-sonnet-5
  title: Anthropic's fix for Fable 5's high cost is turning it into a manager that
    delegates to Sonnet 5
  date: '2026-07-08'
- url: https://qiita.com/Akizonga/items/71828a77980b42f6a5b5
  title: 【ドケチ開発】Claude Codeのトークン消費を85%削る規律と「token-scrooge」
  date: '2026-07-09'
- url: https://ai-heartland.com/explain/fable-5-advisor-pattern
  title: Claude Fable 5のアドバイザーパターン入門｜Sonnet 5実行役が要所だけ相談しトークン代を抑える
  date: '2026-07-09'
- url: https://qiita.com/dceoy/items/e94fbb4abbdbfeb84cbd
  title: Codex CLI で Claude Code の OpusPlan / Advisor パターンを再現する
  date: '2026-08-19'
- url: https://qiita.com/locallab/items/6ec161138560101296d9
  title: Claude Code + OpenRouter Free モデルで実現する「ゼロ円 AI 開発補助」——3 つの活用パターンと注意点
  date: '2026-08-21'
- url: https://zenn.dev/pepabo/articles/claude-ollama-hybrid-review-usage
  title: Claudeのrate limitをOllama併用でかわし、コストは自作コマンドで見えるようにした
  date: '2026-09-08'
- url: https://qiita.com/locallab/items/7fff1666d533f9e926c6
  title: Claude Code + OpenRouter 無料モデルで AI コーディング支援コストを月 0 円にする 5 つの設定
  date: '2026-09-22'
- url: https://zenn.dev/joinclass/articles/claude-code-oct-2026-release-adoption
  title: Claude Code 10月リリースを導入判断で読む：Haiku 5.5・effort指定・hooksのonFailureをどう入れるか
  date: '2026-10-22'
- url: https://qiita.com/hooosberg/items/d9c77e58ec3ae5f8ade1
  title: 【個人開発】月150ドルのAI課金沼から脱出した僕が、月20ドルで最強の生産性を手に入れた「90/10ルール」
  date: '2026-10-24'
- url: https://qiita.com/araom/items/3d026f2df58c7328aa74
  title: ランチ明けの「続きやって」が一番高い。Claude Code のキャッシュは 1 時間で切れる
  date: '2026-10-25'
- url: https://zenn.dev/wataru823/articles/747e24518d22d9
  title: OpenCode Go × dshで月$10 — Opus 5.5で計画し、DeepSeek V4.1 Flashに大量実行させる
  date: '2026-11-06'
- url: https://zenn.dev/imochuhai/articles/0ccc6b91d1c0d5
  title: Claude Code の長い会話を --resume すると、1時間の前と後で費用が約10倍ちがった
  date: '2026-12-22'
- url: https://qiita.com/hasegawa--2025/items/77f1d5d234259ed4c706
  title: Amazon Bedrock の Claude を Web サービスに組み込んで、費用の上限を「1 回・利用者・組織・環境・アカウント」の 5 段で掛けた
  date: '2026-12-26'
- url: https://zenn.dev/cnych/articles/de69c6e202fa82
  title: Claude Code・CursorのMCPエージェントがAI動画API予算を溶かすのを防ぐ実践ガイド【上限ガードレール設計】
  date: '2026-12-31'
---






















# Cost Optimization

---

## 2026-12-31

### Claude Code・CursorのMCPエージェントがAI動画API予算を溶かすのを防ぐ実践ガイド【上限ガードレール設計】

Claude Code・Cursor・Claude Desktop などのMCPエージェントがAI動画生成APIの予算を使い切らないよう、多層防御で上限を設ける実践ガイド。第1層はRemote MCP（APIPod）の estimate_cost と get_balance による事前見積もり、第2層は apipod CLI の --max-cost で上限を機械的に強制する方式。見積もりが $1.50 を超えるか、非対話環境で --max-cost が未指定なら、課金前に終了コード6で中断する。CLAUDE.md や .cursor/rules に貼る6行のガードレール例も紹介している。プロンプト規律だけに頼らず、クライアント側の実行前承認も組み合わせる設計思想を示している。

- **ソース**: [Zenn mcp](https://zenn.dev/cnych/articles/de69c6e202fa82)
- **重要度**: 5/10
- **タグ**: claude-code, mcp, cursor

---

## 2026-12-26

### Amazon Bedrock の Claude を Web サービスに組み込んで、費用の上限を「1 回・利用者・組織・環境・アカウント」の 5 段で掛けた

Amazon Bedrock 経由で Claude を Web サービスに組み込んだ実装例として、費用の上限を「1回・利用者・組織・環境・アカウント」の5段で掛ける設計を紹介する記事。maxTokens を型で必須にして機能ごとに値を決め、入力はトークン数を見積もって上限超過時は 422 で断る。利用者単位では Redis の INCR と Lua で分・時・日の3つの窓を同時に数え、Redis に届かない場合は 503 で断る。組織単位の月次上限は Haiku 4.5 基準の QuotaUnits（ブランド型）に換算し、Sonnet の単価差やキャッシュの重みも反映する。画像生成は事前予約と精算、利用ログと Redis の夜間突合でずれを検知する。

- **ソース**: [Qiita claude](https://qiita.com/hasegawa--2025/items/77f1d5d234259ed4c706)
- **重要度**: 5/10
- **タグ**: claude-api, haiku, pricing

---

## 2026-12-22

### Claude Code の長い会話を --resume すると、1時間の前と後で費用が約10倍ちがった

Claude Code で約14万トークンの長い会話を --resume すると、10分後は約0.058ドル、70分後は約0.567ドルと約10倍の差が出た測定記録。差の原因は prompt cache から読めたか、TTL（この環境では1時間）切れで書き直しになったかによる。--resume 時の total_cost_usd は会話開始からの累計である点にも注意が必要。最後の動きから55分以内なら元の会話に戻し、長い会話で時間が過ぎていれば引き継ぎ書を作って新規セッションを始める、という運用基準を紹介している。

- **ソース**: [Zenn claude](https://zenn.dev/imochuhai/articles/0ccc6b91d1c0d5)
- **重要度**: 6/10
- **タグ**: claude-code, performance, pricing

---

## 2026-11-06

### OpenCode Go × dshで月$10 — Opus 5.5で計画し、DeepSeek V4.1 Flashに大量実行させる

Opus 5.5で計画を立て、OpenCode Go（月$10）のDeepSeek V4.1 FlashをDeepSeek Harness（dsh）経由で実行部隊として活用するコスト最適化戦略を解説。高価なモデルは判断が必要な部分のみに使い、大量の実装・調査・テストは安価なモデルに任せる。FrontierCS 2ベンチマークではOpus 5.5が優位だが、API費用は約187倍の差があるため、タスクの性質に応じてモデルを使い分けることで月$10のサブスクで効率的な開発が可能になる。

- **ソース**: [Zenn claude](https://zenn.dev/wataru823/articles/747e24518d22d9)
- **重要度**: 6/10
- **タグ**: opus, pricing, cowork

---

## 2026-10-25

### ランチ明けの「続きやって」が一番高い。Claude Code のキャッシュは 1 時間で切れる

Claude Codeのプロンプトキャッシュは1時間で切れ、再開時の書き込みコストが通常の150倍に跳ね上がる。25日間の実測データで、1時間以上空けた再開が全書き込みコストの半分以上（227 USD）を占めることが判明。対策として、作業状況をファイルに残して新セッションで引き継ぐ「steeringスキル」の活用が有効。キャッシュTTLは定額プランで1時間、API利用時は5分で、promptCacheTtlで設定変更可能。

- **ソース**: [Qiita claudecode](https://qiita.com/araom/items/3d026f2df58c7328aa74)
- **重要度**: 7/10
- **タグ**: claude-code, performance, prompt

---

## 2026-10-24

### 【個人開発】月150ドルのAI課金沼から脱出した僕が、月20ドルで最強の生産性を手に入れた「90/10ルール」

個人開発者が月150ドルのAIサブスク費用を月20ドルに削減した実践記事。「90/10ルール」として、難易度の高い10%の作業にはGoogle AI Pro（Claude 3.5 Sonnet/Opus含む）を使い、残り90%のルーチン作業は無料ツール（WorkBuddy、Ollama、Qwen2.5-Coder）で対応する方法を紹介。キャッシュフロー重視の個人開発者向けコスト最適化戦略。

- **ソース**: [Qiita claude](https://qiita.com/hooosberg/items/d9c77e58ec3ae5f8ade1)
- **重要度**: 6/10
- **タグ**: pricing, sonnet, opus

---

## 2026-10-22

### Claude Code 10月リリースを導入判断で読む：Haiku 5.5・effort指定・hooksのonFailureをどう入れるか

合同会社ジョインクラスによる、Claude Code 10月リリースの導入判断基準を実運用の観点から解説。Haiku 5.5への移行、effort指定、実測コストトラッキングの重要性を、無人実行環境での実測データをもとに説明。「話題の機能」と「自社で効く機能」は別物という教訓と、モデル変更前の1週間実測の重要性を強調。

- **ソース**: [Zenn claude](https://zenn.dev/joinclass/articles/claude-code-oct-2026-release-adoption)
- **重要度**: 7/10
- **タグ**: claude-code, haiku

---

## 2026-09-22

### Claude Code + OpenRouter 無料モデルで AI コーディング支援コストを月 0 円にする 5 つの設定

Claude CodeをOpenRouter経由の無料モデルで利用し、月額コストを0円にする設定方法を解説。ANTHROPIC_BASE_URLの差し替えとモデル指定の明示化、CLAUDE.mdでのコンテキスト節約、モデルの使い分け戦略、有料モデルへのフォールバック設定など5つの具体的な手法を紹介。OpenRouterの:freeサフィックス付きモデルを活用することで、個人開発レベルでは月額$0での運用が可能になるが、レート制限やコンテキスト制限があるため使い分けが重要。

- **ソース**: [Qiita claude](https://qiita.com/locallab/items/7fff1666d533f9e926c6)
- **重要度**: 7/10
- **タグ**: claude-code, pricing, setup

---

## 2026-09-08

### Claudeのrate limitをOllama併用でかわし、コストは自作コマンドで見えるようにした

Claude CodeによるPRレビューでrate limit対策としてOllamaを併用するハイブリッド構成を導入。8観点のうち軽い4観点をOllama（qwen3.6:27b）にオフロードし、Claudeのトークン消費を約40%削減。ccusageとollama-usageの2つのコマンドで使用量を正確に集計し、コスト管理を可視化した実践的な事例。

- **ソース**: [Zenn claude](https://zenn.dev/pepabo/articles/claude-ollama-hybrid-review-usage)
- **重要度**: 7/10
- **タグ**: claude-code, cowork, performance

---

## 2026-08-21

### Claude Code + OpenRouter Free モデルで実現する「ゼロ円 AI 開発補助」——3 つの活用パターンと注意点

OpenRouterの無料モデル(:free)とClaude Codeを組み合わせて、コストゼロでAI開発補助を実現する方法を解説。コミットメッセージ生成、コードレビュー、ドキュメント翻訳など3つの活用パターンを紹介し、レートリミット・品質・ライセンスの注意点も明記。プレミアムモデルとの使い分けにより構造的なコスト削減が可能。

- **ソース**: [Qiita claude](https://qiita.com/locallab/items/6ec161138560101296d9)
- **重要度**: 6/10
- **タグ**: claude-code, pricing, cowork

---

## 2026-08-19

### Codex CLI で Claude Code の OpusPlan / Advisor パターンを再現する

Codex CLIでClaude CodeのOpusPlan/Advisorパターンを再現する手法を紹介。GPT-5.6 Lunaの高いコスト効率を活用しつつ、必要な場面でGPT-5.6 Solを呼び出すsubagents構成により、Claude CodeのOpus planner→Sonnet executor→Opus advisorに相当する仕組みを実装。計画と判断を上位モデルに委譲するコスト効率的なアプローチ。

- **ソース**: [Qiita claudecode](https://qiita.com/dceoy/items/e94fbb4abbdbfeb84cbd)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, pricing

---

## 2026-07-09

### 【ドケチ開発】Claude Codeのトークン消費を85%削る規律と「token-scrooge」

Claude Codeのトークン消費を85%削減した実践的なコスト最適化手法を解説。CLAUDE.mdを17.8KBから2.7KBに圧縮し、プラグインの重複排除、英語化、スキル機能の活用、安価なモデルへのルーティングなどの技法を体系化。これらの知見をOSSプラグイン「token-scrooge」として公開している。

- **ソース**: [Qiita claude](https://qiita.com/Akizonga/items/71828a77980b42f6a5b5)
- **重要度**: 7/10
- **タグ**: claude-code, performance, prompt

---

### Claude Fable 5のアドバイザーパターン入門｜Sonnet 5実行役が要所だけ相談しトークン代を抑える

Anthropic公式アカウント @ClaudeDevs が2026年7月7日に示した「アドバイザーパターン」の解説記事。実行役（Sonnet 5）が作業を回し、要所だけ相談役（Fable 5）に助言を求める役割分担により、品質を保ちつつトークンコストを抑える設計手法。公式の「Advisorツール」として製品化されており、物量が多く難所が時々混じる長時間タスクに有効。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/fable-5-advisor-pattern)
- **重要度**: 7/10
- **タグ**: sonnet, prompt, performance

---

## 2026-07-08

### Anthropic's fix for Fable 5's high cost is turning it into a manager that delegates to Sonnet 5

Anthropicは、高コストなClaude Fable 5（※おそらくOpus 3.5の誤記）の利用コスト削減策として、Fable 5をプランナーとして使用しSonnet 5に実行を委譲する2つのパターンを提案。「Advisor」パターンではSonnet 5が主実行者となりFable 5を必要時のみ呼び出し、コストを63%に削減しながら92%の性能を維持。「Planner」パターンではFable 5がタスクを計画しSonnet 5ワーカーに委譲、コスト46%で性能96%を達成。中国製オープンソースモデルやGPT-5.6 Solの価格競争圧力が背景にある。

- **ソース**: [The Decoder Claude](https://the-decoder.com/anthropics-fix-for-fable-5s-high-cost-is-turning-it-into-a-manager-that-delegates-to-sonnet-5)
- **重要度**: 7/10
- **タグ**: opus, sonnet, pricing

---

## 2026-06-25

### Claude Code の請求書に震えた話と、コストを半分にした実践メモ

Claude Code の API 従量課金が想定外に高額になった経験から、実践的なコスト削減手法を紹介。モデルの使い分け（Sonnet→Haiku）、/clear による会話リセット、.claudeignore でのファイル除外、サブエージェント活用、CLAUDE.md での前提共有などにより、API 実費をほぼゼロに削減。Max プランの 5 時間枠は固定時刻リセットではなく最終リクエスト起点である点も解説。

- **ソース**: [Qiita claudecode](https://qiita.com/kenji_harada/items/55eaca31d23525b6d03f)
- **重要度**: 7/10
- **タグ**: claude-code, pricing, performance

---

## 2026-06-04

### 個人開発のAI API利用構成と2026年4月の課金額を公開する（サブスク＋API連携）

個人開発者がClaude ProとChatGPT Plusの月額サブスクを中心に運用し、API利用を最小限に抑えることで、2026年4月のAPI課金を前月比約$422削減し$4.48に抑えた事例。大学プロジェクトでもサブスク中心の運用で十分対応可能であることを実証。ハイブリッド構成による効果的なコスト管理手法を紹介。

- **ソース**: [Zenn claude](https://zenn.dev/t_tokunaga/articles/2026-05-01-ai-model-stack-cost-breakdown-2026-04)
- **重要度**: 6/10
- **タグ**: pricing, claude-api, cowork

---

## 2026-05-02

### I gave Claude Code a $0.02/call coworker and stopped hitting Pro limits — here's the full setup

Claude Code の Pro プラン利用制限を回避するため、安価な AI モデル（Kimi K2.5）と連携する仕組みを構築した事例。CLI スクリプト経由で大量ファイル読み込みやボイラープレート生成を安価なモデルに委譲し、Claude は Bash ツールで呼び出す。3週間の運用で週次制限に到達せず、Kimi の総コストは$0.38、ドキュメント更新のトークン消費を5000→200に削減した。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1t1o43w/i_gave_claude_code_a_002call_coworker_and_stopped)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, pricing

---

## 2026-04-30

### 「AI に書かせる」から「AI に仕事を振る」へ — Claude Code Status line で Cost per Task を可視化する

AIの能力が飽和した時代に、Cost per Task（タスク当たりコスト）が差別化要因となっている。モデル選択で5倍、Skillやsubagent活用で10倍のコスト差が生まれる。Claude Code の Status line を使った可視化が、コスト最適化の第一歩として推奨される。記事ではSkill化、Custom subagent、Hook、settings.json による具体的な改善手法も紹介している。

- **ソース**: [Qiita claudecode](https://qiita.com/tkysi-mi/items/c1d58233a8a7ab8a0959)
- **重要度**: 7/10
- **タグ**: claude-code, performance, prompt

---

## 2026-04-28

### 1日4000万トークン無料!? AIエージェントの「トークン破産」を防ぐ最強LLMプロバイダー比較

自律型AIエージェント（Claude Code、OpenHands等）の大量トークン消費問題に対し、中国系プラットフォーム（Tencent Cloudで1日4000万トークン無料、Alibaba Cloud等）や Google AI Studio、OpenRouter などの格安・無料LLMプロバイダーを比較。タスク別にプロバイダーを使い分けるコスト最適化手法を解説している。

- **ソース**: [Qiita claude](https://qiita.com/lumichy/items/a920ad8960a517182e88)
- **重要度**: 7/10
- **タグ**: claude-code, pricing, cowork

---

## 2026-04-24

### なぜClaude Codeは「トークンを食いまくる」のか、そしてそれを止める6つの習慣

Claude Codeは会話履歴を毎回全て再送信する仕組みのため、セッションが長くなるほどトークン消費が指数関数的に増加する。この記事では、タスクごとにターミナルを分ける、能動的な/compactコマンド使用、必要な部分のみ渡す、CLAUDE.md圧縮、.claudeignore活用、/costでの定期確認という6つの習慣を紹介し、追加ツールなしで1日数ドル、年間1000ドル以上のコスト削減を実現する方法を解説している。

- **ソース**: [Zenn claude](https://zenn.dev/ruralwritter/articles/b5e90a4883308e)
- **重要度**: 7/10
- **タグ**: claude-code, performance, pricing

---

## 2026-04-16

### Claude Codeのコスト最適化、/costだけで終わる話じゃない。Opus 4.7時代の完全チートシート

Opus 4.7のデフォルトeffort levelがxhighに変更され、トークン消費量が増加。/cost、/stats、statusline機能でのコスト監視、effort level調整（high/medium）、Skill/Subagent frontmatterでの個別最適化、opusplanによるハイブリッド実行、PreToolUse hookでのログフィルタリングなど、実践的なコスト削減テクニックを網羅的に解説。

- **ソース**: [Qiita claude](https://qiita.com/moha0918_/items/b004c2f6070ee1c34d85)
- **重要度**: 8/10
- **タグ**: opus, claude-code, performance

---

### Claude Codeのコスト最適化、/costだけで終わる話じゃない。Opus 4.7時代の完全チートシート

Opus 4.7からデフォルトのeffort levelがxhighに変更され、無意識にトークン消費が増加する問題への対処法を解説。/costと/effortコマンドの活用、Skill/Subagent単位でのeffort制御、opusplanモードによるコスト削減、PreToolUseフックでのログフィルタリングなど、実践的なコスト最適化手法を網羅的に紹介している。

- **ソース**: [Qiita claudecode](https://qiita.com/moha0918_/items/b004c2f6070ee1c34d85)
- **重要度**: 7/10
- **タグ**: claude-code, opus

---

## 2026-04-15

### 【2026年】Claude APIを最安で使う方法：サブスク不要で40%以上節約

Claude APIの料金を最大55%削減する5つの方法を解説。AIゲートウェイ（Crazyrouter等）の活用、プロンプトキャッシュによる90%削減、モデル選択の最適化、バッチAPIによる50%割引、出力トークンの制限など、サブスクなしで実践できる節約術を具体例とともに紹介している。月10万リクエストで40%以上のコスト削減が可能。

- **ソース**: [Zenn claude](https://zenn.dev/xujfcn/articles/claude-api-cheap-guide-2026)
- **重要度**: 7/10
- **タグ**: claude-api, pricing, performance

---

## 2026-04-03

### Claude Codeで”トークン破産”しないためのコスト最適化とコンテキスト防衛術

Claude Codeのトークン消費を最適化する実践ガイド。ステートレス設計により会話履歴が毎回再送信されるため、セッション後半で大量のトークンを消費する問題を解説。Prompt Cachingの仕組み（初回+25%、2回目以降1/10コスト）を活用し、ccusageツールでの利用状況確認、.claudeignoreによる不要ファイル除外、タスクの極小化などの具体的なコスト削減手法を紹介。

- **ソース**: [Zenn claude](https://zenn.dev/heki1224/articles/b849cc85a330aa)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, performance

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-03 | 自動生成 |
