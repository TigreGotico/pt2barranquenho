"""Repeated short tokens must translate in linear time (#54)."""
import time

import pytest

from pt2barranquenho import translate


@pytest.mark.parametrize("unit", ["Aa.", "a.", "x-."])
def test_repeated_short_token_is_linear(unit):
    text = unit * 20000
    start = time.perf_counter()
    translate(text)
    assert time.perf_counter() - start < 1.0
