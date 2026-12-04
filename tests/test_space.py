"""space/index.html is the page of the demo Space: it installs the newest alpha and its examples are gold rows."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
PAGE = (ROOT / "space" / "index.html").read_text(encoding="utf-8")
GOLD = list(csv.DictReader((ROOT / "gold" / "books.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t"))
EXAMPLES = re.findall(r'^  "(.*)",$', PAGE, re.MULTILINE)


def test_each_example_is_the_portuguese_side_of_a_gold_row():
    assert len(EXAMPLES) == 5
    assert set(EXAMPLES) <= {r["pt"] for r in GOLD}


def test_the_page_installs_the_newest_prerelease_and_shows_its_version():
    assert 'install.callKwargs("pt2barranquenho", {pre: true})' in PAGE
    assert '<span id="version"></span>' in PAGE
    assert 'document.getElementById("version").textContent = "pt2barranquenho " + version' in PAGE
