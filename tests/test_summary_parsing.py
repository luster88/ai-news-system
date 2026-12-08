import json

from scripts.claude_summarize import _safe_parse_claude_json
from scripts.summarize import _safe_parse_summary_json
from scripts.utils import clean_json_text


def test_clean_json_text_strips_code_fences():
    assert clean_json_text('```json\n{"a": 1}\n```') == '{"a": 1}'


def test_news_summary_is_parsed_and_normalized():
    raw = json.dumps({
        "summary": " 要約 ",
        "why_it_matters": "重要",
        "importance_score": "7",
        "tags": ["LLM", "存在しないタグ"],
        "topic_id": "OpenAI Sora_Shutdown",
    })
    parsed = _safe_parse_summary_json(raw)
    assert parsed["summary"] == "要約"
    assert parsed["importance_score"] == 7
    assert parsed["tags"] == ["LLM"]
    assert parsed["topic_id"] == "openai-sora-shutdown"


def test_broken_news_summary_is_marked_as_parse_failure():
    parsed = _safe_parse_summary_json("これは JSON ではありません")
    assert parsed["summary"].startswith("[解析失敗]")
    assert parsed["importance_score"] == 1


def test_claude_summary_falls_back_to_valid_category_and_clamps_score():
    raw = json.dumps({
        "summary": "要約",
        "category": "unknown-category",
        "subcategory": "Claude Code",
        "tags": ["mcp", "bogus"],
        "importance_score": 42,
    })
    parsed = _safe_parse_claude_json(raw)
    assert parsed["category"] == "ecosystem"
    assert parsed["subcategory"] == "claude-code"
    assert parsed["tags"] == ["mcp"]
    assert parsed["importance_score"] == 10
