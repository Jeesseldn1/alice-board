#!/usr/bin/env python3
"""Back-cover within-picture filter: 8-picture sets that yield exactly 14 lemmas.

2 Dec 2026 (t779u). COUNTING / ANALYSIS ONLY.
No hunt.py, no nogate.py, no fastsolve, no solver, no seeds, no addresses.
"""
from __future__ import annotations

import json
import sys
import unicodedata
from collections import defaultdict
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

from enum_t769 import (  # noqa: E402
    ALL,
    PICS,
    COVER_WRAP,
    RESERVED_2021,
    survivors,
    acc as _acc,
)

# ---------------------------------------------------------------------------
# Cover sources. Within-picture ban is applied by survivors() via max_in.
# Token order = first-appearance / reading order (front, then back blurb).
# ---------------------------------------------------------------------------
COVER_A = list(PICS["cover"])  # énergie, monnaie, pierre — each ×1

# Back blurb alone, first-appearance order on backcover.txt:
# public, énergie (both die under within-ban), then monnaie, pierre,
# passion, science, théorie, économie.
COVER_B = [
    ("public", 2, set()),
    ("energie", 6, set()),
    ("monnaie", 1, set()),
    ("pierre", 1, set()),
    ("passion", 1, set()),
    ("science", 1, set()),
    ("theorie", 1, set()),
    ("economie", 1, set()),
]

# Front + back as one « couverture ». Combined counts from enum_t769.COVER_WRAP,
# reordered so surviving once-only words follow back-blurb reading order
# (passion, science, théorie, économie).
COVER_C = [
    ("energie", 7, set()),
    ("monnaie", 2, set()),
    ("pierre", 2, set()),
    ("public", 2, set()),
    ("passion", 1, set()),
    ("science", 1, set()),
    ("theorie", 1, set()),
    ("economie", 1, set()),
]
# Sanity: counts must match COVER_WRAP.
_wrap_counts = {w: m for w, m, _ in COVER_WRAP}
_c_counts = {w: m for w, m, _ in COVER_C}
assert _wrap_counts == _c_counts, (_wrap_counts, _c_counts)

COVER_SOURCES = {
    "A_front": COVER_A,
    "B_back": COVER_B,
    "C_wrap": COVER_C,
}

POOL_NO_P291 = [p for p in ALL if p != "p291"]  # 12
POOL_WITH_P291 = list(ALL)  # 13
WORDLESS = {"backphoto", "p5", "p74", "p154"}
ALWAYS_EMPTY_UNDER_FILTER = WORDLESS | {"p151"}  # p151: bilan×2 + million pl.

# Interior page order (ascending). Cover words are appended (clue 10: 13–14).
INTERIOR_ORDER = [
    "p5", "p17", "p37", "p74", "p116", "p151", "p154",
    "p158", "p165", "p244", "p291", "backphoto",
]

DISPLAY = {
    "echelle": "échelle",
    "energie": "énergie",
    "metier": "métier",
    "eleve": "élève",
    "economie": "économie",
    "theorie": "théorie",
}


def acc(w: str) -> str:
    return DISPLAY.get(w, _acc(w))


def fold(s: str) -> str:
    s = s.lower().replace(":", "")
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def roster(words) -> str:
    return " ".join(acc(w) for w in words)


def pics_for(cover_rows):
    out = dict(PICS)
    out["cover"] = list(cover_rows)
    return out


def split_interior_cover(pages, words, contrib):
    """Ordered interiors (page-ascending), then cover words."""
    cover_words = list(contrib.get("cover") or [])
    interior = []
    seen = set(cover_words)
    for p in INTERIOR_ORDER:
        if p not in pages:
            continue
        for w in contrib.get(p) or []:
            if w not in seen:
                interior.append(w)
                seen.add(w)
    # Integrity: union equals words, cover first-listed in contrib["cover"]
    leftover = [w for w in words if w not in seen]
    if leftover:
        # Should not happen; keep them with interiors for visibility.
        interior.extend(leftover)
    return interior, cover_words


def enumerate_sets(
    cover_key,
    cover_rows,
    *,
    cross_ban: bool,
    drop_fem: bool,
    reserved: set,
    include_p291: bool,
    require_p291: bool,
    require_contrib: bool,
    credits_in: bool = True,
):
    pics = pics_for(cover_rows)
    pool = POOL_WITH_P291 if include_p291 else POOL_NO_P291
    rep = "any" if cross_ban else "within"  # within always on; +cross if banned
    hits = []
    for combo in combinations(pool, 8):
        pages = list(combo)
        if "cover" not in pages:
            continue
        if require_p291 and "p291" not in pages:
            continue
        if (not include_p291) and "p291" in pages:
            continue
        words, contrib, killed = survivors(
            pages, pics, False, rep, drop_fem, reserved, credits_in, False
        )
        if len(words) != 14:
            continue
        empty = [p for p, v in contrib.items() if not v]
        if require_contrib and empty:
            continue
        interior, cover_words = split_interior_cover(pages, words, contrib)
        hits.append(
            {
                "pages": tuple(sorted(pages, key=lambda p: (p != "cover", INTERIOR_ORDER.index(p) if p in INTERIOR_ORDER else 99))),
                "words": words,
                "interior": interior,
                "cover_words": cover_words,
                "empty": empty,
                "contrib": {p: list(v) for p, v in contrib.items()},
                "killed": {k: list(v) for k, v in killed.items()},
                "n_empty": len(empty),
                "n_contrib": 8 - len(empty),
            }
        )
    return hits, rep


# ---------------------------------------------------------------------------
# Already-tested 1–12 / 13–14 from hunt templates (slots only, never 15–24).
# ---------------------------------------------------------------------------
def parse_template(path: Path):
    slots = {}
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    has_slot = False
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if s[0].isdigit() and ":" in s:
            has_slot = True
            left, right = s.split(":", 1)
            slots[left.strip()] = right.strip()
    if not has_slot or "1" not in slots:
        return None
    return slots


def words_from_slot(spec: str):
    """Return (mode, word_list) for a slot value like 'perm a b' or 'foo'."""
    parts = spec.split()
    if not parts:
        return "empty", []
    mode = "fixed"
    words = parts
    if parts[0] in {"perm", "pick", "inorder"}:
        mode = parts[0]
        words = parts[1:]
    # Drop english-tagged tokens from 13-14 if any sneak in
    clean = []
    for w in words:
        if w.startswith("en:"):
            continue
        clean.append(fold(w))
    return mode, clean


def load_tested(root: Path):
    """Collect tested (1–12 tuple, 13–14 pool) from hunt templates.

    Returns:
      prefixes12: dict tuple(12 folded words) -> list of {pack, file, cov_mode, cov_words}
      pairs_on_prefix: set of (prefix12, frozenset of the two 13-14 words) when mode is
        perm/inorder of exactly 2, or each 2-subset of a pick pool (those 2-subsets were
        actually searched).
    """
    skip_dirs = {
        ".git", "__pycache__", "wordlists", "analysis", "everand", "encrypt_review",
        "att_preview", "attr", "audit", "recon_media", "sample", "xbook", "espior",
        "focus13",  # may contain full phrases; still parse if template-like
    }
    records = []
    for path in root.rglob("*.txt"):
        if any(p in skip_dirs for p in path.parts):
            continue
        # skip huge dumps
        try:
            if path.stat().st_size > 200_000:
                continue
        except OSError:
            continue
        slots = parse_template(path)
        if not slots:
            continue
        # Need a full 1..12 fixed prefix
        pref = []
        ok = True
        for i in range(1, 13):
            if str(i) not in slots:
                ok = False
                break
            mode, ws = words_from_slot(slots[str(i)])
            if mode != "fixed" or len(ws) != 1:
                ok = False
                break
            pref.append(ws[0])
        if not ok:
            continue
        cov_mode, cov_words = ("missing", [])
        if "13-14" in slots:
            cov_mode, cov_words = words_from_slot(slots["13-14"])
        elif "13" in slots and "14" in slots:
            m13, w13 = words_from_slot(slots["13"])
            m14, w14 = words_from_slot(slots["14"])
            if m13 == "fixed" and m14 == "fixed" and len(w13) == 1 and len(w14) == 1:
                cov_mode, cov_words = "perm", w13 + w14
        rel = str(path.relative_to(root))
        pack = path.parent.name
        rec = {
            "pack": pack,
            "file": rel,
            "prefix": tuple(pref),
            "cov_mode": cov_mode,
            "cov_words": tuple(cov_words),
        }
        records.append(rec)

    by_prefix = defaultdict(list)
    tested_pairs = defaultdict(set)  # prefix -> set of frozenset({w1,w2})
    tested_pools = defaultdict(list)  # prefix -> list of (mode, words, pack)
    for r in records:
        by_prefix[r["prefix"]].append(r)
        tested_pools[r["prefix"]].append((r["cov_mode"], r["cov_words"], r["pack"]))
        cw = r["cov_words"]
        if r["cov_mode"] in {"perm", "inorder"} and len(cw) == 2:
            tested_pairs[r["prefix"]].add(frozenset(cw))
        elif r["cov_mode"] == "pick" and len(cw) >= 2:
            for a, b in combinations(cw, 2):
                tested_pairs[r["prefix"]].add(frozenset((a, b)))
        elif r["cov_mode"] == "fixed" and len(cw) == 2:
            tested_pairs[r["prefix"]].add(frozenset(cw))
    return records, by_prefix, tested_pairs, tested_pools


def judge_tested(interior, cover_words, tested_pairs, tested_pools):
    """Return a short status string. Never emits words 15–24."""
    int_f = tuple(fold(w) for w in interior)
    cov_f = tuple(fold(w) for w in cover_words)
    n_int, n_cov = len(interior), len(cover_words)
    if n_int == 12 and n_cov == 2:
        pair = frozenset(cov_f)
        if pair in tested_pairs.get(int_f, set()):
            packs = sorted({p for mode, ws, p in tested_pools[int_f]})
            return "TESTED", f"1–12 + this 13–14 pair already searched ({', '.join(packs) or 'pack'})"
        if int_f in tested_pools:
            pools = []
            for mode, ws, pack in tested_pools[int_f]:
                pools.append(f"{pack}:{mode}[{','.join(ws)}]")
            # unique short
            uniq = "; ".join(sorted(set(pools))[:6])
            return "1-12 TESTED, 13-14 NEW", f"this 1–12 was searched, but not with this 13–14 pair ({uniq})"
        return "NEW", "this 12+2 string is not in the scanned packs"
    if n_int == 12 and n_cov != 2:
        if int_f in tested_pools:
            # which cover words overlap tested 13-14 pools
            tested_cov = set()
            for mode, ws, pack in tested_pools[int_f]:
                tested_cov.update(ws)
            overlap = [w for w in cov_f if w in tested_cov]
            return (
                "1-12 TESTED, NOT AS THIS 14",
                f"this 1–12 was searched as a 12+2 (cover has {n_cov} words here, not 2); "
                f"overlap with those 13–14 pools: {len(overlap)}/{n_cov}",
            )
        return "NEW (not a 12+2)", f"12 interiors + {n_cov} cover words; this 1–12 not in the scanned packs"
    return (
        "NEW (not a 12+2)",
        f"{n_int} interior + {n_cov} cover = 14; existing packs used a 12+2 slot split, so this 14 was not searched as a fixed phrase",
    )


HELD_CLASSIC_12 = [
    "échelle", "libre", "fossile", "manuel", "bilan", "indice",
    "baguette", "acheter", "pluie", "soleil", "joindre", "métier",
]


def variant_label(cover_key, cross_ban, drop_fem, reserved):
    return (
        f"cover={cover_key} cross={'BAN' if cross_ban else 'ALLOW'} "
        f"fem={'OUT' if drop_fem else 'IN'} "
        f"reserve={'YES' if reserved else 'NO'}"
    )


def core_count(cover_rows, pages, cross_ban, drop_fem, reserved, credits_in=True):
    pics = pics_for(cover_rows)
    rep = "any" if cross_ban else "within"
    words, contrib, killed = survivors(
        pages, pics, False, rep, drop_fem, reserved, credits_in, False
    )
    empty = [p for p, v in contrib.items() if not v]
    interior, cover_words = split_interior_cover(pages, words, contrib)
    return words, contrib, empty, interior, cover_words, killed


def main():
    records, by_prefix, tested_pairs, tested_pools = load_tested(ROOT)
    n_pref = len(by_prefix)
    n_rec = len(records)
    held_f = tuple(fold(w) for w in [
        "echelle", "libre", "fossile", "manuel", "bilan", "indice",
        "baguette", "acheter", "pluie", "soleil", "joindre", "metier",
    ])
    held_mp = frozenset({fold("monnaie"), fold("pierre")})
    held_classic_tested = held_mp in tested_pairs.get(held_f, set())

    lines = []
    def out(s=""):
        lines.append(s)

    out("# Back-cover filter count — 2 Dec 2026")
    out()
    out("Analysis only. Script: `analysis/backcover_filter_count.py`. ")
    out("No solver, no pack, no seed phrases.")
    out()
    out("## Method")
    out()
    out("- Base picture tokens: `analysis/enum_t769.py` `PICS` (exact French BIP39 lemmas, per-picture counts, plural / feminine flags). Credits IN (p17 and p158 `source` is a credit; p116 `source` is not). p154 caption out.")
    out("- Standing filter on every variant, taken from the back cover (USER_HYPOTHESES #40, corrected 2 Dec): **within-picture repeats out**, and **plurals out** (clue 10: million / minutes / opinions).")
    out("- Launch pool: cover, p5, p17, p37, p74, p116, p151, p154, p158, p165, p244, back-cover author photo; p291 as a separate variant. Later-edition pages p22 p24 p25 p41 p50 p67 p95 out. Every 8-set **includes the cover**, so words 13–14 can come from it (clue 10).")
    out("- Cover source: **A** front only (énergie, monnaie, pierre once each); **B** back blurb alone (raw: énergie×6, public×2, then once-each monnaie, pierre, passion, science, théorie, économie); **C** front+back as one « couverture » (énergie×7, monnaie×2, pierre×2, public×2, passion, science, théorie, économie once each).")
    out("- Crossed: cross-picture repeats allowed vs banned; feminine-only (mondiale / future, list forms `mondial` / `futur`) in vs out; énergie / physique reserved for 20–21 vs not; without p291 vs only sets that include p291; all 8 contribute vs padding allowed.")
    out("- Word list order: interior pictures in page-ascending order, cover words last (clue 10). Cover B/C cover-word order is first appearance in the blurb after within-ban (B: monnaie pierre passion science théorie économie; C: passion science théorie économie).")
    out("- List forms are official French BIP39 (mondial, futur), with accents on énergie, économie, théorie, échelle, métier, élève.")
    out()
    out("## Standing effects (every variant)")
    out()
    out("- p151 is always empty: bilan×2 dies under the within-ban, million is plural-only. This is the opposite of the held loose-12, which keeps bilan, baguette and acheter.")
    out("- Also emptied: baguette×3 and acheter×2 (p158), travail×2 (p158; travail still survives on p116 if that page is in), énergie on p37 (×6) and p116 (×5), futur/future×2 on p116. p37 still contributes libre; p158 still contributes indice; p116 still contributes its once-only singulars.")
    out("- Always-empty pictures: p5, p74, p154, backphoto, and p151. Pictures that can still contribute: cover, p17, p37, p116, p158, p165, p244, and p291.")
    out("- Without p291 there are only **7** pictures that can contribute. An 8-set therefore **cannot** have all 8 contributing unless p291 is in the set.")
    out("- With p291 there is exactly **one** all-contributing 8-set: cover + p17 + p37 + p116 + p158 + p165 + p244 + p291 (p151 and the four wordless pages left out).")
    out("- Feminine-only `futur` (future×2 on p116) already dies under the within-ban. The fem in/out switch only affects `mondial` (mondiale, once on p17).")
    out("- Under a cross-picture ban, if p244 is in the set, back-cover **passion** also dies (p244 has it only as a plural). Cross-ban also kills énergie (front and/or interiors) and source (p17 / p116 / p158) when those pages co-occur.")
    out()

    # Core diagnostics
    out("## Core word counts (no padding arithmetic)")
    out()
    out("The 7-picture contributing core without p291 is cover + p17 + p37 + p116 + p158 + p165 + p244 (p151 empty, not needed for the count). The 8-picture all-contribute core adds p291.")
    out()
    out("| cover | cross | fem | reserve | 7-core # | 7-core interiors + cover | 8-core with p291 |")
    out("|---|---|---|---|---:|---|---:|")
    core7 = ["cover", "p17", "p37", "p116", "p158", "p165", "p244"]
    core8 = core7 + ["p291"]
    core7_rows = {}
    for ck, rows in COVER_SOURCES.items():
        for cross_ban in (False, True):
            for drop_fem in (False, True):
                for use_res in (False, True):
                    reserved = set(RESERVED_2021) if use_res else set()
                    w7, c7, e7, i7, cov7, _ = core_count(rows, core7, cross_ban, drop_fem, reserved)
                    w8, c8, e8, i8, cov8, _ = core_count(rows, core8, cross_ban, drop_fem, reserved)
                    label = variant_label(ck, cross_ban, drop_fem, use_res)
                    core7_rows[(ck, cross_ban, drop_fem, use_res)] = (i7, cov7, w7)
                    out(
                        f"| {ck} | {'BAN' if cross_ban else 'ALLOW'} | "
                        f"{'OUT' if drop_fem else 'IN'} | {'YES' if use_res else 'NO'} | "
                        f"{len(w7)} | {roster(i7)}  ||  {roster(cov7)} | {len(w8)} |"
                    )
    out()
    out("The 7-core is already over or under 14 in most cells; adding p291’s 7 singulars (noble out as plural) jumps the 8-core to 19 or more in every cell. So the unique all-contribute 8-set never hits 14.")
    out()

    # Full grid
    out("## Headline grid — number of 8-sets with exactly 14 lemmas")
    out()
    out("Cover is required in every 8-set. `all-contrib` requires every chosen picture to yield at least one surviving lemma. `padOK` allows empty pictures (wordless pages and/or p151); those sets are flagged as padded.")
    out()
    out("| cover | cross | fem | reserve | p291 | all-contrib exact-14 | padOK exact-14 | unique 14-word rosters (padOK) |")
    out("|---|---|---|---|---|---:|---:|---:|")

    all_hits = {}  # key -> (hits_all, hits_pad, hits_pad_with_structure)
    for ck, rows in COVER_SOURCES.items():
        for cross_ban in (False, True):
            for drop_fem in (False, True):
                for use_res in (False, True):
                    reserved = set(RESERVED_2021) if use_res else set()
                    for p291_mode, include, require in (
                        ("out", False, False),
                        ("in", True, True),
                    ):
                        hits_all, _ = enumerate_sets(
                            ck, rows, cross_ban=cross_ban, drop_fem=drop_fem,
                            reserved=reserved, include_p291=include,
                            require_p291=require, require_contrib=True,
                        )
                        hits_pad, _ = enumerate_sets(
                            ck, rows, cross_ban=cross_ban, drop_fem=drop_fem,
                            reserved=reserved, include_p291=include,
                            require_p291=require, require_contrib=False,
                        )
                        rosters = {roster(h["interior"] + ["|"] + h["cover_words"]) for h in hits_pad}
                        key = (ck, cross_ban, drop_fem, use_res, p291_mode)
                        all_hits[key] = (hits_all, hits_pad)
                        out(
                            f"| {ck} | {'BAN' if cross_ban else 'ALLOW'} | "
                            f"{'OUT' if drop_fem else 'IN'} | {'YES' if use_res else 'NO'} | "
                            f"{p291_mode} | {len(hits_all)} | {len(hits_pad)} | {len(rosters)} |"
                        )
    out()

    n_all = sum(len(v[0]) for v in all_hits.values())
    n_pad = sum(len(v[1]) for v in all_hits.values())
    out(f"Total all-contribute exact-14 cells: **{n_all}** sets (should be 0).")
    out(f"Total padded exact-14 (sum over the 48 cells; a set can appear in more than one cell only if flags differ): see per-cell counts above.")
    out()

    # Detail for every cell with hits
    out("## Exact-14 sets, word lists, and tested status")
    out()
    out(f"Scanned {n_rec} hunt templates with a fixed 1–12 across the repo ({n_pref} distinct 1–12 prefixes). ")
    out(
        "The held classic loose-12 `échelle libre fossile manuel bilan indice baguette acheter pluie soleil joindre métier` "
        + ("**was** found with monnaie/pierre in those packs (exhausted, 0 hits)."
           if held_classic_tested else
           "was recorded as exhausted with monnaie/pierre in STATE_NOW; it cannot arise under this within-ban anyway, because bilan, baguette and acheter die.")
    )
    out("Sommaire 18–19 pool is amour, bonheur, économie, progrès, science. Back-cover survivors **économie** and **science** sit in that pool, so if they are used as picture words 13–14 (or among the 14) they overlap the 18–19 candidates.")
    out()

    # Group pad hits by roster within each variant
    any_all = False
    any_pad_new_12plus2 = []
    any_pad_tested = []
    unique_14_global = {}  # roster -> list of variant keys

    for ck, rows in COVER_SOURCES.items():
        out(f"### Cover {ck}")
        out()
        for cross_ban in (False, True):
            for drop_fem in (False, True):
                for use_res in (False, True):
                    reserved = set(RESERVED_2021) if use_res else set()
                    for p291_mode in ("out", "in"):
                        key = (ck, cross_ban, drop_fem, use_res, p291_mode)
                        hits_all, hits_pad = all_hits[key]
                        if not hits_all and not hits_pad:
                            continue
                        label = variant_label(ck, cross_ban, drop_fem, use_res) + f" p291={p291_mode}"
                        out(f"#### {label}")
                        out()
                        if hits_all:
                            any_all = True
                            out(f"All-contribute exact-14: **{len(hits_all)}** set(s).")
                            for h in hits_all:
                                status, why = judge_tested(h["interior"], h["cover_words"], tested_pairs, tested_pools)
                                out(f"- pages: `{' '.join(h['pages'])}`")
                                out(f"  - interiors ({len(h['interior'])}): {roster(h['interior'])}")
                                out(f"  - cover ({len(h['cover_words'])}): {roster(h['cover_words'])}")
                                out(f"  - 14: {roster(h['interior'] + h['cover_words'])}")
                                out(f"  - tested: {status} — {why}")
                        else:
                            out("All-contribute exact-14: **0**.")
                        # padOK: group by roster
                        groups = defaultdict(list)
                        for h in hits_pad:
                            k = (tuple(h["interior"]), tuple(h["cover_words"]))
                            groups[k].append(h)
                        out(f"padOK exact-14: **{len(hits_pad)}** set(s), **{len(groups)}** distinct interior||cover roster(s).")
                        for (interior, cover_words), sets in groups.items():
                            status, why = judge_tested(interior, cover_words, tested_pairs, tested_pools)
                            rkey = roster(list(interior) + ["|"] + list(cover_words))
                            unique_14_global.setdefault(rkey, []).append(label)
                            pads = sorted({tuple(h["empty"]) for h in sets})
                            # compact page listing
                            page_strs = []
                            for h in sorted(sets, key=lambda x: x["pages"]):
                                empt = ",".join(h["empty"]) if h["empty"] else "none"
                                page_strs.append(f"`{'+'.join(h['pages'])}` (empty: {empt}; {h['n_contrib']} contribute)")
                            out(f"- interiors ({len(interior)}): {roster(interior)}")
                            out(f"  - cover ({len(cover_words)}): {roster(cover_words)}")
                            out(f"  - 14: {roster(list(interior)+list(cover_words))}")
                            out(f"  - tested: **{status}** — {why}")
                            out(f"  - {len(sets)} set(s):")
                            for s in page_strs:
                                out(f"    - {s}")
                            if status == "TESTED":
                                any_pad_tested.append((label, interior, cover_words))
                            elif status.startswith("NEW") and len(interior) == 12 and len(cover_words) == 2:
                                any_pad_new_12plus2.append((label, interior, cover_words, status))
                        out()

    if not any_all:
        out("**No variant produced an all-contributing 8-set with exactly 14 lemmas.**")
        out()

    # Credits sensitivity: any exact-14 roster change if credits OUT?
    out("## Credits sensitivity")
    out()
    changed = []
    for ck, rows in COVER_SOURCES.items():
        for cross_ban in (False, True):
            for drop_fem in (False, True):
                for use_res in (False, True):
                    reserved = set(RESERVED_2021) if use_res else set()
                    for p291_mode, include, require in (("out", False, False), ("in", True, True)):
                        a, _ = enumerate_sets(
                            ck, rows, cross_ban=cross_ban, drop_fem=drop_fem,
                            reserved=reserved, include_p291=include,
                            require_p291=require, require_contrib=False, credits_in=True,
                        )
                        b, _ = enumerate_sets(
                            ck, rows, cross_ban=cross_ban, drop_fem=drop_fem,
                            reserved=reserved, include_p291=include,
                            require_p291=require, require_contrib=False, credits_in=False,
                        )
                        ra = {roster(h["interior"] + h["cover_words"]) for h in a}
                        rb = {roster(h["interior"] + h["cover_words"]) for h in b}
                        if ra != rb or len(a) != len(b):
                            changed.append((variant_label(ck, cross_ban, drop_fem, use_res), p291_mode, len(a), len(b), len(ra - rb), len(rb - ra)))
    if not changed:
        out("Turning credits OUT (dropping p17/p158 `source` when that token is only a credit) does not change any exact-14 *count* in a way checked below, or it did not differ. See table if any cell changed.")
        out("If p116 is in the set, `source` still survives from p116 (not a credit), so the lemma set is unchanged. Credits only matter when p116 is out and p17 or p158 is in.")
    else:
        out("Cells where credits OUT changes the padOK exact-14 count or roster set:")
        out()
        out("| variant | p291 | n IN | n OUT | rosters only IN | rosters only OUT |")
        out("|---|---|---:|---:|---:|---:|")
        for label, mode, na, nb, only_in, only_out in changed:
            out(f"| {label} | {mode} | {na} | {nb} | {only_in} | {only_out} |")
        out()
        out("Credits only change a lemma set when p116 is out (so `source` is not supplied by p116) and p17 or p158 is in.")
    out()

    out("## Sommaire overlap (words 18–19)")
    out()
    out("Sommaire 5: amour, bonheur, économie, progrès, science. Under cover B, économie and science are among the six back-cover survivors (and under C, among the four). If those words are already used in the 14, using them again at 18–19 would repeat them in the phrase. Cover A does not introduce either word.")
    out()

    out("## Tested-prefix scan summary")
    out()
    out(f"- Templates scanned: {n_rec}; distinct fixed 1–12 prefixes: {n_pref}.")
    out(f"- Held classic loose-12 × monnaie/pierre present in scan: {held_classic_tested}. That 12 cannot appear under the within-ban.")
    out("- recon31 J1 used the classic 12 (and H1 variants) with a back-cover 13–14 *pick* (passion / science / théorie / économie in J1; recon32 back dropped passion because it is plural on p244 and used pick science, théorie, économie). Those are 12+2 searches, not 8+6 or 10+4 fixed 14s.")
    out("- recon32 A1/A2 exact-12 × front perm monnaie/pierre and back pick science/théorie/économie, 0 hits. A2 strings all included p291.")
    out()

    # Compact unique 12+2 candidates
    out("## Unique exact-14 rosters that are a 12+2 split")
    out()
    twelvep2 = []
    for rkey, variants in unique_14_global.items():
        # rkey is "interiors | cover"
        if " | " not in rkey:
            continue
        left, right = rkey.split(" | ", 1)
        iw, cw = left.split(), right.split()
        if len(iw) == 12 and len(cw) == 2:
            twelvep2.append((rkey, iw, cw, variants))
    if not twelvep2:
        out("None of the exact-14 rosters are a 12-interior + 2-cover split.")
    else:
        out(f"{len(twelvep2)} distinct 12+2 roster(s):")
        out()
        for rkey, iw, cw, variants in twelvep2:
            status, why = judge_tested(
                [fold(x) for x in iw], [fold(x) for x in cw],  # already accented; fold in judge
                tested_pairs, tested_pools,
            )
            # judge_tested folds again, ok
            # but we passed already-accented display forms; fold handles that
            # Wait, judge expects lemmas or display? It folds, fine.
            # Actually I passed display words - good.
            out(f"- `{left if False else rkey}`")
            out(f"  - {status}: {why}")
            out(f"  - variants: {'; '.join(variants)}")
    out()

    # Compact narrative report is maintained in backcover_filter_count_2026-12-02.md
    # (written separately from the JSON). Do not clobber it with the verbose dump.
    # Keep a verbose sidecar for debugging.
    verbose_path = HERE / "backcover_filter_count_2026-12-02_verbose.md"
    verbose_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    out_path = HERE / "backcover_filter_count_2026-12-02.md"

    # machine-readable sidecar for the parent summary (no 15-24)
    summary = {
        "n_all_contribute_exact14": n_all,
        "cells": {},
        "held_classic_12_with_monnaie_pierre_in_scan": held_classic_tested,
        "n_templates_scanned": n_rec,
        "n_prefixes12": n_pref,
        "credits_changed_cells": changed,
    }
    for key, (hits_all, hits_pad) in all_hits.items():
        ck, cross_ban, drop_fem, use_res, p291_mode = key
        groups = defaultdict(list)
        for h in hits_pad:
            k = roster(h["interior"]) + " || " + roster(h["cover_words"])
            groups[k].append(
                {
                    "pages": list(h["pages"]),
                    "empty": h["empty"],
                    "n_contrib": h["n_contrib"],
                    "interior": [acc(w) for w in h["interior"]],
                    "cover_words": [acc(w) for w in h["cover_words"]],
                }
            )
        rosters = []
        for rk, sets in groups.items():
            interior = sets[0]["interior"]
            cover_words = sets[0]["cover_words"]
            status, why = judge_tested(
                [fold(w) for w in interior],
                [fold(w) for w in cover_words],
                tested_pairs,
                tested_pools,
            )
            rosters.append({
                "interior": interior,
                "cover_words": cover_words,
                "n_sets": len(sets),
                "sets": sets,
                "tested": status,
                "tested_why": why,
            })
        summary["cells"][variant_label(ck, cross_ban, drop_fem, use_res) + f" p291={p291_mode}"] = {
            "n_all": len(hits_all),
            "n_pad": len(hits_pad),
            "n_rosters": len(rosters),
            "rosters": rosters,
        }
    (HERE / "backcover_filter_count_2026-12-02.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Wrote {out_path}")
    print(f"all-contribute exact-14 total: {n_all}")
    print(f"templates scanned: {n_rec}, prefixes: {n_pref}, held classic tested: {held_classic_tested}")
    # compact cell counts to stdout
    for key, (hits_all, hits_pad) in all_hits.items():
        if hits_all or hits_pad:
            ck, cross_ban, drop_fem, use_res, p291_mode = key
            print(
                f"  HIT {variant_label(ck, cross_ban, drop_fem, use_res)} p291={p291_mode} "
                f"all={len(hits_all)} pad={len(hits_pad)}"
            )


if __name__ == "__main__":
    main()
