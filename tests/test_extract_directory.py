from apidiff.extract import extract_directory


def test_extract_directory_uses_module_qualified_names(tmp_path):
    package = tmp_path / "pkg"
    package.mkdir()
    (package / "__init__.py").write_text("", encoding="utf-8")
    (package / "utils.py").write_text(
        """
def public_func():
    pass


def _hidden():
    pass


class Thing:
    pass
""",
        encoding="utf-8",
    )

    result = extract_directory(package)

    assert result == [
        ("function", "utils.public_func", "()"),
        ("class", "utils.Thing", ""),
    ]
