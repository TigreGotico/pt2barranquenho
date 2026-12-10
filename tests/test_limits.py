"""Known limits from docs/limits.md that have a printed correct form. Each test fails until the rules handle it."""
import pytest

from pt2barranquenho import translate


@pytest.mark.xfail(strict=True, reason="#43: a Barranquenho-specific word only for the 13 nouns the books print")
def test_limit_lexicon_carpinteiro():
    # gold/books.tsv b291, Gramática V (g45): carpinteiro > abegãu
    assert translate("carpinteiro") == "abegãu"


@pytest.mark.xfail(strict=True, reason="#43: an imported name spelled like a Portuguese word still changes")
def test_limit_imported_toponym_valverde():
    # gold/books.tsv b192, Gramática II 2 (g17): "em palavras importadas como topónimos"; Valverde keeps v
    assert translate("Valverde") == "Valverde"


@pytest.mark.xfail(strict=True, reason="#43: the Gramática prints guhtô for porque gostamos dela")
def test_limit_gostar_past_form():
    # gold/books.tsv b272, Gramática IV 1.2 (g42): porque gostamos dela > porqui nuh guhtô
    assert translate("porque gostamos dela") == "porqui nuh guhtô"


@pytest.mark.xfail(strict=True, reason="#43: the compound perfect outside a span of time depends on meaning")
def test_limit_compound_perfect_without_time_span():
    # gold/books.tsv b320, Convenção 3.1 (c34): Aqui conheci muita gente > Aquí tenhu conhecidu muita genti
    # Only the verb phrase: the code writes munta, not the Convenção muita (rules/README.md, the muita row).
    assert "tenhu conhecidu" in translate("Aqui conheci muita gente")
