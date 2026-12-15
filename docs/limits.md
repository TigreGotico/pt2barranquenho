# Limits
<!-- agent-hint
covers: what the rules do not do and where the books disagree
source: pt2barranquenho/__init__.py; rules/README.md
generated: no
verify: python3 -c "from pt2barranquenho import translate as t; assert t('Tenho cócegas')=='Tenhu cohquilha'"
see: contributing.md
-->

The rules follow two books and cover less than a speaker knows. This page lists what the output gets wrong or leaves alone, so a reader can judge it.

## Example

```python
from pt2barranquenho import translate

translate("Tenho cócegas")     # 'Tenhu cohquilha'
translate("a minha macieira")  # 'a minha maçanêru': minha stays, only the determiner changes
```

## Limits

- Barranquenho has more variation than the books record. The books themselves disagree in places: *aqui* and *aquí*, *treh* and *trêh*, *ele* and *eli*. Issue: #62.
- The rules choose a Barranquenho-specific word only for the 13 nouns the books print. The 2025 dictionary lists many more beside their Portuguese cognates, and context decides which one a speaker uses. Used as a word list, the dictionary lowers the scores. Test: `tests/test_limits.py::test_limit_lexicon_carpinteiro`.
- Gender changes that follow Spanish (*o leite* > *a lêti*) cover only the nouns the books name. The change reaches the determiner just before the noun, not an adjective or a possessive: *a minha macieira* keeps *minha*. Issue: #63.
- A word keeps its spelling when it has a letter or a sequence Portuguese does not use (*k*, *w*, *y*, *ll*, *th*, *hn*, a final *t*), because the Gramática keeps the spelling of imported names. Initials (*E.*), names with an apostrophe (*O'Neill*) or a capital inside (*McMaster*), and words that start with *s* and a consonant (*Stefan*) also stay. An imported name spelled like a Portuguese word still changes: *Lars* gives *Lar*. Test: `tests/test_limits.py::test_limit_imported_toponym_valverde`.
- *gostar* loses *de* and takes a dative pronoun before a 3rd person form (*le gohta tomá*). In *gostava* and *gostaria*, the 1st and 3rd persons look alike. At the start of a clause the rules choose the polite 1st person of pt-PT (*Me gohtaba sabê*), and after a noun the 3rd person (*U mê abô le gohtaba pehcá*). A 3rd person pronoun liked goes with the *de*. The Gramática prints *guhtô*, a past form, for *porque gostamos dela*, and the rules give *nuh gohta*. A 1st or 2nd person liked keeps *de* and the Portuguese verb (*gohtu muntu de ti*), because the books print no form for it. Test: `tests/test_limits.py::test_limit_gostar_past_form`.
- A preterite takes *ter* + participle (*oji tenhu compradu*) only next to *hoje*, *este ano* or a similar span of time, and only in the 1st and 3rd person singular. Other uses of the compound perfect, such as *Aquí tenhu conhecidu muita genti*, depend on meaning. Test: `tests/test_limits.py::test_limit_compound_perfect_without_time_span`.
- Stress comes from the Portuguese accent rules. A word with irregular stress can get the wrong final vowel. Issue: #64.
- The Portuguese spelling does not show vowel quality. A final stressed *e* or *o* before *-r* is closed (*senhô*, *colhê*) except in a short list of words that are open in pt-PT (*mulhé*, *melhó*, *pió*). The noun *colher* is *colhé*, the Convenção form (the Gramática prints *culhé*), after *uma*, a feminine possessive or demonstrative, a contraction such as *na* or *da*, *com a*, and *a* at the start of a clause. In other places, such as *colher de sopa* or *para a colher* (where *a* can be the object pronoun), *colher* stays the verb *colhê*. The code knows *caló* and *capela-mó* only because the books print them. Issue: #67.
- The pronoun *se* and the conjunction *se* are told apart from the neighbouring words. A text of *se* and one imperfect in *-ava* or *-avam* that starts with a vowel is the pronoun before the verb (*se usavam* gives *s'usabon*). Any other fragment, or a pronoun at the start of a clause, gets *si*. Issue: #67.
- The 2nd person singular keeps its *-h* only after *tú* or *te*, and in the irregular forms no noun shares (*ehtáh*, *tinhah*). Without the pronoun, *comes* and *come* look alike to the rules. *eras*, *foras* and *estavas* need *tú* too, because *eras* and *foras* are also nouns. Test: `tests/test_limits.py::test_limit_second_person_without_pronoun`.
- Only the present indicative of the 2nd person plural (*vós comeis* gives *bóh comeih*) is translated, for the seven verbs of the Gramática tables. Portuguese from Portugal uses *vocês* in its place, and the other tenses and verbs keep the rules for a word without a table form. Issue: #67.
- `tests/test_paradigms.py` checks every person the Gramática tables print for *amá*, *comê*, *partí*, *sê*, *ehtá*, *abê* and *tê*, except the forms where the books disagree. `tests/test_closed_classes.py` does the same for the pronoun, possessive, demonstrative, relative, indefinite and numeral tables. The forms where the books disagree have no test. Issue: #65.
- *-amos* becomes *-emu*, except in the present subjunctive of the verbs in a closed list of stems (*comamu*, *partamu*). A subjunctive outside the list gets *-emu*. Issue: #70.
- *foi*, *foram* + infinitive count as *ir* only at the start of a clause or after a subject pronoun or an adverb, because they are also forms of *ser*. Test: `tests/test_limits.py::test_limit_foi_plus_infinitive_after_a_noun`.
- No native speaker has reviewed the output. Issue: #66.

---
[← Evaluation](evaluation.md) · [Home](index.md) · [Contributing →](contributing.md)
