"""The score table of docs/evaluation.md holds the numbers of benchmarks/results.json."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
RESULTS = json.loads((ROOT / "benchmarks" / "results.json").read_text(encoding="utf-8"))
PAGE = (ROOT / "docs" / "evaluation.md").read_text(encoding="utf-8")
# | `gold/<set>.tsv` | rows | what it is | copy chrF2 | rules exact | rules chrF2 |
ROWS = re.findall(r"^\| `gold/(\w+)\.tsv` \| (\d+) \| [^|]+ \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|$", PAGE, re.MULTILINE)


def test_the_page_has_a_row_for_each_set_of_the_result_file():
    assert [r[0] for r in ROWS] == list(RESULTS)


def test_each_cell_of_the_page_equals_the_result_file():
    for name, rows, copy_chrf2, rules_exact, rules_chrf2 in ROWS:
        r = RESULTS[name]["all"]
        assert (rows, copy_chrf2, rules_exact, rules_chrf2) == \
            (str(r["rows"]), f"{r['copy_chrf2']:.1f}", f"{r['rules_exact']:.3f}", f"{r['rules_chrf2']:.1f}"), name
