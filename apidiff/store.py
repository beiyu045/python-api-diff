"""Store API comparison results in a SQLite database."""

from contextlib import closing
from pathlib import Path
import sqlite3


def save_result(
    result: dict[str, list[tuple[str, ...]]],
    db_path: Path,
) -> None:
    """Save one comparison result into the qwerty table."""
    db_path = db_path.resolve()
    db_path.parent.mkdir(parents=True, exist_ok=True)

    rows: list[tuple[str, str, str, str, str]] = []

    for kind, name, signature in result["added"]:
        rows.append(("added", kind, name, "", signature))

    for kind, name, signature in result["removed"]:
        rows.append(("removed", kind, name, signature, ""))

    for kind, name, old_signature, new_signature in result["changed"]:
        rows.append(("changed", kind, name, old_signature, new_signature))

    with closing(sqlite3.connect(db_path)) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS qwerty (
                category TEXT NOT NULL,
                kind TEXT NOT NULL,
                name TEXT NOT NULL,
                old_signature TEXT NOT NULL,
                new_signature TEXT NOT NULL
            )
            """
        )
        connection.execute("DELETE FROM qwerty")
        connection.executemany(
            "INSERT INTO qwerty VALUES (?, ?, ?, ?, ?)",
            rows,
        )
        connection.commit()
