import scripts.claude_summarize as claude_summarize
import scripts.summarize as summarize
from scripts.utils import rank_articles


def _articles(n, source="S", region="us"):
    return [
        {"title": f"t{i}", "link": f"https://example.com/{source}/{i}", "source": source, "region": region, "summary": ""}
        for i in range(1, n + 1)
    ]


def test_rank_articles_orders_by_score_and_keeps_feed_order_on_ties(fake_client):
    articles = _articles(4)
    ranked = rank_articles(fake_client({"scores": {"1": 3, "2": 9, "3": 3, "4": 6}}), articles, "m", "基準")
    assert [a["title"] for a in ranked] == ["t2", "t4", "t1", "t3"]
    assert ranked[0]["triage_score"] == 9


def test_rank_articles_falls_back_to_feed_order_when_the_call_fails(fake_client):
    articles = _articles(4)
    assert rank_articles(fake_client(RuntimeError("boom")), articles, "m", "基準") == articles
    assert rank_articles(fake_client("not json"), articles, "m", "基準") == articles


def test_rank_articles_falls_back_when_most_scores_are_missing(fake_client):
    articles = _articles(10)
    ranked = rank_articles(fake_client({"scores": {"1": 9, "2": 8}}), articles, "m", "基準")
    assert ranked == articles
    assert "triage_score" not in ranked[0]


def test_duplicate_reports_are_merged_into_the_best_scored_article(fake_client):
    articles = _articles(4)
    articles[2]["source"] = "Other"
    reply = {"scores": {"1": 5, "2": 4, "3": 8, "4": 6}, "groups": [[1, 3, 4]]}
    ranked = rank_articles(fake_client(reply), articles, "m", "基準", group_duplicates=True)

    assert [a["title"] for a in ranked] == ["t3", "t2"]
    assert [r["title"] for r in ranked[0]["also_reported"]] == ["t1", "t4"]
    assert "also_reported" not in ranked[1]


def test_official_source_represents_a_group_on_equal_scores(fake_client):
    articles = _articles(2)
    articles[1]["kind"] = "official"
    reply = {"scores": {"1": 7, "2": 7}, "groups": [[1, 2]]}
    ranked = rank_articles(fake_client(reply), articles, "m", "基準", group_duplicates=True)
    assert [a["title"] for a in ranked] == ["t2"]


def test_invalid_groups_are_ignored(fake_client):
    articles = _articles(3)
    reply = {"scores": {"1": 5, "2": 5, "3": 5}, "groups": [[1], [2, 99], "x", [3, 3]]}
    ranked = rank_articles(fake_client(reply), articles, "m", "基準", group_duplicates=True)
    assert len(ranked) == 3
    assert not any(a.get("also_reported") for a in ranked)


def test_groups_are_not_merged_unless_requested(fake_client):
    articles = _articles(2)
    reply = {"scores": {"1": 5, "2": 5}, "groups": [[1, 2]]}
    assert len(rank_articles(fake_client(reply), articles, "m", "基準")) == 2


def test_news_selection_keeps_per_source_cap_and_region_rotation():
    # 高得点順に並んだ入力（採点後の状態）: us の同一ソース 5 件のあとに jp が 2 件
    articles = _articles(5, source="A", region="us") + _articles(2, source="B", region="jp")
    selected = summarize._select_articles_for_summary(articles)
    from_a = [a for a in selected if a["source"] == "A"]
    assert len(from_a) == summarize.MAX_PER_SOURCE
    assert [a["title"] for a in from_a] == ["t1", "t2", "t3"]
    assert len([a for a in selected if a["source"] == "B"]) == 2


def test_claude_selection_keeps_per_source_cap():
    articles = _articles(10, source="A") + _articles(1, source="B")
    selected = claude_summarize._select_articles(articles)
    assert len([a for a in selected if a["source"] == "A"]) == claude_summarize.MAX_PER_SOURCE
    assert selected[-1]["source"] == "B"
