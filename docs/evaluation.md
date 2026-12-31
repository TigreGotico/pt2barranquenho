# Evaluation
<!-- agent-hint
covers: the gold sets, the scores and the commands that produce them
source: benchmarks/results.json; scripts/evaluate.py; scripts/benchmark.py
generated: no
verify: python3 -c "import json; r=json.load(open('benchmarks/results.json')); assert r['books']['all']['rules_chrf2']==85.2346"
see: limits.md
-->

Four gold files test the translator. `gold/README.md` describes their columns and how each was built.

![chrF2 from copying the Portuguese to the rules: books 40.3 to 85.2, convention_text 59.1 to 94.8, external_respelled 34.2 to 61.7, external 37.1 to 40.8.](img/chrf.png)

`img/plot_chrf.py` makes this figure from `benchmarks/results.json`, which `scripts/benchmark.py --write` writes. `tests/test_results.py` scores the sets again and checks the file, the table and the figure text against it. `books` is a development set: the rules come from the same books.

| Set | Rows | What it is | Copy the Portuguese: chrF2 | Rules: exact | Rules: chrF2 |
| --- | ---: | --- | ---: | ---: | ---: |
| `gold/books.tsv` | 321 | the examples of the two books, each checked on its page | 40.3 | 0.844 | 85.2 |
| `gold/convention_text.tsv` | 8 | the text the Convenção prints to show the norm applied | 59.1 | 0.250 | 94.8 |
| `gold/external_respelled.tsv` | 34 | sentences from other sources, respelled into the 2025 norm | 34.2 | 0.118 | 61.7 |
| `gold/external.tsv` | 36 | the 34 sentences of `external_respelled.tsv` and two more (`x006`, `x033`), in their published spelling | 37.1 | 0.000 | 40.8 |

"Exact" accepts the reference or any alternative the books print, after lowercasing. chrF2 is corpus chrF from sacrebleu. "Copy the Portuguese" scores the input unchanged, as a floor.

## What each set measures

- `books.tsv` is a development set. The rules come from the same books, so its score measures how well the rules cover the books, not how well they translate unseen text.
- `convention_text.tsv` is the best test of running text. The rules were not written from it, but three rule fixes came from its errors: Roman numerals, hyphenated compounds and *tamén*. It is also short. Its Barranquenho is the authors' own rendering of a Portuguese original. The Portuguese is a municipal description of the Igreja Matriz.
- The two external sets are the only text the rules were not built from. Most of it predates the 2025 norm, and its Portuguese is often a free gloss. The respelled set keeps each speaker's words and grammar and changes only the spelling, following the Convenção. The difference between the two sets shows how much of the error is spelling.
- An AI agent (Claude Opus 5.5), not a native speaker, checked every row of the respelled set against the Convenção and the Gramática (`gold/external_respelled_review.tsv`). The set is not native-reviewed. The respelling follows the same norm as the rules, so its scores are higher than those of `external.tsv`. Only the differences in words and grammar are evidence that the respelling did not create.

A full test needs everyday Portuguese sentences that native speakers translate into the 2025 spelling. No such set exists yet. `gold/native_todo.tsv` is the sheet for it: 87 sentences of the OVOS voice assistant with the output of the rules and an empty column for the speaker. No speaker has filled it, so nothing scores against it.

## Commands

```bash
# Scores, by subset, for one gold file
uv run --with sacrebleu --with-editable . python scripts/evaluate.py gold/books.tsv

# The same, with every row the rules get wrong
uv run --with sacrebleu --with-editable . python scripts/evaluate.py gold/convention_text.tsv --errors

# Check that each gold pair is printed on its cited page
python scripts/verify_gold.py gold/books.tsv convencao=<Convenção PDF> gramatica=<Gramática PDF>
```

## Tests

`tests/` holds 15 files:

| File | What it checks |
| --- | --- |
| `test_citations.py` | each example pair in `rules/citations.tsv` translates as printed, and the code and the ledger cite the same sections |
| `test_paradigms.py` | every person of the seven verb tables of the Gramática (*amá*, *comê*, *partí*, *sê*, *ehtá*, *abê*, *tê*), except where the books disagree |
| `test_closed_classes.py` | the 118 forms of the pronoun, possessive, demonstrative, relative, indefinite and numeral tables |
| `test_grammar_tables.py` | the paradigms and closed-class tables printed in the Gramática, table by table |
| `test_gold.py` | every gold row listed in `gold/passing.txt` keeps translating to its reference or an alternative |
| `test_sentences.py` | ordinary sentences, one rule or one condition each |
| `test_protected_tokens.py` | web addresses, e-mail addresses, file paths and slot-like tokens pass through unchanged |
| `test_results.py` | each cell of the score table on this page equals `benchmarks/results.json` |
| `test_cli.py` | the command translates each line of standard input and keeps its indentation |
| `test_space.py` | the demo page installs the newest alpha, and its examples are rows of `gold/books.tsv` |
| `test_native_sheet.py` | the filter that selects the sentences of `gold/native_todo.tsv`, and that the sheet holds the current output of the rules and no answer |
| `test_limits.py` | each known limit of `docs/limits.md` that has a printed correct form; each stays an expected failure until the rules handle it |
| `test_linear_time.py` | a text of 20000 short tokens translates in under one second |
| `test_release_workflow.py` | no translation rule: the GitHub workflow that publishes an alpha after a merge starts on `pull_request_target`, which also works for a pull request from a fork |
| `test_docs.py` | the file table on this page lists every file of `tests/`, and the count in the sentence above it is the number of those files |

```bash
uv run --with pytest --with sacrebleu --with-editable . python -m pytest -q
```

---
[← Constructions](constructions.md) · [Home](index.md) · [Limits →](limits.md)
