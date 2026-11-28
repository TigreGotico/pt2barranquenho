# pt2barranquenho

`pt2barranquenho` translates European Portuguese text into Barranquenho with hand-written rules. It is a baseline: no parallel corpus of Barranquenho exists to train a statistical model, so the rules come from the language's two reference books.

[Barranquenho](https://en.wikipedia.org/wiki/Barranquenho) is the language of Barrancos, a municipality of about 1,500 people on the Portuguese border with Spain. It has a Portuguese base with Andalusian and Extremaduran Spanish features. Portugal recognised it as cultural heritage in 2021, and its first orthographic convention, grammar and dictionary appeared in 2025.

## Install and use

A demo runs in the browser at [huggingface.co/spaces/TigreGotico/pt2barranquenho](https://huggingface.co/spaces/TigreGotico/pt2barranquenho). The page in `space/` loads the package with Pyodide, so no server runs the rules.

```bash
uv pip install -e .
echo "A minha mãe disse-me que o leite estava frio." | pt2barranquenho
# A minha mãi me dissi que a lêti ehtaba friu.
```

```python
from pt2barranquenho import translate, word

translate("Ontem fomos à feira e comprámos três quilos de feijão.")
# 'Onten fomu à fêra i compramu trêh quilu de fejãu.'
word("espanhol")   # 'ehpanhó'
```

`translate` takes one sentence or line. It leaves template slots such as `{name}` as they are, so it can convert OVOS dialog files. `word` converts one lowercase word with no context.

The rules follow the *Convenção Ortográfica do Barranquenho* and the *Gramática Básica de Barranquenho* (Universidade de Évora, 2025). No native speaker has reviewed the output.

## Documentation

| Page | Content |
| --- | --- |
| [Index](docs/index.md) | the language, the sources and the licence |
| [Quickstart](docs/quickstart.md) | install, the command line, the Python call, the browser demo |
| [API](docs/api.md) | `translate` and `word` |
| [How it works](docs/how-it-works.md) | a summary of the rules, the passes and the spelling rules |
| [Constructions](docs/constructions.md) | the sentence-level rules |
| [Evaluation](docs/evaluation.md) | the gold sets, the scores and the commands |
| [Limits](docs/limits.md) | where the rules can give a wrong form |
| [Contributing](docs/contributing.md) | how to add a rule with its citation and its test |

The code is Apache-2.0. The rights to the quoted book examples stay with their authors.
