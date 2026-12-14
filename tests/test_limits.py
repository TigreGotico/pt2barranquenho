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


@pytest.mark.xfail(strict=True, reason="the final vowel of the noun colher, #67")
def test_limit_vowel_quality_colher():
    # Printed: Gramática (g14, gold b185) colher > culhé; Convenção «colhé (subst. port. 'colher')».
    # The verb colher > colhê is gold b308, so the test uses the noun with an article.
    assert translate("a colher") in {"a culhé", "a colhé"}


@pytest.mark.xfail(strict=True, reason="a pronoun se at the start of a fragment gets si, #67")
def test_limit_se_pronoun_in_a_fragment():
    # gold/books.tsv b221, Gramática (g25): se usavam > s'usabon
    assert translate("se usavam") == "s'usabon"


@pytest.mark.xfail(strict=True, reason="the 2nd person singular without tú loses its -h, #67")
def test_limit_second_person_without_pronoun():
    # Convenção 2.1 (c30): tú comih, ela comi; the comê table of the Gramática prints comih for the 2nd person
    assert translate("comes pão") == "comih pãu"


@pytest.mark.xfail(strict=True, reason="the vós verb forms are not translated, #67")
def test_limit_second_person_plural_vos():
    # the comê table of the Gramática prints comeih for the present indicative, 2nd person plural
    assert translate("vós comeis") == "bóh comeih"


@pytest.mark.xfail(strict=True, reason="foi + infinitive after a noun is not read as ir, #67")
def test_limit_foi_plus_infinitive_after_a_noun():
    # Gramática 1.3: "a estrutura inclui sempre a preposição a: foi a bê uh pai" (gold b274 eli foi a jugá).
    # The sentence with a noun subject is built by that rule; no book prints it.
    assert translate("A Maria foi comprar pão") == "A Maria foi a comprá pãu"


@pytest.mark.xfail(strict=True, reason="Convenção 1.8.3 and Gramática Tabela 9 give munta, so the gold sentence keeps a book variant")
def test_limit_muita_in_the_convencao_example():
    # gold/books.tsv b321, Convenção 3.1 (c34): Morria muita gente > Se morria muita genti
    # The rule keeps munta: Convenção 1.8.3 "reduzido a [ũ], grafa-se com <-un>" and Gramática III 1.1.6, Tabela 9 (muntu, munta, muntuh, muntah).
    assert translate("Morria muita gente") == "Se morria muita genti"
