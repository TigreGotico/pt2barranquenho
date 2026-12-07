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


def test_the_result_file_equals_a_fresh_scoring_of_the_gold_sets():
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    from benchmark import compute
    assert compute() == RESULTS


def test_the_figure_text_holds_the_numbers_of_the_result_file():
    alt = re.search(r'!\[([^\]]+)\]\(img/chrf\.png\)', PAGE).group(1)
    expected = "chrF2 from copying the Portuguese to the rules: " + ", ".join(
        f"{name} {RESULTS[name]['all']['copy_chrf2']:.1f} to {RESULTS[name]['all']['rules_chrf2']:.1f}"
        for name in ("books", "convention_text", "external_respelled", "external")) + "."
    assert alt == expected


def test_the_page_names_the_rows_that_only_external_has():
    def ids(name):
        return {line.split("\t")[0] for line in (ROOT / "gold" / f"{name}.tsv").read_text(encoding="utf-8").splitlines()[1:]}
    extra = sorted(ids("external") - ids("external_respelled"))
    assert ids("external_respelled") < ids("external")
    row = next(line for line in PAGE.splitlines() if line.startswith("| `gold/external.tsv`"))
    assert f"{len(ids('external_respelled'))} sentences" in row
    assert all(f"`{i}`" in row for i in extra)
