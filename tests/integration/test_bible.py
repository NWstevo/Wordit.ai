import pytest

from wordit.bible import VerseNotFoundError


def test_verse_returns_text_for_valid_reference(bible):
    assert bible.verse("John", 3, 16).startswith("For God so loved the world")


def test_verse_raises_for_missing_verse(bible):
    with pytest.raises(VerseNotFoundError):
        bible.verse("John", 3, 72)
