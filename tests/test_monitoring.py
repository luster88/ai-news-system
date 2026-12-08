from datetime import datetime, timedelta, timezone

from scripts.metrics import check_health
from scripts.model_status import model_warnings, parse_model_status

STATUS_PAGE = """
## Model status

| API model name | Current state | Deprecated | Retired |
| :--- | :--- | :--- | :--- |
| claude-sonnet-5-5 | Active | N/A | Not sooner than September 28, 2027 |
| claude-opus-4-5-20251101 | Deprecated | November 23, 2026 | January 22, 2027 |
| claude-sonnet-4-5-20250929 | Retired | September 30, 2026 | November 30, 2026 |

| Retirement date | Deprecated model | Recommended replacement |
| November 30, 2026 | `claude-sonnet-4-5-20250929` | `claude-sonnet-5-5` |
"""


def _entry(body_total=10, selected=5):
    return {
        "collection": {"total_raw": 100, "by_source": {"A": 5}},
        "body_fetch": {"total": body_total, "success_rate": 0.9},
        "summarization": {"selected": selected},
    }


def _day(offset):
    return (datetime.now(timezone.utc) - timedelta(days=offset)).strftime("%Y-%m-%d")


def _types(data):
    return {w["type"] for w in check_health(data)}


def test_healthy_run_has_no_warnings():
    assert check_health({_day(0): _entry()}) == []


def test_missing_recent_runs_are_reported():
    assert "stale" in _types({_day(9): _entry()})


def test_zero_summaries_after_fetching_articles_is_reported():
    assert "zero_output" in _types({_day(0): _entry(selected=0)})
    # 新着が無くて何も取得していない日は警告しない
    assert "zero_output" not in _types({_day(0): _entry(body_total=0, selected=0)})


def test_zero_streak_ignores_days_before_a_source_was_added():
    new_source_day = _entry()
    new_source_day["collection"]["by_source"] = {"A": 5, "New": 0}
    data = {_day(0): new_source_day, _day(1): _entry(), _day(2): _entry()}
    assert "zero_streak" not in _types(data)

    for offset in (1, 2):
        data[_day(offset)]["collection"]["by_source"] = {"A": 5, "New": 0}
    assert "zero_streak" in _types(data)


def test_model_status_table_is_parsed():
    rows = parse_model_status(STATUS_PAGE)
    assert [r["state"] for r in rows] == ["Active", "Deprecated", "Retired"]


def test_model_warnings_cover_active_deprecated_retired_and_unknown():
    rows = parse_model_status(STATUS_PAGE)
    assert model_warnings(rows, ["claude-sonnet-5-5"]) == []
    assert "January 22, 2027 に廃止予定" in model_warnings(rows, ["claude-opus-4-5"])[0]
    # 日付なしの別名でも日付付き ID の行に対応づく
    assert "廃止済み" in model_warnings(rows, ["claude-sonnet-4-5"])[0]
    assert "見つかりません" in model_warnings(rows, ["claude-unknown-9"])[0]


def test_unreadable_status_page_is_reported():
    assert "読み取れませんでした" in model_warnings([], ["claude-sonnet-5-5"])[0]
