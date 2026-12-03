#!/usr/bin/env python3
"""Scan transcripts for exact and inflected French BIP39 matches.

Compare NFC-normalized. Official fr.txt may be NFD-encoded.
Inflection rules (adjective/noun): plural -s/-x/-aux, feminine -e/-es/-ne/-le/-euse/-rice/-ive,
and plural feminine combinations.
Verb conjugations whose infinitive is on the list are reported separately (weaker).
"""
from __future__ import annotations

import re
import unicodedata
from collections import OrderedDict
from pathlib import Path

ROOT = Path("/workspace/noizat-hunt")
FR_PATH = ROOT / "fr.txt"
EN_PATH = ROOT / "en.txt"
TEXT_DIR = ROOT / "images_text"
OUT_MD = ROOT / "inflected_scan.md"

ELISION = re.compile(
    r"^(?:l|d|n|s|m|t|c|j|qu)'(.+)$", re.IGNORECASE
)
# tokens: letters including accents, or letters with internal apostrophe already stripped
TOKEN_RE = re.compile(r"[A-Za-zÀ-ÿ]+(?:'[A-Za-zÀ-ÿ]+)?", re.UNICODE)

# Officially excluded surface forms (clue 10)
EXCLUDED_SURFACE = {"million", "millions", "minute", "minutes", "opinion", "opinions"}


def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def fold(s: str) -> str:
    s = nfc(s)
    return "".join(
        c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn"
    ).lower()


def load_lists():
    fr = [nfc(w) for w in FR_PATH.read_text(encoding="utf-8").splitlines() if w.strip()]
    en = [w for w in EN_PATH.read_text(encoding="utf-8").splitlines() if w.strip()]
    if len(fr) != 2048 or len(en) != 2048:
        raise SystemExit(f"unexpected list lengths fr={len(fr)} en={len(en)}")
    by_fold = {}
    for i, w in enumerate(fr, 1):
        by_fold.setdefault(fold(w), []).append((i, w, en[i - 1]))
    infinitives = {fold(w): (i, w, en[i - 1]) for i, w in enumerate(fr, 1)
                   if fold(w).endswith(("er", "ir", "re", "oir"))}
    return fr, en, by_fold, infinitives


def strip_elision(tok: str) -> str:
    m = ELISION.match(tok)
    return m.group(1) if m else tok


def noun_adj_lemmas(token_folded: str) -> list[tuple[str, str]]:
    """Return (lemma_folded, rule) candidates, not including the token itself."""
    t = token_folded
    out: list[tuple[str, str]] = []

    def add(lemma: str, rule: str):
        if lemma and lemma != t and len(lemma) >= 3:
            out.append((lemma, rule))

    # Plural feminine / feminine plural first (longer suffixes)
    if t.endswith("euses"):
        add(t[:-5] + "eur", "plural feminine -euses → -eur")
        add(t[:-5] + "eux", "plural feminine -euses → -eux")
    if t.endswith("rices"):
        add(t[:-5] + "eur", "plural feminine -rices → -eur")
    if t.endswith("ives"):
        add(t[:-4] + "if", "plural feminine -ives → -if")
    if t.endswith("eaux"):
        add(t[:-1], "plural -x (eaux → eau)")  # chapeaux → chapeau? eaux ends with x
        # actually "eaux" is plural of "eau": drop x? "eaux"[:-1] = "eau". Also -aux style
    if t.endswith("aux") and not t.endswith("eaux"):
        add(t[:-3] + "al", "plural -aux → -al")
        add(t[:-3] + "ail", "plural -aux → -ail")

    # Feminine suffixes (singular)
    if t.endswith("euse"):
        add(t[:-4] + "eur", "feminine -euse → -eur")
        add(t[:-4] + "eux", "feminine -euse → -eux")
    if t.endswith("rice"):
        add(t[:-4] + "eur", "feminine -rice → -eur")
    if t.endswith("ive"):
        add(t[:-3] + "if", "feminine -ive → -if")

    # -ne, -le (as specified). Apply to forms ending in ne/le, and plural nes/les.
    if t.endswith("nes") and not t.endswith("euses") and not t.endswith("ones"):
        add(t[:-3], "plural feminine -nes → stem (drop -nes)")
        add(t[:-1], "plural -s of a -ne word")
    if t.endswith("les") and not t.endswith("ables") and not t.endswith("ibles"):
        # "possibles" shouldn't go through -le; handled cautiously
        add(t[:-3], "plural feminine -les → stem (drop -les)")
        add(t[:-1], "plural -s of a -le word")
    if t.endswith("ne") and not t.endswith("euse") and not t.endswith("ine") or t.endswith("ne"):
        if t.endswith("ne") and not t.endswith("euse"):
            add(t[:-2], "feminine -ne")
    if t.endswith("le") and not t.endswith("able") and not t.endswith("ible"):
        add(t[:-2], "feminine -le")

    # Standard feminine -e and plural -es / -s / -x
    if t.endswith("es") and len(t) > 3:
        add(t[:-1], "plural -s of a word ending in -e")
        add(t[:-2], "feminine/plural -es")
    if t.endswith("s") and not t.endswith("es") and len(t) > 2:
        add(t[:-1], "plural -s")
    if t.endswith("x") and not t.endswith("aux") and len(t) > 2:
        add(t[:-1], "plural -x")
    if t.endswith("e") and not t.endswith(("euse", "rice", "ive", "ne", "le", "ee")) and len(t) > 3:
        add(t[:-1], "feminine -e")
    # also a plain feminine -e for words like mondiale, réelle, officielle, future, passée
    if t.endswith("e") and len(t) > 3:
        add(t[:-1], "feminine -e")
    if t.endswith("ee"):  # rare; accentless ée
        add(t[:-1], "feminine -e on a word already ending in e")

    # unique, preserve order
    seen = set()
    uniq = []
    for lemma, rule in out:
        if lemma not in seen:
            seen.add(lemma)
            uniq.append((lemma, rule))
    return uniq


def verb_infinitive_candidates(token_folded: str) -> list[tuple[str, str]]:
    """Weaker: guess infinitives from conjugated / participle forms."""
    t = token_folded
    out: list[tuple[str, str]] = []

    def add(lemma: str, rule: str):
        if lemma and lemma != t and len(lemma) >= 3:
            out.append((lemma, rule))

    # Past participle / adjective: -e, -es, -ees (accentless ee for é/ée)
    for suf, name in (("ees", "-ées"), ("es", "-és/-ées"), ("ee", "-ée"), ("e", "-é/-e")):
        if t.endswith(suf) and len(t) > len(suf) + 2:
            stem = t[: -len(suf)]
            add(stem + "er", f"verb participle {name} → -er")
            add(stem + "ir", f"verb participle {name} → -ir")

    # Present / imperative-like: -e, -es, -ent, -ons, -ez
    if t.endswith("ent") and len(t) > 5:
        stem = t[:-3]
        add(stem + "er", "verb 3pl -ent → -er")
        add(stem + "ir", "verb 3pl -ent → -ir")
    if t.endswith("ons") and len(t) > 5:
        add(t[:-3] + "er", "verb 1pl -ons → -er")
        add(t[:-3] + "ir", "verb 1pl -ons → -ir")
    if t.endswith("ez") and len(t) > 4:
        add(t[:-2] + "er", "verb 2pl -ez → -er")
        add(t[:-2] + "ir", "verb 2pl -ez → -ir")
    if t.endswith("es") and len(t) > 4:
        add(t[:-2] + "er", "verb 2sg -es → -er")
        add(t[:-1] + "r", "verb 2sg -es → stem+r (écrire etc.)")
    if t.endswith("e") and len(t) > 3:
        add(t + "r", "verb 1sg/3sg -e → -er")
        add(t[:-1] + "er", "verb 1sg/3sg -e → -er (stem)")

    # Imperfect / conditional fragments
    for suf in ("ais", "ait", "aient", "ions", "iez"):
        if t.endswith(suf) and len(t) > len(suf) + 2:
            stem = t[: -len(suf)]
            add(stem + "er", f"verb imperfect/cond -{suf} → -er")
            add(stem + "ir", f"verb imperfect/cond -{suf} → -ir")

    # Present participle -ant
    if t.endswith("ant") and len(t) > 5:
        add(t[:-3] + "er", "verb participle -ant → -er")
        add(t[:-3] + "ir", "verb participle -ant → -ir")

    # Past participle irregular-ish: -i, -is, -it (fini, pris, dit) — skip, too noisy

    # sorti / sortis / sorties → sortir ; protégé already handled via -e → proteger?
    # "protege" (accentless) + r = proteger. Good.
    # "sorti": doesn't end in e. Try + r → "sortir"
    if not t.endswith(("er", "ir", "re", "oir")):
        add(t + "r", "verb bare stem + r")
        add(t + "ir", "verb bare stem + ir")
        add(t + "re", "verb bare stem + re")

    seen = set()
    uniq = []
    for lemma, rule in out:
        if lemma not in seen:
            seen.add(lemma)
            uniq.append((lemma, rule))
    return uniq


def strip_editorial(text: str) -> str:
    """Drop [square-bracket] editorial notes before tokenizing."""
    return re.sub(r"\[[^\]]*\]", " ", text)


def tokenize(text: str) -> list[tuple[int, str, str]]:
    """Return list of (position 1-based, original token, elision-stripped original)."""
    text = strip_editorial(text)
    tokens = []
    pos = 0
    for m in TOKEN_RE.finditer(text):
        raw = m.group(0)
        # skip [Figure ...] tags? Keep words inside brackets too but skip the word "Figure"
        stripped = strip_elision(raw)
        if not stripped:
            continue
        pos += 1
        tokens.append((pos, raw, stripped))
    return tokens


def lookup(folded: str, by_fold):
    return by_fold.get(folded, [])


def scan_text(text: str, by_fold, infinitives):
    exact = []  # dicts
    inflected = []
    verbs = []
    seen_exact = set()
    seen_infl = set()
    seen_verb = set()

    for pos, raw, stripped in tokenize(text):
        f = fold(stripped)
        if not f:
            continue
        hits = lookup(f, by_fold)
        if hits:
            for rank, fr, en in hits:
                key = (pos, fr)
                if key not in seen_exact:
                    seen_exact.add(key)
                    exact.append(
                        dict(pos=pos, surface=nfc(stripped), official=fr, rank=rank, english=en, rule="exact")
                    )
            continue  # exact takes precedence; don't also call it inflected

        # noun/adj inflection
        found_infl = False
        for lemma, rule in noun_adj_lemmas(f):
            hits = lookup(lemma, by_fold)
            for rank, fr, en in hits:
                key = (pos, fr, rule)
                if key not in seen_infl:
                    seen_infl.add(key)
                    inflected.append(
                        dict(pos=pos, surface=nfc(stripped), official=fr, rank=rank, english=en, rule=rule)
                    )
                    found_infl = True
            if found_infl:
                break  # keep the first (usually longest-suffix) successful rule

        # verb, even if also an inflection? only if not already exact or noun/adj
        if found_infl:
            continue
        for lemma, rule in verb_infinitive_candidates(f):
            # only if lemma is a known infinitive-like list word
            if lemma in infinitives:
                rank, fr, en = infinitives[lemma]
                key = (pos, fr, rule)
                if key not in seen_verb:
                    seen_verb.add(key)
                    verbs.append(
                        dict(pos=pos, surface=nfc(stripped), official=fr, rank=rank, english=en, rule=rule)
                    )
                break
    return exact, inflected, verbs


PAGES = OrderedDict([
    ("p17", "Everand p17 — chart « Echelle mondiale » (slot words 1–12, current template: échelle)"),
    ("p22", "Everand p22 — caisson of 10 dots (extra figure; no text in the graphic)"),
    ("p24", "Everand p24 — spread-dots + combination/Pascal diagram (extra figure)"),
    ("p25", "Everand p25 — red bell-curve / Probabilité (extra figure; print used cloche/hasard/chance)"),
    ("p37", "Everand p37 — « Énergie libre » bar (slot words 1–12, current: libre / énergie)"),
    ("p41", "Everand p41 — tree of life (extra figure)"),
    ("p50", "Everand p50 — outils / états boxes (slot words 1–12, current: outil nombreux)"),
    ("p67", "Everand p67 — portrait of Rudolf Clausius (extra figure; no text on the photo)"),
    ("p74", "Everand p74 — yin-yang symbol (extra figure; print rebus noirceur/blanchir)"),
    ("p95", "Everand p95 — Dévaluation monétaire chart through 2025 (extra figure; likely absent from 2024 print)"),
    ("p116", "Everand p116 — Source d'énergie table (extra figure)"),
    ("p151", "Everand p151 — Évolution du bilan de la BCE (slot words 1–12, current: bilan)"),
    ("p154", "Everand p154 — Weimar stamp (excluded « million »; dropped from some print templates)"),
    ("p158", "Everand p158 — indice baguette chart (slot words 1–12, current: indice baguette acheter travail; minutes excluded)"),
    ("p165", "Everand p165 — Pluie/Soleil decision tree (slot words 1–12, current: pluie soleil)"),
    ("p244", "Everand p244 — identity web (slot words 1–12, current: joindre métier achat; opinions excluded)"),
    ("p291", "Everand p291 — YIN/YANG opposites table (slot words 1–12, current: automne hiver élève silence parole recevoir donner)"),
    ("cover", "Front cover (slot words 13–14, current: énergie monnaie)"),
    ("sommaire", "Sommaire / table of contents (slot words 18–19)"),
    ("backcover", "Back cover (optional reading of « couverture » for 13–14)"),
    ("bio", "À propos de l'auteur (biography text; years/word 17 context, not 1–14)"),
    ("chapter_openings", "Chapter openings combined (slot words 20–21)"),
])

# Which pages belong to which hunt slots
SLOT_PAGES = {
    "1-12 images (current Everand 8)": ["p17", "p37", "p50", "p151", "p158", "p165", "p244", "p291"],
    "1-12 extra figures (not in current 8)": ["p22", "p24", "p25", "p41", "p67", "p74", "p95", "p116", "p154"],
    "13-14 cover": ["cover"],
    "13-14 back cover (hypothesis only)": ["backcover"],
    "18-19 sommaire": ["sommaire"],
    "20-21 chapter openings": ["chapter_openings"],
}


def fmt_row(d, excluded=False):
    flag = " — OFFICIALLY EXCLUDED" if excluded else ""
    return (
        f"| {d['pos']} | {d['surface']} | {d['official']} | {d['rank']} | {d['english']} | {d['rule']}{flag} |"
    )


def is_excluded(d):
    return fold(d["surface"]) in EXCLUDED_SURFACE or fold(d["official"]) in {"million", "minute", "opinion"}


def unique_lemmas(rows):
    out = OrderedDict()
    for r in rows:
        key = (r["official"], r["english"], r["rank"])
        out.setdefault(key, []).append(r)
    return out


def main():
    fr, en, by_fold, infinitives = load_lists()
    results = OrderedDict()
    for key, title in PAGES.items():
        path = TEXT_DIR / f"{key}.txt"
        text = path.read_text(encoding="utf-8")
        exact, infl, verbs = scan_text(text, by_fold, infinitives)
        results[key] = dict(title=title, exact=exact, infl=infl, verbs=verbs, path=path)

    lines = []
    A = lines.append
    A("# Inflected-form BIP39 scan")
    A("")
    A("Source texts: `/workspace/noizat-hunt/images_text/`.")
    A("Lists: official `fr.txt` / `en.txt`, compared NFC-normalized (and accent-insensitive).")
    A("Ranks are 1-based French BIP39 indices; English is the word at the same rank.")
    A("")
    A("Two match categories besides exact:")
    A("1. **Inflected (noun/adjective)** — plural (`-s`, `-x`, `-aux`), feminine (`-e`, `-es`, `-ne`, `-le`, `-euse`, `-rice`, `-ive`), and plural feminine. This is the category that can change templates.")
    A("2. **Verb forms (weaker)** — conjugated or participle forms whose infinitive is on the list, reported separately.")
    A("")
    A("Elision (`l'énergie` → `énergie`) is stripped before matching and already handled.")
    A("Official clue 10 excludes the surface words **million**, **minutes**, **opinions** (and therefore their exact lemmas million / minute / opinion).")
    A("")
    A("Figure transcripts contain the text *in the graphic and its caption*, not the surrounding body prose, except a short lead-in when it sits immediately against the figure (noted in the transcript).")
    A("")

    # Per-page tables
    A("## Per-page results")
    A("")
    for key, rec in results.items():
        A(f"### {rec['title']}")
        A("")
        A(f"Transcript: `images_text/{key}.txt`")
        A("")
        if rec["exact"]:
            A("**Exact matches** (confirms existing lists)")
            A("")
            A("| pos | surface | official FR | rank | English | rule |")
            A("|---:|---|---|---:|---|---|")
            for d in rec["exact"]:
                A(fmt_row(d, is_excluded(d)))
            A("")
        else:
            A("**Exact matches:** none.")
            A("")
        if rec["infl"]:
            A("**NEW inflected matches** (noun/adjective morphology)")
            A("")
            A("| pos | surface | official FR | rank | English | rule |")
            A("|---:|---|---|---:|---|---|")
            for d in rec["infl"]:
                A(fmt_row(d, is_excluded(d)))
            A("")
        else:
            A("**NEW inflected matches:** none.")
            A("")
        if rec["verbs"]:
            A("**Verb forms (weaker)**")
            A("")
            A("| pos | surface | official FR | rank | English | rule |")
            A("|---:|---|---|---:|---|---|")
            for d in rec["verbs"]:
                A(fmt_row(d, is_excluded(d)))
            A("")
        else:
            A("**Verb forms:** none.")
            A("")

    # Slot summary of NEW candidates that would change templates
    A("## New candidates that would change templates")
    A("")
    A("Only **new inflected (or newly noticed exact) lemmas that are not already in the current template for that slot**, and not officially excluded.")
    A("Verb forms are listed after, as a weaker add-on.")
    A("")

    # Known current template words (folded) by slot
    current = {
        "1-12 images (current Everand 8)": {
            "echelle", "libre", "energie", "outil", "nombreux",
            "bilan", "indice", "baguette", "acheter", "travail",
            "pluie", "soleil", "joindre", "metier", "achat",
            "automne", "hiver", "eleve", "silence", "parole", "recevoir", "donner",
            # print-style extras sometimes mixed into later templates
            "noirceur", "blanchir", "cloche", "hasard", "chance", "mesure",
        },
        "1-12 extra figures (not in current 8)": set(),
        "13-14 cover": {"energie", "monnaie", "pierre"},
        "13-14 back cover (hypothesis only)": {"public", "energie", "monnaie", "pierre", "passion", "science", "theorie", "economie"},
        "18-19 sommaire": {"energie", "economie", "monnaie", "progres", "amour", "bonheur", "science"},
        "20-21 chapter openings": {"piece", "metal", "energie", "physique"},
    }

    new_by_slot = OrderedDict()
    verb_by_slot = OrderedDict()
    exact_new_by_slot = OrderedDict()

    for slot, keys in SLOT_PAGES.items():
        new_items = []
        verb_items = []
        exact_new = []
        known = current.get(slot, set())
        for k in keys:
            rec = results[k]
            page = k
            for d in rec["exact"]:
                if is_excluded(d):
                    continue
                if fold(d["official"]) not in known:
                    exact_new.append((page, d))
            for d in rec["infl"]:
                if is_excluded(d):
                    continue
                if fold(d["official"]) not in known:
                    new_items.append((page, d))
            for d in rec["verbs"]:
                if is_excluded(d):
                    continue
                if fold(d["official"]) not in known:
                    verb_items.append((page, d))
        new_by_slot[slot] = new_items
        verb_by_slot[slot] = verb_items
        exact_new_by_slot[slot] = exact_new

        A(f"### {slot}")
        A("")
        if exact_new:
            A("Newly noticed **exact** list words in this slot's text (not already in the current template):")
            A("")
            A("| page | surface | official FR | rank | English |")
            A("|---|---|---|---:|---|")
            seen = set()
            for page, d in exact_new:
                key = (page, d["official"])
                if key in seen:
                    continue
                seen.add(key)
                A(f"| {page} | {d['surface']} | {d['official']} | {d['rank']} | {d['english']} |")
            A("")
        if new_items:
            A("**New inflected** lemmas:")
            A("")
            A("| page | surface | official FR | rank | English | rule |")
            A("|---|---|---|---:|---|---|")
            seen = set()
            for page, d in new_items:
                key = (page, d["official"], d["surface"])
                if key in seen:
                    continue
                seen.add(key)
                A(f"| {page} | {d['surface']} | {d['official']} | {d['rank']} | {d['english']} | {d['rule']} |")
            A("")
        if not exact_new and not new_items:
            A("No new noun/adjective candidates that would change the current template.")
            A("")
        if verb_items:
            A("Weaker **verb-form** candidates:")
            A("")
            A("| page | surface | official FR | rank | English | rule |")
            A("|---|---|---|---:|---|---|")
            seen = set()
            for page, d in verb_items:
                key = (page, d["official"], d["surface"])
                if key in seen:
                    continue
                seen.add(key)
                A(f"| {page} | {d['surface']} | {d['official']} | {d['rank']} | {d['english']} | {d['rule']} |")
            A("")

    A("## Image pages vs ordinary text, and ambiguities")
    A("")
    A("Classified from the 40 Everand / related screenshots (plus `cover.png`).")
    A("")
    A("**Figure / image pages (charts, illustrations, stamps, tables, photos, captions):**")
    A("")
    A("- p17 — « Echelle mondiale » PIB vs energy chart (also re-cropped as a later screenshot)")
    A("- p22 — textless 10-dot caisson diagram")
    A("- p24 — textless spread-dots diagram + Pascal/combination diagram with a « mesure de pression » callout")
    A("- p25 — red Probabilité bell curve")
    A("- p37 — Énergie libre grey bar")
    A("- p41 — tree of life (Bactéries / Archaea / Eucarya / l'origine)")
    A("- p50 — 2 outils / 5 outils state boxes")
    A("- p67 — photographic portrait of Rudolf Clausius (thermodynamic physicist). No text on the photo. Duplicate screenshot exists.")
    A("- p74 — yin-yang symbol, no text in the glyph (a later screenshot repeats this page)")
    A("- p95 — Dévaluation monétaire vs inflation officielle, series through 2025")
    A("- p116 — Source d'énergie / Temporalité / Preuve table")
    A("- p151 — Évolution du bilan de la BCE (also re-cropped later)")
    A("- p154 — Weimar « 2 Millionen » stamp")
    A("- p158 — indice baguette chart (also re-cropped later)")
    A("- p165 — Pluie / Soleil decision tree")
    A("- p244 — identity web")
    A("- p291 — YIN / YANG opposites table")
    A("- front cover (`cover.png`)")
    A("- back cover (yellow 2024 print rear, ISBN 978-9916-723-86-9)")
    A("")
    A("**Ordinary text or non-figure book pages:** chapter-opening spreads (chs. 1, 3–16 and others), sommaire, « À propos de l'auteur » / book blurb, plus one X/Twitter screenshot that is not from the book.")
    A("")
    A("**Ambiguous / limited text:**")
    A("")
    A("- p22 diagram: no printed words inside the graphic.")
    A("- p67 portrait: no printed words on the photograph; identification as Rudolf Clausius comes from the sentence above it.")
    A("- p74 yin-yang: no printed words in the symbol.")
    A("- p41 tree of life: many taxon labels; a couple of legend lines are small and only partly legible.")
    A("- p154 stamp: German text (`Deutsches Reich`, `2 Millionen`, `MARK`), not French.")
    A("- p50 right-hand box: labels are small but were readable on a zoomed crop (`Trop nombreux pour être énumérés`, `Stocké ou sorti de l'établi`).")
    A("- p95 is a digital-edition chart running to 2025; hunters have said this later series is not in the 2024 print, so words from this figure are a weak basis for a 2024-print phrase.")
    A("")

    A("## Judgement")
    A("")
    A("The scan was worth doing. A handful of real missed forms sit *inside the current eight hunt images*, and one of them is strong.")
    A("")
    A("1. **Strong: `mondiale` → `mondial` (rank 1263, English **oven**) on p17.** It is in the chart title itself, `Echelle mondiale`, beside the word already used (`échelle` / English **erase**). If the author counted inflected forms, the first image is two words (`échelle`, `mondial`) rather than one. That is the hunter's exact example, and it would change the 1–12 layout, not just add a synonym to a pick list.")
    A("2. **Solid but secondary: `passions` → `passion` (1438, **recipe**) on p244, under Hobbies (« Mes passions »).** It is in the identity-web figure. It would be added to the existing `joindre / métier / achat` group. Official exclusion of `opinions` does not apply here.")
    A("3. **Solid but secondary: `Nobles` → `noble` (1323, **pipe**) in the p291 table, YANG column, opposite `Roturiers`.** Same kind of miss as (2): a plural sitting in a table we already mine. It would widen the already long p291 pick list (`automne hiver élève silence parole recevoir donner` + `noble`).")
    A("4. **`Achats` → `achat` and `outils` → `outil` are inflections we already treated as the singular list word, because the singular also appears (`Chaque outil`, and `achat` was already stemmed).** Not a change.")
    A("5. **Officially excluded and should stay out:** `millions` → `million` (p151 axis and p154 caption/stamp), `minutes` → `minute` (p158), `opinions` → `opinion` (p244). These confirm the extraction, they do not add candidates.")
    A("6. **Weaker verb/participle forms that appear as *diagram labels* (more interesting than body-text conjugations, still weaker than 1–3):** p50 `énumérés` → `énumérer` (691, **film**) and `sorti` / `sortent` → `sortir` (1794, **then**); p165 `protégé` → `protéger` (1562, **segment**), a consequence label in the decision tree.")
    A("7. **Adjacent exact words, not previously in the 8-image template, but not as strong as (1)–(3):** p17 and p158 chart attribution `Source` → `source` (1802, **thrive**); p37 definition sentence `chaleur` (367, **column**) and `utile` (1959, **visit**), plus `exemples` → `exemple` (766, **garden**); p291 lead-in `chaleur` again. These are printed next to the figures but are either boilerplate (`Source :`) or prose, not labels in the graphic.")
    A("8. **Extra figures not in the current eight.** If any of these were later judged to be among the eight images, they do have list words: p24 caption/callout has exact `nature`, `théorie`, `mesure`; p95 has exact `ampleur` and `mesure` (but the 2025 chart is a poor 2024-print source); p116 table has exact `énergie`, `fossile`, `travail`, `manuel`, `physique` and inflected `future` → `futur` (888, **humble**). The Clausius portrait and the yin-yang glyph have no printed BIP39 text of their own. The p41 tree has an English label `Animals`; stemming that to French `animal` (111, **assist**) is not a legitimate French inflection.")
    A("9. **Cover / sommaire / chapter openings.** The front cover has no new inflection (`face`, `cachée` / `cacher` are not on the list). Sommaire titles are already the known exact pool; `libertés` does not stem to a list word. Chapter openings already supply `pièce` and `métal`. Openings do contain other list words and a few inflections (`grande` → `grand`, `centrale` → `central`, `siècles` → `siècle`, `banquiers` → `banquier`, `humains` → `humain`, `angoisses` → `angoisse`), but none is as tightly targeted as the ch.11 `pièce de métal` pair, so I would not change 20–21 on this alone. Back-cover `méconnus` → `méconnu` (1218, **oblige**) and `sociaux` → `social` (1778, **taste**) are real but only matter under the back-cover 13–14 hypothesis, which remains weak next to the title words `énergie` and `monnaie`.")
    A("")
    A("**Bottom line:** the one change I would actually put into a template is adding **`mondial` (`oven`)** alongside **`échelle` (`erase`)** for the p17 image. I would also be willing to add **`passion` (`recipe`)** to the p244 group and **`noble` (`pipe`)** to the p291 group, as low-cost extras. I would not, on this evidence, swap cover words, run a backwards reading, or pull years out of anything new here. Verb forms can stay in reserve.")
    A("")

    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_MD} ({OUT_MD.stat().st_size} bytes)")

    # also print a concise console summary
    print("\n==== CONCISE NEW INFLECTED (non-excluded) ====")
    for slot, items in new_by_slot.items():
        if not items:
            continue
        print(f"\n{slot}")
        seen = set()
        for page, d in items:
            key = (page, d["official"])
            if key in seen:
                continue
            seen.add(key)
            print(f"  {page}: {d['surface']} -> {d['official']} (#{d['rank']}, en:{d['english']})  [{d['rule']}]")
    print("\n==== EXACT NEW (non-excluded, not in current template) ====")
    for slot, items in exact_new_by_slot.items():
        if not items:
            continue
        print(f"\n{slot}")
        seen = set()
        for page, d in items:
            key = (page, d["official"])
            if key in seen:
                continue
            seen.add(key)
            print(f"  {page}: {d['surface']} = {d['official']} (#{d['rank']}, en:{d['english']})")
    print("\n==== VERB NEW ====")
    for slot, items in verb_by_slot.items():
        if not items:
            continue
        print(f"\n{slot}")
        seen = set()
        for page, d in items:
            key = (page, d["official"], d["surface"])
            if key in seen:
                continue
            seen.add(key)
            print(f"  {page}: {d['surface']} -> {d['official']} (#{d['rank']}, en:{d['english']})  [{d['rule']}]")


if __name__ == "__main__":
    main()
