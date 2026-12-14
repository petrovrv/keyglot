"""0.3.37: 'интервью' typed with ь slipped to б is the word, not 'интервб.'."""
import pytest

from keyglot.engine import Ctx, Engine, simulate
from keyglot.layouts import Layouts
from keyglot.lexicon import LanguageModel


@pytest.fixture(scope="module")
def eng():
    return Engine(Layouts(static=True), LanguageModel())


def sim(eng, text, layout="ru"):
    return simulate(eng, text, layout, Ctx(kind="text"), polish={})


@pytest.mark.parametrize("typed,want", [("интервбю", "интервью"), ("Интервбю", "Интервью"), ("интервью", "интервью")])
def test_intervyu(eng, typed, want):
    assert sim(eng, typed) == want
