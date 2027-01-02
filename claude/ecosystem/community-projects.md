---
title: Community Projects
category: ecosystem
subcategory: community-projects
tags:
- claude-api
- claude-code
- cowork
- cursor
- haiku
- mac
- opus
- performance
- prompt
- 新機能
date: '2026-04-25'
updated: '2027-01-02'
sources:
- url: https://www.reddit.com/r/ClaudeAI/comments/1sv7fvc/im_a_nursing_student_who_built_a_660kpage
  title: I’m a nursing student who built a 660K-page pharmaceutical database using
    Claude Haiku — solo, on the side
  date: '2026-04-25'
- url: https://www.reddit.com/r/ClaudeAI/comments/1tlneww/anyone_else_go_way_too_deep_building_a_personal
  title: Anyone else go way too deep building a personal app just for themselves?
  date: '2026-05-23'
- url: https://www.reddit.com/r/ClaudeAI/comments/1ui05sr/day_32_of_building_gta_6_using_claude
  title: Day 32 of building GTA 6 using claude
  date: '2026-06-28'
- url: https://www.reddit.com/r/ClaudeAI/comments/1uub12j/day_43_of_building_gta_6_using_claude
  title: Day 43 of building GTA 6 using claude
  date: '2026-07-12'
- url: https://www.reddit.com/r/ClaudeAI/comments/1vdp2iv/i_turned_hand_gestures_into_web_shooting
  title: I Turned Hand Gestures into Web Shooting
  date: '2026-08-02'
- url: https://www.reddit.com/r/ClaudeAI/comments/1vn7yk3/i_built_a_watercolor_simulator_based_on_real
  title: I built a watercolor Simulator based on real physics (V2)
  date: '2026-08-13'
- url: https://www.reddit.com/r/ClaudeAI/comments/1voxq2f/world_of_claudecraft_after_2_months_of_vibe_coding
  title: World of Claudecraft after 2 months of vibe coding
  date: '2026-08-15'
- url: https://www.reddit.com/r/ClaudeAI/comments/1w1s79z/i_made_a_website_with_claude_where_you_try_to
  title: I made a website with Claude where you try to time the market and beat a
    couch. 100K+ plays later, the couch still wins 62%
  date: '2026-08-29'
- url: https://zenn.dev/microai/articles/5566817cd979c2
  title: 'バイブコーディングにハマって開発してたら、いつの間にかターミナルアプリを作っていた話 #1 きっかけ編'
  date: '2026-09-01'
- url: https://www.reddit.com/r/ClaudeAI/comments/1w9zz9f/week_6_of_making_my_fishing_game_entirely_with_ai
  title: Week 6 of making my fishing game entirely with AI
  date: '2026-09-07'
- url: https://www.reddit.com/r/ClaudeAI/comments/1wb7190/i_made_a_virtual_lounge_for_vibecoders_to_hang
  title: I made a virtual lounge for vibecoders to hang out while claude code is running.
  date: '2026-09-09'
- url: https://www.reddit.com/r/ClaudeAI/comments/1wgu8g3/i_used_claude_to_write_a_capcut_replacement_and
  title: I used Claude to write a CapCut replacement and now people are actually ditching
    CapCut for it.
  date: '2026-09-16'
- url: https://www.reddit.com/r/ClaudeAI/comments/1wh1t5v/templeos_running_inside_the_ingame_monitors_of
  title: TempleOS running inside the in-game monitors of Half Life 1
  date: '2026-09-16'
- url: https://www.reddit.com/r/ClaudeAI/comments/1x9dl1f/adobe_office_outlook_elevenlabs_ai_is_cloning_all
  title: 'Adobe, Office, Outlook, ElevenLabs: AI is cloning all of it in Rust'
  date: '2026-10-18'
- url: https://zenn.dev/konbu_love/articles/64a97ac8d1153d
  title: 色を仕込んで一本燃やす、ブラウザの線香花火を作ってもらいました
  date: '2026-11-19'
- url: https://qiita.com/yusuke0511/items/932cad17220301167e62
  title: AIと「神」になって、仮想世界の住人を1万年見守るゲームを作った【Claude】
  date: '2026-11-20'
- url: https://zenn.dev/kei013144/articles/648fc54547c955
  title: Anthropicの新言語Rattleが気になったのでZip解凍ツールを作ったら、テスト3,000回でも見えない1行があった
  date: '2027-01-02'
---
















# Community Projects

---

## 2027-01-02

### Anthropicの新言語Rattleが気になったのでZip解凍ツールを作ったら、テスト3,000回でも見えない1行があった

Anthropicが2026年12月に公開したとされる証明付き言語「Rattle」でZip解凍ツール rzip を実装した個人開発者の体験記。ファジング3,000回でもクラッシュしなかったが、名前が空のときに name.len() - 1 が0を下回る潜在的な1行が残っており、テストは一度もその前提を試していなかったと分析している。Rattleは requires / ensures によるcontractと proof checker で前提をビルド時に検証する言語であり、「名前は空でない」という前提が機械可読な形で書かれていなかった点が見落としの本質だと説明する。後半ではRattleの目的や方向性を公式資料や開発者の発言からまとめている。

- **ソース**: [Zenn claude](https://zenn.dev/kei013144/articles/648fc54547c955)
- **重要度**: 4/10
- **タグ**: claude-code, 新機能

---

## 2026-11-20

### AIと「神」になって、仮想世界の住人を1万年見守るゲームを作った【Claude】

Claude を使って仮想世界シミュレーションゲームを開発した事例。プレイヤーが神様となり AI と共に世界を創造し、住人の進化を観察する。「謎解きモード」では暗号を仕込んで住人が解読するか検証し、「歴史シミュレーションモード」では人類の進化を 1 万年にわたって観察できる。世界設定は AI が候補を提示してくれるため、初心者でも楽しめる設計。

- **ソース**: [Qiita claude](https://qiita.com/yusuke0511/items/932cad17220301167e62)
- **重要度**: 4/10
- **タグ**: claude-api, cowork, 新機能

---

## 2026-11-19

### 色を仕込んで一本燃やす、ブラウザの線香花火を作ってもらいました

Claude（Fable 5.2）を使用してAndroidスマホのみで開発したブラウザベースの線香花火シミュレーター。ユーザーが色を配置し、火が下から上へ昇りながら色を混ぜていく仕組み。index.html 1ファイルのみ、外部ライブラリ不使用で Canvas と Web Audio API を活用。初期版のバグ修正も Claude が対応し、最終的に五段階の燃え方・水面反射・音響効果を実装。

- **ソース**: [Zenn claude](https://zenn.dev/konbu_love/articles/64a97ac8d1153d)
- **重要度**: 4/10
- **タグ**: claude-code, cursor, 新機能

---

## 2026-10-18

### Adobe, Office, Outlook, ElevenLabs: AI is cloning all of it in Rust

Rustで書かれたAI支援オープンソースプロジェクトが急速に拡大。Adobe製品の代替（PhotoCraftなど16.8万GitHub stars獲得）、Microsoft Office互換（Excel 501/523数式対応）、さらにブラウザエンジンBrowseCraftまで登場。100以上のエンタープライズアプリの代替開発が進行中。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1x9dl1f/adobe_office_outlook_elevenlabs_ai_is_cloning_all)
- **重要度**: 6/10
- **タグ**: cowork, claude-code, 新機能

---

## 2026-09-16

### I used Claude to write a CapCut replacement and now people are actually ditching CapCut for it.

開発者がClaude（ファブルモデル）を使用して、わずか3週間でCapCutの代替となる動画編集ツール「Concat」を開発。GitHubで既に10,000ダウンロードを達成し、実際にCapCutから乗り換えるユーザーが出ている。技術スタックはRust、Slint、GPUシェーダーで、完全無料のオープンソースプロジェクト。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1wgu8g3/i_used_claude_to_write_a_capcut_replacement_and)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, 新機能

---

### TempleOS running inside the in-game monitors of Half Life 1

Half-Life 1のゲーム内モニターでTempleOSを実行するプロジェクト。QEMUでTempleOSインスタンスを起動し、VNCでゲーム内画面にストリーミング表示、実際にタイプ入力も可能。Claude は VNCクライアント、QEMU起動、入力配線を適切に処理したが、1998年製のGoldSrcエンジンのOpenGLフック実装では苦戦し、開発者が手動修正した。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1wh1t5v/templeos_running_inside_the_ingame_monitors_of)
- **重要度**: 4/10
- **タグ**: claude-code, cowork, performance

---

## 2026-09-09

### I made a virtual lounge for vibecoders to hang out while claude code is running.

Claude Code を使って開発されたバーチャルラウンジ「Rooftop.chat」が公開された。開発者が Claude Code での作業中に一人で待機する時間が増えたことから、vibecoders（開発者コミュニティ）が交流できる仮想空間を作成。音声・テキストチャット、プール、バーチャル散歩などの機能を備え、18歳以上のユーザーが利用可能。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1wb7190/i_made_a_virtual_lounge_for_vibecoders_to_hang)
- **重要度**: 4/10
- **タグ**: claude-code, cowork, 新機能

---

## 2026-09-07

### Week 6 of making my fishing game entirely with AI

ユーザーがClaude AIを使って釣りゲームを開発している6週目の進捗報告。新たに2つのドッキング場所と3Dシーンを追加し、スタート地点のマップを完成させた。実行ファイルを公開してフィードバックを募集している。前週までの進捗リンクも含まれ、今後はクエスト追加や装備ページ、アイテムシステムの実装が予定されている。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1w9zz9f/week_6_of_making_my_fishing_game_entirely_with_ai)
- **重要度**: 4/10
- **タグ**: claude-code, cowork, 新機能

---

## 2026-09-01

### バイブコーディングにハマって開発してたら、いつの間にかターミナルアプリを作っていた話 #1 きっかけ編

個人開発者がClaude（Anthropic）を活用してMac用ターミナルアプリ「microTerm」を開発した体験記。ノッチにターミナルを埋め込む機能を実現し、SwiftTermをベースにGPU描画による高速化に成功。Warp、Ghostty、iTerm2などとのベンチマーク比較も実施し、近日ローンチ予定。

- **ソース**: [Zenn claude](https://zenn.dev/microai/articles/5566817cd979c2)
- **重要度**: 4/10
- **タグ**: claude-code, mac, cowork

---

## 2026-08-29

### I made a website with Claude where you try to time the market and beat a couch. 100K+ plays later, the couch still wins 62%

Claudeを使って株式市場のタイミングを計るゲーム「Beat the Couch」を開発。ユーザーは10万回以上プレイしたが、単純にバイ&ホールドするソファに対して38%しか勝てなかった。Claudeはデータパイプライン（1928年からのS&P 500データ）、ゲーム全体の単一HTMLファイル、Cloudflareバックエンド、Redditアプリ版まで構築した。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1w1s79z/i_made_a_website_with_claude_where_you_try_to)
- **重要度**: 4/10
- **タグ**: claude-code, cowork, prompt

---

## 2026-08-15

### World of Claudecraft after 2 months of vibe coding

コミュニティが Claude を使った「vibe coding」で2ヶ月間開発したゲーム「World of ClaudeCraft」の進捗報告。グラフィックスが大幅に改善され、多数の機能が追加された。プロジェクトは MIT ライセンスで公開されており、初心者も含めて開発者を歓迎している。Claude がゲーム開発においても強力なツールであることを実証する事例。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1voxq2f/world_of_claudecraft_after_2_months_of_vibe_coding)
- **重要度**: 6/10
- **タグ**: claude-code, cowork, 新機能

---

## 2026-08-13

### I built a watercolor Simulator based on real physics (V2)

RedditユーザーがClaude（記事内で明示的に言及されていないが、r/ClaudeAIサブレッジットへの投稿）を使用して物理ベースの水彩画シミュレーター（sudoaquarelle.com）を構築・改良したプロジェクトを共有。52種類の顔料、Kubelka-Munk理論に基づく色混合予測、塩やアルコール技法などの実験的機能、さらにシミュレーターが描画中に実際の関数呼び出しを表示する「コードモード」を実装。SIGGRAPH論文のCurtis et al.の物理モデルをベースにブラウザで動作し、現在は子供向けバージョンを開発中。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1vn7yk3/i_built_a_watercolor_simulator_based_on_real)
- **重要度**: 4/10
- **タグ**: claude-code, cowork, 新機能

---

## 2026-08-02

### I Turned Hand Gestures into Web Shooting

ユーザーが Claude Opus 4.8 を活用して、手のジェスチャーでウェブを射出するスパイダーヒーローゲームを開発。React と MediaPipe を使用した実装で、現在も開発中のプロジェクト。コミュニティからのフィードバックを求めている段階。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1vdp2iv/i_turned_hand_gestures_into_web_shooting)
- **重要度**: 4/10
- **タグ**: claude-code, opus, cowork

---

## 2026-07-12

### Day 43 of building GTA 6 using claude

開発者がClaudeを使用してGTA風のボクセルスタイルオンラインゲーム「The Flair Game」を43日間かけて開発中。プレイヤーがプロンプトで車・建物・武器を生成でき、NPCがAIエージェントとして動作する動的な世界を構築している。本日のアップデートではキャラクターアニメーション、銀行システム、ショップ改善、NPC改良、パフォーマンス向上を実装し、コミュニティからのフィードバックを求めている。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1uub12j/day_43_of_building_gta_6_using_claude)
- **重要度**: 4/10
- **タグ**: claude-code, cowork, prompt

---

## 2026-06-28

### Day 32 of building GTA 6 using claude

開発者がClaudeを使用してGTAオンラインのボクセルスタイルクローンを32日間かけて構築中。プレイヤーがプロンプトで車、建物、武器を生成でき、NPCは全てAIエージェント。動的な永続的世界の実現を目指し、コミュニティからのフィードバックを求めている。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1ui05sr/day_32_of_building_gta_6_using_claude)
- **重要度**: 4/10
- **タグ**: claude-code, cowork, prompt

---

## 2026-05-23

### Anyone else go way too deep building a personal app just for themselves?

RedditユーザーがClaudeを活用して個人用ダッシュボードPWAを構築した経験を共有。Notion、Google Calendar、Fitbit、Plex等の既存ツールを統合し、タスク・カレンダー・財務・健康・メディア管理を一元化。既存アプリを完全に置き換えるのではなく、必要な情報を集約してアプリ間の移動を削減することに焦点を当てている。コミュニティに対し、同様のプロジェクトで何を置き換え、何を残したか、実際に毎日使う機能は何かを問いかけている。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1tlneww/anyone_else_go_way_too_deep_building_a_personal)
- **重要度**: 4/10
- **タグ**: cowork, claude-code, cursor

---

## 2026-04-25

### I’m a nursing student who built a 660K-page pharmaceutical database using Claude Haiku — solo, on the side

NYU看護学生が Claude Haiku を使用して66万ページの医薬品データベース「The Drug Database」を個人で構築。RxNorm、FDA DailyMed、MED-RT、DrugBankなどの公的ソースから157万件以上の薬物相互作用データを統合し、成分・ブランド名・疾患・薬物クラスを相互に関連付けた分類システムを実現。Claude Haikuが大規模な医療分類処理で重要な役割を果たし、完全無料でサインアップ不要のサービスとして公開中。

- **ソース**: [Reddit r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1sv7fvc/im_a_nursing_student_who_built_a_660kpage)
- **重要度**: 6/10
- **タグ**: haiku, claude-api, cowork

---

## 関連リンク

- [Claude Info トップ](../README.md)

---

## 更新履歴

| 日付 | 内容 |
|------|------|
| 2026-04-25 | 自動生成 |
