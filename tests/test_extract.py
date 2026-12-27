"""Tests for the public API extractor."""
from pathlib import Path

from apidiff.extract import extract_public_api

FIXTURES = Path(__file__).parent / "fixtures"


def test_extract_old_api():
    result = extract_public_api(FIXTURES / "old" / "sample.py")
    assert result == [
        ("function", "greet", "(name)"),
        ("function", "old_function", "()"),
    ]


def test_extract_new_api():
    result = extract_public_api(FIXTURES / "new" / "sample.py")
    assert result == [
        ("function", "greet", "(name, excited=False)"),
        ("function", "new_function", "()"),
    ]