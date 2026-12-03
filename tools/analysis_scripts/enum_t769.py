#!/usr/bin/env python3
"""t769u: 7- or 8-picture sets from the 13 launch pictures that yield exactly 14 lemmas.
Analysis only. No seeds, no hunt.py, no addresses.
"""
from itertools import combinations
from collections import defaultdict, Counter

# lemma, multiplicity in this picture, flags
PICS = {
  "cover": [("energie",1,set()), ("monnaie",1,set()), ("pierre",1,set())],
  "backphoto": [],
  "p5": [],
  "p17": [("echelle",1,set()), ("mondial",1,{"fem_only"}), ("energie",1,set()), ("source",1,{"credit"})],
  "p37": [("energie",6,set()), ("libre",1,set())],
  "p74": [],
  "p116": [("source",1,set()), ("energie",5,set()), ("fossile",1,set()), ("travail",1,set()),
           ("manuel",1,set()), ("physique",1,set()), ("futur",2,{"fem_only"})],
  "p151": [("bilan",2,set()), ("million",1,{"pl_only"})],
  "p154": [],  # German only; FR millions is caption
  "p158": [("indice",1,set()), ("baguette",3,set()), ("travail",2,set()), ("acheter",2,set()),
           ("minute",1,{"pl_only"}), ("source",1,{"credit"})],
  "p165": [("pluie",1,set()), ("soleil",1,set())],
  "p244": [("achat",1,{"pl_only"}), ("opinion",1,{"pl_only"}), ("passion",1,{"pl_only"}),
           ("joindre",1,set()), ("metier",1,set())],
  "p291": [("automne",1,set()), ("hiver",1,set()), ("noble",1,{"pl_only"}),
           ("eleve",1,set()), ("silence",1,set()), ("parole",1,set()),
           ("recevoir",1,set()), ("donner",1,set())],
}
# Optional sensitivities
COVER_WRAP = [("energie",7,set()), ("monnaie",2,set()), ("pierre",2,set()),
              ("public",2,set()), ("economie",1,set()), ("passion",1,set()),
              ("science",1,set()), ("theorie",1,set())]
P154_CAPTION = [("million",1,{"pl_only"})]

ACCENT = {
  "echelle":"échelle", "energie":"énergie", "metier":"métier", "eleve":"élève",
  "economie":"économie", "theorie":"théorie",
}
def acc(w): return ACCENT.get(w, w)

ALL = ["cover","backphoto","p5","p17","p37","p74","p116","p151","p154","p158","p165","p244","p291"]
WORDLESS = {"backphoto","p5","p74","p154"}
RESERVED_2021 = {"energie", "physique"}

def tokens(pics, page, credits_in, p154_cap):
    rows = list(pics[page])
    if page == "p154" and p154_cap:
        rows = list(P154_CAPTION)
    out = []
    for lemma, mult, flags in rows:
        if not credits_in and "credit" in flags:
            continue
        out.append((lemma, mult, flags))
    return out

def survivors(pages, pics, allow_pl, rep, drop_fem, reserved, credits_in, p154_cap):
    """rep: allow | cross | within | any. Subset scope = chosen pages only.
    Returns (ordered unique lemmas, contrib dict, killed reasons)."""
    info = defaultdict(lambda: {"pages":set(),"total":0,"max_in":0,"pl":[],"fem":[]})
    for p in pages:
        for lemma, mult, flags in tokens(pics, p, credits_in, p154_cap):
            info[lemma]["pages"].add(p)
            info[lemma]["total"] += mult
            info[lemma]["max_in"] = max(info[lemma]["max_in"], mult)
            info[lemma]["pl"].append("pl_only" in flags)
            info[lemma]["fem"].append("fem_only" in flags)
    killed = {}
    for lemma, inf in info.items():
        pl_only = all(inf["pl"]) and inf["pl"]
        fem_only = all(inf["fem"]) and ind["fem"] if False else (all(inf["fem"]) and len(inf["fem"])>0)
        cross = len(inf["pages"]) > 1
        within = ind["max_in"] > 1 if False else inf["max_in"] > 1
        why = []
        if lemma in reserved:
            why.append("reserved")
        if not allow_pl and pl_only:
            why.append("plural")
        if drop_fem and fem_only:
            why.append("fem")
        if rep == "cross" and cross:
            why.append("cross")
        elif rep == "within" and within:
            why.append("within")
        elif rep == "any" and (cross or within):
            why.append("repeat")
        if why:
            killed[lemma] = why
    seen = set()
    ordered = []
    contrib = {p: [] for p in pages}
    for p in pages:
        for lemma, mult, flags in tokens(pics, p, credits_in, p154_cap):
            if lemma in killed or lemma in seen:
                continue
            seen.add(lemma)
            ordered.append(lemma)
            contrib[p].append(lemma)
    return ordered, contrib, killed

def enumerate_all(pics, cover_in, n, allow_pl, rep, drop_fem, reserved, credits_in, p154_cap, require_contrib):
    pool = list(ALL)
    hits = []
    for combo in combinations(pool, n):
        pages = list(combo)
        has_cover = "cover" in pages
        if cover_in and not has_cover:
            continue
        if (not cover_in) and has_cover:
            continue
        words, contrib, killed = survivors(pages, pics, allow_pl, rep, drop_fem, reserved, credits_in, p154_cap)
        if len(words) != 14:
            continue
        if require_contrib and any(len(v) == 0 for v in contrib.values()):
            continue
        empty = [p for p, v in contrib.items() if not v]
        hits.append((tuple(pages), words, empty, contrib))
    return hits

def roster_key(words):
    return " ".join(acc(w) for w in words)

VARIANTS = [
    (1, True,  True,  "allow"),
    (2, False, True,  "allow"),
    (3, True,  True,  None),   # plurals only = repeats not
    (4, False, True,  None),
    (5, True,  False, "allow"), # repeats only = plurals not
    (6, False, False, "allow"),
    (7, True,  False, None),
    (8, False, False, None),
]
REP_MODES_WHEN_BANNED = ["cross", "within", "any"]

def run_grid(pics, label, drop_fem, reserved, credits_in, p154_cap):
    print(f"\n===== {label} fem_drop={drop_fem} reserved={sorted(reserved) or 'none'} credits={'IN' if credits_in else 'OUT'} p154cap={p154_cap} =====")
    summary = []
    for vid, cover_in, allow_pl, rep_ok in VARIANTS:
        modes = ["allow"] if rep_ok else REP_MODES_WHEN_BANNED
        for rep in modes:
            for n in (7, 8):
                for rc in (True, False):
                    hits = enumerate_all(pics, cover_in, n, allow_pl, rep, drop_fem, reserved, credits_in, p154_cap, rc)
                    rosters = {}
                    for pages, words, empty, contrib in hits:
                        k = roster_key(words)
                        rosters.setdefault(k, []).append((pages, empty, contrib))
                    tag = f"V{vid} n={n} cover={'IN' if cover_in else 'OUT'} pl={'Y' if allow_pl else 'N'} rep={rep} contrib={'all' if rc else 'padOK'}"
                    summary.append((tag, len(hits), len(rosters), hits, rosters))
                    print(f"{tag}: sets={len(hits)} unique_rosters={len(rosters)}")
    return summary

def show_rosters(summary, max_rosters=30, max_sets_each=8):
    for tag, nsets, nros, hits, rosters in summary:
        if nsets == 0:
            continue
        print(f"\n## {tag}  sets={nsets} rosters={nros}")
        items = sorted(rosters.items(), key=lambda kv: -len(kv[1]))
        for i, (k, sets) in enumerate(items[:max_rosters]):
            print(f"  [{len(sets)} sets] {k}")
            for pages, empty, contrib in sets[:max_sets_each]:
                empt = f" empty={list(empty)}" if empty else ""
                print(f"      {list(pages)}{empt}")
            if len(sets) > max_sets_each:
                print(f"      ... +{len(sets)-max_sets_each} more sets")
        if nros > max_rosters:
            print(f"  ... +{nros-max_rosters} more rosters")

if __name__ == "__main__":
    import copy
    base = PICS
    # Primary: user's 2x2 only. Keep fem (not a plural). No silent reserve. Credits IN. p154 empty.
    s1 = run_grid(base, "PRIMARY", drop_fem=False, reserved=set(), credits_in=True, p154_cap=False)
    show_rosters(s1)
    s2 = run_grid(base, "FEM DROPPED (audit default)", drop_fem=True, reserved=set(), credits_in=True, p154_cap=False)
    show_rosters(s2)
    s3 = run_grid(base, "RESERVE energie/physique", drop_fem=False, reserved=RESERVED_2021, credits_in=True, p154_cap=False)
    show_rosters(s3)
    s4 = run_grid(base, "FEM DROP + RESERVE", drop_fem=True, reserved=RESERVED_2021, credits_in=True, p154_cap=False)
    show_rosters(s4)
    s5 = run_grid(base, "PRIMARY credits OUT", drop_fem=False, reserved=set(), credits_in=False, p154_cap=False)
    show_rosters(s5)
    wrap = dict(base)
    wrap["cover"] = COVER_WRAP
    s6 = run_grid(wrap, "COVER = front+back blurb as one picture, PRIMARY flags", drop_fem=False, reserved=set(), credits_in=True, p154_cap=False)
    show_rosters(s6)
    s7 = run_grid(base, "p154 caption millions IN, PRIMARY", drop_fem=False, reserved=set(), credits_in=True, p154_cap=True)
    show_rosters(s7)
