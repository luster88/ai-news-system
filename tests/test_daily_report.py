import scripts.summarize as summarize
from scripts.render_markdown import _render_article_lines


def _article(**extra):
    return {"source": "OpenAI News", "link": "https://example.com/a", "importance_score": 8, "summary_ja": "要約", **extra}


def test_source_type_and_other_reports_are_rendered():
    lines = _render_article_lines(_article(
        kind="official",
        also_reported=[
            {"source": "The Verge AI", "title": "Verge の記事", "link": "https://example.com/v"},
            {"source": "TechCrunch AI", "title": "TC の記事", "link": "https://example.com/t"},
        ],
    ))
    assert "- Type: 公式" in lines
    assert "- Also reported by: 2 sources" in lines
    assert "  - The Verge AI: [Verge の記事](https://example.com/v)" in lines


def test_plain_article_has_no_type_or_other_reports_lines():
    lines = _render_article_lines(_article())
    assert not any(l.startswith(("- Type:", "- Also reported by")) for l in lines)


def test_recent_topics_are_listed_once_and_offered_in_the_prompt(monkeypatch):
    monkeypatch.setattr(summarize, "load_past_articles", lambda: [
        {"topic_id": "nvidia-ceo-resignation", "title": "フアンCEOが辞任"},
        {"topic_id": "nvidia-ceo-resignation", "title": "別媒体の同じ話題"},
        {"topic_id": "", "title": "トピックなし"},
        {"topic_id": "gemini-4-release", "title": "Gemini 4 発表"},
    ])
    block = summarize._recent_topics_block()
    assert block.splitlines() == [
        "- nvidia-ceo-resignation: フアンCEOが辞任",
        "- gemini-4-release: Gemini 4 発表",
    ]

    article = {"title": "フアンCEOが復帰", "link": "https://example.com/x", "summary": "s"}
    with_topics, _ = summarize._build_article_prompt(article, block)
    without_topics, _ = summarize._build_article_prompt(article)
    assert "nvidia-ceo-resignation: フアンCEOが辞任" in with_topics
    assert "直近のトピック" not in without_topics
