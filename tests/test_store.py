import sqlite3

from apidiff.store import save_result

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


def test_save_result_creates_qwerty_table(tmp_path):
    database = tmp_path / "qwerty.db"
    save_result(SAMPLE_RESULT, database)

    with sqlite3.connect(database) as connection:
        tables = {
            row[0]
            for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table'"
            )
        }
        rows = connection.execute(
            """
            SELECT category, kind, name, old_signature, new_signature
            FROM qwerty
            ORDER BY rowid
            """
        ).fetchall()

    assert "qwerty" in tables
    assert rows == [
        ("added", "function", "pkg.new_function", "", "()"),
        ("removed", "function", "pkg.old_function", "()", ""),
        (
            "changed",
            "function",
            "pkg.greet",
            "(name)",
            "(name, excited=False)",
        ),
    ]


def test_save_result_replaces_previous_rows(tmp_path):
    database = tmp_path / "qwerty.db"
    save_result(SAMPLE_RESULT, database)
    save_result(SAMPLE_RESULT, database)

    with sqlite3.connect(database) as connection:
        count = connection.execute("SELECT COUNT(*) FROM qwerty").fetchone()[0]

    assert count == 3
