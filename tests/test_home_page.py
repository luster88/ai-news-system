from scripts.build_site import _home_card, _section_headings

REPORT = """# AI News Daily

## 今日の総括
- 総括

## 注目3件
### 1. 一つ目の記事
- Summary: a
### 2. 二つ目の記事
### 3. 三つ目の記事

## US
### 1. 一つ目の記事
### 2. US だけの記事
"""


def test_top_stories_are_read_from_their_section_only():
    assert _section_headings(REPORT, "注目3件") == ["一つ目の記事", "二つ目の記事", "三つ目の記事"]
    assert _section_headings(REPORT, "US", limit=1) == ["一つ目の記事"]


def test_missing_section_gives_no_headings():
    assert _section_headings(REPORT, "今週のハイライト") == []


def test_home_card_escapes_titles():
    card = _home_card("今日の3件", ["A <b> & C"], "news/x/index.html", "日報を読む")
    assert "・A &lt;b&gt; &amp; C" in card
    assert 'href="news/x/index.html"' in card
