# Quickstart
<!-- agent-hint
covers: how to install the package and call it from the shell and from Python
source: pt2barranquenho/__init__.py:translate
generated: no
verify: python3 -c "from pt2barranquenho import translate as t; assert t('Os meus tios compraram pão.')=='Uh mê tiu compraron pãu.'; assert t('Eu sou {name}')=='Eu sô {name}'"
see: api.md
-->

## Install

The package has no dependencies. Install it from the repository:

```bash
git clone https://github.com/TigreGotico/pt2barranquenho
cd pt2barranquenho
uv pip install -e .
```

## Command line

`pt2barranquenho` reads Portuguese from standard input, one line at a time, and prints one Barranquenho line for each:

```bash
echo "Os meus tios compraram pão." | pt2barranquenho
# Uh mê tiu compraron pãu.

pt2barranquenho < dialog.txt > dialog.barr.txt
```

## Python

```python
from pt2barranquenho import translate, word

translate("A minha mãe disse-me que o leite estava frio.")
# 'A minha mãi me dissi que a lêti ehtaba friu.'

word("espanhol")
# 'ehpanhó'
```

`translate` takes one sentence or line. `word` takes one lowercase word and applies the spelling rules with no context. The [API page](api.md) gives the details.

## OVOS dialog files

`translate` leaves template slots, names and acronyms as they are, so it can convert the dialog files of an OVOS skill line by line:

```python
translate("Eu sou {name}")       # 'Eu sô {name}'
translate("O PS e o PCP")        # 'U PS i u PCP'
```

## Browser demo

The Hugging Face Space [TigreGotico/pt2barranquenho](https://huggingface.co/spaces/TigreGotico/pt2barranquenho) runs the same package in the browser with Pyodide. The page is `space/index.html` in this repository. It installs the newest prerelease of the package from PyPI when the page loads, and shows the version at the bottom of the page. Its five example sentences are rows of `gold/books.tsv`.

---
[Home](index.md) · [API →](api.md)
