"""Extract public API from Python source files."""

from pathlib import Path

import libcst as cst


def extract_public_api(path: Path) -> list[tuple[str, str]]:
    """Return public top-level functions and classes as (kind, name) pairs."""
    source = path.read_text(encoding="utf-8")
    module = cst.parse_module(source)

    symbols: list[tuple[str, str]] = []

    for statement in module.body:
        if isinstance(statement, cst.FunctionDef):
            if not statement.name.value.startswith("_"):
                symbols.append(("function", statement.name.value))
        elif isinstance(statement, cst.ClassDef):
            if not statement.name.value.startswith("_"):
                symbols.append(("class", statement.name.value))

    return symbols