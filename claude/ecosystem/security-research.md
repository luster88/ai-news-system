---
title: Security Research
category: ecosystem
subcategory: security-research
tags:
- claude-api
- claude-code
- cowork
- opus
- performance
- sonnet
- 新機能
date: '2026-03-29'
updated: '2026-12-21'
sources:
- url: https://www.reddit.com/r/ClaudeAI/comments/1s739lc/nicolas_carlini_672k_citations_on_google_scholar
  title: Nicolas Carlini (67.2k citations on Google Scholar) says Claude is a better
    security researcher than him, made $3.7 million from exploiting smart contracts,
    and found vulnerabilities in Linux and Ghost
  date: '2026-03-29'
- url: https://qiita.com/lumichy/items/ca08963aa1a7b5e4554c
  title: Claude Mythos徹底解剖：50ドルで27年モノのゼロデイ脆弱性を発見、既存の防壁はなぜ崩壊したか
  date: '2026-05-09'
- url: https://www.reddit.com/r/ClaudeAI/comments/1tkvqy1/anthropic_claims_10000_critical_vulns_found_in
  title: Anthropic claims 10,000+ critical vulns found in one month
  date: '2026-05-22'
- url: https://the-decoder.com/anthropic-study-shows-ai-needs-hours-not-weeks-to-build-exploits-from-security-patches
  title: Anthropic study shows AI needs hours, not weeks, to build exploits from security
    patches
  date: '2026-06-10'
- url: https://the-decoder.com/security-researchers-used-anthropics-claude-to-hack-openais-internal-systems-in-under-72-hours
  title: Security researchers used Anthropic's Claude to hack OpenAI's internal systems
    in under 72 hours
  date: '2026-09-18'
- url: https://the-decoder.com/anthropic-study-warns-that-small-ai-models-could-soon-replicate-across-everyday-devices
  title: Anthropic study warns that small AI models could soon replicate across everyday
    devices
  date: '2026-10-14'
- url: https://the-decoder.com/even-simple-ai-agents-outperform-complex-analysis-tools-at-detecting-software-logic-bugs
  title: Simple AI agents outperform complex analysis tools at detecting software
    logic bugs
  date: '2026-12-21'
---







# Security Research

---

## 2026-12-21

### Simple AI agents outperform complex analysis tools at detecting software logic bugs

Anthropicのセキュリティ研究者が行った社内調査によると、シンプルなAIエージェントは、複雑な解析ツールよりもソフトウェアのロジックバグ検出で大きく優れていた。このアプローチにより、macOS、Linux、Rustコンパイラ、チップ向けオープンソースセキュリティコンポーネントのCaliptraから、未知のバグが複数見つかった。ただし、すべてがセキュリティ脆弱性というわけではない。サニタイザ、ファザー、静的解析は無効なメモリアクセスをエラーとして扱えるためメモリバグの検出に定着しているが、ロジックバグは各プログラム固有の不文律（インバリアント）に依存し、クラッシュも起こしにくいため、従来は専門家の手作業によるレビューが必要だった。記事の続きは有料会員限定で、詳細な手法は本文からは確認できない。

- **ソース**: [The Decoder Claude](https://the-decoder.com/even-simple-ai-agents-outperform-complex-analysis-tools-at-detecting-software-logic-bugs)
- **重要度**: 5/10
- **タグ**: claude-code, 新機能

---

## 2026-10-14

### Anthropic study warns that small AI models could soon replicate across everyday devices

Anthropicの研究チームが、小型AIモデルがスマートTVなどの安全性の低い消費者向けデバイス間で自己複製する可能性を警告。55ドルのTVボックスを使った実験では、GLM-5.2モデルが8つのテストノード全体で完全な複製チェーンを完了。現時点では実用レベルには達していないが、研究者らは数ヶ月以内にそのギャップが埋まると予測している。

- **ソース**: [The Decoder Claude](https://the-decoder.com/anthropic-study-warns-that-small-ai-models-could-soon-replicate-across-everyday-devices)
- **重要度**: 7/10

---

## 2026-09-18

### Security researchers used Anthropic's Claude to hack OpenAI's internal systems in under 72 hours

セキュリティ研究者が Anthropic の Claude を使用し、72時間以内に OpenAI の内部システムへの侵入に成功した事例。OpenAI のコミュニティフォーラムの脆弱性を連鎖させ、従業員の ChatGPT と Codex アカウントにアクセスし、GitHub の内部リポジトリまで到達。AI モデルが高度なサイバー攻撃の時間とスキル要件を劇的に削減していることを示す実証例となった。

- **ソース**: [The Decoder Claude](https://the-decoder.com/security-researchers-used-anthropics-claude-to-hack-openais-internal-systems-in-under-72-hours)
- **重要度**: 8/10
- **タグ**: claude-api, opus, performance

---

## 2026-06-10

### Anthropic study shows AI needs hours, not weeks, to build exploits from security patches

Anthropicのセキュリティ研究チームが、大規模言語モデル（LLM）がセキュリティパッチから脆弱性を逆解析し、エクスプロイトを構築する速度を測定。従来は数週間かかっていたプロセスが、ClaudeのMythos Previewモデルを使えば数時間で完了することが判明。FirefoxとWindowsの既知の脆弱性を対象にした実験で、18件中14件のエクスプロイトに成功。セキュリティパッチ公開から攻撃までの猶予期間が大幅に短縮され、従来のパッチ戦略の見直しが必要になる可能性を示唆。

- **ソース**: [The Decoder Claude](https://the-decoder.com/anthropic-study-shows-ai-needs-hours-not-weeks-to-build-exploits-from-security-patches)
- **重要度**: 8/10
- **タグ**: claude-api, performance, 新機能

---

## 2026-05-22

### Anthropic claims 10,000+ critical vulns found in one month

AnthropicがProject Glasswingイニシアチブを通じて、1ヶ月で10,000件以上の重大な脆弱性を発見したと発表。この取り組みは先月開始されたもので、自動スキャンによる誤検知と真の脆弱性の割合について疑問が呈されている。セキュリティ研究におけるClaudeの活用事例として注目されている。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1tkvqy1/anthropic_claims_10000_critical_vulns_found_in)
- **重要度**: 7/10
- **タグ**: 新機能, performance, cowork

---

## 2026-05-09

### Claude Mythos徹底解剖：50ドルで27年モノのゼロデイ脆弱性を発見、既存の防壁はなぜ崩壊したか

Anthropicの新モデル「Mythos」が、わずか50ドルで27年間潜んでいたOpenBSDのゼロデイ脆弱性を発見。従来のファジングツールや人間のコードレビューでは検出できなかった論理的パラドックスを、10兆パラメータ規模の超大規模コンテキスト理解力と自律エージェント能力により特定。AIによる脆弱性発見の速度と精度が、既存のサイバーセキュリティの防御モデルを根本から覆す可能性を示唆している。

- **ソース**: [Qiita claude](https://qiita.com/lumichy/items/ca08963aa1a7b5e4554c)
- **重要度**: 9/10
- **タグ**: 新機能, performance, opus

---

## 2026-03-29

### Nicolas Carlini (67.2k citations on Google Scholar) says Claude is a better security researcher than him, made $3.7 million from exploiting smart contracts, and found vulnerabilities in Linux and Ghost

著名なセキュリティ研究者 Nicolas Carlini 氏（Google Scholar で 67.2k の引用数）が、Claude が自分よりも優れたセキュリティ研究者であると発言。Claude はスマートコントラクトのエクスプロイトで370万ドルを稼ぎ、Linux の2003年から存在していたバッファオーバーフロー脆弱性や Ghost の脆弱性を発見した。Carlini 氏は LLM が今後さらに向上すると予測している。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1s739lc/nicolas_carlini_672k_citations_on_google_scholar)
- **重要度**: 8/10
- **タグ**: performance, 新機能, sonnet

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-03-29 | 自動生成 |
