import json

from apidiff.report import render_json, render_markdown

SAMPLE_RESULT = {
    "added": [("function", "pkg.new_function", "()")],
    "removed": [("function", "pkg.old_function", "()")],
    "changed": [
        (
            "function",
            "pkg.greet",
            "(name)",
            "(name, excited=False)",
        ),
    ],
}


def test_render_markdown_contains_sections_and_entries():
    text = render_markdown(SAMPLE_RESULT, "old-version", "new-version")

    assert "# 公共 API 差异报告" in text
    assert "old-version" in text
    assert "new-version" in text
    assert "新增 API：1" in text
    assert "`function` `pkg.new_function` `()`" in text
    assert "`function` `pkg.old_function` `()`" in text
    assert (
        "`function` `pkg.greet`：`(name)` → `(name, excited=False)`"
        in text
    )


def test_render_markdown_shows_empty_sections():
    text = render_markdown(
        {"added": [], "removed": [], "changed": []},
        "old",
        "new",
    )

    assert text.count("（无）") == 3


def test_render_json_round_trip():
    data = json.loads(render_json(SAMPLE_RESULT))

    assert data == {
        "added": [["function", "pkg.new_function", "()"]],
        "removed": [["function", "pkg.old_function", "()"]],
        "changed": [
            [
                "function",
                "pkg.greet",
                "(name)",
                "(name, excited=False)",
            ],
        ],
    }
