"""Extract public API from Python source files."""

from pathlib import Path

import libcst as cst


def _format_params(params: cst.Parameters) -> str:
    """Render a function's parameter list as text."""
    text = cst.Module([]).code_for_node(params)
    return f"({text})"


def _module_name(root: Path, path: Path) -> str:
    """Return a module name relative to the scanned source root."""
    parts = list(path.relative_to(root).with_suffix("").parts)
    if parts and parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(parts)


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


def extract_directory(root: Path) -> list[tuple[str, str, str]]:
    """Extract qualified public API entries from all Python files under root."""
    root = root.resolve()
    if not root.is_dir():
        raise NotADirectoryError(str(root))

    skipped_directories = {".git", ".venv", "venv", "__pycache__"}
    symbols: list[tuple[str, str, str]] = []

    for path in sorted(root.rglob("*.py")):
        relative = path.relative_to(root)
        if any(
            part in skipped_directories or part.startswith(".")
            for part in relative.parts
        ):
            continue

        module = _module_name(root, path)
        for kind, name, signature in extract_public_api(path):
            qualified_name = f"{module}.{name}" if module else name
            symbols.append((kind, qualified_name, signature))

    return symbols