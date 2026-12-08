from scripts.build_site import _read_claude_daily_entries

TOPIC_FILE = """---
title: Claude Code Updates
date: '2026-01-01'
---

# Claude Code Updates

---

## 2026-02-10

### 新しい記事

追記された記事の要約。

- **ソース**: [Zenn claude](https://example.com/new)
- **重要度**: 8/10
- **タグ**: claude-code

---

## 2026-01-01

### 低い記事

要約A。

- **ソース**: [Qiita claude](https://example.com/low)
- **重要度**: 3/10

---

### 高い記事

要約B。

- **ソース**: [Anthropic News](https://example.com/high)
- **重要度**: 9/10

---

## 関連リンク

### これは記事ではない

- [Claude Info トップ](../README.md)
"""


def test_articles_are_regrouped_by_the_day_they_were_added(tmp_path):
    md_file = tmp_path / "claude-code-updates.md"
    md_file.write_text(TOPIC_FILE, encoding="utf-8")

    daily = _read_claude_daily_entries([("releases", "claude-code-updates", md_file)])

    # 作成日（2026-01-01）より後に追記された記事も、追記した日の下に入る
    assert sorted(daily) == ["2026-01-01", "2026-02-10"]
    assert daily["2026-02-10"][0] == {
        "title": "新しい記事",
        "summary": "追記された記事の要約。",
        "source": "Zenn claude",
        "link": "https://example.com/new",
        "score": 8,
        "category": "releases",
        "slug": "claude-code-updates",
    }
    # 同じ日の中は重要度順。日付以外の見出し以降は記事として扱わない
    assert [e["title"] for e in daily["2026-01-01"]] == ["高い記事", "低い記事"]
