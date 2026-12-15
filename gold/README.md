# Gold data

## books.tsv

`books.tsv` holds 321 pairs of European Portuguese and Barranquenho. Every pair is an example printed in the *Convenção Ortográfica do Barranquenho* (2025) or the *Gramática Básica de Barranquenho* (2025).

| Column | Content |
| --- | --- |
| `id` | `b001` to `b321` |
| `pt` | the Portuguese, as the book glosses it |
| `barr` | the Barranquenho, as printed |
| `alt` | other forms the books print for the same Portuguese, separated by `|` |
| `pages` | PDF pages: `c` for the Convenção, `g` for the Gramática, separated by `;` |
| `kind` | `word`, `phrase` or `sentence` |
| `class` | `regular`, `syntax`, `lexical` or `idiom` |
| `note` | a misprint, a disagreement between the books, or a construction |

**How it was built.** `scripts/extract_book_pairs.py` reads the glosses (`biba, dedu (pt. 'viva, dedo')`) and aligns lists of equal length. The candidates were then checked by hand:

- Rows that the extraction cut badly were dropped or repaired from the page.
- Sentences outside the gloss pattern were added: the syntax examples, the riddles and the expressions.
- Where the two books disagree, the more frequent form is the reference and the other goes in `alt`.

`scripts/verify_gold.py` then checks that both the Portuguese and every Barranquenho form appear on a cited page:

```bash
python scripts/verify_gold.py gold/books.tsv convencao=<Convenção PDF> gramatica=<Gramática PDF>
```

**Use.** This is a development set. The rules of `pt2barranquenho` come from the same books, so a score on this set measures coverage of the books, not translation of unseen text.

## external.tsv

`external.tsv` holds 36 pairs from sources outside the 2025 books, in the same columns. `pages` holds the source URL. `note` names the source and its spelling. The sources are a study published by the Câmara Municipal de Barrancos, sayings printed on sugar packets (cited in *Estudis Romànics*, 2021), field transcriptions (CILFR 2018), press quotes and a local blog. Most predate the 2025 convention and use their own spelling, and the Portuguese is often a free gloss. Score this set with chrF only.

## convention_text.tsv

`convention_text.tsv` holds the eight sentences of the text that the Convenção prints under "Aplicação da Convenção" (PDF pages 38 to 40). The Portuguese is a description of the Igreja Matriz from the Câmara Municipal de Barrancos website. The Barranquenho is the authors' rendering in the 2025 spelling. The Portuguese keeps two misprints from the book (*doc.*, *laterias*).

## external_respelled.tsv

`external_respelled.tsv` holds 34 of the 36 rows of `external.tsv`, respelled into the 2025 norm. The respelling changes spelling only and keeps each speaker's words, word order and agreement. `note` keeps the published form. Two rows are left out: x006 has an unreadable word in its source, and x033 is a garbled copy of the saying in x022.

`external_respelled_review.tsv` holds the verdicts of an AI review (Claude Opus 5.5), not a native speaker, of every row against the Convenção, the Gramática and the dictionary: 28 OK, 2 FIX, 4 DOUBT. Both FIX rows were corrected. The DOUBT rows keep the speaker's published form where the norm does not require a change. The set is not native-reviewed.

## native_todo.tsv

`native_todo.tsv` is a sheet for a native speaker. It holds 87 everyday pt-PT sentences from the OVOS voice assistant: what a user says to the assistant, and what the assistant answers. The sentences come from the pt-PT `.dialog` and `.intent` files of 24 OVOS skills and components. Each is a repository of the OpenVoiceOS organisation on GitHub that GitHub lists as Apache-2.0. The `source` column names the repository of each row.

| Column | Content |
| --- | --- |
| `id` | `n002` to `n147`. A removed row keeps its number, so the numbers have gaps |
| `pt` | the Portuguese sentence |
| `rules` | the output of `pt2barranquenho` for that sentence |
| `barr` | empty: the speaker writes the Barranquenho here |
| `area` | the rule area the sentence tests: `gostar`, `faz`, `perfect`, `periphrasis`, `pronoun` or `spelling`. No row of the sheet has the area `faz` or `perfect` |
| `source` | the OpenVoiceOS repository that the sentence comes from |

The speaker writes how a person from Barrancos says the sentence. The `rules` column is only a starting point and can be wrong.

`scripts/native_sheet.py` selected 150 rows from the dialog and intent files that it was given. The script has no list of skills: the files on its command line decide. 61 rows were then removed by hand: 10 from a quote skill, 33 from five repositories that GitHub does not list as Apache-2.0, 3 with a determiner that does not agree, 11 that lean to pt-BR or read badly, and 4 near copies or lines of game narration.

When a speaker fills the sheet, the filled rows go into `native.tsv` in the columns of `books.tsv`, and `native_todo.tsv` and its test are deleted. `native.tsv` is then the first test set that the rules did not see.

## passing.txt

`passing.txt` lists the ids that `pt2barranquenho` translates correctly. `tests/test_gold.py` fails when one of them breaks. When a change fixes more rows, add their ids to the list.

## Rights

The pairs quote the books, cite them by page and stay short. The rights to the texts stay with their authors.
