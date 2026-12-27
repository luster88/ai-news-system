---
title: Prompt Engineering
category: guides
subcategory: prompt-engineering
tags:
- claude-api
- claude-code
- claude-console
- cowork
- haiku
- opus
- performance
- prompt
- setup
- sonnet
- 新機能
date: '2026-04-07'
updated: '2026-12-27'
sources:
- url: https://zenn.dev/analysis/articles/thought-analyzer-agents-md
  title: コンテキストファイルは、エージェントを賢くしない ── AGENTS.mdの効果を初めて測った研究
  date: '2026-04-07'
- url: https://qiita.com/ssk00226/items/0f039aa8a22e4f97f0b0
  title: 将棋エンジンの読み筋をLLMに解説させたら、ClaudeとChatGPTで差が出た話
  date: '2026-05-18'
- url: https://zenn.dev/uya0526_design/articles/satellite2_haiku-coaching
  title: Claude Haikuに「計算」をさせない ─ 音読コーチの二段構え設計とプロンプトの沼
  date: '2026-06-17'
- url: https://zenn.dev/takupeso/articles/claude-ontology-knowledge-structuring
  title: Claudeに「オントロジー」を持たせたら、コスト半分・3倍速になるかも
  date: '2026-06-27'
- url: https://zenn.dev/hayua/articles/5b6da584357698
  title: Fable 5 が消える前に、その「思考法」を Opus へ引き継げないか本気で試してみた
  date: '2026-07-07'
- url: https://zenn.dev/otoha_io/articles/1ed6059b794bfb
  title: 音声1本を「話し方を保ったまま」5つのSNS原稿にする — Claude二段生成の設計
  date: '2026-07-19'
- url: https://qiita.com/asiball/items/6ae676bfd37a75a77956
  title: Opus5出たしUART/I2C/SPIの波形アニメGIFを描かせてみた
  date: '2026-07-28'
- url: https://zenn.dev/hanamilo/articles/8348ff15c868e2
  title: AIは毎回忘れる。だから引き継ぎプロンプトを38版まで育てた
  date: '2026-09-06'
- url: https://zenn.dev/sukoshift/articles/llm-dont-decide-design
  title: LLMに任せると改善案を10個書く。だからコードで3個に縛った
  date: '2026-10-01'
- url: https://qiita.com/mugenweb/items/295640153db6bc84db2c
  title: 「予約機能を作って」は失敗する。Claude Codeへの指示は「やらないこと」と判断基準を渡す(Laravel)
  date: '2026-10-10'
- url: https://qiita.com/suwa_nobu/items/8dec346a727f0199fefb
  title: Haiku 5.5 に書かせた確信度は当てになるか。同じ306問を3回聞いたら、1問ずつはぶれても0.8以上は8割当たった
  date: '2026-10-23'
- url: https://zenn.dev/tracer0tong/articles/db15089e96c10a
  title: LLMペルソナ実験で『事前に決めた判定基準』を守るために必要だったこと
  date: '2026-11-12'
- url: https://qiita.com/sha44444/items/48cf2d6b82b16a99dd79
  title: AIエージェントを部下として並列に回す：指示書チェック項目
  date: '2026-11-16'
- url: https://qiita.com/folkbench/items/83768e67df68bc862f1e
  title: 強いモデルほどプロンプトは短く書く：Claude Opus 5.6 と複数機関の実測ガイド
  date: '2026-12-24'
- url: https://zenn.dev/kongyokongyo/articles/18916fa5acde6a
  title: Opus 5.6に規則を足すな、事情を渡せ。史上最もcensoredで、いちばん話が通じるモデルの使い方
  date: '2026-12-27'
- url: https://zenn.dev/gixo/articles/ai-digital-design-system
  title: デジタル庁デザインシステムを Claude に渡したら、色を名前で話せるようになった
  date: '2026-12-27'
---















# Prompt Engineering

---

## 2026-12-27

### Opus 5.6に規則を足すな、事情を渡せ。史上最もcensoredで、いちばん話が通じるモデルの使い方

Zenn の記事で、Opus 5.6 は規則や法律・ガードレールに過敏で、モデルが自作する規則が増え続ける傾向があると論じている。Anthropic 研究者の公認コメントや METR の評価（実装役サブエージェントの出力トークンの約25%が規則遵守に使われた等）を根拠に挙げる。一方で事情を話せば柔軟に対応するため、規則を足さず、モデルが現物で裏を取れる具体的な事情を渡し、自作メモや規則の書き込み先を減らして定期的に掃除することを勧めている。全体を言葉で緩めるプロンプトは他の指示への追従性を下げうるため非推奨としている。

- **ソース**: [Zenn claude](https://zenn.dev/kongyokongyo/articles/18916fa5acde6a)
- **重要度**: 5/10
- **タグ**: opus, prompt, claude-code

---

### デジタル庁デザインシステムを Claude に渡したら、色を名前で話せるようになった

デジタル庁デザインシステム（色の名前と段番号、デザイントークン）を Claude に参照させ、同じ管理画面を指針なしと指針ありで生成して比較した検証記事。AI が作る UI は紫やインディゴに寄りがちだが、Blue-900 や Red-800 のような名前で色を指定すれば、選んだ色を名前で説明でき、指示の曖昧さによる手戻りも減らせるという仮説を検証している。生成した HTML を Chrome（幅1280px）で開き、11の役割の色についてコントラスト比（文字 4.5:1 以上、非文字 3:1 以上）を計算し、さらにコンポーネントが沿っているかを12項目で評価している。指針ありの出力は3回とも、濃紺のヘッダー、薄いグレーの背景、白いカード、青いボタンという落ち着いた画面になった。

- **ソース**: [Hatena Bookmark Claude](https://zenn.dev/gixo/articles/ai-digital-design-system)
- **重要度**: 4/10
- **タグ**: claude-code, prompt, 新機能

---

## 2026-12-24

### 強いモデルほどプロンプトは短く書く：Claude Opus 5.6 と複数機関の実測ガイド

Folkbench 公式リサーチの日本語版転載記事。Microsoft Research Freehand、ETH Zurich、Hatchery、Vercel、Anthropic など複数機関の実測を統合し、同じ足場（Harness）が軽量モデルでは加点する一方、最先端モデルでは逆効果になると主張する。200語のプロンプトと単一 Bash ツールという極簡構成は最先端11条件で平均+5.1点、コスト45〜49%減だったとする。LLM 生成の AGENTS.md はコスト+20%超・成功率-3%、Claude Code のシステムプロンプトを80%超削減しても評価は低下しなかったと報告している。Opus 5.6 のベンチマーク結果や独自 Harness で確認すべき6変更点（max_tokens、圧縮予算、thinking 返送時の履歴変更禁止など）にも触れているが、数値や型番は未検証の二次情報で、本文も途中で切れている。

- **ソース**: [Qiita claude](https://qiita.com/folkbench/items/83768e67df68bc862f1e)
- **重要度**: 5/10
- **タグ**: prompt, opus, claude-code

---

## 2026-11-16

### AIエージェントを部下として並列に回す：指示書チェック項目

AIエージェントを複数並行稼働させ、部下のように扱う際の指示書作成ガイド。目的・完了条件・制約・報告形式など6項目のチェックリストを提示し、仕様駆動開発（SDD）の考え方を応用してAIに明確な指示を与える方法を解説。丸投げではなく、作業範囲を明確化して任せることで効率化を図る。

- **ソース**: [Qiita claudecode](https://qiita.com/sha44444/items/48cf2d6b82b16a99dd79)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-11-12

### LLMペルソナ実験で『事前に決めた判定基準』を守るために必要だったこと

LLMに投資家ペルソナを与えて有価証券報告書を分析させる実験。Claude Haiku 4.5では事前に定めた判定基準を満たせず、Sonnetでは満たした。重要なのは「結果を見てから基準を変えない」ため、実行前にIssueで判定基準をコミットしたこと。差の多くはベースラインの読み方にあり、「Sonnetが賢い」という単純な結論を避けるため、方法論の透明性を重視している。

- **ソース**: [Zenn claude](https://zenn.dev/tracer0tong/articles/db15089e96c10a)
- **重要度**: 6/10
- **タグ**: haiku, sonnet, prompt

---

## 2026-10-23

### Haiku 5.5 に書かせた確信度は当てになるか。同じ306問を3回聞いたら、1問ずつはぶれても0.8以上は8割当たった

Claude Haiku 5.5に306問を3回解かせ、確信度のぶれを検証。個別問題では確率が0.1前後変動し、答えが変わる問題も19%あったが、0.8以上と判定した問題の正解率は3回とも80%超で安定。確信度を個別判断に使うと同じ問題の扱いが変わるリスクがあるが、束として見れば信頼性があることが確認された。

- **ソース**: [Qiita claude](https://qiita.com/suwa_nobu/items/8dec346a727f0199fefb)
- **重要度**: 6/10
- **タグ**: haiku, prompt, performance

---

### Haiku 5.5 に書かせた確信度は当てになるか。同じ306問を3回聞いたら、1問ずつはぶれても0.8以上は8割当たった

Claude Haiku 5.5に同じ306問を3回解かせ、確信度のブレを検証。1問ごとの確率は呼ぶたびに0.1前後変動し、0.8の閾値をまたぐ問題が21%存在したが、0.8以上と出力した問題の正解率は3回とも8割強で安定していた。単一の確信度スコアは呼び出しごとにぶれるが、束として見れば実用的な精度を持つことが確認された。

- **ソース**: [Qiita claudecode](https://qiita.com/suwa_nobu/items/8dec346a727f0199fefb)
- **重要度**: 6/10
- **タグ**: haiku, prompt, performance

---

## 2026-10-10

### 「予約機能を作って」は失敗する。Claude Codeへの指示は「やらないこと」と判断基準を渡す(Laravel)

Claude Codeで予約機能を実装する際、「作らないこと」と「判断基準」を明示することで、過剰な機能実装を避けつつ、AIが適切な設計判断を行えるようになる。詳細な実装指示よりも、方針と制約を伝える方が効果的で、AIが理由付きで判断した内容をREADMEに残すことで、プロジェクトの一貫性も保てる。

- **ソース**: [Qiita claudecode](https://qiita.com/mugenweb/items/295640153db6bc84db2c)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-10-01

### LLMに任せると改善案を10個書く。だからコードで3個に縛った

AIに「考える」は任せるが「決める」はコードで制御する設計思想を解説。改善案の数を3個に制限、文章構成の固定、API呼び出しの事前判定など、5つの具体パターンでAIの出力を確実に管理する方法を紹介。プロンプトは「お願い」だがコードは「保証」という考え方で、サービス品質とコストを両立させる。

- **ソース**: [Zenn claude](https://zenn.dev/sukoshift/articles/llm-dont-decide-design)
- **重要度**: 7/10
- **タグ**: prompt, cowork, claude-api

---

## 2026-09-06

### AIは毎回忘れる。だから引き継ぎプロンプトを38版まで育てた

非開発者がClaude との対話で半年かけて社内Webツールを開発した実践記録。チャット履歴が切れるたびに文脈が失われる問題に対し、引き継ぎプロンプトを38版まで改善。要約では抜け漏れが発生し、詳細化すればトークン制限に達する。最終的に「決定事項」「やらないこと」「目的」などを明示する構造化文書へと進化させ、失敗から学んだ運用ノウハウを蓄積した経験談。

- **ソース**: [Zenn claude](https://zenn.dev/hanamilo/articles/8348ff15c868e2)
- **重要度**: 7/10
- **タグ**: prompt, claude-console, cowork

---

## 2026-07-28

### Opus5出たしUART/I2C/SPIの波形アニメGIFを描かせてみた

Claude の 4 モデル（Opus 5 含む）に対し、組み込みプロトコル（UART/I2C/SPI）の波形アニメーション GIF を同じプロンプトで生成させる実験記事。UART では全モデルが下位ビットから送る仕様を正しく描画。I2C で 1 モデルだけがビット値は正しいがプロトコル違反の波形を出力。SPI 含め全体的にモデル間の差は小さく、基礎知識は共通して持っていることが確認された。

- **ソース**: [Qiita claude](https://qiita.com/asiball/items/6ae676bfd37a75a77956)
- **重要度**: 6/10
- **タグ**: opus, prompt, 新機能

---

## 2026-07-19

### 音声1本を「話し方を保ったまま」5つのSNS原稿にする — Claude二段生成の設計

個人開発ツールOTOHAで、1本の音声を話者の口調を保持したまま5つのSNS形式（X、Instagram、縦動画台本、note、メルマガ）に変換する設計を紹介。Claudeを使った二段階生成（前処理で口調プロファイルを抽出→各フォーマットに制約として適用）により、媒体間での人格のブレを防ぎ、並列処理で高速化を実現。幻覚を防ぐ共通ルールや語尾の自然さとの両立など、実装上の工夫と課題を詳しく解説。

- **ソース**: [Zenn claude](https://zenn.dev/otoha_io/articles/1ed6059b794bfb)
- **重要度**: 6/10
- **タグ**: prompt, haiku, cowork

---

## 2026-07-07

### Fable 5 が消える前に、その「思考法」を Opus へ引き継げないか本気で試してみた

Claude Fable 5のサブスク提供終了を前に、Fableの思考プロセスをskillとして書き出しOpusに引き継げるか検証した記事。Fableに自身の思考法を6つ抽出させ、汎用チェックリストと比較実験を実施。結果、Fable特有の上乗せ効果は確認できず、Opusは既に同等の思考能力を持っていたことが判明。AI評価バイアスを排除し、計算機で白黒つく問題のみで検証した点が特徴的。

- **ソース**: [Zenn claude](https://zenn.dev/hayua/articles/5b6da584357698)
- **重要度**: 6/10
- **タグ**: opus, prompt, performance

---

## 2026-06-27

### Claudeに「オントロジー」を持たせたら、コスト半分・3倍速になるかも

ClaudeCodeにナレッジを渡す際、従来の@指定やMarkdownの箇条書きはフラットな情報配置に過ぎず、概念間の関係性が欠如していることが、アウトプットのブレの原因となっていた。オントロジー（概念と関係を明示的に定義する手法）を導入することで、モデルに推測させず関係を確定させることができ、結果としてコスト半減・3倍速を実現できる可能性がある。従来のタグやフォルダと異なり、オントロジーはcalls、depends-onなど型付きの関係をグラフ構造で表現できる点が特徴。

- **ソース**: [Zenn claude](https://zenn.dev/takupeso/articles/claude-ontology-knowledge-structuring)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, performance

---

## 2026-06-17

### Claude Haikuに「計算」をさせない ─ 音読コーチの二段構え設計とプロンプトの沼

音読速度計測アプリで、計算・判定ロジックをすべてコード側で確定させ、Claude Haikuには「整理済みの事実」を温かく具体的な言葉に翻訳させる「二段構え設計」を解説。役割分担により小さなモデルでも安定した出力を実現したが、プロンプトキャッシュは最小トークン数（4,096）に届かず実際には機能しなかったという検証結果も報告。LLMに計算させず言語化のみを担わせる実装のベストプラクティスとして有益。

- **ソース**: [Zenn claude](https://zenn.dev/uya0526_design/articles/satellite2_haiku-coaching)
- **重要度**: 6/10
- **タグ**: prompt, haiku, setup

---

## 2026-05-18

### 将棋エンジンの読み筋をLLMに解説させたら、ClaudeとChatGPTで差が出た話

将棋エンジン（水匠5）の解析結果を Claude と ChatGPT に解説させる比較実験。同じ局面・評価値・プロンプトで5種類の対象者向け解説を生成した結果、Claude は深い教材文と段階的説明に優れ、ChatGPT は簡潔で安定した表現が特徴的だった。LLM は単なる文章生成ではなく UX を左右する「解釈レイヤー」として機能することが示された。

- **ソース**: [Qiita claude](https://qiita.com/ssk00226/items/0f039aa8a22e4f97f0b0)
- **重要度**: 6/10
- **タグ**: prompt, claude-api, cowork

---

## 2026-04-07

### コンテキストファイルは、エージェントを賢くしない ── AGENTS.mdの効果を初めて測った研究

ETH Zurichの研究により、CLAUDE.mdやAGENTS.mdなどのコンテキストファイルがエージェントのタスク成功率を平均3%低下させ、コストを20%以上増加させることが判明。LLMが自動生成したコンテキストファイルは特に効果が低く、人間が書く場合も「LLMが推論できない固有情報」のみに絞るべきと結論。thought-analyzerのskill.md v3.0設計も同様の知見に基づき、不要な指示を削除して簡略化している。

- **ソース**: [Zenn claude](https://zenn.dev/analysis/articles/thought-analyzer-agents-md)
- **重要度**: 7/10
- **タグ**: claude-code, prompt, performance

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-07 | 自動生成 |
