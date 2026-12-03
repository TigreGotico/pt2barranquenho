"""URLs, e-mail addresses and slot-like tokens pass through translate() unchanged."""
import pytest

from pt2barranquenho import translate

UNCHANGED = [
    "https://example.com/vida",
    "http://www.example.com/a/b?q=1",
    "www.example.com/vida",
    "maria.silva@example.com",
    "vinte_e_um",
    "{location}",
]


@pytest.mark.parametrize("text", UNCHANGED)
def test_protected_token_unchanged(text):
    assert translate(text) == text


def test_url_inside_text_keeps_url_and_translates_the_rest():
    assert translate("Os meus tios compraram pão em https://example.com/vida hoje.") == \
        "Uh mê tiu compraron pãu en https://example.com/vida oji."


def test_email_inside_text_keeps_address():
    assert translate("Os meus tios escrevem para maria.silva@example.com hoje.") == \
        "Uh mê tiu ehcreben para maria.silva@example.com oji."


@pytest.mark.parametrize("token", ["https://example.com/vida", "maria.silva@example.com"])
def test_token_keeps_the_context_of_the_words_around_it(token):
    assert translate(f"Escreve para {token} se fores.") == translate("Escreve para Lisboa se fores.").replace("Lihboa", token)
