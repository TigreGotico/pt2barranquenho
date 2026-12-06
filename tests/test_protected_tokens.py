"""URLs, e-mail addresses, handles, tags and slot-like tokens pass through translate() unchanged."""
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


def test_input_number_equal_to_a_mask_survives():
    assert translate("a https://x.pt b https://y.pt c 900000001") == "a https://x.pt b https://y.pt c 900000001"


def test_handle_unchanged():
    assert translate("@utilizador") == "@utilizador"


def test_acronym_in_mixed_case_line_unchanged():
    assert translate("A CP e a ONU") == "A CP i a ONU"


@pytest.mark.xfail(strict=True, reason="#28: in an all-capitals line an acronym is not told from a word without a list")
def test_acronym_in_all_caps_line_unchanged():
    assert translate("A CP E A ONU") == "A CP I A ONU"


def test_all_caps_line_is_translated():
    assert translate("ISTO É UM AVISO") == "IHTU É UN ABISU"


@pytest.mark.parametrize("text, expected", [
    ("Os meus tios seguem @utilizador hoje.", "Uh mê tiu seguen @utilizador oji."),
    ("A festa tem a etiqueta #barrancos2024 este ano.", "A fehta ten a etiqueta #barrancos2024 ehti anu."),
    ("Escreve a @maria_silva e a @joao.", "Ehcrebi a @maria_silva i a @joao."),
    ("O número 900000000 e o site www.example.com ficam.", "U númeru 900000000 i u siti www.example.com ficon."),
    ("Os meninos usam #festa e #toiros.", "Uh meninu uson #festa i #toiros."),
    ("Ligaram 2 vezes a @ana hoje.", "Ligaron 2 bezi a @ana oji."),
    ("A ONU e a CP escrevem para a NATO.", "A ONU i a CP ehcreben para a NATO."),
    ("O texto {nome} vai para @utilizador.", "U tehtu {nome} bai para @utilizador."),
    ("Vejo ٣ casas e https://x.pt hoje.", "Beju ٣ casa i https://x.pt oji."),
    ("O código ٩٠٠٠٠٠٠٠٠ fica.", "U códigu ٩٠٠٠٠٠٠٠٠ fica."),
    ("ESCREVE PARA @UTILIZADOR HOJE", "EHCREBI PARA @UTILIZADOR OJI"),
])
def test_token_in_sentence_unchanged(text, expected):
    assert translate(text) == expected


def test_a_text_with_every_digit_set_still_translates():
    from pt2barranquenho import _digit_zeros
    digits = "".join(chr(zero) for zero in _digit_zeros())
    assert translate(digits + " https://x.pt") == digits + " https://x.pt"
