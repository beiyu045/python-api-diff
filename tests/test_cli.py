import json
import sqlite3
from pathlib import Path

from apidiff.cli import main

FIXTURES = Path(__file__).parent / "fixtures"


def test_cli_writes_reports_and_database(tmp_path):
    json_path = tmp_path / "out" / "report.json"
    markdown_path = tmp_path / "out" / "report.md"
    database_path = tmp_path / "out" / "qwerty.db"

    exit_code = main([
        "--old",
        str(FIXTURES / "old"),
        "--new",
        str(FIXTURES / "new"),
        "--old-label",
        "old-version",
        "--new-label",
        "new-version",
        "--json",
        str(json_path),
        "--markdown",
        str(markdown_path),
        "--db",
        str(database_path),
    ])

    assert exit_code == 0
    assert json_path.exists()
    assert markdown_path.exists()
    assert database_path.exists()

    data = json.loads(json_path.read_text(encoding="utf-8"))
    assert data["added"] == [["function", "sample.new_function", "()"]]
    assert data["removed"] == [["function", "sample.old_function", "()"]]
    assert data["changed"] == [[
        "function",
        "sample.greet",
        "(name)",
        "(name, excited=False)",
    ]]

    markdown = markdown_path.read_text(encoding="utf-8")
    assert "old-version" in markdown
    assert "new-version" in markdown

    with sqlite3.connect(database_path) as connection:
        count = connection.execute("SELECT COUNT(*) FROM qwerty").fetchone()[0]

    assert count == 3
