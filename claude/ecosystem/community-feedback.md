---
title: Community Feedback
category: ecosystem
subcategory: community-feedback
tags:
- claude-api
- claude-code
- cowork
- opus
- performance
- pricing
- sonnet
- 新機能
date: '2026-04-18'
updated: '2026-12-29'
sources:
- url: https://www.reddit.com/r/ClaudeAI/comments/1sp1mzs/look_how_they_massacred_my_boy
  title: Look how they massacred my boy
  date: '2026-04-18'
- url: https://www.reddit.com/r/ClaudeAI/comments/1tq9qrr/opus_48_max_told_me_to_drive_to_the_car_wash
  title: Opus 4.8 (max) told me to Drive to the car wash 🥳
  date: '2026-05-28'
- url: https://www.reddit.com/r/ClaudeAI/comments/1trd1cj/i_hate_that_opus_48_is_honest
  title: i hate that opus 4.8 is honest
  date: '2026-05-29'
- url: https://www.reddit.com/r/ClaudeAI/comments/1v2u429/claude_doesnt_lie_anymore
  title: claude doesn’t lie anymore
  date: '2026-07-21'
- url: https://www.reddit.com/r/ClaudeAI/comments/1v6973n/opus_5_token_usage_is_amazing
  title: Opus 5 Token Usage is Amazing
  date: '2026-07-25'
- url: https://www.reddit.com/r/ClaudeAI/comments/1w5ai3j/fable_51_is_insane_and_it_burned_usage_which_is
  title: Fable 5.1 is insane and it burned usage, which is fine. Anthropic just needs
    to nail Opus 5.1
  date: '2026-09-02'
- url: https://www.reddit.com/r/ClaudeAI/comments/1wnil7n/opus_55_in_claude_code_is_crazy_fast_especially
  title: Opus 5.5 in Claude Code is crazy fast, especially at spotting UI bugs
  date: '2026-09-23'
- url: https://www.reddit.com/r/ClaudeAI/comments/1wo9lbs/opus_55_is_the_new_46
  title: OPUS 5.5 IS THE NEW 4.6!
  date: '2026-09-24'
- url: https://institute.anthropic.com/your-thoughts-on-ai
  title: What 490k people told Anthropic they want from AI
  date: '2026-12-11'
- url: https://techcrunch.com/2026/12/13/claude-users-biggest-request-is-ai-safety
  title: Claude users’ biggest request is AI safety
  date: '2026-12-14'
- url: https://jo3-l.dev/posts/chonky-sdk
  title: The Anthropic and OpenAI SDKs blew up my Go binary size by 75 MB
  date: '2026-12-17'
- url: https://note.com/howdy39/n/n993b2da71f36
  title: 新しい Claude Projects を触って、Slack と Notion の役割が変わりそうだなと思った話｜Tatsuya Nakano /
    howdy39
  date: '2026-12-29'
---












# Community Feedback

---

## 2026-12-29

### 新しい Claude Projects を触って、Slack と Notion の役割が変わりそうだなと思った話｜Tatsuya Nakano / howdy39

Anthropic の Boris Cherny 氏が「仕事の95%を Projects でやっている」と投稿したことをきっかけに、筆者が新しい Claude Projects を数日使った感想をまとめた記事。リポジトリやフォルダ単位ではなく「プロジェクト」単位で作業をまとめられる点を自然な設計と評価している。現状は個人専用だが、チーム共有、メンバー間チャット、簡易タスク管理が加われば、Slack や Notion の役割が大きく変わるという個人的な未来予想を述べている。

- **ソース**: [Hatena Bookmark Claude](https://note.com/howdy39/n/n993b2da71f36)
- **重要度**: 4/10
- **タグ**: 新機能, cowork

---

## 2026-12-17

### The Anthropic and OpenAI SDKs blew up my Go binary size by 75 MB

Go で LLM API を使う小規模プロジェクトのバイナリが 100 MB 超になり、そのうち約 75 MB が Anthropic と OpenAI の公式 SDK に由来していたという調査記事。Anthropic SDK はビルドに 2 GB を要し、リポジトリのルートにファイルが大量にあるなど肥大化が目立つと指摘している。Go のデッドコード削除（DCE）が効かない原因は、ランタイムのリフレクション（メソッドを名前で参照する機能）を使うと Go リンカーの DCE 解析が阻害される既知の制約と、SDK 側の設計判断の両方にあるとしている。AWS など他社の Go SDK と比べても、基本機能だけで取り込む量が多いと述べている。

- **ソース**: [Hacker News Claude](https://jo3-l.dev/posts/chonky-sdk)
- **重要度**: 4/10
- **タグ**: claude-api, performance

---

## 2026-12-14

### Claude users’ biggest request is AI safety

Anthropicは、Claude および Claude Code のユーザー490,074人を対象に、AIが生活に与えた影響と同社への要望を尋ねた大規模な定性調査の結果を公表した。Anthropic自身が「史上最大の定性調査」と位置づけている。同社への要望で最多だったのは「AIをより安全に開発すること」(32%)で、次いで「AIへのアクセス改善」(27%)だった。国の豊かさによって回答の傾向が異なり、豊かな国ほど安全性を求める声が強く、貧しい国ほどAIが高価すぎるという声が多かった。AI開発の減速や一時停止への支持は北米・西欧・オセアニアで多く、加速への支持は中央・東アジアで多かった。回答者はAnthropicのユーザーに限られ、オプトイン方式で自己選択バイアスもあるため、一般の人々を代表する結果ではない。

- **ソース**: [TechCrunch Claude](https://techcrunch.com/2026/12/13/claude-users-biggest-request-is-ai-safety)
- **重要度**: 4/10
- **タグ**: claude-code

---

## 2026-12-11

### What 490k people told Anthropic they want from AI

Anthropic Institute が、約49万人の回答者に「Anthropic は何を変えるべきか」を尋ねた調査の結果を公開した。回答は大きく「AIをより安全にする」と「AIへのアクセスを広げる」の2つに分かれた。世界全体では安全性向上が最多の要望で、北米・欧州・東アジアでも同様だった。一方、アフリカやラテンアメリカでは「アクセス改善」が最多で、サハラ以南アフリカでは北米の4倍の人が「AIは高すぎる」と回答した。

- **ソース**: [Hacker News Claude](https://institute.anthropic.com/your-thoughts-on-ai)
- **重要度**: 4/10
- **タグ**: pricing

---

## 2026-09-24

### OPUS 5.5 IS THE NEW 4.6!

Reddit ユーザーが Opus 5.5 の品質向上を報告。以前は「作業完了」と言いながら実際には動作しないコードを出力する問題があったが、Opus 5.5 では大幅に改善され、Opus 4.6 の品質を超えたと評価。コミュニティでは新モデルの実行精度とタスク完遂能力の向上が話題に。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1wo9lbs/opus_55_is_the_new_46)
- **重要度**: 6/10
- **タグ**: opus, performance, cowork

---

## 2026-09-23

### Opus 5.5 in Claude Code is crazy fast, especially at spotting UI bugs

Reddit ユーザーが Claude Code で Opus 5.5 を使用した際の体験を報告。従来の Opus と比較して、コード記述速度だけでなくバグ発見速度が大幅に向上し、特に UI バグの特定において顕著な改善が見られたとのこと。ただし、リリース直後の印象である可能性も自認している。他のユーザーからの同様の体験報告を求めている。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1wnil7n/opus_55_in_claude_code_is_crazy_fast_especially)
- **重要度**: 5/10
- **タグ**: opus, claude-code, performance

---

## 2026-09-02

### Fable 5.1 is insane and it burned usage, which is fine. Anthropic just needs to nail Opus 5.1

Redditユーザーが新モデル「Fable 5.1」を1日使用した感想を共有。モデルの品質は過去最高と評価する一方、使用量の30%を1日で消費したことを報告。コーディング作業には高性能だが消費が激しいため、日常的な開発作業用に「Opus 5.1」の改善（性格、コミュニケーション、不正確性、過剰な動作の修正）が重要だと指摘。Fableが思考を担当し、Opusが実装を担当する役割分担が理想的で、Opus 5.1の成否がAnthropicの今後を左右すると主張している。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1w5ai3j/fable_51_is_insane_and_it_burned_usage_which_is)
- **重要度**: 6/10
- **タグ**: opus, performance, claude-code

---

## 2026-07-25

### Opus 5 Token Usage is Amazing

Opus 5のトークン使用効率が大幅に改善されているという報告。同じタスクでFableと比較して、トークン消費が大幅に少なく、結果の品質も満足できるレベル。Opus 5への批判的な投稿が多い中、ポジティブな使用体験を共有している。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1v6973n/opus_5_token_usage_is_amazing)
- **重要度**: 6/10
- **タグ**: opus, performance, 新機能

---

## 2026-07-21

### claude doesn’t lie anymore

Reddit の ClaudeAI コミュニティで、Claude が以前よりも嘘をつかなくなったという報告がシェアされています。ユーザーが投稿した画像には、Claude の回答精度や正直さに関する何らかの変化が示されている可能性があります。コミュニティでの議論を通じて、Claude の出力品質や信頼性の向上についての意見交換が行われています。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1v2u429/claude_doesnt_lie_anymore)
- **重要度**: 4/10
- **タグ**: performance, sonnet, cowork

---

## 2026-05-29

### i hate that opus 4.8 is honest

Opus 4.8の新しい動作について、ユーザーが「誠実すぎる」ことに戸惑いを表明。Anthropicのリリースノートで「欠陥を見逃す確率が4分の1に低下」と記載された通り、すべての回答に注意喚起や限界についての透明性が追加されている。以前の「少し無茶でも協力的」な雰囲気から「セラピーを受けて境界線を持つようになった友人」のような変化に、良いことだと理解しつつも疲れを感じるという内容。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1trd1cj/i_hate_that_opus_48_is_honest)
- **重要度**: 6/10
- **タグ**: opus, performance, cowork

---

## 2026-05-28

### Opus 4.8 (max) told me to Drive to the car wash 🥳

Reddit ユーザーが Claude Opus 4.8 (max) モデルの使用体験を共有。モデルが「洗車場へ運転して行くように」と指示を出した事例を報告し、「これまでのところ堅実なモデル」と評価している。コミュニティでの新モデルに対する初期反応の一つ。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1tq9qrr/opus_48_max_told_me_to_drive_to_the_car_wash)
- **重要度**: 4/10
- **タグ**: opus, performance

---

## 2026-04-18

### Look how they massacred my boy

Reddit の r/ClaudeAI コミュニティに投稿された画像付き投稿。タイトル「Look how they massacred my boy」は映画『ゴッドファーザー』の有名なセリフで、何かが劣化・改悪されたことを嘆く文脈で使われる。Claude のモデル性能低下やアップデート後の品質変化についてのユーザーの不満を表現していると推測される。具体的な内容は画像を確認する必要がある。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1sp1mzs/look_how_they_massacred_my_boy)
- **重要度**: 4/10
- **タグ**: performance, sonnet

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-18 | 自動生成 |
