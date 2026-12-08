"""0.3.27: layout words learned from retyping (УЗС -> EPC), adjacent retyped typos, hot keys after a fix."""
import pytest

from keyglot.engine import Ctx, Engine, empty_state
from keyglot.layouts import Layouts
from keyglot.lexicon import LanguageModel

import test_inputlog

VK_SPACE, VK_BACK = 0x20, 0x08


@pytest.fixture(scope="module")
def lm():
    return LanguageModel()


@pytest.fixture
def eng(lm):
    return Engine(Layouts(static=True), lm, empty_state())


def _keys(e, word, group):
    return e.L.keys_for(word, group)


def test_layout_word_needs_two_observations(eng):
    keys = _keys(eng, "УЗС", "ru")
    kid = eng.key_id(keys)
    assert kid == "epc"
    assert eng.learn_layout_word(kid, "lat") is False
    assert eng.layout_word(kid) is None
    assert eng.learn_layout_word(kid, "lat") is True
    d = eng.decide(keys, "ru", Ctx())
    assert d["action"] == "rewrite" and d["text"] == "EPC" and d["group"] == "lat"
    # the same word typed in the right layout is left alone
    d = eng.decide(_keys(eng, "EPC", "lat"), "lat", Ctx())
    assert d["action"] == "keep" and d["reason"] == "learned layout word"


def test_layout_word_undo_removes_the_rule(eng):
    kid = "epc"
    eng.learn_layout_word(kid, "lat")
    eng.learn_layout_word(kid, "lat")
    eng.add_exception(kid)
    assert eng.layout_word(kid) is None


def test_layout_word_not_in_terminal_fields(eng):
    kid = "epc"
    eng.learn_layout_word(kid, "lat")
    eng.learn_layout_word(kid, "lat")
    d = eng.decide(_keys(eng, "УЗС", "ru"), "ru", Ctx(kind="terminal"))
    assert d["reason"] != "learned layout word"


def _type_in(r, hkl, monkeypatch, word, group):
    monkeypatch.setattr(test_inputlog.R.W, "window_hkl", lambda h: hkl)
    for vk, shift, caps in r.r.E.L.keys_for(word, group):
        r.r.on_key(vk, True, False, 0)
    r.r.on_key(VK_SPACE, True, False, 0)


def test_adjacent_same_keys_in_other_layout_is_learned(lm, monkeypatch, tmp_path):
    e = Engine(Layouts(static=True), lm, empty_state())
    r = test_inputlog.run.__wrapped__(e, monkeypatch, tmp_path)
    for _ in range(2):
        _type_in(r, 0x04190419, monkeypatch, "ЧЙЯ", "ru")  # no word in either layout: Keyglot keeps it
        _type_in(r, 0x04090409, monkeypatch, "XQZ", "lat")
        r.r.on_key(VK_BACK, True, False, 0)  # keep the next pair independent of the first
        r.r.prev = None
    assert e.layout_word("xqz") == "lat"


def test_adjacent_typo_then_word_is_learned(lm, monkeypatch, tmp_path):
    e = Engine(Layouts(static=True), lm, empty_state())
    r = test_inputlog.run.__wrapped__(e, monkeypatch, tmp_path)
    r.typ("it is wrkoing")
    r.typ("working")
    assert any(k.startswith("en:wrko") for k in e.state["patterns"]["fix"])


def test_hot_key_uses_the_tail_when_prev_is_gone(lm, monkeypatch, tmp_path):
    e = Engine(Layouts(static=True), lm, empty_state())
    r = test_inputlog.run.__wrapped__(e, monkeypatch, tmp_path)
    r.typ("ghbdtn")
    r.r.prev = None  # a fix of two words, a click and so on
    keys, group, shown = r.r._tail_word("lat")
    assert group == "ru" and shown == "привет"
