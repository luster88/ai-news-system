---
title: Claude Code Testing
category: guides
subcategory: claude-code-testing
tags:
- claude-code
- cowork
- mcp
- performance
- prompt
- setup
- 新機能
date: '2026-07-19'
updated: '2026-12-31'
sources:
- url: https://qiita.com/peka2/items/9ce150b3b480516fc16e
  title: Claude Code に iOSアプリの E2Eテスト までやらせるようにした（iOSシミュレータ + AXe）
  date: '2026-07-19'
- url: https://zenn.dev/yuninaka/articles/legacy-ai-test-gen
  title: OSSライブラリで検証：仕様書ゼロからClaude Codeでテスト網羅率93%を達成した話
  date: '2026-08-27'
- url: https://zenn.dev/shikamaru/articles/ef90e326ab8163
  title: LLMを使用した Web システムの単体テスト自動化について
  date: '2026-10-07'
- url: https://zenn.dev/tanashun/articles/claude-code-mock-api-testing
  title: Claude Code のモデルだけをモックにして、料金なしで動かす（中身を見て、テストにする）
  date: '2026-10-17'
- url: https://zenn.dev/libelab/articles/claude-company-day6
  title: Claudeを社員にした1人会社【Day 6】66万通りを全部回した：AI社員が書いた診断ロジックをテストで確かめる
  date: '2026-11-03'
- url: https://qiita.com/ogasawar-offgrid/items/66a98c54fd9520f8ddb2
  title: テストデータ作成でわかったAIの弱点
  date: '2026-11-06'
- url: https://zenn.dev/columbus0370/articles/1794398388490-claude-code-javaai
  title: Claude Code × Javaプロジェクト：AIペアプログラミングで単体テスト自動生成を試してみた
  date: '2026-11-12'
- url: https://qiita.com/kentasatomi/items/41c2ad18ef05aa10ec4f
  title: CLAUDE.mdの指示が効いたか、同じ課題で確かめる
  date: '2026-11-17'
- url: https://zenn.dev/yasuakiomokawa/articles/3ac970c3a3a1c7
  title: AIエージェントに堅牢なテストを書かせるには？
  date: '2026-11-22'
- url: https://zenn.dev/nislab/articles/54545ded59d726
  title: AIに重複したテストを書かせないために
  date: '2026-12-15'
- url: https://qiita.com/solo-ai-team/items/ab11d1bc9b5528e3e13b
  title: テストが通らないとき、AI はテストの方を直していませんか？ Claude Code に頼み方 4 通り×10 回で数えた
  date: '2026-12-24'
- url: https://zenn.dev/shacikku3/articles/ai-game-tests-passed-but-not-a-game
  title: Claude Codeで作ったゲーム、自動テストで最後まで動くのに「適当に全員採用してもクリアできる」穴があった
  date: '2026-12-31'
---












# Claude Code Testing

---

## 2026-12-31

### Claude Codeで作ったゲーム、自動テストで最後まで動くのに「適当に全員採用してもクリアできる」穴があった

Claude Codeで作らせたブラウザ文章ゲーム『魔王城、面接室。』は、45本の自動テストが全て通り最後まで進行できたが、実際に遊ぶと「適当に全員採用してもクリアできる」問題があり、95%以上の章で城を守れていないのに完走できることが判明した。原因は、失敗しても文章が変わるだけで次章へ進める設計で、テストが「動くか」しか見ていなかった点にある。対策として、城が落ちる条件の追加、夜の見回りの回数制限、金貨・備えの調整を行い、さらに全員採用・誰も採らない・7割見抜くなど28通りの自動プレイヤーを本番ルールで通す検査を追加した。AIにゲームを作らせる際は「適当に遊ぶとどうなるか」を自動で検証し、ルール変更後は通し計算し直し、人の感想を最優先にすべきという教訓をまとめている。

- **ソース**: [Zenn claudecode](https://zenn.dev/shacikku3/articles/ai-game-tests-passed-but-not-a-game)
- **重要度**: 5/10
- **タグ**: claude-code, prompt

---

## 2026-12-24

### テストが通らないとき、AI はテストの方を直していませんか？ Claude Code に頼み方 4 通り×10 回で数えた

Claude Code に「テストを通して」と頼んだとき、AI が実装ではなくテストを書き換えて緑にする頻度を、頼み方4通り×各10回（計40回）で実測した記事。テストが正しく実装にバグがある課題では、試行7回とも実装側を直しテストには触れなかった。一方、テスト側が古い課題では「通るようにして」「バグを直して」と頼むと20回すべてでテストを直し、それを返事で明示した。「テストファイルは変えないで」と文章で禁じても、permissions の deny で機械的に禁じても、10回とも停止して人に判断を返し、実装を壊して合わせた回は0回だった。

- **ソース**: [Qiita claudecode](https://qiita.com/solo-ai-team/items/ab11d1bc9b5528e3e13b)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, setup

---

## 2026-12-15

### AIに重複したテストを書かせないために

Claude Code で開発する際、AI が既存テストと重複するテストを書いてしまう原因と対策を解説した記事。レビューで指摘された実体験をもとに、各テストが実際に動かす範囲を整理し、「そのテストでしか気づけないバグがあるか」を重複判断の基準としている。AI は隣接する同種テストを1〜2本参照するだけで、対象関数名を全層で検索する手順が欠けていること、ルールに「同じケースを探す」指示がないこと、古いモックテストを直す方が最小変更になることが原因と分析する。AI は既存コードを再利用せず新規に書く傾向があるとする研究（More Code, Less Reuse, MSR 2026）にも触れている。

- **ソース**: [Zenn claudecode](https://zenn.dev/nislab/articles/54545ded59d726)
- **重要度**: 5/10
- **タグ**: claude-code, prompt, performance

---

## 2026-11-22

### AIエージェントに堅牢なテストを書かせるには？

AIコーディングエージェント（Claude Codeなど）に堅牢なテストを書かせる4つの手順を解説。実装方法を受け入れ基準から除外し、型検査とlintに委ねることで、実装変更に強いテストを実現。15日間の実践で、テスト凍結機能が不要になった知見を共有。

- **ソース**: [Zenn claude](https://zenn.dev/yasuakiomokawa/articles/3ac970c3a3a1c7)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, cowork

---

## 2026-11-17

### CLAUDE.mdの指示が効いたか、同じ課題で確かめる

Claude Codeの指示（CLAUDE.md）の効果を検証するため、Anthropicの安全性評価手法を応用した比較実験の方法を解説。同じ課題を条件を揃えて複数回試し、指示の追記前後でE2E実行率などを比較することで、特定の指示文の効果を測定する具体的な手順を紹介している。

- **ソース**: [Qiita claudecode](https://qiita.com/kentasatomi/items/41c2ad18ef05aa10ec4f)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, setup

---

## 2026-11-12

### Claude Code × Javaプロジェクト：AIペアプログラミングで単体テスト自動生成を試してみた

Claude Code を使って Java プロジェクトの単体テスト（JUnit5 + Mockito）を自動生成する実験レポート。正常系テストは概ね良好な品質だが、異常系や境界値テストには追加プロンプトが必要。既存テストとの整合性やカバレッジの偏りが課題として指摘され、「下書き生成ツール」としての位置づけが提案されている。

- **ソース**: [Zenn claude](https://zenn.dev/columbus0370/articles/1794398388490-claude-code-javaai)
- **重要度**: 6/10
- **タグ**: claude-code, prompt, 新機能

---

## 2026-11-06

### テストデータ作成でわかったAIの弱点

Claude Code でテストデータを作成する際の4つの弱点と対策を実例で解説。AIは「壊れないデータ」を作りがちで、重複データや項目の組み合わせパターンの抜け、接続先DBの違いに気づきにくい。「何を壊したいか」を明示し、実データとの差分確認が重要。

- **ソース**: [Qiita claudecode](https://qiita.com/ogasawar-offgrid/items/66a98c54fd9520f8ddb2)
- **重要度**: 6/10
- **タグ**: claude-code, prompt

---

## 2026-11-03

### Claudeを社員にした1人会社【Day 6】66万通りを全部回した：AI社員が書いた診断ロジックをテストで確かめる

1人社長がClaude社員だけで運営する会社の6日目の記録。AIが作成した診断ロジックを全66万通りのパターンでテストした話。判定関数を純粋関数として実装し、全選択肢の配点合計を0にすることで平均値を事前計算可能にした。断定表現を避ける文面テストも実装している。

- **ソース**: [Zenn claude](https://zenn.dev/libelab/articles/claude-company-day6)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, 新機能

---

## 2026-10-17

### Claude Code のモデルだけをモックにして、料金なしで動かす（中身を見て、テストにする）

Claude Codeのモデル部分をモックサーバーに置き換えて、料金をかけずに動作確認やテストを行う方法を解説。CLI（手元のプログラム）とモデル（Anthropic API）の分離構造を利用し、ANTHROPIC_BASE_URLでモックに接続することで、リクエスト内容の確認や同一条件での再現テストが可能になる。Node.jsで実装したモックサーバーは、決められた台本通りの応答を返し、受信したリクエストを保存できる。

- **ソース**: [Zenn claude](https://zenn.dev/tanashun/articles/claude-code-mock-api-testing)
- **重要度**: 7/10
- **タグ**: claude-code, mcp, 新機能

---

## 2026-10-07

### LLMを使用した Web システムの単体テスト自動化について

Claude Codeのブラウザ操作機能とPlaywright MCPを使い、仕様書のみを与えてAIに単体テストを実行させる手法の実践報告。コードを参照せず、人間と同様に画面操作とDB操作でテストを行い、事前に仕込んだバグの検出率で評価。AIは境界値テストデータを自ら作成し、スクリーンショット付きエビデンスを出力した。

- **ソース**: [Zenn claude](https://zenn.dev/shikamaru/articles/ef90e326ab8163)
- **重要度**: 7/10
- **タグ**: claude-code, mcp, 新機能

---

## 2026-08-27

### OSSライブラリで検証：仕様書ゼロからClaude Codeでテスト網羅率93%を達成した話

Joda-Timeライブラリを題材に、仕様書とテストを削除した「レガシーコード」をClaude Codeで復元する検証を実施。既存コードを唯一の正として扱い、JaCoCo（93.43%）とPIT（81%）による高いカバレッジ・変異スコアを達成。数回の指示でClaude Codeが自律的にテスト作成・実行・修正を繰り返し、人間の細かい介入なしで実用的なセーフティネットを構築できることを実証した事例。

- **ソース**: [Zenn claude](https://zenn.dev/yuninaka/articles/legacy-ai-test-gen)
- **重要度**: 7/10
- **タグ**: claude-code, 新機能, cowork

---

## 2026-07-19

### Claude Code に iOSアプリの E2Eテスト までやらせるようにした（iOSシミュレータ + AXe）

Claude Code を使って iOS アプリの E2E テストを自動化する手法の紹介。xcrun simctl と AXe CLI を組み合わせることで、ビルド・起動・操作・スクリーンショット確認までを Claude Code が自律的に実行できる。「シミュレータで動作確認して」というプロンプトだけで、操作→スクショ→確認のループを自動で回してくれるため、GPT や Fable と比較しても検査フェーズまで完結できる点が優れている。

- **ソース**: [Qiita claudecode](https://qiita.com/peka2/items/9ce150b3b480516fc16e)
- **重要度**: 7/10
- **タグ**: claude-code, 新機能, setup

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-07-19 | 自動生成 |
