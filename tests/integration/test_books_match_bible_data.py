from wordit.bible import Bible
from wordit.detection import BOOKS


def test_every_detected_book_exists_in_the_bible_data():
    kjv = Bible.from_file("data/kjv.json")
    assert list(kjv.data["books"]) == list(BOOKS)
