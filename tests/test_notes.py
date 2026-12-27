"""Tests for note titles."""

import pytest

from acme_notes.notes import normalize_title


def test_normalize_title() -> None:
    assert normalize_title("  My note  ") == "My note"


def test_reject_empty_title() -> None:
    with pytest.raises(ValueError, match="title must not be empty"):
        normalize_title("   ")
