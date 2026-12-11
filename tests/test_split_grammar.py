"""Grammar check of word splits (0.3.33): «до кинул», «ген те» are not two neighbouring Russian words."""
import pytest

from keyglot import morph
from keyglot.lexicon import LanguageModel
from keyglot.spell import Speller

pytestmark = pytest.mark.skipif(not morph.available(), reason="pymorphy3 not installed")


@pytest.fixture(scope="module")
def S():
    return Speller(LanguageModel())


@pytest.mark.parametrize("a,b,ok", [
    ("до", "кинул", False),       # preposition + verb
    ("по", "убирать", False),     # preposition + infinitive
    ("до", "гонку", False),       # до governs the genitive
    ("в", "ширину", True),
    ("у", "обоих", True),         # animate accusative = genitive
    ("ген", "те", False),         # noun + demonstrative
    ("можно", "не", True),
])
def test_pair_ok(a, b, ok):
    assert morph.pair_ok(a, b) is ok


@pytest.mark.parametrize("word", ["докинул", "привидится", "поищешь", "полезть", "доделай", "дозаполнить",
                                  "генте", "уставка", "отпишет", "скана", "ключена", "сашину", "соседни"])
def test_not_split(S, word):
    assert S.split(word, "ru") is None


@pytest.mark.parametrize("word,parts", [
    ("можноне", ("можно", "не")), ("тогоже", ("того", "же")), ("быхотел", ("бы", "хотел")),
    ("сокращениеот", ("сокращение", "от")), ("вширину", ("в", "ширину")), ("уобоих", ("у", "обоих")),
    ("ещераз", ("ещё", "раз")), ("правильнопомню", ("правильно", "помню")),
    ("накота", ("на", "кота")), ("просына", ("про", "сына")), ("вночи", ("в", "ночи")),
    ("придули", ("приду", "ли")), ("ответьна", ("ответь", "на")), ("междудвух", ("между", "двух")),
])
def test_still_split(S, word, parts):
    assert S.split(word, "ru") == parts or S.split(word, "ru") == (parts[0].replace("ё", "е"), parts[1])


def test_other_languages_untouched(S):
    assert S.split("helloworld", "en") == ("hello", "world")
