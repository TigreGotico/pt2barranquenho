# AGENTS.md

`pt2barranquenho` is a rule-based translator from European Portuguese to Barranquenho. It has no dependencies. Every rule cites a section of two books.

## Map

| Path | Holds |
| :--- | :--- |
| `pt2barranquenho/__init__.py` | all rules: `translate`, `word` and the closed classes |
| `rules/` | `citations.tsv`, the quoted sections. Edit only with a source |
| `gold/` | the gold sets. Do not edit them |
| `tests/` | the suites; `test_gold.py` checks the rows in `gold/passing.txt` |
| `scripts/` | `evaluate.py`, `benchmark.py`, `verify_citations.py`, `verify_gold.py` |
| `benchmarks/results.json` | scores from `scripts/benchmark.py`, the data of `docs/img/plot_chrf.py` |
| `space/` | the Hugging Face Space page |
| `docs/` | the documentation; start at `docs/index.md` |

## Commands

```bash
uv venv && uv pip install --prerelease=allow -e '.[test]'
.venv/bin/python -m pytest -q
uv run --with sacrebleu --with-editable . python scripts/evaluate.py gold/books.tsv
```

## Rules

- A rule needs a book citation in its comment and a row in `rules/citations.tsv`.
- A rule starts with a failing test in `tests/test_sentences.py`.
- Run the four gold sets before and after a rule change: `docs/contributing.md`.
- The release workflow writes `version.py` and `CHANGELOG.md`.
