# Changelog

## 0.3.38 — 2026-12-15

- Real word no longer typo-fixed: «пощупай» → «подумай». Shipped keep ru:пощупа; 4 tests.

## 0.3.37 — 2026-12-14

- «интервбю» (ь slipped to б before ю) gives «интервью», not «интервб.»: a word ending in «ью» is preferred over the punctuation reading when it is a known word.
- Backspace after a fix: the first press is an ordinary Backspace (erases the space), the second takes the fix back and returns the erased mark. Learning from undo counts the second press only.
- Diagnostics: every Shift/Alt+Backspace is logged as `hot_seen` (modifiers, previous key, cycle) to find out why the hotkeys do not fire. 3 tests changed, 3 added.

## 0.3.36 — 2026-12-14

- Trailing punctuation is no longer «translated» from slips: «уверенЮ»/«понялЮ» (Shift+ю next to the comma key) now give a comma instead of «>»; two different marks after a word («понима,?», «интерв,.», «тру.?») are no longer produced. 6 tests.

## 0.3.35 — 2026-12-14

- Real Dutch word no longer split: Grensstraat («Grens straat»). Shipped keep nl:grensstraat; 3 tests.


## 0.3.34 — 2026-12-13

- Real words no longer split: тупит («ту пит», twice), освои («о свои»). Shipped keep cores туп/тупи, осво/освои; 5 tests.


## 0.3.33 — 2026-12-11

- General rule for "forgotten space" splits in Russian (instead of one exception per word): the pair must be
  grammatical (pymorphy3) — a preposition is followed by a noun in the case it governs (not «до кинул», «по лезть»),
  a noun is not followed by «те/тот» («ген те»), and a rare noun before a particle/preposition is a cut word
  («ска на», «саши ну»). On the real log words 34 false cuts became 11, and 12 of 12 true splits stayed.
- Adds pymorphy3 + pymorphy3-dicts-ru (installer about +7 MB); without them the rule is off.
- tools/split_eval.py: labelled evaluation of splits.

## 0.3.32 — 2026-12-10

- Stop splitting the city name Гент in any case form (генте → «ген те»); keep rule covers гент/генте/гента.

## 0.3.31 — 2026-12-10

- Stop splitting the real Russian word задало («за дало»); keep rule covers задал/задало/задача.

## 0.3.30 — 2026-12-09

- Filter "undo + manual fix": if a typo fix is undone with Backspace and the word is then erased and replaced by a different word, the keep vote of the undo is withdrawn (journal: pattern keep-withdrawn), so hand-fixed typos no longer become learned keep rules.
- Single learned votes older than 30 days are dropped.

## 0.3.29 — 2026-12-09

- Stop splitting the real Russian word полезть («по лезть») and stop turning алиасы into «алисы».

## 0.3.27 — 2026-12-08

- Learn layout words: the same keys typed in one layout and then retyped in another (УЗС -> EPC), also when the old word was selected and typed over (the text shows both), or swapped with Shift+Backspace. From the second time the word is switched automatically; a Backspace undo removes the rule.
- Learn typo pairs the same way from an unknown word followed by a close known word (typed over a selection).
- Shift+Backspace / Alt+Backspace fall back to the last finished word of the text when no previous word is held (after a fix, a click); the first key in a new window works; a miss is logged as hot_miss with the reason.
- Journal: layout changes between words are marked [⇄ru] / [⇄lat], Win+Space as [Win+␣].

## 0.3.26 — 2026-12-08

- Stop splitting the real Russian word пробей («про бей»).
- Keep the brand Goodwe (was corrected to «Goode»).

## 0.3.25 — 2026-12-07

- Stop splitting the real Russian word поищешь («по ищешь»).
- Add regression coverage for several forms.

## 0.3.24 — 2026-12-06

- Treat the address field of the Cordyceps browser (CO Desktop) as an address bar: no word fixes there.

## 0.3.23 — 2026-12-06

- Stop splitting the real Russian word поубирать («по убирать»).
- Add regression coverage for several forms.

## 0.3.22 — 2026-12-05

- Stop splitting the real words уставка («у ставка»), owntracks («own tracks») and Dutch fragmentje.
- Add regression coverage for several forms.

## 0.3.21 — 2026-12-04

- Stop splitting the real Russian possessive сонины («со нины»).
- Add regression coverage for several forms.

## 0.3.20 — 2026-12-03

- Stop rewriting the real Russian word бодаюсь (бодаться) to «боюсь».
- Add regression coverage for several forms.

## 0.3.19 — 2026-12-02

- Stop splitting the real Russian words скана («ска на»), спишется («с пишется»), дозаполнить («до заполнить») and созвон («со звон»).
- Add regression coverage for several forms of each.

## 0.3.18 — 2026-11-29

- Stop rewriting the real word «ретушью» to «ретушь./» and splitting «догонку» into «до гонку».
- Add regression coverage for several forms of each.
- A word whose core is a keep rule is no longer rewritten by layout conversion either (ю -> ".").

## 0.3.17 — 2026-11-28

- Stop splitting the real Russian words докинул, привидится and сверь (e.g. «сверь» -> «с верь»).
- Add regression coverage for several forms of each.
- A word whose core is a keep rule is no longer rewritten by layout conversion either (ю -> ".").

## 0.3.16 — 2026-11-26

- Fix the Russian typo «еше» (ш for щ): it is now corrected to «ещё», not to the nonsense «ешё».
- Add regression coverage for lowercase and capitalized forms.

## 0.3.15 — 2026-11-25

- Preserve the Russian word подпапка (subfolder) instead of splitting it into «под папка».
- Add regression coverage for lowercase, capitalization and inflected form.

## 0.3.14 — 2026-11-24

- Preserve the Russian imperative разведай and its plural form instead of inserting a space.
- Add regression coverage for capitalization, punctuation and the plural imperative.

## 0.3.13 — 2026-11-23

- Preserve the Vitaz name instead of removing its final letter.
- Add regression coverage for lowercase, capitalization and trailing punctuation.

## 0.3.12 — 2026-11-22

- Preserve the DeepSeek model brand instead of splitting it into "Deep seek".
- Add regression coverage for lowercase, capitalization and trailing punctuation.

## 0.3.11 — 2026-11-21

- Preserve the Sonoff device brand instead of splitting it into "Son off".
- Add regression coverage for capitalization and trailing punctuation.

## 0.3.10 — 2026-11-20

- Keep valid Russian words that were incorrectly split: колко, обучишься, неумеренно,
  призакрыл, приоткрытие, сопоставь, приоткрытыми. Shipped core rules also cover inflections.
- Add seven regression cases for false space insertion, including punctuation.

## 0.3.9 — 2026-11-19

- A last б (or ю) that is a slip of the neighbour key makes a word: "поставб" -> "поставь", "делатб" -> "делать",
  not "постав," (the comma reading stays when the word before it is more common: "так,", "дел,").
- Thorizon (a company name) is kept: it was "fixed" to Horizon.

## 0.3.8 — 2026-11-18

- The shipped core rules (скам) are inside the program: 0.3.7 looked for them in a data file the build
  does not include.

## 0.3.7 — 2026-11-18

- Rules over word cores (the word without its ending, so one rule covers every form): **keep** a core
  (never typo-fixed or re-spaced), **fix** a pair of cores (typed -> meant), **ctx** a triplet of cores
  (previous | this: no space fix between them). Shipped rules in the program, learned ones in state.json.
- Learned without a model: a typo fix undone with Backspace, or erased and typed again as it was, counts for
  keep; an undone space fix counts for ctx; an unknown word erased and retyped as a close known word counts for
  a fix pair. A rule turns on at the second time. A fix erased and retyped as it was is not repeated.
- "скам" (скамом, скама, скамер …) is no longer "fixed" into "самом".
- tools/log_digest.py lists the rules turned on and those seen once.

## 0.3.6 — 2026-11-18

- Fewer false space fixes: a word before the space that is already a word changes only into a common one
  ("в брико" no longer becomes "вб рико"); a word with one letter missed is not split in two
  ("голвы" no longer becomes "гол вы").

## 0.3.5 — 2026-11-18

- **Shift+Backspace** converts the current or just typed word to the other layout (like Pause); pressed again it
  shows the next layout, then the word as it was. It also undoes a wrong automatic switch. It counts only right
  after Shift goes down, so Backspace while Shift is still held for capitals stays a plain Backspace.
- **Alt+Backspace** treats the word as a typo and fixes it without the auto-fix thresholds (also two-letter slips,
  a missing space, ё, words that exist); pressed again: the next suggestion, then the word as it was.
  With no word to fix the key goes through (Undo in Office still works there).
- Shift/Alt held by the user are released for the rewrite; a masking key keeps Alt from opening the window menu.
- Option `"hotkeys": false` in config.json turns both off.

## 0.3.4 — 2026-11-17

- Ctrl+Enter (send in CO Desktop, WhatsApp Web …) now fixes the last word like Enter does. Keyglot holds the
  key back, releases Ctrl for its Backspaces (so they do not become Ctrl+Backspace), types the fix and sends Ctrl+Enter.
- After a click, arrows, Home/End, Delete or a Ctrl shortcut the next word may continue text left of the caret:
  it gets no typo, ё or space fix and is no anchor for the next word (a click into `помо|` then `жет ему` became
  `же тему`). When the field shows a space or nothing left of the caret, the word is fixed as usual.
- Text without letters is never converted: `:-)` stays (was `Ж-)`), a lone `.` or `,` stays (was `ю`, `б`).
- A stray first letter is removed only when it is a neighbour key (`дописывает` is no longer `описывает`).
- A letter typed twice around a space is dropped once (`хочуя я` → `хочу я`, was `хочу яя`).

## 0.3.3 — 2026-11-16

- Fix: typing in Edge, WhatsApp Web, CO Desktop and other Chromium/Electron windows lagged at the start of a phrase —
  letters appeared only after a second or two. Keyglot read the visible conversation through UI Automation
  (`GetVisibleRanges`), which Chromium answers in 2+ s on its UI thread, and the window did not draw the keys
  meanwhile. Now it reads up to 3000 characters just before the field (or at the end of the document) in ~10–50 ms,
  and keeps it for 60 s.

## 0.3.2 — 2026-11-16

- The detailed input log writes one line per input instead of one per word. An input is what you type into one
  field until Enter, Tab, Esc, a window or browser-tab change, a click into another field or a minute's pause.
  The line has the final text, the text before it, the program, window, field, layouts, language of the text and
  conversation, and `keys`: every key in order — characters as the layout showed them, `⌫` Backspace, `⌦` Delete,
  arrows, `[^Z]` and other Ctrl shortcuts, `[click]`, `[Pause]`, `{→привет}` where Keyglot rewrote a word,
  `{undo}` where Backspace undid it. Words worth a look (fixes, near misses, retyped words, Backspace inside a word)
  are listed in `decisions` with the candidates and scores.
- A password field anywhere in the input drops the whole input; excluded windows are checked by title at every word.
- Pause on a word still being typed now keeps the converted word in the context Keyglot reads.
- `tools/log_digest.py` reads both formats and shows the edited inputs with their keys.

## 0.3.1 — 2026-11-16

- Detailed input log (Settings → General, off by default): one line per word with what was typed, what Keyglot
  decided and why (candidates, margin), the program, field, layout and the language of the text and conversation,
  plus your own edits — Backspace after a fix, Pause, and text you erased and typed again. Daily files in
  `%LOCALAPPDATA%\Keyglot\input`, deleted after 14 days (`log_days`). Password fields are never written, nor windows
  that match the exclusion list (password managers; ING, Keytrade by default — editable in Settings).
- The corrections log skips the excluded windows too.
- `tools/log_digest.py`: a Markdown digest of one day of the detailed log (undone fixes, retyped words, near misses).
- Fewer false fixes: a missing space is restored only when one part is a common word (`валидна` is no longer
  `вали дна`), never after a compound head (`автокоррекции` stays); a one-letter typo beats a split
  (`моели` → `модели`, not `моё ли`); case forms of a known noun are not typos (`имейла` stays).

## 0.3.0 — 2026-11-16

- Typo fixes in words already typed in the right layout: one wrong, missing, extra or swapped letter
  (neighbour keys and doubled letters count as likely), two edits for longer words (`програама` → `программа`).
  Only words unknown in all languages of their alphabet; forms that look like a real inflection stay.
- ё in Russian words (`еще` → `ещё`, `пришел` → `пришёл`); words that are different words with е (`все`, `небо`) stay.
- A misplaced space: one letter too late or too early (`приветк ак`, `приве ткак` → `привет как`), a missing
  space (`приветкак`), a stray space inside a word.
- Fix: the first letters of a word are never turned into punctuation (`эьл` became `'mk`).
- The layout is read from the thread that has the keyboard focus, and the switch request also goes to the focused
  window (Chromium/Electron apps such as Edge, LinkedIn, CO Desktop).
- The log records the layout of each fix and `switch_missed` when a requested layout switch did not take.
- Settings: Fix typos, Put ё, Fix spaces (all on by default).

## 0.2.0 — 2026-11-16

First public build.

- Corrects words typed in the wrong layout (English/Dutch, Russian, Ukrainian) at Space or Enter, switches the layout.
- Decides by context, not by one word: the program and window, the kind of field, the text before the caret,
  the visible conversation or document, the previous word, a manual layout switch, learned habits.
- Field kinds: terminals and code (only Cyrillic garbage → Latin commands and keywords; comments and strings are prose),
  paths and Run dialog, e-mail/login fields, browser address bar (domain vs search), password fields are never touched.
- A word in another language that is a real word stays: `deadline` in a Russian text is kept.
- Fixes the previous short word too (`b ghbdtn` → `и привет`) and punctuation typed on Latin positions (`приветю` → `привет.`).
- Backspace right after a correction restores the original and remembers it. Pause converts the last word by hand, Shift+Pause turns Keyglot off/on.
- Picks the layout in advance when you switch to a window where you nearly always write one language.
- Tray icon with the current language, settings window (per-program modes, exceptions), English/Russian/Ukrainian/Dutch UI.
- Per-user installer, start with Windows, automatic updates from GitHub Releases (SHA-256 checked).
