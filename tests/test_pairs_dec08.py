"""0.3.28: two-letter layout words are learned as pairs with the word before them."""
import pytest

from keyglot.engine import Ctx, Engine, empty_state
from keyglot.layouts import Layouts
from keyglot.lexicon import LanguageModel


@pytest.fixture
def eng():
    return Engine(Layouts(static=True), LanguageModel(), empty_state())


def test_two_letter_word_needs_context(eng):
    kid = eng.key_id(eng.L.keys_for("ну", "ru"))
    assert kid == "ye"
    assert eng.learn_layout_word(kid, "lat", "") is False
    assert eng.learn_layout_word(kid, "lat", "good") is False
    assert eng.learn_layout_word(kid, "lat", "good") is True
    assert eng.layout_word(kid, "good") == "lat"
    assert eng.layout_word(kid, "other") is None
    assert eng.layout_word(kid) is None


def test_two_letter_pair_decides_only_in_its_context(eng):
    keys = eng.L.keys_for("ну", "ru")
    for _ in range(2):
        eng.learn_layout_word("ye", "lat", "good")
    d = eng.decide(keys, "ru", Ctx(prev_core="good"))
    assert d["reason"] == "learned layout word" and d["text"] == "ye"
    d = eng.decide(keys, "ru", Ctx(prev_core="bad"))
    assert d["reason"] != "learned layout word"


def test_three_letter_word_still_by_keys_alone(eng):
    kid = eng.key_id(eng.L.keys_for("УЗС", "ru"))
    eng.learn_layout_word(kid, "lat")
    assert eng.learn_layout_word(kid, "lat") is True
    assert eng.layout_word(kid, "anything") == "lat"


def test_exception_clears_pairs(eng):
    for _ in range(2):
        eng.learn_layout_word("ye", "lat", "good")
    eng.add_exception("ye")
    assert eng.layout_word("ye", "good") is None
