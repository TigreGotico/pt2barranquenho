"""The test-file table of docs/evaluation.md lists every file of tests/, and its count matches."""
import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
SECTION = (ROOT / "docs" / "evaluation.md").read_text(encoding="utf-8").split("## Tests", 1)[1]
COUNT = int(re.search(r"`tests/` holds (\d+) files:", SECTION).group(1))
LISTED = re.findall(r"^\| `(test_\w+\.py)` \|", SECTION, re.MULTILINE)
FILES = {p.name for p in (ROOT / "tests").glob("*.py")}


def test_the_table_lists_every_test_file():
    assert set(LISTED) == FILES


def test_the_count_in_the_sentence_is_the_number_of_test_files():
    assert COUNT == len(FILES)
