"""Evaluate Speller.split on words labelled from the real log: TRUE = a space was really forgotten,
FALSE = a real word or typo that must not be cut. Usage: python tools/split_eval.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from keyglot.lexicon import LanguageModel
from keyglot import spell

TRUE = "можноне тогоже иесть быхотел естьтакже сокращениеот вширину ещераз уобоих правильнопомню настроке аудитистории".split()
FALSE = ("докинул привидится сверь соседни сашину обакой сонины уставка скана спишется дозаполнить созвон ключена "
         "сараее дохожу отпишет доплато поищешь канвас доделай пробей полезть ванно соучаствовать генте золодной "
         "задало главено питой сегодля поубирать задоу такак утони").split()

if __name__ == "__main__":
    S = spell.Speller(LanguageModel())
    lost = [w for w in TRUE if not S.split(w, "ru")]
    cut = [(w, S.split(w, "ru")) for w in FALSE if S.split(w, "ru")]
    print("true kept %d/%d, lost: %s" % (len(TRUE) - len(lost), len(TRUE), lost))
    print("false still cut %d/%d: %s" % (len(cut), len(FALSE), cut))
