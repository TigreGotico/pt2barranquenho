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


def _limits():
    text = (ROOT / "docs" / "limits.md").read_text(encoding="utf-8")
    section = text.split("## Limits", 1)[1].split("\n---", 1)[0]
    return [b for b in re.split(r"^- ", section, flags=re.MULTILINE)[1:]]


def test_limits_page_lists_15_limits():
    assert len(_limits()) == 15


def test_every_limit_names_a_test_or_an_issue():
    untracked = []
    for bullet in _limits():
        tests = re.findall(r"`(tests/\w+\.py)::(\w+)`", bullet)
        defined = all(re.search(rf"^def {name}\(", (ROOT / path).read_text(encoding="utf-8"), re.MULTILINE)
                      for path, name in tests)
        if not ((tests and defined) or re.search(r"Issue: #\d+\.", bullet)):
            untracked.append(bullet[:60])
    assert not untracked, untracked
