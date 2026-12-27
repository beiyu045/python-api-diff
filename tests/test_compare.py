from pathlib import Path

from apidiff.compare import compare_api
from apidiff.extract import extract_public_api

FIXTURES = Path(__file__).parent / "fixtures"


def test_compare_reports_added_removed_and_changed():
    old = extract_public_api(FIXTURES / "old" / "sample.py")
    new = extract_public_api(FIXTURES / "new" / "sample.py")

    result = compare_api(old, new)

    assert result == {
        "added": [("function", "new_function", "()")],
        "removed": [("function", "old_function", "()")],
        "changed": [
            (
                "function",
                "greet",
                "(name)",
                "(name, excited=False)",
            ),
        ],
    }


def test_compare_identical_apis():
    old = extract_public_api(FIXTURES / "old" / "sample.py")

    result = compare_api(old, old)

    assert result == {
        "added": [],
        "removed": [],
        "changed": [],
    }
