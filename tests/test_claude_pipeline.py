import pytest

import scripts.claude_render as claude_render
import scripts.claude_summarize as claude_summarize


def _write_topic(base, category, slug, article_count):
    path = base / category / f"{slug}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("# t\n\n## 2026-01-01\n\n" + "### a\n\n本文\n\n" * article_count, encoding="utf-8")


def test_existing_topic_file_is_matched_exactly(tmp_path, monkeypatch):
    monkeypatch.setattr(claude_render, "CLAUDE_DIR", tmp_path)
    _write_topic(tmp_path, "releases", "claude-code-updates", 1)
    assert claude_render._find_existing_file("releases", "claude-code") is None
    assert claude_render._find_existing_file("releases", "Claude Code Updates").name == "claude-code-updates.md"


def test_major_topics_lists_only_topics_with_enough_articles(tmp_path, monkeypatch):
    monkeypatch.setattr(claude_render, "CLAUDE_DIR", tmp_path)
    _write_topic(tmp_path, "guides", "big-topic", 3)
    _write_topic(tmp_path, "guides", "one-off", 1)
    assert claude_render.list_major_topics(min_articles=3) == {"guides": ["big-topic"]}


def test_summarize_raises_when_every_api_call_fails(fake_client, monkeypatch):
    """モデル廃止などで全件失敗したら、0件の正常終了にせず例外で止める。"""
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    monkeypatch.setattr(claude_summarize, "Anthropic", lambda **kw: fake_client(RuntimeError("404 model retired")))
    monkeypatch.setattr(claude_summarize, "list_major_topics", lambda: {})
    articles = [
        {"title": f"t{i}", "link": f"https://example.com/{i}", "source": f"S{i}", "summary": "s"}
        for i in range(3)
    ]
    with pytest.raises(RuntimeError, match="all 3 API calls failed"):
        claude_summarize.summarize_claude_articles(articles)
