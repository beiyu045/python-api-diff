"""Extract public API from Python source files."""

from pathlib import Path

import libcst as cst


def _format_params(params: cst.Parameters) -> str:
    """Render a function's parameter list as text."""
    text = cst.Module([]).code_for_node(params)
    return f"({text})"


def extract_public_api(path: Path) -> list[tuple[str, str, str]]:
    """Return public top-level functions and classes with signatures."""
    source = path.read_text(encoding="utf-8")
    module = cst.parse_module(source)

    symbols: list[tuple[str, str, str]] = []

    for statement in module.body:
        if isinstance(statement, cst.FunctionDef):
            if not statement.name.value.startswith("_"):
                symbols.append((
                    "function",
                    statement.name.value,
                    _format_params(statement.params),
                ))
        elif isinstance(statement, cst.ClassDef):
            if not statement.name.value.startswith("_"):
                symbols.append(("class", statement.name.value, ""))

    return symbols