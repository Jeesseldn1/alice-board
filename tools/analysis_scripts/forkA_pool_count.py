#!/usr/bin/env python3
"""Fork A pool size: clue 10 bans only million/minutes/opinions (or their
stated reasons); the author then chose 12 interior words from the leftover
pool, in picture / print order; cover monnaie/pierre = 13–14, both orders.

2 Dec 2026 (t784u). COUNTING / ANALYSIS ONLY.
No hunt.py, no nogate.py, no fastsolve, no solver, no seeds, no addresses.
Never writes a 15–24 or a 24-word phrase.
"""
from __future__ import annotations

import json
import math
import sys
from collections import defaultdict
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

from enum_t769 import PICS, RESERVED_2021, survivors, tokens  # noqa: E402
from backcover_filter_count import (  # noqa: E402
    HELD_CLASSIC_12,
    DISPLAY,
    acc,
    fold,
    load_tested,
)

# ---------------------------------------------------------------------------
# Picture sets. Later-edition pages are out. Cover is slots 13–14 only.
# ---------------------------------------------------------------------------
CLASSIC7 = ["p17", "p37", "p116", "p151", "p158", "p165", "p244"]
WITH_P291 = CLASSIC7 + ["p291"]
# Inside-picture unique exact forms, first-appearance / visual-audit order.
# PICS already encodes this; this list is the report's print-order reference.
PRINT_ORDER = {
    "p17": ["echelle", "mondial", "energie", "source"],
    "p37": ["energie", "libre"],
    "p116": ["source", "energie", "fossile", "travail", "manuel", "physique", "futur"],
    "p151": ["bilan", "million"],
    "p158": ["indice", "baguette", "travail", "acheter", "minute", "source"],
    "p165": ["pluie", "soleil"],
    "p244": ["achat", "opinion", "passion", "joindre", "metier"],
    "p291": ["automne", "hiver", "noble", "eleve", "silence", "parole", "recevoir", "donner"],
}
# p291 column-major order (visual audit alternative): parole/recevoir swap.
P291_COL_ORDER = ["automne", "hiver", "noble", "eleve", "silence", "recevoir", "parole", "donner"]

THREE_NAMED = {"million", "minute", "opinion"}  # lemmas of million, minutes, opinions
FRAME_2021 = {"energie", "physique"}
SOMmaire5 = 5
# 15–16 vision/vitesse both orders × 17 accepter × 18–19 P(5,2)=20
# × 20–21 énergie/physique both orders × 22–24 open always win (swap never run).
FRAME_15_24 = 2 * 1 * (SOMmaire5 * (SOMmaire5 - 1)) * 2 * 1  # 80
COVER_ORDERS = 2  # monnaie / pierre both orders
PHRASES_PER_12 = COVER_ORDERS * FRAME_15_24  # 160

VARIANTS = {
    "A0": "allow",   # only three named out; exact forms kept; repeats kept
    "A1": "allow",   # plurals already out from exact; same pool as A0
    "A2": "cross",   # within-picture repeats kept, cross-picture out
    "A3": "within",  # cross kept, within out (lemma-global, max_in>1)
    "A4": "any",     # both out
}


def comb(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    return math.comb(n, k)


def ways_choose(group_sizes, k, min_each=0, permute_within=False):
    """Number of ways to pick exactly k items from groups.

    If permute_within is False (print order known), each k-subset of a group
    is one subsequence: C(n, t). If True, each subset has t! orders: P(n, t).
    """
    if min_each > 0 and any(n < min_each for n in group_sizes):
        return 0
    dp = [1] + [0] * k
    for n in group_sizes:
        ndp = [0] * (k + 1)
        lo = min_each
        for already in range(k + 1):
            if dp[already] == 0:
                continue
            for t in range(lo, min(n, k - already) + 1):
                ways = comb(n, t)
                if permute_within:
                    ways *= math.factorial(t)
                ndp[already + t] += dp[already] * ways
        dp = ndp
    return dp[k]


def first_appearance_pool(pages, pics, rep, drop_fem, reserved, credits_in, allow_pl=False):
    """Unique surviving interior lemmas in picture + print order.

    Cover is included in the survivor scope (so cross with cover énergie
    counts) but cover words are not in the 1–12 pool.
    Currency: three named lemmas are always banned.
    """
    scope = ["cover"] + list(pages)
    reserved = set(reserved)
    reserved |= THREE_NAMED  # belt and braces; they are already pl_only
    words, contrib, killed = survivors(
        scope, pics, allow_pl, rep, drop_fem, reserved, credits_in, False
    )
    # Re-walk interiors in page order so the pool is first-appearance only
    # and not whatever order survivors() first listed (it walks scope order,
    # which starts with cover — énergie could be attributed to the cover).
    seen = set()
    by_page = {p: [] for p in pages}
    ordered = []
    raw_on_page = {p: [] for p in pages}
    for p in pages:
        for lemma, _mult, flags in tokens(pics, p, credits_in, False):
            if lemma in THREE_NAMED:
                continue
            if lemma in killed:
                # still record that the page had it, for raw-on-page notes
                continue
            if lemma not in raw_on_page[p]:
                raw_on_page[p].append(lemma)
            if lemma in seen:
                continue
            seen.add(lemma)
            ordered.append(lemma)
            by_page[p].append(lemma)
    return ordered, by_page, raw_on_page, killed


def local_within_pool(pages, pics, also_cross, drop_fem, reserved, credits_in):
    """Within-ban applies only to a picture's own repeating tokens.

    A lemma with max_in>1 dies on that picture but survives on pictures
    where it is printed once (W1-style). Cross-ban, if also_cross, still
    kills the lemma everywhere. Used as a sensitivity, not a main A3/A4.
    """
    reserved = set(reserved) | THREE_NAMED
    # collect per page / global
    info = defaultdict(lambda: {"pages": set(), "max_in": 0, "pl": [], "fem": []})
    page_rows = {}
    for p in ["cover"] + list(pages):
        rows = []
        for lemma, mult, flags in tokens(pics, p, credits_in, False):
            rows.append((lemma, mult, flags))
            info[lemma]["pages"].add(p)
            info[lemma]["max_in"] = max(info[lemma]["max_in"], mult)
            info[lemma]["pl"].append("pl_only" in flags)
            info[lemma]["fem"].append("fem_only" in flags)
        page_rows[p] = rows

    def dead_on(lemma, p, mult, flags):
        if lemma in reserved or lemma in THREE_NAMED:
            return True
        pl_only = "pl_only" in flags
        fem_only = "fem_only" in flags
        if pl_only:
            return True
        if drop_fem and fem_only:
            return True
        if also_cross and len(info[lemma]["pages"]) > 1:
            return True
        if mult > 1:
            return True
        return False

    seen = set()
    ordered = []
    by_page = {p: [] for p in pages}
    raw_on_page = {p: [] for p in pages}
    killed_global = {}
    for p in pages:
        for lemma, mult, flags in page_rows[p]:
            if dead_on(lemma, p, mult, flags):
                killed_global.setdefault(lemma, []).append(f"local@{p}×{mult}")
                continue
            if lemma not in raw_on_page[p]:
                raw_on_page[p].append(lemma)
            if lemma in seen:
                continue
            seen.add(lemma)
            ordered.append(lemma)
            by_page[p].append(lemma)
    return ordered, by_page, raw_on_page, killed_global


def source_header_out(ordered, by_page, raw_on_page):
    """W1 also dropped the p116 'Source d'énergie' header, not only credits."""
    ordered = [w for w in ordered if not (w == "source")]
    by_page = {p: [w for w in ws if w != "source"] for p, ws in by_page.items()}
    raw_on_page = {p: [w for w in ws if w != "source"] for p, ws in raw_on_page.items()}
    return ordered, by_page, raw_on_page


def soft_plurals_add(pages, credits_in, drop_fem):
    """Other pl_only lemmas (not the three named). Only used as a switch."""
    extra = []
    if "p244" in pages:
        extra += ["achat", "passion"]
    if "p291" in pages:
        extra += ["noble"]
    return extra


def cell_stats(ordered, by_page, pages):
    N = len(ordered)
    sizes = [len(by_page[p]) for p in pages]
    empty = [p for p in pages if len(by_page[p]) == 0]
    nonempty = [n for n in sizes if n > 0]
    can_all = len(empty) == 0
    n12 = comb(N, 12)
    n12_all = ways_choose(sizes, 12, min_each=1) if can_all else 0
    n12_from_nonempty = ways_choose(nonempty, 12, min_each=0)
    n12_all_nonempty = ways_choose(nonempty, 12, min_each=1) if nonempty and sum(nonempty) >= 12 else 0
    n12_perm = ways_choose(sizes, 12, min_each=0, permute_within=True)
    n12_all_perm = ways_choose(sizes, 12, min_each=1, permute_within=True) if can_all else 0
    return {
        "N": N,
        "sizes": sizes,
        "empty": empty,
        "n_empty": len(empty),
        "can_every_picture_contribute": can_all,
        "C_N_12": n12,
        "n12_print_order": n12,  # print order known ⇒ 1 order per subset
        "n12_all_contribute": n12_all,
        "n12_ignoring_empty_pages": n12_from_nonempty,
        "n12_all_nonempty_contribute": n12_all_nonempty,
        "n12_if_within_order_unknown": n12_perm,
        "n12_all_if_within_order_unknown": n12_all_perm,
        "phrases_print_order": n12 * PHRASES_PER_12,
        "phrases_all_contribute": n12_all * PHRASES_PER_12,
    }


def overlap_2021(ordered):
    return [w for w in ordered if w in FRAME_2021]


def iter_subsets_as_prefixes(ordered, by_page, pages, k=12):
    """Yield each k-subset in picture/print order, plus whether it
    includes at least one first-appearance word from every page."""
    N = len(ordered)
    if N < k:
        return
    index = {w: i for i, w in enumerate(ordered)}
    page_of = {}
    for p, ws in by_page.items():
        for w in ws:
            page_of[w] = p
    needed = [p for p in pages if by_page[p]]
    # If some chosen pages are empty they can never all contribute.
    all_pages_have_words = all(by_page[p] for p in pages)
    for combo in combinations(range(N), k):
        words = tuple(ordered[i] for i in combo)
        hit_pages = {page_of[w] for w in words}
        all_c = all_pages_have_words and all(p in hit_pages for p in pages)
        nonempty_c = all(p in hit_pages for p in needed)
        yield words, all_c, nonempty_c


def build_tested_index(tested_pairs, tested_pools):
    """bag -> list of prefixes; exact prefix lookup stays on tested_pools."""
    pair_mp = frozenset({"monnaie", "pierre"})
    by_bag = defaultdict(list)
    for pref in tested_pools:
        by_bag[frozenset(pref)].append(pref)
    return pair_mp, by_bag


def judge_prefix(words, tested_pairs, tested_pools, pair_mp, by_bag):
    pref = tuple(fold(w) for w in words)
    packs_mp = []
    packs_other = []
    if pref in tested_pools:
        for mode, ws, pack in tested_pools[pref]:
            packs_other.append((pack, mode, tuple(ws)))
        if pair_mp in tested_pairs.get(pref, set()):
            packs_mp = sorted({pack for pack, mode, _ws in packs_other})
            return "TESTED", packs_mp, packs_other
        return "1-12 TESTED, 13-14 OTHER", [], packs_other
    bag = frozenset(pref)
    others = by_bag.get(bag, [])
    if any(pair_mp in tested_pairs.get(other, set()) for other in others if other != pref):
        return "SAME 12, OTHER ORDER", [], []
    if others:
        # same 12 words in another order, but not with monnaie/pierre
        return "SAME 12, OTHER ORDER", [], []
    return "NEW", [], []


def display_list(words):
    return " ".join(acc(w) for w in words)


_TESTED_MEMO = {}


def run_cell(label, pages, pics, rep, drop_fem, reserved, credits_in, tested_pairs, tested_pools, pair_mp, by_bag, local=False, drop_source_header=False):
    if local:
        ordered, by_page, raw_on_page, killed = local_within_pool(
            pages, pics, also_cross=(rep == "any"), drop_fem=drop_fem, reserved=reserved, credits_in=credits_in
        )
        if rep == "cross":
            # local-within + cross is just A2 (cross already kills shared lemmas)
            ordered, by_page, raw_on_page, killed = first_appearance_pool(
                pages, pics, "cross", drop_fem, reserved, credits_in
            )
    else:
        ordered, by_page, raw_on_page, killed = first_appearance_pool(
            pages, pics, rep, drop_fem, reserved, credits_in
        )
    if drop_source_header:
        ordered, by_page, raw_on_page = source_header_out(ordered, by_page, raw_on_page)
    stats = cell_stats(ordered, by_page, pages)
    ov = overlap_2021(ordered)
    tested = {"TESTED": 0, "1-12 TESTED, 13-14 OTHER": 0, "SAME 12, OTHER ORDER": 0, "NEW": 0}
    tested_allc = dict(tested)
    tested_examples = defaultdict(list)
    # Only iterate subsets when we can actually form 12s. Memoize by pool+pages
    # so A0/A1 (identical under exact forms) and repeated switches stay cheap.
    if stats["N"] >= 12:
        memo_key = (tuple(ordered), tuple(pages), tuple((p, tuple(by_page[p])) for p in pages))
        cached = _TESTED_MEMO.get(memo_key)
        if cached:
            tested, tested_allc, tested_examples = cached
        else:
            for words, all_c, _nonempty_c in iter_subsets_as_prefixes(ordered, by_page, pages, 12):
                status, packs, _other = judge_prefix(words, tested_pairs, tested_pools, pair_mp, by_bag)
                tested[status] += 1
                if all_c:
                    tested_allc[status] += 1
                if status != "NEW" and len(tested_examples[status]) < 8:
                    tested_examples[status].append(
                        {"words": display_list(words), "packs": packs, "all_contribute": all_c}
                    )
            _TESTED_MEMO[memo_key] = (tested, tested_allc, dict(tested_examples))
    # Flag held classic 12 membership
    held = tuple(fold(w) for w in HELD_CLASSIC_12)
    held_in_pool = all(fold(w) in {fold(x) for x in ordered} for w in HELD_CLASSIC_12)
    held_is_the_pool = {fold(x) for x in ordered} == set(held) and len(ordered) == 12

    return {
        "label": label,
        "pages": pages,
        "pool": [acc(w) for w in ordered],
        "pool_ascii": list(ordered),
        "by_page": {p: [acc(w) for w in by_page[p]] for p in pages},
        "raw_on_page": {p: [acc(w) for w in raw_on_page[p]] for p in pages},
        "empty": stats["empty"],
        "killed": {k: list(v) if not isinstance(v, list) else v for k, v in killed.items()},
        "overlap_20_21": [acc(w) for w in ov],
        "held_classic_in_pool": held_in_pool,
        "held_classic_is_the_entire_pool": held_is_the_pool,
        **stats,
        "tested": tested if stats["N"] >= 12 else None,
        "tested_all_contribute": tested_allc if stats["N"] >= 12 and stats["can_every_picture_contribute"] else None,
        "tested_examples": {k: v for k, v in tested_examples.items()},
    }


def variant_label(vid, reserve, credits_in, p291, drop_fem=True, local=False, header_out=False):
    bits = [vid]
    bits.append("reserve" if reserve else "no-reserve")
    bits.append("credits-IN" if credits_in else "credits-OUT")
    bits.append("fem-OUT" if drop_fem else "fem-IN")
    bits.append("p291" if p291 else "classic7")
    if local:
        bits.append("within-LOCAL")
    if header_out:
        bits.append("source-header-OUT")
    return " ".join(bits)


def main():
    records, by_prefix, tested_pairs, tested_pools = load_tested(ROOT)
    pair_mp, by_bag = build_tested_index(tested_pairs, tested_pools)
    held = tuple(fold(w) for w in HELD_CLASSIC_12)
    held_mp = pair_mp in tested_pairs.get(held, set())
    n_pref_mp = sum(1 for p, pairs in tested_pairs.items() if pair_mp in pairs)

    cells = []
    # Main grid: A0–A4 × reserve × credits × classic7/p291, default fem out, exact forms.
    # A0 and A1 share rep="allow"; we still emit both labels (they must match).
    for vid, rep in VARIANTS.items():
        for reserve in (False, True):
            reserved = set(RESERVED_2021) if reserve else set()
            for credits_in in (True, False):
                for p291 in (False, True):
                    pages = WITH_P291 if p291 else CLASSIC7
                    label = variant_label(vid, reserve, credits_in, p291)
                    cell = run_cell(
                        label, pages, PICS, rep, True, reserved, credits_in,
                        tested_pairs, tested_pools, pair_mp, by_bag,
                    )
                    cell["variant"] = vid
                    cell["reserve"] = reserve
                    cell["credits_in"] = credits_in
                    cell["p291"] = p291
                    cell["drop_fem"] = True
                    cell["local"] = False
                    cells.append(cell)

    # Fem-in switch: only A0 and A2, classic7 and p291, credits IN, reserve yes/no.
    fem_cells = []
    for vid, rep in (("A0", "allow"), ("A2", "cross"), ("A3", "within"), ("A4", "any")):
        for reserve in (False, True):
            reserved = set(RESERVED_2021) if reserve else set()
            for p291 in (False, True):
                pages = WITH_P291 if p291 else CLASSIC7
                label = variant_label(vid, reserve, True, p291, drop_fem=False)
                cell = run_cell(
                    label, pages, PICS, rep, False, reserved, True,
                    tested_pairs, tested_pools, pair_mp, by_bag,
                )
                cell["variant"] = vid + "-femIN"
                cell["reserve"] = reserve
                cell["credits_in"] = True
                cell["p291"] = p291
                cell["drop_fem"] = False
                cell["local"] = False
                fem_cells.append(cell)

    # Soft other-plurals (achat, passion, noble) on A0: report N only by adding them
    # in print order at their pages. Not mixed into the main grid.
    soft = {}
    for p291 in (False, True):
        pages = WITH_P291 if p291 else CLASSIC7
        extras = soft_plurals_add(pages, True, True)
        # A0 no-reserve credits IN fem OUT
        base = next(
            c for c in cells
            if c["variant"] == "A0" and not c["reserve"] and c["credits_in"] and c["p291"] == p291
        )
        soft[("classic7" if not p291 else "p291")] = {
            "base_N": base["N"],
            "extra": [acc(w) for w in extras],
            "N_if_other_plurals_kept": base["N"] + len(extras),
            "C_if_kept": comb(base["N"] + len(extras), 12),
        }

    # Local within-ban sensitivity (W1-style): A3-local and A4-local,
    # plus W1's extra "all source out including p116 header".
    local_cells = []
    for vid, rep in (("A3", "within"), ("A4", "any")):
        for reserve in (False, True):
            reserved = set(RESERVED_2021) if reserve else set()
            for credits_in in (True, False):
                for p291 in (False, True):
                    for header_out in (False, True):
                        if header_out and credits_in:
                            continue  # header-out is an add-on to credits-out / all-source-out
                        pages = WITH_P291 if p291 else CLASSIC7
                        label = variant_label(vid, reserve, credits_in, p291, local=True, header_out=header_out)
                        cell = run_cell(
                            label, pages, PICS, rep, True, reserved, credits_in,
                            tested_pairs, tested_pools, pair_mp, by_bag, local=True, drop_source_header=header_out,
                        )
                        cell["variant"] = vid + "-local" + ("-headerOUT" if header_out else "")
                        cell["reserve"] = reserve
                        cell["credits_in"] = credits_in
                        cell["p291"] = p291
                        cell["drop_fem"] = True
                        cell["local"] = True
                        cell["header_out"] = header_out
                        local_cells.append(cell)

    # Compact stdout
    def show(cell):
        ev = "ALL-CONTRIB" if cell["can_every_picture_contribute"] else f"empty={cell['empty']}"
        t = cell.get("tested") or {}
        tbits = ""
        if t:
            tbits = (
                f"  tested={t.get('TESTED',0)} "
                f"12-other14={t.get('1-12 TESTED, 13-14 OTHER',0)} "
                f"other-order={t.get('SAME 12, OTHER ORDER',0)} "
                f"new={t.get('NEW',0)}"
            )
        print(
            f"{cell['label']}: N={cell['N']} C={cell['C_N_12']} "
            f"allc={cell['n12_all_contribute']} phrases={cell['phrases_print_order']} "
            f"{ev} held_in={cell['held_classic_in_pool']} "
            f"pool=[{display_list(cell['pool_ascii'])}]{tbits}"
        )

    print(f"templates={len(records)} prefixes={len(by_prefix)} prefixes_with_monnaie_pierre={n_pref_mp} held_mp={held_mp}")
    print(f"FRAME 15–24 = {FRAME_15_24}; ×2 cover = {PHRASES_PER_12} phrases per 12")
    print("\n===== MAIN GRID (exact forms, fem out) =====")
    for c in cells:
        show(c)

    # A0 vs A1 identity check
    mismatches = []
    for a0 in cells:
        if a0["variant"] != "A0":
            continue
        a1 = next(
            x for x in cells
            if x["variant"] == "A1"
            and x["reserve"] == a0["reserve"]
            and x["credits_in"] == a0["credits_in"]
            and x["p291"] == a0["p291"]
        )
        if a0["pool_ascii"] != a1["pool_ascii"]:
            mismatches.append((a0["label"], a1["label"]))
    print(f"\nA0==A1 under exact forms: {not mismatches} mismatches={mismatches}")

    print("\n===== FEM-IN SWITCH =====")
    for c in fem_cells:
        show(c)

    print("\n===== OTHER PLURALS SWITCH (achat, passion, noble) =====")
    for k, v in soft.items():
        print(f"  {k}: base N={v['base_N']} + {v['extra']} => N={v['N_if_other_plurals_kept']} C={v['C_if_kept']}")

    print("\n===== LOCAL WITHIN-BAN SENSITIVITY =====")
    for c in local_cells:
        show(c)

    # p291 column-order note: only lists containing both parole and recevoir flip.
    # That does not change C(N,12); it doubles those particular phrases if both
    # reading orders must be tried. Count them for A0 p291 no-reserve credits IN.
    a0_p291 = next(
        c for c in cells
        if c["variant"] == "A0" and not c["reserve"] and c["credits_in"] and c["p291"] and c["drop_fem"]
    )
    pool_set = set(a0_p291["pool_ascii"])
    both = "parole" in pool_set and "recevoir" in pool_set
    n_both = 0
    if both and a0_p291["N"] >= 12:
        rest = a0_p291["N"] - 2
        n_both = comb(rest, 10)  # must include both words, pick 10 more
    print(f"\np291 column-order: lists that include both parole and recevoir: {n_both} (×2 if both readings tried)")

    out = {
        "meta": {
            "date": "2026-12-02",
            "task": "forkA_pool_count",
            "frame_15_24": FRAME_15_24,
            "phrases_per_12": PHRASES_PER_12,
            "templates_scanned": len(records),
            "prefixes_scanned": len(by_prefix),
            "prefixes_with_monnaie_pierre": n_pref_mp,
            "held_classic_12_tested_with_monnaie_pierre": held_mp,
            "A0_equals_A1_under_exact_forms": not mismatches,
            "p291_lists_with_parole_and_recevoir_A0_noreserve_creditsIN": n_both,
            "note": "Pools and 1–12 prefixes only. No 15–24 words, no 24-word phrases.",
        },
        "main": cells,
        "fem_in": fem_cells,
        "other_plurals": soft,
        "local_within": local_cells,
    }
    # Drop bulky killed maps / examples already limited. Write compact JSON.
    json_path = HERE / "forkA_pool_count_2026-12-02.json"
    json_path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nWrote {json_path}")
    return out


if __name__ == "__main__":
    main()
