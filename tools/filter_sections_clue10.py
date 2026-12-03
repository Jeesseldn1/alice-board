#!/usr/bin/env python3
"""Apply clue-10 plural + repeat filters to the five-section BIP39 lists.

Analysis only. No seeds, no address derivation, no hunt.py.
Picture-print counts come from visual_audit_clue10_2026-11-20.md (by eye),
not from figures.json.
"""
from __future__ import annotations

import csv
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/noizat-hunt")
FR_PATH = ROOT / "audit/conv/fr_official.txt"
EN_PATH = ROOT / "en.txt"
if not EN_PATH.exists() or len(EN_PATH.read_text(encoding="utf-8").splitlines()) != 2048:
    EN_PATH = ROOT / "audit/conv/en_official.txt"

SECTIONS_TSV = ROOT / "bip39_book_sections_2026-11-23.tsv"
LOC_TSV = ROOT / "book_bip39_558_locations_2026-11-19.tsv"
TEXT_DIR = ROOT / "everand/text"
BACKCOVER = ROOT / "backcover.txt"
OUT_MD = ROOT / "bip39_book_sections_filtered_2026-11-23.md"
OUT_TSV = ROOT / "bip39_book_sections_filtered_2026-11-23.tsv"

TOKEN_RE = re.compile(r"[A-Za-zÀ-ÿ]+(?:'[A-Za-zÀ-ÿ]+)?", re.UNICODE)
ELISION = re.compile(r"^(?:l|d|n|s|m|t|c|j|qu)'(.+)$", re.IGNORECASE)

# Picture pages in Section 1 (Everand). Back cover is separate (no page number).
PICTURE_PAGES = {2, 5, 17, 22, 24, 25, 37, 41, 50, 67, 74, 95, 116, 151, 154, 158, 165, 244, 291}
CH4 = set(range(34, 45))
CH11 = set(range(108, 136))
TIGHT5 = CH4 | CH11

# Preferred locks (French, NFC)
LOCK_1_12 = [
    "échelle", "libre", "fossile", "manuel", "bilan", "indice",
    "baguette", "acheter", "pluie", "soleil", "joindre", "métier",
]
LOCK_13_14 = ["monnaie", "pierre"]
LOCK_13_14_BACK = ["passion", "science", "théorie", "économie"]
LOCK_15_16 = ["vision", "vitesse"]
LOCK_17 = ["accepter"]
LOCK_18_19 = ["amour", "bonheur", "économie", "progrès", "science"]
LOCK_18_19_WIDE = ["énergie", "monnaie"]
LOCK_20_21 = ["énergie", "physique"]

# ---------------------------------------------------------------------------
# By-eye INSIDE-picture exact prints (visual_audit_clue10_2026-11-20.md).
# Credits "Source :" / "Source:" are counted as inside (main audit reading).
# p25 "au fur et à mesure" is a caption, not inside.
# Back-cover blurb is running text, not inside a picture.
# ---------------------------------------------------------------------------
# page -> list of (word, count) for exact list-form prints inside the picture
INSIDE_BY_PAGE = {
    2: [("énergie", 1), ("monnaie", 1), ("pierre", 1)],
    5: [],
    17: [("échelle", 1), ("énergie", 1), ("source", 1)],
    22: [],
    24: [("mesure", 1)],
    25: [],
    37: [("énergie", 6), ("libre", 1)],
    41: [("séquence", 1)],
    50: [("nombreux", 1), ("outil", 1)],
    67: [],
    74: [],
    95: [("ampleur", 1), ("mesure", 1), ("source", 1)],
    116: [("source", 1), ("énergie", 5), ("fossile", 1), ("travail", 1), ("manuel", 1), ("physique", 1)],
    151: [("bilan", 2)],
    154: [],
    158: [("indice", 1), ("baguette", 3), ("travail", 2), ("acheter", 2), ("source", 1)],
    165: [("pluie", 1), ("soleil", 1)],
    244: [("joindre", 1), ("métier", 1)],
    291: [
        ("automne", 1), ("hiver", 1), ("élève", 1), ("silence", 1),
        ("parole", 1), ("recevoir", 1), ("donner", 1),
    ],
}

# Plural surfaces found inside pictures, by eye (and back-cover running text, noted separately).
# Lemma is the official French BIP39 word.
PICTURE_PLURALS = [
    # (lemma, surface, where)
    ("million", "millions", "inside p151 y-axis (×1); also French 'millions' in p154 caption, German 'Millionen' on the stamp"),
    ("minute", "minutes", "inside p158 label « en minutes* » (×1)"),
    ("opinion", "opinions", "inside p244 « Opinions » (×1)"),
    ("achat", "Achats", "inside p244 left column (×1)"),
    ("passion", "passions", "inside p244 right column (×1)"),
    ("noble", "Nobles", "inside p291 table (×1)"),
    ("outil", "outils", "inside p50 box titles (×2), plus singular outil ×1 in the same picture"),
]

# Back-cover running-text plurals (not inside a picture). Visual audit §1.
BACKCOVER_PLURALS = [
    ("physique", "physiques", "back-cover blurb « liens physiques »"),
    ("exemple", "exemples", "back-cover blurb"),
    # méconnus, sociaux: méconnu is BIP39 #1218; social is #1778
    ("méconnu", "méconnus", "back-cover blurb"),
    ("social", "sociaux", "back-cover blurb « comportements sociaux »"),
]


def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def fold(s: str) -> str:
    s = nfc(s)
    return "".join(
        c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn"
    ).lower()


def casefold_nfc(s: str) -> str:
    return nfc(s).casefold()


def has_accent(s: str) -> bool:
    return any(unicodedata.category(c) == "Mn" for c in unicodedata.normalize("NFD", nfc(s)))


ENGLISH_STOP = {
    "animals", "animal", "source", "resources", "mark", "millionen",
}

def surface_matches_token(token: str, surface: str) -> bool:
    """Accent-sensitive plural match, with unaccented-OCR tolerance.

    'élevés' must not match 'élèves'; unaccented 'eleves' may match 'élèves'.
    """
    if casefold_nfc(token) == casefold_nfc(surface):
        return True
    if has_accent(token):
        return False
    return fold(token) == fold(surface)


def strip_elision(tok: str) -> str:
    m = ELISION.match(tok)
    return m.group(1) if m else tok


def load_lists():
    fr = [nfc(w) for w in FR_PATH.read_text(encoding="utf-8").splitlines() if w.strip()]
    en = [w for w in EN_PATH.read_text(encoding="utf-8").splitlines() if w.strip()]
    if len(fr) != 2048 or len(en) != 2048:
        raise SystemExit(f"unexpected list lengths fr={len(fr)} en={len(en)}")
    by_fold = {fold(w): (i + 1, w, en[i]) for i, w in enumerate(fr)}
    return fr, en, by_fold


def parse_page_counts(field: str) -> dict[int, int]:
    """Parse 'p17:1;p37:6' or empty into {page: count}."""
    out = {}
    if not field or not str(field).strip():
        return out
    for part in str(field).split(";"):
        part = part.strip()
        if not part:
            continue
        m = re.match(r"p(\d+):(\d+)$", part)
        if m:
            out[int(m.group(1))] = int(m.group(2))
    return out


def load_locations():
    loc = {}
    with LOC_TSV.open(encoding="utf-8") as f:
        r = csv.DictReader(f, delimiter="\t")
        for row in r:
            w = nfc(row["word"])
            loc[w] = {
                "rank": int(row["bip39_index_1based"]),
                "total": int(row["total_count"]),
                "picture": parse_page_counts(row["picture_pages"]),
                "body": parse_page_counts(row["body_pages"]),
                "caption": parse_page_counts(row["caption_pages"]),
                "cover": parse_page_counts(row["cover"]) if row.get("cover") else {},
                "sommaire": parse_page_counts(row["sommaire"]) if row.get("sommaire") else {},
                "credit": parse_page_counts(row["credit"]) if row.get("credit") else {},
                "notes": row.get("notes") or "",
            }
    return loc


def count_on_pages(loc_row: dict, pages: set[int], include_picture=True) -> int:
    total = 0
    buckets = ["body", "caption", "sommaire", "credit", "cover"]
    if include_picture:
        buckets = ["picture"] + buckets
    for b in buckets:
        for p, c in loc_row.get(b, {}).items():
            if p in pages:
                total += c
    return total


def pages_of(loc_row: dict, pages: set[int], include_picture=True) -> list[str]:
    hits = []
    buckets = (["picture"] if include_picture else []) + ["body", "caption", "sommaire", "credit", "cover"]
    found = defaultdict(int)
    src = {}
    for b in buckets:
        for p, c in loc_row.get(b, {}).items():
            if p in pages:
                found[p] += c
                src.setdefault(p, set()).add(b)
    for p in sorted(found):
        tag = "+".join(sorted(src[p]))
        hits.append(f"p{p}×{found[p]}" + (f" ({tag})" if tag != "body" else ""))
    return hits


def plural_surfaces(word: str) -> list[tuple[str, str]]:
    """Forward-generate noun/adjective plural surfaces of a French list word.

    Does not generate feminine singulars or verb conjugations.
    Words already ending in -s/-x/-z are invariant in the masculine; a feminine
    plural may still be generated (nombreux → nombreuses).
    """
    w = nfc(word)
    f = fold(w)
    out: list[tuple[str, str]] = []

    def add(surface: str, rule: str):
        s = nfc(surface)
        if s and fold(s) != f and len(s) >= 3:
            out.append((s, rule))

    if f.endswith("al"):
        add(w[:-2] + "aux", "-al → -aux")
        add(w[:-2] + "ales", "feminine plural -ales")
    if f.endswith("ail"):
        add(w[:-3] + "aux", "-ail → -aux")
        add(w + "s", "-ail + s")
    if f.endswith(("eau", "au", "eu")) and not f.endswith("eau"):
        # -au / -eu
        add(w + "x", "-au/-eu + x")
    if f.endswith("eau"):
        add(w + "x", "-eau + x")
    if f.endswith("eu") and not f.endswith("eau"):
        add(w + "x", "-eu + x")
    if f.endswith("if"):
        add(w[:-2] + "ives", "feminine plural -ives")
        add(w + "s", "+s")
    if f.endswith("eux"):
        add(w[:-3] + "euses", "feminine plural -euses")
    if f.endswith("eur") and not f.endswith("peur"):  # keep -eur adjectives/nouns
        add(w[:-3] + "euses", "feminine plural -euses")
        add(w[:-3] + "rices", "feminine plural -rices")
        add(w + "s", "+s")
    if f.endswith("el"):
        add(w + "les", "feminine plural -elles")
        add(w + "s", "+s")
    # invariant masculine ending: still allow +s only if not already s/x/z
    if not f.endswith(("s", "x", "z", "al", "ail", "eau", "au", "eu", "if", "eur", "el")):
        add(w + "s", "+s")
    # also +s for -al etc already added

    # unique by folded surface
    seen = set()
    uniq = []
    for s, rule in out:
        k = fold(s)
        if k not in seen:
            seen.add(k)
            uniq.append((s, rule))
    return uniq


def plural_lemma_candidates(token_folded: str) -> list[tuple[str, str]]:
    """Reverse: from a surface, guess plural-only lemmas (no feminine singular, no verbs)."""
    t = token_folded
    out: list[tuple[str, str]] = []

    def add(lemma: str, rule: str):
        if lemma and lemma != t and len(lemma) >= 3:
            out.append((lemma, rule))

    if t.endswith("euses"):
        add(t[:-5] + "eur", "plural feminine -euses → -eur")
        add(t[:-5] + "eux", "plural feminine -euses → -eux")
    if t.endswith("rices"):
        add(t[:-5] + "eur", "plural feminine -rices → -eur")
    if t.endswith("ives"):
        add(t[:-4] + "if", "plural feminine -ives → -if")
    if t.endswith("eaux"):
        add(t[:-1], "plural -x (eaux → eau)")
    if t.endswith("aux") and not t.endswith("eaux"):
        add(t[:-3] + "al", "plural -aux → -al")
        add(t[:-3] + "ail", "plural -aux → -ail")
    if t.endswith("ales") and len(t) > 5:
        add(t[:-4] + "al", "feminine plural -ales → -al")
    if t.endswith("elles") and len(t) > 6:
        add(t[:-3], "feminine plural -elles → -el")  # formelles → formel? t[:-3]=formel? "formelles"[:-3]="formel" wait [:-3] is "formel" if we drop "les"? 
        # "formelles"[:-3] = "formel" — actually [:-3] drops "les" giving "formel". Good enough: also t[:-2] = formelle (singular feminine, skip)
    if t.endswith("es") and len(t) > 3:
        add(t[:-1], "plural -s of a word ending in -e")
    if t.endswith("s") and not t.endswith("es") and not t.endswith("aux") and len(t) > 2:
        add(t[:-1], "plural -s")
    if t.endswith("x") and not t.endswith("aux") and len(t) > 2:
        add(t[:-1], "plural -x")

    seen = set()
    uniq = []
    for lemma, rule in out:
        if lemma not in seen:
            seen.add(lemma)
            uniq.append((lemma, rule))
    return uniq


def tokenize_text(text: str) -> list[str]:
    # drop editorial headers / figure notes in square brackets
    text = re.sub(r"^\s*#.*$", " ", text, flags=re.MULTILINE)
    text = re.sub(r"^-{3,}.*$", " ", text, flags=re.MULTILINE)
    text = re.sub(r"\[[^\]]*\]", " ", text)
    out = []
    for m in TOKEN_RE.finditer(text):
        raw = m.group(0)
        stripped = strip_elision(raw)
        if stripped:
            out.append(stripped)
    return out


def load_page_tokens() -> dict[int, list[str]]:
    pages = {}
    for path in TEXT_DIR.glob("p*.txt"):
        p = int(path.stem[1:])
        pages[p] = tokenize_text(path.read_text(encoding="utf-8"))
    return pages


def tokens_for(pages_wanted: set[int], page_tokens: dict[int, list[str]], extra_texts: list[str] | None = None) -> list[str]:
    toks = []
    for p in sorted(pages_wanted):
        toks.extend(page_tokens.get(p, []))
    if extra_texts:
        for t in extra_texts:
            toks.extend(tokenize_text(t))
    return toks


def find_plurals_in_tokens(tokens: list[str], by_fold: dict, restrict_to: set[str] | None = None) -> dict[str, list[tuple[str, str]]]:
    """lemma -> list of (surface, rule) plural hits. restrict_to is NFC lemmas."""
    lemma_set = set(restrict_to) if restrict_to is not None else None
    forward: list[tuple[str, str, str]] = []  # (surface, lemma, rule)
    if lemma_set:
        for w in lemma_set:
            for s, rule in plural_surfaces(w):
                forward.append((s, w, rule))

    hits = defaultdict(list)
    seen_pair = set()
    for tok in tokens:
        if fold(tok) in ENGLISH_STOP:
            continue
        # forward, accent-sensitive
        if lemma_set:
            for s, lemma, rule in forward:
                if surface_matches_token(tok, s):
                    key = (lemma, casefold_nfc(tok), rule)
                    if key not in seen_pair:
                        seen_pair.add(key)
                        hits[lemma].append((tok, rule))
            continue
        # unrestricted reverse path (not used in this script)
        for lemma_f, rule in plural_lemma_candidates(fold(tok)):
            if lemma_f in by_fold:
                rank, lemma, en = by_fold[lemma_f]
                key = (lemma, casefold_nfc(tok), rule)
                if key not in seen_pair:
                    seen_pair.add(key)
                    hits[lemma].append((tok, rule))
    return hits


def load_section_rows():
    rows = defaultdict(list)
    with SECTIONS_TSV.open(encoding="utf-8") as f:
        r = csv.DictReader(f, delimiter="\t")
        for row in r:
            sec = int(row["section"])
            rows[sec].append({
                "word": nfc(row["word_fr"]),
                "rank": int(row["rank"]),
                "en": row["word_en"],
                "note": row["page_or_note"],
            })
    return rows


def in_book_note(note: str) -> bool:
    n = note.lower()
    if "not_in_book" in n or "not in the captured" in n or "not in the book" in n:
        return False
    if "word not printed" in n or "word is not in the book" in n or "word is not in" in n:
        return False
    if "not in the 558" in n:
        return False
    if note.startswith("NOT_IN_BOOK"):
        return False
    return True


def is_tight5(note: str) -> bool:
    return "ch4 " in note or "ch11 " in note or "in chapter 4" in note or "in chapter 11" in note


def fmt_word(w, rank, en):
    return f"`{w}` (#{rank} → `{en}`)"


def list_block(items, limit=None):
    """items: list of (word, rank, en, extra)."""
    use = items if limit is None else items[:limit]
    lines = ["| French | Rank | English | Notes |", "| --- | ---: | --- | --- |"]
    for row in use:
        w, rank, en, extra = row
        lines.append(f"| {w} | {rank} | {en} | {extra} |")
    return "\n".join(lines)


def main():
    fr, en, by_fold = load_lists()
    loc = load_locations()
    sections = load_section_rows()
    page_tokens = load_page_tokens()
    backcover_text = BACKCOVER.read_text(encoding="utf-8") if BACKCOVER.exists() else ""

    # ---- image inventory from visual audit ----
    image_pages = defaultdict(set)  # word -> set of picture pages
    image_total = defaultdict(int)  # word -> exact inside-picture print count
    for p, pairs in INSIDE_BY_PAGE.items():
        for w, c in pairs:
            w = nfc(w)
            image_pages[w].add(p)
            image_total[w] += c

    cross_picture = {w for w, ps in image_pages.items() if len(ps) > 1}
    tight_repeat = {w for w, c in image_total.items() if c > 1}

    picture_plural_lemmas = {nfc(w) for w, _, _ in PICTURE_PLURALS}
    backcover_plural_lemmas = {nfc(w) for w, _, _ in BACKCOVER_PLURALS}

    # OCR plural scan on picture pages + back cover (section 1 source)
    s1_tokens = tokens_for(PICTURE_PAGES, page_tokens, extra_texts=[backcover_text])
    s1_words = [r["word"] for r in sections[1]]
    s1_ocr_plurals = find_plurals_in_tokens(s1_tokens, by_fold, restrict_to=set(s1_words) | picture_plural_lemmas | backcover_plural_lemmas)

    # Official §1 plural drop: a plural surface inside a picture (clue-10 examples + outil/achat/passion/noble).
    # OCR on picture pages may add more; keep only if we can show the surface, and tag source.
    def s1_plural_reason(w: str) -> str | None:
        w = nfc(w)
        for lemma, surface, where in PICTURE_PLURALS:
            if nfc(lemma) == w:
                return f"plural in a picture: {surface} ({where})"
        return None

    # ---- Section 1 raw ----
    s1_raw = sections[1]
    assert len(s1_raw) == 166, len(s1_raw)
    inside_words = set(image_total.keys())
    # sanity: 30 inside
    if len(inside_words) != 30:
        raise SystemExit(f"inside unique count {len(inside_words)} != 30: {sorted(inside_words)}")

    def row_tuple(r, notes=""):
        return (r["word"], r["rank"], r["en"], notes)

    s1_after_plurals = []
    s1_dropped_plurals = []
    for r in s1_raw:
        reason = s1_plural_reason(r["word"])
        if reason:
            s1_dropped_plurals.append((r, reason))
        else:
            s1_after_plurals.append(r)

    def a1_drop_reason(w: str) -> str | None:
        pr = s1_plural_reason(w)
        if pr:
            return pr
        if w in cross_picture:
            pages = ",".join(f"p{p}" for p in sorted(image_pages[w]))
            return f"cross-picture ({len(image_pages[w])} pictures: {pages}; {image_total[w]} exact prints)"
        return None

    def a2_drop_reason(w: str) -> str | None:
        pr = s1_plural_reason(w)
        if pr:
            return pr
        if w in tight_repeat or (w in image_total and image_total[w] > 1):
            pages = ",".join(f"p{p}×{c}" for p, c in ((p, next(cc for pp, cc in INSIDE_BY_PAGE[p] if nfc(pp)==w)) for p in sorted(image_pages[w])))
            return f"image total use {image_total[w]} > 1 ({pages})"
        return None

    s1_a1 = []
    s1_a1_drop = []
    s1_a2 = []
    s1_a2_drop = []
    for r in s1_raw:
        r1 = a1_drop_reason(r["word"])
        r2 = a2_drop_reason(r["word"])
        if r1:
            s1_a1_drop.append((r, r1))
        else:
            s1_a1.append(r)
        if r2:
            s1_a2_drop.append((r, r2))
        else:
            s1_a2.append(r)

    # split inside vs body-only for reporting
    def split_inside(rows):
        inn = [r for r in rows if r["word"] in inside_words]
        out = [r for r in rows if r["word"] not in inside_words]
        return inn, out

    s1_raw_in, s1_raw_body = split_inside(s1_raw)
    s1_pl_in, s1_pl_body = split_inside(s1_after_plurals)
    s1_a1_in, s1_a1_body = split_inside(s1_a1)
    s1_a2_in, s1_a2_body = split_inside(s1_a2)

    # extra: section-source (picture-page text) repeats and OCR plurals, informational
    def s1_text_count(w):
        if w in loc:
            c = count_on_pages(loc[w], PICTURE_PAGES, include_picture=True)
            # back cover exact prints are not in 558 as a page; add from sections note if needed later
            return c
        return 0

    # ---- Section 2 ----
    s2_all = sections[2]
    s2_raw = [r for r in s2_all if in_book_note(r["note"])]
    # 10 in-book
    s2_tokens = tokens_for(set(page_tokens.keys()), page_tokens, extra_texts=[backcover_text])
    s2_ocr_plurals = find_plurals_in_tokens(s2_tokens, by_fold, restrict_to={r["word"] for r in s2_raw})

    def book_total(w):
        return loc[w]["total"] if w in loc else 0

    s2_after_pl = []
    s2_drop_pl = []
    for r in s2_raw:
        if r["word"] in s2_ocr_plurals:
            surfaces = ", ".join(f"{s} ({rule})" for s, rule in s2_ocr_plurals[r["word"]])
            s2_drop_pl.append((r, f"plural in book: {surfaces}"))
        else:
            s2_after_pl.append(r)

    s2_final = []
    s2_drop_rep = []
    for r in s2_after_pl:
        c = book_total(r["word"])
        if c > 1:
            s2_drop_rep.append((r, f"section-local (book) count {c} > 1"))
        else:
            s2_final.append(r)
    # also words dropped only for plural already accounted; combined drop list for repeats applied after plurals

    # ---- Section 3 ----
    s3_all = sections[3]
    s3_raw = [r for r in s3_all if in_book_note(r["note"])]
    s3_ocr_plurals = find_plurals_in_tokens(s3_tokens if False else s2_tokens, by_fold, restrict_to={r["word"] for r in s3_raw})
    s3_after_pl = []
    s3_drop_pl = []
    for r in s3_raw:
        if r["word"] in s3_ocr_plurals:
            surfaces = ", ".join(f"{s} ({rule})" for s, rule in s3_ocr_plurals[r["word"]])
            s3_drop_pl.append((r, f"plural in book: {surfaces}"))
        else:
            s3_after_pl.append(r)
    s3_final = []
    s3_drop_rep = []
    for r in s3_after_pl:
        c = book_total(r["word"])
        if c > 1:
            s3_drop_rep.append((r, f"section-local (book) count {c} > 1"))
        else:
            s3_final.append(r)

    # ---- Section 4: sommaire-local counts from the reference file (eye-read) ----
    # énergie ×3, monnaie ×3, others ×1. Pages p2 and p3.
    SOMMAIRE_COUNT = {
        "énergie": 3,
        "économie": 1,
        "monnaie": 3,
        "progrès": 1,
        "amour": 1,
        "bonheur": 1,
        "science": 1,
    }
    s4_raw = sections[4]
    assert len(s4_raw) == 7
    s4_tokens = tokens_for({2, 3}, page_tokens)
    s4_ocr_plurals = find_plurals_in_tokens(s4_tokens, by_fold, restrict_to={r["word"] for r in s4_raw})
    s4_after_pl = []
    s4_drop_pl = []
    for r in s4_raw:
        if r["word"] in s4_ocr_plurals:
            surfaces = ", ".join(f"{s} ({rule})" for s, rule in s4_ocr_plurals[r["word"]])
            s4_drop_pl.append((r, f"plural in sommaire: {surfaces}"))
        else:
            s4_after_pl.append(r)
    s4_final = []
    s4_drop_rep = []
    for r in s4_after_pl:
        c = SOMMAIRE_COUNT.get(r["word"], 0)
        if c > 1:
            s4_drop_rep.append((r, f"section-local (sommaire) count {c} > 1"))
        else:
            s4_final.append(r)

    # ---- Section 5 tight ----
    s5_all = sections[5]
    s5_raw = [r for r in s5_all if is_tight5(r["note"])]
    if len(s5_raw) != 170:
        # fallback unique
        pass
    # dedup just in case
    seen = set()
    s5_tight = []
    for r in s5_raw:
        if r["word"] not in seen:
            seen.add(r["word"])
            s5_tight.append(r)
    s5_tokens = tokens_for(TIGHT5, page_tokens)
    s5_ocr_plurals = find_plurals_in_tokens(s5_tokens, by_fold, restrict_to={r["word"] for r in s5_tight})

    def tight_count(w):
        if w not in loc:
            return 0
        return count_on_pages(loc[w], TIGHT5, include_picture=True)

    s5_after_pl = []
    s5_drop_pl = []
    for r in s5_tight:
        if r["word"] in s5_ocr_plurals:
            surfaces = ", ".join(f"{s} ({rule})" for s, rule in s5_ocr_plurals[r["word"]])
            s5_drop_pl.append((r, f"plural in ch4∪ch11 (captured pages): {surfaces}"))
        else:
            s5_after_pl.append(r)
    s5_final = []
    s5_drop_rep = []
    for r in s5_after_pl:
        c = tight_count(r["word"])
        if c > 1:
            s5_drop_rep.append((r, f"section-local (ch4∪ch11 captured) count {c} > 1"))
        else:
            s5_final.append(r)

    # Image-ban flag for later sections
    image_banned = {}
    for w in set(list(cross_picture) + list(picture_plural_lemmas) + list(tight_repeat)):
        reasons = []
        if w in picture_plural_lemmas:
            reasons.append(s1_plural_reason(w) or "plural in a picture")
        if w in cross_picture:
            reasons.append(f"cross-picture ({len(image_pages[w])} pictures)")
        if w in tight_repeat:
            reasons.append(f"image total {image_total[w]} > 1")
        image_banned[w] = "; ".join(reasons)

    # Also million/minute/opinion even if not in section lists as exact
    for lemma, surface, where in PICTURE_PLURALS:
        image_banned.setdefault(nfc(lemma), f"plural in a picture: {surface} ({where})")

    # ---- lock survival ----
    def status(word, surviving_set, drop_map):
        if word in surviving_set:
            return "survives"
        if word in drop_map:
            return "DROPPED: " + drop_map[word]
        return "not in raw in-scope list / dropped earlier"

    def drop_map_from(pairs):
        return {r["word"]: reason for r, reason in pairs}

    # Build markdown
    def notes_s1(r, kind):
        bits = []
        w = r["word"]
        if w in inside_words:
            pages = ", ".join(f"p{p}×{image_total[w] and next(c for ww,c in INSIDE_BY_PAGE[p] if nfc(ww)==w)}" for p in sorted(image_pages[w]))
            bits.append(f"inside: {pages} (total {image_total[w]})")
        else:
            bits.append("same-page text / back-cover only")
        if kind == "A1" and a1_drop_reason(w):
            bits.append("OUT: " + a1_drop_reason(w))
        if kind == "A2" and a2_drop_reason(w):
            bits.append("OUT: " + a2_drop_reason(w))
        if kind == "pl" and s1_plural_reason(w):
            bits.append("OUT: " + s1_plural_reason(w))
        extra = s1_ocr_plurals.get(w)
        if extra and not s1_plural_reason(w):
            bits.append("OCR/section-text plural (not used for official A1/A2): " + ", ".join(f"{s}" for s, _ in extra))
        return "; ".join(bits)

    lines = []
    A = lines.append

    A("# BIP39 five-section lists, clue-10 filtered — 23 Nov 2026, Asia/Singapore (UTC+8)")
    A("")
    A("Analysis only. No seed phrases, no address tests, no `FOUND_SECRET`.")
    A("")
    A("## Slot map")
    A("")
    A("The 21 French words sit in five buckets: **14** from picture pages (§1, slots 1–14) + **2** Olympic year-words (§2, 15–16) + **1** département / name word (§3, 17) + **2** sommaire words (§4, 18–19) + **2** from the Energy / Monnaie chapters (§5, 20–21). Words 22–24 stay `open always win` and are not in this file.")
    A("")
    A("## What was filtered")
    A("")
    A("Clue 10 (original): « Les mots million, minutes et opinions ne font pas partie de la solution car utilisés plusieurs fois dans les images ou au pluriel. » Either fault is enough.")
    A("")
    A("The user asked to drop repeats with the same properties as those three words, and to drop plurals, across all five sections.")
    A("")
    A("Two official readings for **§1 (pictures)**:")
    A("")
    A("- **A1 — H1 classic:** drop plurals; drop a word that appears in more than one *picture* (cross-picture). A within-picture-only repeat (bilan ×2, baguette ×3, acheter ×2) is kept.")
    A("- **A2 — tight-on-images:** drop plurals; drop a word whose total exact print count *inside images* is greater than 1. This is the reading that matches « utilisés plusieurs fois dans les images » as a raw count, not only a cross-picture count.")
    A("")
    A("Picture-print counts are the 20 Nov by-eye inventory in `visual_audit_clue10_2026-11-20.md`, not `figures.json`. Chart credits (`Source :` / `Source:`) are counted as inside, which is the main audit reading. The p25 line « au fur et à mesure » is treated as a caption, not inside. The back-cover blurb is running text, not inside a picture.")
    A("")
    A("Plural drop for §1 (official A1/A2): a noun/adjective plural surface of the list word appears **inside a picture**. That is the property million / minutes / opinions actually show, and it is why `outil` (outils ×2 + outil ×1 on p50) is dropped. Feminine singulars (`mondiale`, `future`) are not plurals and were already out of the exact lists. `nombreux` is morphologically a masculine plural, but it *is* the official list word and is printed in exact form; prior audits kept it, and this pass keeps it too.")
    A("")
    A("For **§2–§5**: drop plurals always (a plural surface in that section’s source). Then drop a word whose exact print count *inside that section’s source* is greater than 1. Sources: §2 and §3 = the captured book; §4 = the sommaire only; §5 = tight chapter scope, chapter 4 « Énergie » (p34–p44) ∪ chapter 11 « Monnaie » (p108–p135). A word already banned by a §1 image rule is flagged, not silently removed from its own section.")
    A("")
    A("**Pushback, before the counts.** Clue 10 is a picture-word rule for slots 1–14. Applying “print count > 1” to running text in §§2–5 knocks out the preferred locks `vision` / `vitesse`, `accepter`, and `énergie` / `physique`, because a year-word, a name-word, or a chapter theme-word is supposed to show up more than once in a book. I still compute that reading because it was asked for; I would not treat those lock deaths as evidence the locks were wrong. A2 is also stronger than the author’s three examples support: none of million, minutes, or opinions is a within-picture repeat.")
    A("")
    A("Body-text counts and §5 chapter counts are **lower bounds**: only 140 of 299 Everand pages were photographed, and several pages inside chapters 4 and 11 are missing.")
    A("")

    # Summary table
    A("## Counts at a glance")
    A("")
    A("| Section | Raw (in-scope) | After plurals only | After plurals + repeats | Repeat rule |")
    A("| --- | ---: | ---: | ---: | --- |")
    A(f"| §1 all 166 (inside + same-page text) | 166 | {len(s1_after_plurals)} | A1 {len(s1_a1)} / A2 {len(s1_a2)} | A1 cross-picture; A2 image total > 1 |")
    A(f"| §1 inside pictures only (the official 1–14 pool) | {len(s1_raw_in)} | {len(s1_pl_in)} | **A1 {len(s1_a1_in)} / A2 {len(s1_a2_in)}** | same |")
    A(f"| §1 same-page text / back-cover only | {len(s1_raw_body)} | {len(s1_pl_body)} | A1 {len(s1_a1_body)} / A2 {len(s1_a2_body)} | image-repeat rules do not touch body-only words |")
    A(f"| §2 Olympic year-words in the book | {len(s2_raw)} | {len(s2_after_pl)} | **{len(s2_final)}** | book print count > 1 |")
    A(f"| §3 département / name words in the book | {len(s3_raw)} | {len(s3_after_pl)} | **{len(s3_final)}** | book print count > 1 |")
    A(f"| §4 sommaire | {len(s4_raw)} | {len(s4_after_pl)} | **{len(s4_final)}** | sommaire print count > 1 |")
    A(f"| §5 tight (ch4 ∪ ch11, captured pages) | {len(s5_tight)} | {len(s5_after_pl)} | **{len(s5_final)}** | chapter-scope print count > 1 |")
    A("")

    # Lock table
    A("## Preferred locks")
    A("")

    def lock_line(slot, words, survive_fn, notes=""):
        parts = []
        for w in words:
            ok, why = survive_fn(w)
            mark = "survives" if ok else "DROPPED"
            parts.append(f"`{w}` **{mark}**" + (f" ({why})" if why and not ok else (f" ({why})" if why and ok else "")))
        A(f"- **{slot}:** " + "; ".join(parts) + (f". {notes}" if notes else ""))

    def s1_lock(w, reading):
        fn = a1_drop_reason if reading == "A1" else a2_drop_reason
        r = fn(w)
        if r:
            return False, r
        if w not in {x["word"] for x in s1_raw}:
            return False, "not in the §1 raw list"
        return True, "in §1, passes this reading"

    A("### Under A1 (H1 classic)")
    A("")
    lock_line("1–12 classic loose", LOCK_1_12, lambda w: s1_lock(w, "A1"))
    lock_line("13–14 front-cover hold", LOCK_13_14, lambda w: s1_lock(w, "A1"), "Each is printed once inside the cover image. Back-cover text is not an image, so the whole-wrap double-print of monnaie/pierre is not an A1/A2 kill.")
    lock_line("13–14 back-cover alternative", LOCK_13_14_BACK, lambda w: s1_lock(w, "A1"))
    A("")
    A("### Under A2 (tight-on-images)")
    A("")
    lock_line("1–12 classic loose", LOCK_1_12, lambda w: s1_lock(w, "A2"))
    lock_line("13–14 front-cover hold", LOCK_13_14, lambda w: s1_lock(w, "A2"))
    lock_line("13–14 back-cover alternative", LOCK_13_14_BACK, lambda w: s1_lock(w, "A2"))
    A("")

    def later_lock(w, final_rows, drop_pl, drop_rep, raw_rows):
        if w in {r["word"] for r in final_rows}:
            return True, ""
        for r, reason in drop_pl:
            if r["word"] == w:
                return False, reason
        for r, reason in drop_rep:
            if r["word"] == w:
                return False, reason
        if w not in {r["word"] for r in raw_rows}:
            return False, "not in the in-scope raw list"
        return False, "dropped"

    A("### §§2–5 (plurals + section-local repeats)")
    A("")
    lock_line("15–16 preferred", LOCK_15_16, lambda w: later_lock(w, s2_final, s2_drop_pl, s2_drop_rep, s2_raw))
    lock_line("17 lock", LOCK_17, lambda w: later_lock(w, s3_final, s3_drop_pl, s3_drop_rep, s3_raw))
    lock_line("18–19 preferred pool", LOCK_18_19, lambda w: later_lock(w, s4_final, s4_drop_pl, s4_drop_rep, s4_raw))
    lock_line("18–19 reserved TOC extras", LOCK_18_19_WIDE, lambda w: later_lock(w, s4_final, s4_drop_pl, s4_drop_rep, s4_raw))
    lock_line("20–21 lock", LOCK_20_21, lambda w: later_lock(w, s5_final, s5_drop_pl, s5_drop_rep, s5_tight))
    A("")
    A("**Locks that still stand, if you treat clue 10 as a picture rule only (A1) and do not export uniqueness to running text:** 1–12 classic twelve, monnaie/pierre, vision/vitesse, accepter, the five-word sommaire pool, énergie/physique. Passion is the one preferred-list casualty that is genuinely clue-10-like: `passions` is printed inside the p244 picture.")
    A("")
    A("**Locks that fall if you also apply A2 to pictures:** bilan, baguette, acheter (within-picture repeats). The other nine of the classic twelve, and monnaie/pierre, still stand.")
    A("")
    A("**Locks that fall if you export repeats to §§2–5 running text:** vision (8 prints), vitesse (18), accepter (5), énergie and physique (both repeat inside ch4 ∪ ch11). The five-word sommaire pool still stands; énergie and monnaie drop out of the wider TOC pool because each is printed three times in the sommaire.")
    A("")

    # ---------------- Section 1 detail ----------------
    A("## Section 1 — slots 1–14")
    A("")
    A(f"Raw unique exact list words on picture pages (inside + same-page text + back-cover blurb): **166**. Of those, **30** are inside a picture at least once.")
    A("")
    A(f"After plurals only: **{len(s1_after_plurals)}** (inside {len(s1_pl_in)}, body-only {len(s1_pl_body)}).")
    A(f"After plurals + A1: **{len(s1_a1)}** (inside **{len(s1_a1_in)}**, body-only {len(s1_a1_body)}).")
    A(f"After plurals + A2: **{len(s1_a2)}** (inside **{len(s1_a2_in)}**, body-only {len(s1_a2_body)}).")
    A("")
    A("The useful 1–14 numbers are the inside-picture counts. Same-page body text was included in the raw §1 file as a wider net; clue 10 itself points at words *inside the images*. Image-repeat rules do not remove a body-only word, so A1 and A2 leave the same body-only list as plurals-only.")
    A("")
    A("### Plurals dropped from §1")
    A("")
    if s1_dropped_plurals:
        A(list_block([row_tuple(r, reason) for r, reason in s1_dropped_plurals]))
    else:
        A("None of the 166 exact-form words had a picture plural. (The official exclusions million / minute / opinion are not in the 166 as exact forms; they appear in pictures only as plurals.)")
    A("")
    A("Picture plurals whose exact lemma is *not* in the 166 (already absent from the exact §1 list):")
    A("")
    A("| Lemma | Surface | In the 166? | Where |")
    A("| --- | --- | --- | --- |")
    for lemma, surface, where in PICTURE_PLURALS:
        in166 = "yes" if nfc(lemma) in {r["word"] for r in s1_raw} else "no"
        A(f"| {lemma} | {surface} | {in166} | {where} |")
    A("")
    A("Back-cover running-text plurals (not used to kill a word under official A1/A2, because they are not inside a picture): " + "; ".join(f"`{s}` → `{lem}` ({where})" for lem, s, where in BACKCOVER_PLURALS) + ".")
    A("")

    A("### Cross-picture words (A1 kills these; A2 also does, because each has total image use > 1)")
    A("")
    A("| French | Rank | English | Pictures | Exact image prints |")
    A("| --- | ---: | --- | --- | ---: |")
    for w in sorted(cross_picture, key=lambda x: by_fold[fold(x)][0]):
        rank, frw, enw = by_fold[fold(w)]
        pages = ", ".join(f"p{p}" for p in sorted(image_pages[w]))
        A(f"| {frw} | {rank} | {enw} | {pages} | {image_total[w]} |")
    A("")

    A("### Extra A2-only kills (within-picture repeats, one picture only)")
    A("")
    a2_only = [w for w in sorted(tight_repeat, key=lambda x: by_fold[fold(x)][0]) if w not in cross_picture]
    A("| French | Rank | English | Image prints |")
    A("| --- | ---: | --- | --- |")
    for w in a2_only:
        rank, frw, enw = by_fold[fold(w)]
        pages = ", ".join(f"p{p}×{next(c for ww,c in INSIDE_BY_PAGE[p] if nfc(ww)==w)}" for p in sorted(image_pages[w]))
        A(f"| {frw} | {rank} | {enw} | {pages} (total {image_total[w]}) |")
    A("")

    def emit_word_list(title, rows, note_fn, appendix_key=None):
        A(f"### {title}")
        A("")
        A(f"**{len(rows)}** words.")
        A("")
        rows_sorted = sorted(rows, key=lambda r: (r["rank"], r["word"]))
        decorated = [(r["word"], r["rank"], r["en"], note_fn(r) if note_fn else "") for r in rows_sorted]
        if len(decorated) > 80:
            A(list_block(decorated, 40))
            A("")
            A(f"First 40 shown. The remaining {len(decorated)-40} are in the appendix ({appendix_key}).")
            A("")
            return appendix_key, title, decorated
        else:
            A(list_block(decorated))
            A("")
            return None

    appendices = []
    for title, rows, fn, key in [
        ("Inside-picture survivors under A1 (H1 classic)", s1_a1_in, lambda r: notes_s1(r, "ok"), None),
        ("Inside-picture survivors under A2 (tight-on-images)", s1_a2_in, lambda r: notes_s1(r, "ok"), None),
        ("Same-page text / back-cover words still in after plurals (A1 and A2 leave this list unchanged)", s1_a1_body, lambda r: notes_s1(r, "ok"), "s1-body"),
    ]:
        app = emit_word_list(title, rows, fn, key)
        if app:
            appendices.append(app)

    # ---------------- Section 2 ----------------
    A("## Section 2 — slots 15–16 (Olympic year-words)")
    A("")
    A(f"In-scope raw list: the **{len(s2_raw)}** official Olympic-year ranks whose French word is actually in the captured book. The other official year-words (and optional `vital` / 2021) are already out because every word 1–21 has to be printed in the book.")
    A("")
    A(f"After plurals only: **{len(s2_after_pl)}**. After plurals + book-print count > 1: **{len(s2_final)}**.")
    A("")
    if s2_drop_pl:
        A("Dropped as plurals:")
        A("")
        A(list_block([row_tuple(r, reason) for r, reason in s2_drop_pl]))
        A("")
    else:
        A("No book-plural surface was found for any of the 10 in-book year-words.")
        A("")
    A("Dropped as section-local repeats (book count > 1):")
    A("")
    A(list_block([row_tuple(r, reason + (f"; also image-banned: {image_banned[r['word']]}" if r["word"] in image_banned else "")) for r, reason in s2_drop_rep]))
    A("")
    A("Survivors:")
    A("")
    def s2_note(r):
        c = book_total(r["word"])
        flag = f"; image-banned: {image_banned[r['word']]}" if r["word"] in image_banned else ""
        return f"book count {c}{flag}"
    A(list_block([row_tuple(r, s2_note(r)) for r in sorted(s2_final, key=lambda r: r["rank"])]))
    A("")
    A("Preferred `vision` (8 prints) and `vitesse` (18 prints) both fail the section-local repeat rule. The four survivors — `traction`, `uranium`, `vétuste`, `voter` — have no used author-bio tie in our packs. I would not swap the preferred pair for these four on the strength of a running-text uniqueness rule.")
    A("")

    # ---------------- Section 3 ----------------
    A("## Section 3 — slot 17 (département / name)")
    A("")
    A(f"In-scope raw list: the **{len(s3_raw)}** in-book words from the shortlist plus every captured word whose rank is a département number. Words such as `acteur`, `accabler` and `acclamer` are out because they are not in the book.")
    A("")
    A(f"After plurals only: **{len(s3_after_pl)}**. After plurals + book-print count > 1: **{len(s3_final)}**.")
    A("")
    if s3_drop_pl:
        A("Dropped as plurals:")
        A("")
        A(list_block([row_tuple(r, reason + (f"; also image-banned: {image_banned[r['word']]}" if r["word"] in image_banned else "")) for r, reason in s3_drop_pl]))
        A("")
    else:
        A("No book-plural surface was found for the in-book §3 words, other than any recorded below.")
        A("")
    A("Dropped as section-local repeats (book count > 1):")
    A("")
    A(list_block([row_tuple(r, reason + (f"; also image-banned: {image_banned[r['word']]}" if r["word"] in image_banned else "")) for r, reason in sorted(s3_drop_rep, key=lambda x: x[0]["rank"])]))
    A("")
    A("Survivors:")
    A("")
    def s3_note(r):
        c = book_total(r["word"])
        flag = f"; image-banned: {image_banned[r['word']]}" if r["word"] in image_banned else ""
        return f"book count {c}{flag}"
    A(list_block([row_tuple(r, s3_note(r)) for r in sorted(s3_final, key=lambda r: r["rank"])]))
    A("")
    A("Preferred `accepter` is printed 5 times (including once at the opening of chapter 4) and is dropped by the section-local repeat rule. That is a mechanical result, not a reason to abandon Creuse 23: clue 11 ties word 17 to the author’s name, and a name-clue word can easily be reused.")
    A("")

    # ---------------- Section 4 ----------------
    A("## Section 4 — slots 18–19 (sommaire)")
    A("")
    A(f"Raw: **{len(s4_raw)}** exact BIP39 words in the table of contents, eye-read on p2–p3.")
    A("")
    A(f"After plurals only: **{len(s4_after_pl)}**. After plurals + sommaire-print count > 1: **{len(s4_final)}**.")
    A("")
    if s4_drop_pl:
        A("Dropped as plurals:")
        A("")
        A(list_block([row_tuple(r, reason) for r, reason in s4_drop_pl]))
        A("")
    else:
        A("No plural surface of these seven words appears in the sommaire. (`Libertés` is in a heading, but `liberté` is not one of the seven list words.)")
        A("")
    if s4_drop_rep:
        A("Dropped as section-local repeats (sommaire count > 1):")
        A("")
        A(list_block([row_tuple(r, reason + (f"; also image-banned: {image_banned[r['word']]}" if r["word"] in image_banned else "")) for r, reason in s4_drop_rep]))
        A("")
    A("Survivors (this is exactly the preferred 18–19 pool):")
    A("")
    def s4_note(r):
        c = SOMMAIRE_COUNT.get(r["word"], 0)
        flag = f"; image-banned: {image_banned[r['word']]}" if r["word"] in image_banned else ""
        return f"sommaire count {c}{flag}"
    A(list_block([row_tuple(r, s4_note(r)) for r in sorted(s4_final, key=lambda r: r["rank"])]))
    A("")

    # ---------------- Section 5 ----------------
    A("## Section 5 — slots 20–21 (tight: ch4 ∪ ch11)")
    A("")
    A(f"In-scope raw list: **{len(s5_tight)}** unique exact words on the captured pages of chapter 4 (p34–p44) and chapter 11 (p108–p135). Captured: ch4 p34, p37, p39, p41, p43 (6 pages missing); ch11 p108, p111, p113, p116, p118, p120, p123, p125, p128, p130, p133, p135 (14 pages missing). All counts below are lower bounds.")
    A("")
    A(f"After plurals only: **{len(s5_after_pl)}**. After plurals + chapter-scope print count > 1: **{len(s5_final)}**.")
    A("")
    if s5_drop_pl:
        A("Dropped as plurals (surface found in captured ch4 ∪ ch11 text):")
        A("")
        if len(s5_drop_pl) > 80:
            A(list_block([row_tuple(r, reason) for r, reason in sorted(s5_drop_pl, key=lambda x: x[0]["rank"])], 40))
            A("")
            A(f"First 40 shown. Full list in the appendix (s5-plurals).")
            appendices.append(("s5-plurals", "§5 plurals dropped", [row_tuple(r, reason) for r, reason in sorted(s5_drop_pl, key=lambda x: x[0]["rank"])]))
        else:
            A(list_block([row_tuple(r, reason) for r, reason in sorted(s5_drop_pl, key=lambda x: x[0]["rank"])]))
        A("")
    else:
        A("No plural surface of a tight §5 word was found in the captured chapter text.")
        A("")

    A("Dropped as section-local repeats (count on captured ch4 ∪ ch11 pages > 1). Full list in the appendix if long:")
    A("")
    rep_rows = [row_tuple(r, reason + (f"; also image-banned: {image_banned[r['word']]}" if r["word"] in image_banned else "")) for r, reason in sorted(s5_drop_rep, key=lambda x: x[0]["rank"])]
    if len(rep_rows) > 80:
        A(list_block(rep_rows, 40))
        A("")
        A(f"First 40 of {len(rep_rows)} shown. Full list in the appendix (s5-repeats).")
        appendices.append(("s5-repeats", "§5 section-local repeats dropped", rep_rows))
    else:
        A(list_block(rep_rows))
    A("")

    def s5_note(r):
        c = tight_count(r["word"])
        flag = f"; image-banned: {image_banned[r['word']]}" if r["word"] in image_banned else ""
        return f"ch4∪ch11 captured count {c}{flag}"

    s5_surv_rows = [row_tuple(r, s5_note(r)) for r in sorted(s5_final, key=lambda r: r["rank"])]
    A(f"Survivors (**{len(s5_final)}**):")
    A("")
    if len(s5_surv_rows) > 80:
        A(list_block(s5_surv_rows, 40))
        A("")
        A(f"First 40 of {len(s5_surv_rows)} shown. Full list in the appendix (s5-surv).")
        appendices.append(("s5-surv", "§5 tight survivors after plurals + repeats", s5_surv_rows))
    else:
        A(list_block(s5_surv_rows))
    A("")
    A("Preferred `énergie` and `physique` both repeat inside the tight chapter scope (`énergie` throughout chapter 4 and in the p116 table; `physique` on p34 and again in chapter 4 / chapter 11, including once inside the p116 picture). Under a chapter-wide uniqueness rule they die. Clue 13 points at the *start* of a central chapter, which is why the current lock is the first two BIP39 words on p34, not “the two words that appear only once in the chapter.”")
    A("")

    # Informational OCR plurals in §1 source that were not official kills
    extra_s1 = []
    for w, hits in sorted(s1_ocr_plurals.items(), key=lambda kv: fold(kv[0])):
        if s1_plural_reason(w):
            continue
        extra_s1.append((w, hits))
    A("## Notes that did not change official A1/A2")
    A("")
    A("1. **Credits as captions (S1).** If the three `Source :` / `Source:` credits are taken out of the pictures, `source` is printed inside a picture only once (p116 header). It would then survive A1 and A2. This file keeps the main by-eye reading, so `source` is out under both A1 and A2 (four pictures, four prints).")
    A("2. **Whole-wrap couverture.** If the back-cover blurb is treated as part of the 8th image, `monnaie` and `pierre` are each printed twice (front + back) and would fall under A2, and `public` (×2, text only) would also be a repeat. The visual audit treats that blurb as running text, so official A1/A2 keep monnaie and pierre.")
    A("3. **OCR plurals on picture pages or the back cover** that are *not* inside a picture, and so did not officially drop a §1 word:")
    A("")
    if extra_s1:
        for w, hits in extra_s1:
            if w not in {r["word"] for r in s1_raw} and w not in backcover_plural_lemmas:
                continue
            rank, frw, enw = by_fold[fold(w)]
            surf = ", ".join(f"{s} ({rule})" for s, rule in hits)
            where = "in §1 raw list" if w in {r["word"] for r in s1_raw} else "lemma not in the 166"
            A(f"    - `{frw}` (#{rank} → `{enw}`), {where}: {surf}")
    else:
        A("    None beyond the back-cover list already cited.")
    A("")

    if appendices:
        A("## Appendix — full lists longer than 80 words")
        A("")
        for key, title, decorated in appendices:
            if decorated is None:
                continue
            A(f"### {title} (`{key}`)")
            A("")
            A(list_block(decorated))
            A("")

    A("## Sources")
    A("")
    A("- Candidate lists: `bip39_book_sections_2026-11-23.md` / `.tsv`")
    A("- Picture prints and picture plurals: `visual_audit_clue10_2026-11-20.md` (by eye, 20 Nov 2026)")
    A("- Exact book counts: `book_bip39_558_locations_2026-11-19.tsv`")
    A("- Official French/English BIP39 lists: `audit/conv/fr_official.txt`, `en.txt`")
    A("- Section-source plural scan: Everand page text under `everand/text/` plus `backcover.txt`, using the same noun/adjective plural morphology as `inflected_scan.py` (no verb conjugations, no feminine singulars)")
    A("- Filter definitions: `STATE_NOW.md`, `tight_12_sets_2026-11-19.md`, `trinity_filter_run.md`")
    A("")
    A("Companion table: `bip39_book_sections_filtered_2026-11-23.tsv`.")
    A("")

    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")

    # ---- TSV ----
    # One row per word per filter. filter in {raw, plurals_only, A1, A2, plurals_repeats}
    tsv_rows = []

    def add_tsv(section, r, filt, survives, reason=""):
        tsv_rows.append({
            "section": section,
            "word_fr": r["word"],
            "rank": r["rank"],
            "word_en": r["en"],
            "filter": filt,
            "survives": "true" if survives else "false",
            "reason": reason,
            "scope": "",  # filled by caller if needed
        })

    # I'll keep the requested columns and put reason into filter? No, stick to requested
    # section,word_fr,rank,word_en,filter,survives
    # For dropped rows, filter is the filter that was applied; survives false.
    # I can encode a short reason in filter like "A1" / "A2" / "plurals_only" / "plurals_repeats" / "raw"

    official_rows = []

    def emit(section, r, filt, survives):
        official_rows.append((section, r["word"], r["rank"], r["en"], filt, "true" if survives else "false"))

    # §1
    a1_drop = drop_map_from(s1_a1_drop)
    a2_drop = drop_map_from(s1_a2_drop)
    pl_drop = drop_map_from(s1_dropped_plurals)
    for r in s1_raw:
        emit(1, r, "raw", True)
        emit(1, r, "plurals_only", r["word"] not in pl_drop)
        emit(1, r, "A1", r["word"] not in a1_drop)
        emit(1, r, "A2", r["word"] not in a2_drop)

    # §2
    s2_pl = drop_map_from(s2_drop_pl)
    s2_rep = drop_map_from(s2_drop_rep)
    for r in s2_raw:
        emit(2, r, "raw", True)
        emit(2, r, "plurals_only", r["word"] not in s2_pl)
        emit(2, r, "plurals_repeats", r["word"] not in s2_pl and r["word"] not in s2_rep)

    s3_pl = drop_map_from(s3_drop_pl)
    s3_rep = drop_map_from(s3_drop_rep)
    for r in s3_raw:
        emit(3, r, "raw", True)
        emit(3, r, "plurals_only", r["word"] not in s3_pl)
        emit(3, r, "plurals_repeats", r["word"] not in s3_pl and r["word"] not in s3_rep)

    s4_pl = drop_map_from(s4_drop_pl)
    s4_rep = drop_map_from(s4_drop_rep)
    for r in s4_raw:
        emit(4, r, "raw", True)
        emit(4, r, "plurals_only", r["word"] not in s4_pl)
        emit(4, r, "plurals_repeats", r["word"] not in s4_pl and r["word"] not in s4_rep)

    s5_plm = drop_map_from(s5_drop_pl)
    s5_repm = drop_map_from(s5_drop_rep)
    for r in s5_tight:
        emit(5, r, "raw", True)
        emit(5, r, "plurals_only", r["word"] not in s5_plm)
        emit(5, r, "plurals_repeats", r["word"] not in s5_plm and r["word"] not in s5_repm)

    with OUT_TSV.open("w", encoding="utf-8", newline="") as f:
        wri = csv.writer(f, delimiter="\t", lineterminator="\n")
        wri.writerow(["section", "word_fr", "rank", "word_en", "filter", "survives"])
        for row in official_rows:
            wri.writerow(row)

    # Debug print for the parent report (no seeds)
    def names(rows):
        return [r["word"] for r in sorted(rows, key=lambda r: r["rank"])]

    print("=== SUMMARY ===")
    print("s1 raw", 166, "inside", 30, "body", 136)
    print("s1 plurals_only", len(s1_after_plurals), "inside", len(s1_pl_in), "body", len(s1_pl_body))
    print("s1 A1", len(s1_a1), "inside", len(s1_a1_in), "body", len(s1_a1_body))
    print("s1 A2", len(s1_a2), "inside", len(s1_a2_in), "body", len(s1_a2_body))
    print("s1 plural drops:", [(r["word"], reason) for r, reason in s1_dropped_plurals])
    print("s1 A1 inside:", names(s1_a1_in))
    print("s1 A2 inside:", names(s1_a2_in))
    print("s1 A1 drops (all):", [(r["word"], reason) for r, reason in s1_a1_drop])
    print("s1 A2 extra drops:", [(r["word"], reason) for r, reason in s1_a2_drop if r["word"] not in a1_drop])
    print("s2 raw", len(s2_raw), "pl", len(s2_after_pl), "final", len(s2_final), names(s2_final))
    print("s2 pl drops", [(r["word"], reason) for r, reason in s2_drop_pl])
    print("s2 rep drops", [(r["word"], book_total(r["word"])) for r, reason in s2_drop_rep])
    print("s3 raw", len(s3_raw), "pl", len(s3_after_pl), "final", len(s3_final), names(s3_final))
    print("s3 pl drops", [(r["word"], reason) for r, reason in s3_drop_pl])
    print("s3 rep drops", [(r["word"], book_total(r["word"])) for r, reason in s3_drop_rep])
    print("s4 raw", len(s4_raw), "pl", len(s4_after_pl), "final", len(s4_final), names(s4_final))
    print("s4 pl", s4_drop_pl, "rep", [(r["word"], reason) for r, reason in s4_drop_rep])
    print("s5 tight", len(s5_tight), "pl", len(s5_after_pl), "final", len(s5_final))
    print("s5 pl drops", [(r["word"], reason) for r, reason in s5_drop_pl])
    print("s5 lock energie", tight_count("énergie"), "physique", tight_count("physique"))
    print("s5 survivors", names(s5_final))
    print("extra s1 ocr plurals", {w: hits for w, hits in s1_ocr_plurals.items()})
    print("s2 ocr", dict(s2_ocr_plurals))
    print("s3 ocr", dict(s3_ocr_plurals))
    print("s4 ocr", dict(s4_ocr_plurals))
    print("s5 ocr count", len(s5_ocr_plurals), list(s5_ocr_plurals.items())[:30])
    print("wrote", OUT_MD, "bytes", OUT_MD.stat().st_size)
    print("wrote", OUT_TSV, "rows", len(official_rows))


if __name__ == "__main__":
    main()
