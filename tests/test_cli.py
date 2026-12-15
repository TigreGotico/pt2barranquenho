"""The command line translates each line of standard input and keeps its indentation."""
import subprocess
import sys


def run(text):
    return subprocess.run([sys.executable, "-c", "from pt2barranquenho import main; main()"], input=text, capture_output=True,
                          text=True, encoding="utf-8", check=True).stdout


def test_a_line_keeps_its_indentation_and_its_trailing_spaces():
    assert run("  O gato está aqui.\n\tÉ meu.  \n") == "  U gatu ehtá aquí.\n\tÉ meu.  \n"


def test_an_empty_line_stays_empty():
    assert run("O gato.\n\nÉ meu.\n") == "U gatu.\n\nÉ meu.\n"


def test_a_last_line_with_no_newline_is_translated():
    assert run("O gato") == "U gatu\n"
