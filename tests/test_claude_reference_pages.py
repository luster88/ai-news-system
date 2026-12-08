from scripts.build_site import _claude_release_summary_html, _parse_english_date, _sort_model_rows


def _row(model, state, retirement):
    return {"model": model, "state": state, "deprecated": "N/A", "retirement": retirement}


def test_dates_are_read_from_plain_and_qualified_text():
    assert _parse_english_date("January 22, 2027").strftime("%Y-%m-%d") == "2027-01-22"
    assert _parse_english_date("Not sooner than September 28, 2027").strftime("%Y-%m-%d") == "2027-09-28"
    assert _parse_english_date("To be announced") is None


def test_models_are_ordered_by_what_needs_attention_first():
    rows = [
        _row("retired-old", "Retired", "February 19, 2026"),
        _row("active", "Active", "Not sooner than September 28, 2027"),
        _row("deprecated-later", "Deprecated", "March 1, 2027"),
        _row("retired-recent", "Retired", "November 30, 2026"),
        _row("deprecated-undated", "Deprecated", "To be announced"),
        _row("deprecated-soon", "Deprecated", "January 22, 2027"),
    ]
    assert [r["model"] for r in _sort_model_rows(rows)] == [
        "deprecated-soon", "deprecated-later", "deprecated-undated",
        "active",
        "retired-recent", "retired-old",
    ]


def test_structured_release_summary_becomes_a_list():
    html_text = _claude_release_summary_html("変更点: A を追加。 影響: B が変わる。 必要な対応: なし")
    assert html_text == (
        "<ul><li><strong>変更点</strong>: A を追加。</li>"
        "<li><strong>影響</strong>: B が変わる。</li>"
        "<li><strong>必要な対応</strong>: なし</li></ul>"
    )


def test_unstructured_summary_stays_a_paragraph_and_is_escaped():
    assert _claude_release_summary_html("通常の要約 <b>") == "<p>通常の要約 &lt;b&gt;</p>"
