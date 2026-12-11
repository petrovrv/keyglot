"""Grammar check for a proposed word split (Russian): does «a b» make sense as two neighbouring words?

A split such as доплато -> «до плато» or генте -> «ген те» is allowed by the word list but not by grammar:
a preposition is followed by a noun in the case it governs, never by a verb; a noun is not followed by the
demonstrative «те». pymorphy3 gives the parts of speech; without it every check says None (= no opinion).
"""
import threading

_M = None
_TRIED = False
_LOCK = threading.Lock()

# case(s) a preposition governs (pymorphy3 names; gen2/acc2/loc2 are mapped to gent/accs/loct)
GOV = {
    "в": "accs loct", "во": "accs loct", "на": "accs loct", "за": "accs ablt", "под": "accs ablt",
    "над": "ablt", "перед": "ablt", "ради": "gent", "о": "loct accs", "об": "loct accs", "обо": "loct accs",
    "по": "datv loct accs", "при": "loct", "про": "accs", "через": "accs", "для": "gent", "до": "gent",
    "от": "gent", "из": "gent", "у": "gent", "без": "gent", "из-за": "gent", "к": "datv", "ко": "datv",
    "с": "gent ablt", "со": "gent ablt", "между": "ablt gent", "около": "gent", "после": "gent", "кроме": "gent", "против": "gent",
}
GOV = {k: set(v.split()) for k, v in GOV.items()}
_CASE = {"gen2": "gent", "acc2": "accs", "loc2": "loct", "voct": "nomn"}
NOMINAL = {"NOUN", "ADJF", "ADJS", "NPRO", "NUMR", "PRTF"}
DEMONSTRATIVE = {"тот", "этот", "такой"}
FUNCTION = {"PRCL", "CONJ", "PREP", "INTJ", "NPRO"}


def is_function_word(word):
    return any(p[0] in FUNCTION for p in parses(word))


def is_noun(word):
    ps = parses(word)
    return bool(ps) and ps[0][0] == "NOUN"


def is_shaky_noun(word):
    """A noun that is only a guess of the analyser (ска, кан) or not the dominant reading."""
    m = _morph()
    if m is None:
        return False
    best = m.parse(word)[0]
    return best.tag.POS == "NOUN" and best.score < 0.5


def _morph():
    global _M, _TRIED
    if not _TRIED:
        with _LOCK:
            if not _TRIED:
                try:
                    import pymorphy3
                    _M = pymorphy3.MorphAnalyzer()
                except Exception:
                    _M = None
                _TRIED = True
    return _M


def available():
    return _morph() is not None


def parses(word, min_score=0.1):
    """[(pos, case, lemma)] for the readings of the word that are not negligible."""
    m = _morph()
    if m is None:
        return []
    out = []
    top = None
    for p in m.parse(word)[:8]:
        top = top or p.normal_form
        # a weak reading counts only for the same lemma (ночи loc2, but not ставка as the genitive of «ставок»)
        if p.score >= max(min_score, 0.1) or not out or (p.score >= min_score and p.normal_form == top):
            case = str(p.tag.case) if p.tag.case else None
            case = _CASE.get(case, case)
            out.append((p.tag.POS, case, p.normal_form, "Fixd" in p.tag))
            if case == "accs" and p.tag.animacy == "anim":
                out.append((p.tag.POS, "gent", p.normal_form, False))  # animate accusative = genitive: у обоих
    return out


def pair_ok(a, b):
    """True/False: «a b» is / is not a plausible neighbouring pair; None: no opinion (no pymorphy3)."""
    pa, pb = parses(a), parses(b, 0.005)  # a rare case reading is enough for government (в ночи)
    if not pa or not pb:
        return None
    a_prep = pa[0][0] == "PREP"
    if a_prep:
        gov = GOV.get(a)
        for pos, case, lemma, fixed in pb:
            if pos in NOMINAL and (gov is None or case in gov or fixed or case is None):
                return True
        return False
    # a noun followed by the demonstrative «те», «тот»: гены те — only in poetry, with a comma in prose
    if all(p[0] == "NOUN" for p in pa) and pb[0][2] in DEMONSTRATIVE:
        return False
    return True
