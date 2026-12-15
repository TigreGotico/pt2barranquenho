"""URLs, e-mail addresses, handles, tags and slot-like tokens pass through translate() unchanged."""
import time
import unicodedata

import pytest

from pt2barranquenho import PROTECTED, translate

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


def test_acronym_in_all_caps_line_unchanged():
    assert translate("A CP E A ONU") == "A CP I A ONU"


@pytest.mark.parametrize("text, expected", [
    ("A ONU E A CP", "A ONU I A CP"),
    ("A NATO E A UE FALAM", "A NATO I A UE FALON"),
    ("ISTO É UM AVISO", "IHTU É UN ABISU"),
])
def test_acronym_in_all_caps_line_keeps_its_letters(text, expected):
    assert translate(text) == expected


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
    zeros = [c for c in range(0x660, 0x20000) if unicodedata.digit(chr(c), None) == 0 and chr(c).isdecimal()]
    digits = "".join(chr(zero + d) for zero in zeros for d in range(10))
    mask = "".join(chr(zeros[0] + int(d)) for d in "900000000")
    text = f"{digits} {mask} https://x.pt 900000001"
    assert translate(text) == text


def test_input_holding_private_use_characters_survives():
    private = "".join(chr(c) for c in range(0xE000, 0xE010)) + "".join(chr(c) for c in range(0xF0000, 0xF0010))
    text = f"{private} https://x.pt {private} @ana"
    assert translate(text) == text


def test_input_equal_to_an_old_digit_mask_survives():
    assert translate("https://x.pt ٩٠٠٠٠٠٠٠٠ https://y.pt ٩٠٠٠٠٠٠٠١") == "https://x.pt ٩٠٠٠٠٠٠٠٠ https://y.pt ٩٠٠٠٠٠٠٠١"


def test_input_holding_every_private_use_character_of_the_bmp_survives():
    text = "".join(chr(c) for c in range(0xE000, 0xF900)) + " https://x.pt"
    assert translate(text) == text


@pytest.mark.xfail(strict=True, reason="#43: a vowel acronym outside the ACRONYM list translates in a line of capitals")
def test_vowel_acronym_outside_the_list_in_all_caps_line_unchanged():
    assert translate("O IVA") == "O IVA"


@pytest.mark.parametrize("text", [
    "ftp://exemplo.com/ação.zip",
    "mailto:ana@exemplo.pt",
    "file:///home/ana/história.md",
    "exemplo.com/ação",
    "192.168.0.1:8080/história",
    "192.168.0.1",
    "/home/ana/história.md",
    r"C:\Users\Ana\história.md",
])
def test_address_and_path_forms_unchanged(text):
    assert translate(text) == text


@pytest.mark.parametrize("text, expected", [
    ("ftp://exemplo.com/ação.zip, mailto:ana@exemplo.pt.", "ftp://exemplo.com/ação.zip, mailto:ana@exemplo.pt."),
    ("exemplo.com/ação e 192.168.0.1:8080/história", "exemplo.com/ação i 192.168.0.1:8080/história"),
    ("Abre /home/ana/história.md e lê.", "Abri /home/ana/história.md i lê."),
    (r"Abre C:\Users\Ana\história.md e lê.", r"Abri C:\Users\Ana\história.md i lê."),
])
def test_address_and_path_forms_in_a_sentence(text, expected):
    assert translate(text) == expected


def test_trailing_punctuation_stays_outside_the_token():
    assert translate("Vê exemplo.com/ação, depois mailto:ana@exemplo.pt.") == \
        "Bê exemplo.com/ação, dehpoi mailto:ana@exemplo.pt."


@pytest.mark.parametrize("text, expected", [
    ("Escolhe a ou b e/ou c.", "Ehcolhi a o b i/o c."),
    ("Abre a casa e/ou o pão.", "Abri a casa i/o u pãu."),
    ("Nota:isto fica.", "Nota:ihtu fica."),
    ("São 10/12/2024 às 10:30.", "Sãu 10/12/2024 àh 10:30."),
    ("O sim/não e o / de lado.", "U sin/nãu i u / de ladu."),
])
def test_slash_between_words_is_not_frozen(text, expected):
    assert translate(text) == expected


@pytest.mark.parametrize("text, expected", [
    ("Fica a nota:isto.", "Fica a nota:ihtu."),
    ("Resposta:sim/não", "Rehpohta:sin/nãu"),
    ("Hora:10", "Ora:10"),
    ("ex.:1", "ex.:1"),
    ("O Dr.Silva/Costa", "U Dr.Silba/Cohta"),
])
def test_colon_and_capitalised_dot_words_are_not_frozen(text, expected):
    assert translate(text) == expected


def test_scheme_forms_still_pass_through_after_the_colon_guard():
    assert translate("mailto:ana@x.pt") == "mailto:ana@x.pt"
    assert translate("ftp://x.pt/a") == "ftp://x.pt/a"


def test_many_colons_translate_in_linear_time():
    start = time.perf_counter()
    list(PROTECTED.finditer("a:" * 20000))
    assert time.perf_counter() - start < 0.5


@pytest.mark.parametrize("text", ["Sapo.pt/noticias", "Github.com/a/b", "tel:+351912345678", "tel:912 345 678"])
def test_capitalised_domain_and_phone_pass_through(text):
    assert translate(text) == text


def test_a_word_before_a_colon_and_digits_still_translates():
    assert translate("Hora:10") == "Ora:10"
