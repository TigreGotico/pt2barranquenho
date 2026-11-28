# pt2barranquenho documentation

`pt2barranquenho` converts European Portuguese (pt-PT) text into Barranquenho, the language of Barrancos on the Portuguese border with Spain. It uses hand-written rules from two reference books, the *Convenção Ortográfica do Barranquenho* and the *Gramática Básica de Barranquenho* (Gonçalves, Navas, Correia; Universidade de Évora, 2025). No parallel corpus of Barranquenho exists, so the rules are the baseline until native data is available.

The output follows the spelling and grammar rules of the two books. It is not a native translation: no speaker has reviewed it, and Barranquenho has words and turns of phrase that rules cannot predict.

| Page | Content |
| --- | --- |
| [Quickstart](quickstart.md) | install, the command line, the Python call, the browser demo |
| [API](api.md) | `translate` and `word`: what they accept and what they leave unchanged |
| [How it works](how-it-works.md) | the order of the passes and the spelling rules of `word` |
| [Constructions](constructions.md) | the sentence-level rules: pronouns, periphrases, *gostar*, *faz*, the compound perfect, gender |
| [Evaluation](evaluation.md) | the gold sets, the scores and the commands that produce them |
| [Limits](limits.md) | where the rules can give a wrong form, and why |
| [Contributing](contributing.md) | how to add or change a rule with its citation and its test |

Two reference files sit beside these pages. `rules/README.md` explains the citation ledger and lists the rules that come from Portuguese grammar, not from the books. `gold/README.md` describes each gold set and how it was built. Each rule in the code names the section it comes from, and `rules/citations.tsv` quotes that section with its page.

## Barranquenho

[Barranquenho](https://en.wikipedia.org/wiki/Barranquenho) is the language of Barrancos, a municipality of about 1,500 people on the Portuguese border with Spain. It has a Portuguese base with Andalusian and Extremaduran Spanish features. Portugal recognised it as cultural heritage in 2021, and its first orthographic convention, grammar and dictionary appeared in 2025.

## Sources

- Gonçalves, M. F., Navas, M. V. and Correia, V. M. D. (2025). *Convenção Ortográfica do Barranquenho*. Évora: Universidade de Évora. ISBN 978-972-778-463-9.
- Gonçalves, M. F., Navas, M. V. and Correia, V. M. D. (2025). *Gramática Básica de Barranquenho*. Évora: Universidade de Évora. ISBN 978-972-778-464-6.

## Licence

The code is Apache-2.0. The gold rows quote short examples from the two books and cite them by page. The rights to those texts stay with their authors.
