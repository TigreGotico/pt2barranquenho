# pt2barranquenho documentation
<!-- agent-hint
covers: the reading order of the docs and one line for each page
source: docs/
generated: no
verify: diff <(ls docs/*.md | grep -v index.md | xargs -n1 basename | sort) <(grep -o '([a-z0-9-]*\.md)' docs/index.md | tr -d '()' | sort -u)
see: ../README.md
-->

`pt2barranquenho` converts European Portuguese (pt-PT) text into Barranquenho, the language of Barrancos on the Portuguese border with Spain, with hand-written rules from two reference books, the *Convenção Ortográfica do Barranquenho* and the *Gramática Básica de Barranquenho* (Gonçalves, Navas, Correia; Universidade de Évora, 2025). No parallel corpus of Barranquenho exists, so the rules are the baseline until native data is available.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/chrf-dark.svg">
  <img alt="chrF2 from copying the Portuguese to the rules: books 40.3 to 85.1, convention_text 59.1 to 94.8, external_respelled 34.2 to 61.7, external 37.1 to 40.8." src="img/chrf.svg">
</picture>

The output follows the spelling and grammar rules of the two books. It is not a native translation: no speaker has reviewed it, and Barranquenho has words and turns of phrase that rules cannot predict.

## Quickstart

```bash
uv pip install -e .
echo "Os meus tios compraram pão." | pt2barranquenho
```

```text
Uh mê tiu compraron pãu.
```

## Pages

| Page | What you get there |
| :--- | :--- |
| [Quickstart](quickstart.md) | install, the command line, the Python call, the browser demo |
| [API](api.md) | `translate` and `word`: what they accept and what they leave unchanged |
| [How it works](how-it-works.md) | the order of the passes and the spelling rules of `word` |
| [Constructions](constructions.md) | the sentence-level rules: pronouns, periphrases, *gostar*, *faz*, the compound perfect, gender |
| [Evaluation](evaluation.md) | the gold sets, the scores and the commands that produce them |
| [Limits](limits.md) | what the rules leave alone and where the books disagree |
| [Contributing](contributing.md) | how to add or change a rule with its citation and its test |

Two reference files sit beside these pages. `rules/README.md` explains the citation ledger and lists the rules that come from Portuguese grammar, not from the books. `gold/README.md` describes each gold set and how it was built.
