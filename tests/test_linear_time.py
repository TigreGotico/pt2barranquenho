"""Repeated short tokens must scan in linear time (#54)."""
import time

import pytest

from pt2barranquenho import PROTECTED, translate


@pytest.mark.parametrize("unit", ["Aa.", "a.", "x-.", "1.1.", "a@", "a.@"])
def test_protected_pattern_scans_a_repeated_token_in_linear_time(unit):
    text = unit * 20000
    start = time.perf_counter()
    list(PROTECTED.finditer(text))
    assert time.perf_counter() - start < 0.5


@pytest.mark.parametrize("unit", ["Aa.", "a.@"])
def test_translate_a_repeated_token_in_linear_time(unit):
    text = unit * 10000
    start = time.perf_counter()
    translate(text)
    assert time.perf_counter() - start < 5
