from datetime import datetime, timedelta, timezone

from scripts.collect import canonicalize_url, is_bad_url, is_recent_enough, keyword_matches


def test_canonicalize_url_drops_query_fragment_and_trailing_slash():
    assert canonicalize_url("https://example.com/a/b/?utm=1#top") == "https://example.com/a/b"


def test_listing_and_translated_pages_are_rejected():
    assert is_bad_url("https://example.com/tag/ai")
    assert is_bad_url("https://nyosegawa.com/en/posts/hukikae")
    assert not is_bad_url("https://nyosegawa.com/posts/hukikae")


def test_github_release_tag_urls_are_kept():
    assert not is_bad_url("https://github.com/anthropics/claude-code/releases/tag/v2.1.339")


def test_is_recent_enough_uses_published_date_then_url_date():
    now = datetime.now(timezone.utc)
    assert is_recent_enough((now - timedelta(days=1)).isoformat())
    assert not is_recent_enough((now - timedelta(days=60)).isoformat())
    assert not is_recent_enough("", url="https://example.com/2020/01/15/old-post")
    # 日付が分からない記事は落とさない
    assert is_recent_enough("", url="https://example.com/post")


def test_keyword_matches_uses_word_boundaries_for_ascii():
    assert keyword_matches("New AI model released", ["ai"])
    assert not keyword_matches("Supply chain update", ["ai"])
    assert keyword_matches("生成AIの活用事例", ["生成ai"])
