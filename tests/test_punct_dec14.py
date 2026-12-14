"""0.3.36: trailing punctuation is not 'translated' from slips: Shift+ю at a word end is a comma slip,
two different marks after a word (",." ",?") are a misread ending."""
import pytest

from keyglot.engine import Ctx, Engine, simulate
from keyglot.layouts import Layouts
from keyglot.lexicon import LanguageModel


@pytest.fixture(scope="module")
def eng():
    return Engine(Layouts(static=True), LanguageModel())


def sim(eng, text, layout="ru"):
    return simulate(eng, text, layout, Ctx(kind="text"), polish={})


@pytest.mark.parametrize("typed,want", [("уверенЮ", "уверен,"), ("понялЮ", "понял,")])
def test_shift_yu_is_comma_slip(eng, typed, want):
    assert sim(eng, typed) == want


@pytest.mark.parametrize("typed", ["понимаб,", "интервбю", "ревбю"])
def test_no_double_mark_tail(eng, typed):
    out = sim(eng, typed)
    assert ",?" not in out and ",." not in out and ".?" not in out
    assert not out.endswith(">")


def test_real_trailing_marks_still_work(eng):
    assert sim(eng, "ghbdtn,", "lat") == "привет,"
    assert sim(eng, "ghbdtn.", "lat") == "привет."
