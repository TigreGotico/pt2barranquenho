"""Score the rules and the copy floor on every gold set.

    uv run --with sacrebleu --with-editable . python scripts/benchmark.py --write   # rewrite benchmarks/results.json
    uv run --with sacrebleu --with-editable . python scripts/benchmark.py --check   # fail if the file is stale
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from evaluate import score  # noqa: E402

from pt2barranquenho import translate  # noqa: E402

ROOT = Path(__file__).parent.parent
SETS = ["books", "convention_text", "external_respelled", "external"]


def compute():
    results = {}
    for name in SETS:
        rows = list(csv.DictReader((ROOT / "gold" / f"{name}.tsv").read_text(encoding="utf-8").splitlines(),
                                   delimiter="\t"))
        hyps = {"copy": [r["pt"] for r in rows], "rules": [translate(r["pt"]) for r in rows]}
        groups = defaultdict(list)
        for i, r in enumerate(rows):
            groups["all"].append(i)
            groups[f"kind={r['kind']}"].append(i)
            groups[f"class={r['class']}"].append(i)
        results[name] = {}
        for group, idx in groups.items():
            cell = {"rows": len(idx)}
            for system, h in hyps.items():
                exact, chrf = score([rows[i] for i in idx], [h[i] for i in idx])
                cell[f"{system}_exact"] = round(exact, 4)
                cell[f"{system}_chrf2"] = round(chrf, 4)
            results[name][group] = cell
    return results


def main():
    results = compute()
    out = ROOT / "benchmarks" / "results.json"
    if "--check" in sys.argv:
        if json.loads(out.read_text(encoding="utf-8")) != results:
            sys.exit(f"{out.relative_to(ROOT)} is stale: run with --write")
        print(f"sets checked {len(results)}: {out.relative_to(ROOT)} is current")
    elif "--write" in sys.argv:
        out.write_text(json.dumps(results, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"sets in {len(SETS)}, sets out {len(results)} -> {out.relative_to(ROOT)}")
    else:
        sys.exit("pass --write or --check")


if __name__ == "__main__":
    main()
