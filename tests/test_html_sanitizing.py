"""Markdown → HTML 変換で、外部由来のテキストが生の HTML やスクリプトとして出ないことを確かめる。"""

import pytest
from bs4 import BeautifulSoup

from scripts.build_site import _md_to_html, _safe_url


def _soup(md_text):
    return BeautifulSoup(_md_to_html(md_text), "html.parser")


def test_script_block_is_shown_as_text():
    out = _md_to_html("前の段落\n\n<script>alert(1)</script>\n\n後の段落")
    assert "<script" not in out
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in out


def test_inline_html_is_shown_as_text():
    soup = _soup("### 1. タイトル <img src=x onerror=alert(1)>\n\n- Summary: <b>太字</b> <!-- c -->")
    assert soup.find(["img", "b"]) is None
    assert "<img src=x onerror=alert(1)>" in soup.h3.get_text()
    assert "<b>太字</b> <!-- c -->" in soup.li.get_text()


@pytest.mark.parametrize("url", [
    "javascript:alert(1)",
    "JaVaScRiPt:alert(1)",
    " javascript:alert(1)",
    "<java\tscript:alert(1)>",
    "\x01javascript:alert(1)",
    "javascript&#58;alert(1)",
    "j&#x61;vascript:alert(1)",
    "java&Tab;script:alert(1)",
    "vbscript:msgbox(1)",
    "data:text/html,<script>alert(1)</script>",
    "DATA:text/html;base64,PHNjcmlwdD4=",
    "file:///etc/passwd",
])
def test_unsafe_link_schemes_are_neutralized(url):
    soup = _soup(f"[リンク]({url})")
    assert soup.a["href"] == "#"
    assert soup.a.get_text() == "リンク"


def test_unsafe_scheme_with_embedded_newline_is_not_a_live_link():
    soup = _soup("[リンク](java\nscript:alert(1))")
    assert soup.a is None or soup.a["href"] == "#"


def test_unsafe_reference_link_and_image_are_neutralized():
    soup = _soup("[リンク][1] ![画像](javascript:alert(1))\n\n[1]: javascript:alert(1)")
    assert soup.a["href"] == "#"
    assert soup.img["src"] == "#"


@pytest.mark.parametrize("url", [
    "https://example.com/a?b=1&c=2#d",
    "http://example.com/",
    "HTTPS://example.com/",
    "mailto:someone@example.com",
    "../models/index.html",
    "claude-code.md",
    "path/to:colon.html",
    "?q=a:b",
    "#anchor",
])
def test_normal_links_are_kept(url):
    soup = _soup(f"[リンク]({url}) ![画像]({url})")
    assert soup.a["href"] == url
    assert soup.img["src"] == url


def test_autolinks_are_kept():
    soup = _soup("<https://example.com/a> と <someone@example.com>")
    links = [a["href"] for a in soup.find_all("a")]
    assert links == ["https://example.com/a", "mailto:someone@example.com"]


def test_fenced_code_is_rendered_and_escaped():
    out = _md_to_html("```html\n<script>alert(1)</script>\n```")
    assert '<pre><code class="language-html">&lt;script&gt;alert(1)&lt;/script&gt;\n</code></pre>' in out


def test_tables_headings_and_lists_are_rendered():
    soup = _soup(
        "## 見出し\n\n"
        "| モデル | 価格 |\n|---|---|\n| A | **$1** |\n\n"
        "- 一つ目\n- `code` と *強調*\n\n"
        "A &amp; B"
    )
    assert soup.h2["id"]
    assert [th.get_text() for th in soup.find_all("th")] == ["モデル", "価格"]
    assert soup.td.find_next("td").strong.get_text() == "$1"
    assert len(soup.find_all("li")) == 2
    assert soup.code.get_text() == "code"
    assert soup.em.get_text() == "強調"
    assert "A &amp; B" in str(soup)


@pytest.mark.parametrize(
    "url",
    ["javascript:alert(1)", " JaVaScRiPt:alert(1)", "java\tscript:alert(1)", "data:text/html,x", "javascript&#58;alert(1)"],
)
def test_safe_url_は危険なスキームを無効化する(url):
    assert _safe_url(url) == "#"


@pytest.mark.parametrize(
    "url",
    ["https://example.com/a?b=c:d", "http://example.com", "mailto:a@example.com", "../x/index.html", "#top"],
)
def test_safe_url_は通常のURLをそのまま返す(url):
    assert _safe_url(url) == url
