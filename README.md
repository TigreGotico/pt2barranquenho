# pt2barranquenho
<!-- agent-hint
covers: what pt2barranquenho does, how to install it and where the docs are
source: pt2barranquenho/__init__.py; pyproject.toml
generated: no
verify: echo "Os meus tios compraram pão." | pt2barranquenho | grep -q "Uh mê tiu compraron pãu."
see: docs/index.md
-->

`pt2barranquenho` translates European Portuguese text into Barranquenho with hand-written rules. It is a baseline: no parallel corpus of Barranquenho exists to train a statistical model, so the rules come from the language's two reference books.

[Barranquenho](https://en.wikipedia.org/wiki/Barranquenho) is the language of Barrancos, a municipality of about 1,500 people on the Portuguese border with Spain. It has a Portuguese base with Andalusian and Extremaduran Spanish features. Portugal recognised it as cultural heritage in 2021, and its first orthographic convention, grammar and dictionary appeared in 2025.

## Install and use

```bash
uv pip install -e .
echo "A minha mãe disse-me que o leite estava frio." | pt2barranquenho
```

```text
A minha mãi me dissi que a lêti ehtaba friu.
```

```python
from pt2barranquenho import translate, word

translate("Ontem fomos à feira e comprámos três quilos de feijão.")
# 'Onten fomu à fêra i compramu trêh quilu de fejãu.'
word("espanhol")   # 'ehpanhó'
```

A demo runs in the browser at [huggingface.co/spaces/TigreGotico/pt2barranquenho](https://huggingface.co/spaces/TigreGotico/pt2barranquenho). The page in `space/` loads the package with Pyodide, so no server runs the rules. The output is not reviewed by a native speaker.

## Documentation

| Page | Content |
| :--- | :--- |
| [Quickstart](docs/quickstart.md) | install, command line, Python, OVOS dialog files |
| [API](docs/api.md) | `translate` and `word` |
| [How it works](docs/how-it-works.md) | the passes, the spelling rules and a summary by area |
| [Constructions](docs/constructions.md) | pronouns, periphrases, *gostar*, *faz*, the compound perfect, gender |
| [Evaluation](docs/evaluation.md) | the gold sets, the scores and the commands |
| [Limits](docs/limits.md) | what the rules leave alone and where the books disagree |
| [Contributing](docs/contributing.md) | how to add a rule with its citation and test |

## Sources

Each rule in the code names the section it comes from. `rules/citations.tsv` quotes each section with its page, and `rules/README.md` lists the places where the two books disagree.

- Gonçalves, M. F., Navas, M. V. and Correia, V. M. D. (2025). *Convenção Ortográfica do Barranquenho*. Évora: Universidade de Évora. ISBN 978-972-778-463-9.
- Gonçalves, M. F., Navas, M. V. and Correia, V. M. D. (2025). *Gramática Básica de Barranquenho*. Évora: Universidade de Évora. ISBN 978-972-778-464-6.

## Licence

The code is Apache-2.0. The gold rows quote short examples from the two books and cite them by page. The rights to those texts stay with their authors.
