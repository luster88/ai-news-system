---
title: Claude Code Usage Monitoring
category: guides
subcategory: claude-code-usage-monitoring
tags:
- claude-code
- mac
- opus
- performance
- setup
- sonnet
- windows
date: '2026-08-23'
updated: '2027-01-01'
sources:
- url: https://zenn.dev/kazuhito/articles/97ef1df8ad4321
  title: メモ：Claude CodeのStatus Lineに5時間・週間制限の状況を常に表示する（Windows）
  date: '2026-08-23'
- url: https://ai-heartland.com/explain/claude-code-usage-check
  title: Claude Code 使用量 確認の6手段｜/usage で見えるもの・見えないものを実測で切り分ける
  date: '2026-08-31'
- url: https://zenn.dev/crossclub_lab/articles/claude-code-usage-from-transcripts
  title: Claude Code の使用量を自分の会話記録から集計する — 最初の 1 週間で Opus が 58% を使っていた理由
  date: '2026-10-29'
- url: https://zenn.dev/yusuke_shiki/articles/claude-code-jsonl-token-overcount
  title: Claude Codeのログを数え直したら、出力が約121万トークンから約18万になった
  date: '2026-12-20'
- url: https://qiita.com/A-nkt/items/26450d68aaa3d742484f
  title: Claude Code の使用量を自分で見張る：ステータスライン・hook・ガードで上限の手前で止める
  date: '2026-12-21'
- url: https://zenn.dev/xblacktea/articles/24784d376b67d6
  title: Claude Code Max の週間制限1%で、返事は約190回。Opus 5.6 では約110回だった
  date: '2027-01-01'
---






# Claude Code Usage Monitoring

---

## 2027-01-01

### Claude Code Max の週間制限1%で、返事は約190回。Opus 5.6 では約110回だった

Claude Code の Max プランで、週間制限1%あたりにAIが何回返事できるかを、ローカルの会話記録（.jsonl）から集計した実測記事。Opus 5.5 ではほぼ約192〜206回、Opus 5.6 では約110回（年末の使用量半減特典を補正した仮の数値）だった。日ごとの範囲は164〜215回で、残り%×約190が目安になる。自分の記録から同じ数を出す Python の手順も紹介しているが、Pro は未測定で、Opus 5.6 の数値も4日足らずの暫定値である。

- **ソース**: [Zenn claude](https://zenn.dev/xblacktea/articles/24784d376b67d6)
- **重要度**: 5/10
- **タグ**: claude-code, opus, performance

---

## 2026-12-21

### Claude Code の使用量を自分で見張る：ステータスライン・hook・ガードで上限の手前で止める

Claude Code のステータスラインに渡される JSON の rate_limits（5時間枠・週枠の使用率と回復時刻）を使い、追加サービスなしで使用量を監視する手法を紹介する記事。Notification hook で許可待ち・入力待ちを macOS 通知で知らせ、PreToolUse hook で終了コード 2 を返して上限（例: 95%）の手前で Claude Code 自体を止めるガードも解説している。ステータスライン更新は使用中のみ、claude -p では更新されない、複数アカウントでは上書きされる、他のエージェントの枠は見られないといった限界も明記。末尾では、その限界を補う作者製のメニューバーアプリ「AgentMeter」を紹介している。

- **ソース**: [Qiita claude](https://qiita.com/A-nkt/items/26450d68aaa3d742484f)
- **重要度**: 5/10
- **タグ**: claude-code, mac, performance

---

### Claude Code の使用量を自分で見張る：ステータスライン・hook・ガードで上限の手前で止める

Claude Code のサブスクリプション利用時に、ステータスラインへ渡される JSON の rate_limits（5時間枠・週枠の使用率と回復時刻）を使い、外部サービスなしで使用量を監視する方法を解説した記事。Notification hook で許可待ちを macOS 通知で知らせる方法や、使用率が閾値（90〜95%）を超えたら終了コード 2 で止める PreToolUse hook のガードスクリプトも紹介している。限界として、ステータスライン更新時の値しか取れないこと、claude -p の非対話実行では更新されないこと、複数アカウントでは上書きされること、他エージェントの枠は見られないことを挙げる。後半は著者が作った Mac メニューバーアプリ「AgentMeter」の紹介で、これらの限界を補うとしている。

- **ソース**: [Qiita claudecode](https://qiita.com/A-nkt/items/26450d68aaa3d742484f)
- **重要度**: 5/10
- **タグ**: claude-code, mac, setup

---

## 2026-12-20

### Claude Codeのログを数え直したら、出力が約121万トークンから約18万になった

Claude Codeのセッションログ(JSONL)から出力トークンを集計する自作ツール agent-cost で、同一メッセージが複数行に分かれ各行に usage が入るため二重計上が起き、約121万トークンが約18万に修正された事例を解説した記事。assistant の行は269行でメッセージは74件と、行数とメッセージ数が一致していなかった。0.2.0で message.id と requestId の組が一致する行をまとめる方式に変更し、stop_reason が入った最後の行を優先して採用する。片方のIDが欠けた行は identity_missing、完了行がない場合は output_lower_bound として区別する。3行のテストデータで新旧実装の結果の違いを再現している。ただし比較しているのはログ上のトークン数で、実際の請求額は分からない。

- **ソース**: [Zenn claudecode](https://zenn.dev/yusuke_shiki/articles/claude-code-jsonl-token-overcount)
- **重要度**: 5/10
- **タグ**: claude-code, performance

---

## 2026-10-29

### Claude Code の使用量を自分の会話記録から集計する — 最初の 1 週間で Opus が 58% を使っていた理由

Claude Code の使用量を会話記録（.jsonl）から集計する Node.js スクリプトの紹介。筆者は Sonnet のつもりで使っていたが、実際には Opus が 58% を占めていたことが判明。原因は既定モデルが Opus、サブエージェント呼び出し時のモデル未指定、長時間の会話継続の3つ。対策後は Opus 使用率を 18% まで削減したが、目標の 10% 以下には未達。cache_read_input_tokens が使用量の大半を占め、ヘッドレス実行は会話記録に残らないため別途記録が必要。

- **ソース**: [Zenn claude](https://zenn.dev/crossclub_lab/articles/claude-code-usage-from-transcripts)
- **重要度**: 6/10
- **タグ**: claude-code, sonnet, opus

---

## 2026-08-31

### Claude Code 使用量 確認の6手段｜/usage で見えるもの・見えないものを実測で切り分ける

Claude Code の使用量確認方法について、/usage コマンドを含む6つの窓口（/usage、/context、/insights、ステータスライン、OpenTelemetry、組織アナリティクス）を実測データとともに詳解。/usage はローカル履歴のみを反映し、表示される金額は見積りであって請求額ではないこと、契約形態によって利用できる計測手段が異なることを明示。実測では CLAUDE.md などの固定コストで44,519トークンが消費されており、公式推奨の200行に収めると63%削減できることを検証。

- **ソース**: [AI Heartland](https://ai-heartland.com/explain/claude-code-usage-check)
- **重要度**: 7/10
- **タグ**: claude-code, performance

---

## 2026-08-23

### メモ：Claude CodeのStatus Lineに5時間・週間制限の状況を常に表示する（Windows）

Claude Code のステータスラインに 5 時間制限と週間制限の使用状況を常時表示する方法を紹介。Python スクリプトで利用制限情報を取得し、settings.json で Status Line に設定することで、使用ペースの調整を容易にする。60秒ごとに自動更新され、制限到達を防ぐための実用的な Tips。

- **ソース**: [Zenn claude](https://zenn.dev/kazuhito/articles/97ef1df8ad4321)
- **重要度**: 6/10
- **タグ**: claude-code, setup, windows

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-08-23 | 自動生成 |
