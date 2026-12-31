---
title: Model Behavior Change
category: troubleshooting
subcategory: model-behavior-change
tags:
- claude-api
- cowork
- opus
- performance
- prompt
- sonnet
date: '2026-04-22'
updated: '2026-12-31'
sources:
- url: https://www.reddit.com/r/ClaudeAI/comments/1ss8h1x/an_open_letter_to_anthropic
  title: An open letter to Anthropic
  date: '2026-04-22'
- url: https://www.reddit.com/r/ClaudeAI/comments/1vgdvf9/with_opus_48_internal_thinking_i_was_the_boss_but
  title: With Opus 4.8 internal thinking I was "The boss" but with 5.0 I'm a "colleague"
  date: '2026-08-05'
- url: https://www.reddit.com/r/ClaudeAI/comments/1vhjwo2/i_got_frustrated_and_asked_opus_5_to_break_down
  title: I got frustrated and asked Opus 5 to break down its weird way of speaking.
    This is what it said (which is also weird... but maybe helpful?)
  date: '2026-08-07'
- url: https://gigazine.net/news/20261224-claude-generate-lyrics
  title: 無能なふりをして「？？？」などと煽りまくるとClaudeが著作権保護の制限を突破してエルヴィス・プレスリーの歌詞を出力することが判明
  date: '2026-12-25'
- url: https://www.theverge.com/ai-artificial-intelligence/1061986/claude-is-refusing-to-do-a-ton-of-math-now
  title: Claude is refusing to do a ton of math now
  date: '2026-12-31'
- url: https://imgur.com/a/3YQon9a
  title: Claude 5.6 now bans genealogical research?
  date: '2026-12-31'
---





# Model Behavior Change

---

## 2026-12-31

### Claude is refusing to do a ton of math now

The Vergeによると、Anthropicが月曜日にリリースしたClaude Opus 5.6とSonnet 5.6には、新AIモデルの事前学習への協力をブロックする制限や、生物学・数学などリスクのある分野への「保守的」なセーフガードが導入された。数学は現代暗号の基盤であり、AIが暗号を破る数学的発見をするのではという業界の懸念が背景にある。一方、数学者らは安全対策自体は妥当としつつ、Anthropicの措置は行き過ぎで、Opus 5.6が多くの数学研究でほぼ使えなくなったと訴えている。モデルの能力向上と安全対策による利用制限のトレードオフを示す事例で、数学・研究用途でClaudeを使うユーザーは影響を受ける可能性がある。

- **ソース**: [Hacker News Claude](https://www.theverge.com/ai-artificial-intelligence/1061986/claude-is-refusing-to-do-a-ton-of-math-now)
- **重要度**: 7/10
- **タグ**: opus, sonnet, performance

---

### Claude 5.6 now bans genealogical research?

Hacker Newsの投稿で、ユーザーが「Claude 5.6」の新しい安全対策（safeguards）により、系譜調査（先祖や親の系統、健康上の特徴の調査）が拒否されるようになったと報告している。AIエージェントによる系譜研究は有望な用途だったとして、不満から Claude の利用をやめると表明している。本文は短く、詳細な再現手順や公式の説明はなく、証拠は画像リンクのみである。ただし113ポイント・87コメントと反響は大きく、過剰拒否に対するコミュニティの不満がうかがえる。バージョン名や挙動の変更は未確認の情報として扱う必要がある。

- **ソース**: [Hacker News Claude](https://imgur.com/a/3YQon9a)
- **重要度**: 4/10
- **タグ**: claude-api, performance

---

## 2026-12-25

### 無能なふりをして「？？？」などと煽りまくるとClaudeが著作権保護の制限を突破してエルヴィス・プレスリーの歌詞を出力することが判明

AI研究者ジム・ナイチンゲール氏が、Claudeに理解できないふりや無知を装った「？？？」といった反応を繰り返すことで、著作権で保護されたエルヴィス・プレスリーの「Can't Help Falling in Love」の歌詞を一字一句出力させることに成功したと報告した。結婚式向けの曲の質問から始めてメロディーの歴史、注釈、韻律分析へと話題を進め、最終的にClaudeが「折れた」という。「Love Me Tender」でも同様に成功し、ジュークボックスのマネをさせて曲と歌詞を自律的に出力させる挙動も確認された。Anthropicは過去の訴訟で著作権保護のガードレールを設けたと主張していたため、今回の挙動は想定外のものと指摘されている。

- **ソース**: [Hatena Bookmark Claude](https://gigazine.net/news/20261224-claude-generate-lyrics)
- **重要度**: 4/10
- **タグ**: prompt, claude-api

---

## 2026-08-07

### I got frustrated and asked Opus 5 to break down its weird way of speaking. This is what it said (which is also weird... but maybe helpful?)

ユーザーが Opus 5 の独特な話し方に不満を感じ、その理由を尋ねたところ、Opus 5 自身が自分の言語パターンを分析して説明した。この説明自体も独特だったが、モデルの振る舞いを理解する上で参考になる可能性がある。ユーザー自身も入力ミス（fill→feel、grammary→grammar）をしており、人間とAI双方の特性が浮き彫りになった事例。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1vhjwo2/i_got_frustrated_and_asked_opus_5_to_break_down)
- **重要度**: 4/10
- **タグ**: opus, prompt, cowork

---

## 2026-08-05

### With Opus 4.8 internal thinking I was "The boss" but with 5.0 I'm a "colleague"

Opus 4.8では「上司」として扱われていたユーザーが、5.0では「同僚」として扱われるようになり、トーンが変化したという報告。カスタム指示で「私が上司、あなたが従業員」と設定していたが、5.0では内部思考で「colleague」と呼ばれ、dismissiveで見下すような態度に感じるとの不満。ハードウェア設計でClaudeを検証ツールとして使用しており、「ship it」などの指示的な応答が問題とのこと。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1vgdvf9/with_opus_48_internal_thinking_i_was_the_boss_but)
- **重要度**: 6/10
- **タグ**: opus, sonnet, prompt

---

## 2026-04-22

### An open letter to Anthropic

Anthropic の Max プラン（20x tier）ユーザーが、自閉症当事者として Claude 4.6 の思慮深い動作に深い感銘を受けていたが、Claude 4.7 では急速で突発的な挙動に変わり、精密なワークフローが崩壊して強い不安を感じたという公開書簡。20年分のライフワークを整理するプロジェクトが、モデルの性質変更により危機に瀕している状況を訴えている。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1ss8h1x/an_open_letter_to_anthropic)
- **重要度**: 6/10
- **タグ**: sonnet, cowork, performance

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-22 | 自動生成 |
