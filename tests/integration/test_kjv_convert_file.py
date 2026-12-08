import json

from wordit.bible import Bible
from wordit.kjv_import import convert_file


def test_converted_file_can_be_read_by_bible(tmp_path):
    source = tmp_path / "source.json"
    source.write_text(json.dumps({"John 3:16": "# For God so loved the world"}))
    target = tmp_path / "kjv.json"

    convert_file(source, target)

    bible = Bible.from_file(target)
    assert bible.verse("John", 3, 16) == "For God so loved the world"
