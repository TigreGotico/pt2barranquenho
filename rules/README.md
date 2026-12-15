# Rule citations

`citations.tsv` gives the source of each rule in `pt2barranquenho`. It has 112 rows: 58 cite the *Convenção Ortográfica do Barranquenho* and 54 cite the *Gramática Básica de Barranquenho*.

| Column | Content |
| --- | --- |
| `rule` | what the rule does |
| `book` | `Convenção` or `Gramática` |
| `section` | the section number in that book; Gramática sections start with the part (`III 1.1.3`) |
| `pages` | PDF pages, `c` for the Convenção and `g` for the Gramática, separated by `;` |
| `basis` | `rule` when the section states the rule; `example` when the section only prints a form that shows it |
| `quote` | text copied from the cited page |
| `pt`, `barr` | an example pair printed on the cited page, when the book prints one |

Three checks keep the ledger and the code together:

- `scripts/verify_citations.py` checks that the quote and the example pair appear on a cited page.
- `tests/test_citations.py` translates each of the 79 example pairs and expects the printed Barranquenho.
- The same test checks both directions between code and ledger. Every section the ledger names must appear in a code comment. Every "Convenção" or "Gramática" section a comment names must appear in the ledger.

```bash
python scripts/verify_citations.py rules/citations.tsv convencao=<Convenção PDF> gramatica=<Gramática PDF>
```

## Rules without a book source

Some rules come from Portuguese grammar, not from the books, and the code comments mark them "Portuguese":

- `_nuclei` and `_stressed_nucleus` find the stressed syllable by the Portuguese accent rules. The books state their rules by stress, and the Portuguese spelling shows where the stress falls.
- `SUBJECTS`, `PROCLISIS`, `CONJUNCTION_NEXT`, `QUESTION_VERBS` and `SUBJUNCTIVE` tell the pronoun *se* from the conjunction *se*. The Convenção writes them differently (*se*, *si*). The Portuguese input does not mark the difference, so the code decides from the neighbouring words: pt-PT never opens a clause with an atonic pronoun.
- `IR_PAST_AFTER` decides when *foi* + infinitive is *ir* and not *ser*, and `MOTION` when *foram* is a verb of motion.
- An enclitic *-lo* restores the verb's lost *-r* or *-s* (*fazê-lo* > *fazer*).
- `FOREIGN` finds imported words by letters and sequences Portuguese spelling does not use. The Gramática keeps the spelling of imported names (II 2), but its own example *Valverde* has no such letter and still changes.
- Initials, names with an apostrophe or an inner capital, and template slots such as `{name}` pass through unchanged.
- `GOSTAR`, `LIKER` and `NOUN_BEFORE` decide when *gosto* is the verb and who likes. At the start of a clause, *gostava* and *gostaria* take the polite 1st person of pt-PT; after a noun, the 3rd person.
- The *faz* + time rule needs an amount (*faz vinte anos*) that ends the phrase or opens a *que* clause, because *faz anos o João*, *faz bom tempo* and *faz duas horas de ginástica* are a birthday, the weather and a habit.
- `_ongoing_perfect` rewrites only singular preterites next to *hoje* or *este ano*, up to a comma or a subordinate clause. It skips a clause dated with *ontem*, *há* + time or a year, a word after an article, and the *-arei*, *-erei*, *-irei* and *-orei* forms, which can be futures.
- `COLHER_DETERMINERS` and the article rule of `_convert_words` tell the noun *colher* (*colhé*) from the verb (*colhê*): the spelling is the same, and pt-PT shows the noun by its determiner. The article *a* counts at the start of a clause and after *com*, because after *de* or *para* it can be the object pronoun.
- `AVAM_FROM_VOWEL` finds an imperfect in *-ava* or *-avam* that starts with a vowel. A text of *se* and one such form is the pronoun before a verb (*se usavam*, Gramática III 1.1.2, which prints the elision of *se* before a vowel verb). Elsewhere a clause-initial *se* is *si*.
- The 2pl forms of the present indicative in `CLOSED` are the standard pt-PT *vós* forms of the seven verbs; the Gramática tables print the Barranquenho side only.
- `OPEN_R` lists the words whose final stressed *e* or *o* is open in pt-PT (*mulhé*, *melhó*). The Portuguese spelling does not show the quality.

The nouns in `LEXICON` come from the Gramática examples. The *Dicionário de Barranquenho* (2025) has an entry for each one with the same Portuguese gloss, and its corrected edition is the Hugging Face dataset `TigreGotico/dicionario_barranquenho`. Words that the dictionary glosses broadly (*barquinaçu*: queda, rombo, solavanco) are left out.

Numbers, Roman numerals and all-capital acronyms pass through unchanged. This is an implementation choice.

## Where the books disagree

The ledger cites the Convenção where the two books differ, because the Convenção is the spelling norm.

| Portuguese | Convenção | Gramática | Code |
| --- | --- | --- | --- |
| há | *ai* (3.1) | *hai* (III 1.2.5), *á* (the abê table) | *ai*. The Convenção 2.1 rule drops the etymological *h*. |
| se, conjunction | *si* (1.1) | *se* in *se nãu te tibera bindu* (III 1.2.5.3) | *si* |
| tu cantas | *tú labah*: the 2nd person keeps *-h* (2.1) | *tú canta* (IV 1.5) | *-h* |
| muita | *muita genti* (3.1) | *munta* (III 1.1.6, Tabela 9) | *munta*. Convenção 1.8.3 writes the reduced [ũ] as *un*. Gold rows b320 and b321 print *muita* and are not in `passing.txt`; `tests/test_limits.py::test_limit_muita_in_the_convencao_example` records b321. |
| colher, noun | *colhé* (1.2) | *culhé* (II 1.1, the vowel list) | *colhé* |
| hora | no example | *qualqué hora* (III 1.1.6) | *ora*, by the Convenção 2.1 *h* rule |
| qual | *cual* (2.6) | *quà* (III 1.1.7, Tabela 10) | *cual* |
| também | *tamén* (sound table) | *tambén* (III 1.1.2) | *tamén* |
| quatro | *cuatru* (2.4) | *quatru* (III 1.1.8) | *cuatru* |
| estou | *tô* (1.7) | *ehtô* (the ehtá table) | *tô* |
| estive | no example | *ehtubi* (III 1.2.5), *ehtibi* (the ehtá table) | *ehtubi*, as the III 1.2.5 text prints |
| tenhamos, estejamos | no example | *tenhamu* (compound tenses), *tenhemu*, *ehtejemu* (simple tenses); *comamu*, *sejamu*, *ajamu* | *tenhemu*, *ehtejemu*, as the simple-tense tables print |
| comam, partam | no example | *coman*, *partan* (regular tables); *sejon*, *tenhon*, *ehtejon* (irregular tables) | *-on*. The tests leave this person out. |
| está a perceber-me | no example | *m'ehtá a percebé*, and *nuh ehtá bendu* for *está-nos a ver* (IV 1.1, IV 1.3) | the gerund, as IV 1.3 states |
