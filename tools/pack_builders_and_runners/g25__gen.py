#!/usr/bin/env python3
"""G25 template generator — H1/H3 roster tests (ranks 1–6). No search is run here."""
from __future__ import annotations
import csv, itertools, json, os, re, sys, textwrap
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hunt import Lists, fold

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FIGS = os.path.join(ROOT, "everand/figures/figures.json")
TSV558 = os.path.join(ROOT, "book_bip39_558_locations_2026-11-19.tsv")

L = Lists()
FR = L.frmap

# --- picture inventory from figures.json ---------------------------------
raw = {}
for f in json.load(open(FIGS, encoding="utf-8")):
    p = f["page"]
    raw.setdefault(p, {"inside": [], "caption": []})
    for tok, lemma, idx, en, form in f["inside_bip"]:
        if lemma == "sentence":
            continue
        fm = ("fem" if form in ("feminine", "fem")
              else "plural" if form == "plural"
              else "exact" if form == "exact" else form)
        raw[p]["inside"].append((fold(lemma), fm))
    for tok, lemma, idx, en, form in f["caption_bip"]:
        if lemma == "sentence":
            continue
        fm = ("fem" if form in ("feminine", "fem")
              else "plural" if form == "plural"
              else "exact" if form == "exact" else form)
        raw[p]["caption"].append((fold(lemma), fm))
raw.setdefault(154, {"inside": [], "caption": []})
raw[154]["inside"].append((fold("million"), "foreign"))  # German Millionen; foreign not counted

# Interior eligible pictures: drop cover (2), star (5), typographic table (291)
ELIGIBLE = [p for p in sorted(raw) if p not in (2, 5, 291)]
# Column-wise reading of the p116 money table (headers + body columns)
COL_P116 = ["source", "energie", "fossile", "travail", "manuel", "futur", "physique"]


def get_counts(captions_in: bool, fem_pages, colwise: bool = False):
    """Per-page ordered unique singular FR BIP39 words under R-a (exactly one picture)."""
    banned = set()
    loc = {}
    order = {}
    for p in sorted(raw):
        zones = ["inside"] + (["caption"] if captions_in else [])
        seq, seen = [], set()
        allow_fem = (fem_pages == "all") or (p in fem_pages)
        for z in zones:
            for lemma, fm in raw[p][z]:
                if fm == "foreign":
                    continue
                if fm == "plural":
                    banned.add(lemma)
                    continue
                if fm == "fem" and not allow_fem:
                    continue
                if fm not in ("exact", "fem"):
                    continue
                if lemma not in FR:
                    continue
                if lemma not in seen:
                    seen.add(lemma)
                    seq.append(lemma)
                loc.setdefault(lemma, set()).add(p)
        order[p] = seq
    counts = {}
    for p in ELIGIBLE:
        kept = [w for w in order.get(p, [])
                if w not in banned and len(loc.get(w, ())) == 1]
        if kept:
            counts[p] = kept
    if colwise and 116 in counts:
        surv = set(counts[116])
        counts[116] = [w for w in COL_P116 if w in surv]
        for w in surv:
            if w not in counts[116]:
                counts[116].append(w)
    return counts, banned


def rosters_from(counts):
    out = []
    pics = sorted(counts)
    for combo in itertools.combinations(pics, 7):
        by_pic = {p: list(counts[p]) for p in sorted(combo)}
        words = []
        for p in sorted(combo):
            words.extend(by_pic[p])
        if len(words) == 12:
            out.append((tuple(sorted(combo)), tuple(words), by_pic))
    return out


def emit_prefix_lines(by_pic):
    """Fixed within-picture order (author: ordre d'apparition)."""
    lines = []
    pos = 1
    for p in sorted(by_pic):
        ws = by_pic[p]
        k = len(ws)
        if k == 1:
            lines.append("%d: %s" % (pos, ws[0]))
        else:
            lines.append("%d-%d: inorder %s" % (pos, pos + k - 1, " ".join(ws)))
        pos += k
    assert pos == 13, pos
    return lines


def frame_tail(slot17="accepter", years=None, sommaire=None, s2021=None):
    """Default frame pieces. Override blocks by passing replacements."""
    lines = []
    lines.append("13-14: perm monnaie pierre")
    if years is None:
        lines.append("15-16: perm vision vitesse")
    else:
        lines.append("15-16: pick %s" % " ".join(years))
    if isinstance(slot17, str) and " " not in slot17:
        lines.append("17: %s" % slot17)
    else:
        # many alts
        words = slot17 if isinstance(slot17, (list, tuple)) else slot17.split()
        lines.append("17: %s" % " ".join(words))
    if sommaire is None:
        # 20 no-repeat pairs from 5-word pool (énergie/monnaie held out of 18-19)
        lines.append("18-19: pick amour bonheur economie progres science")
    elif sommaire == "49":
        # 7×7 with repeats via independent alts
        pool = "energie economie monnaie progres amour bonheur science"
        lines.append("18: %s" % pool)
        lines.append("19: %s" % pool)
    else:
        lines.append(sommaire)
    if s2021 is None:
        lines.append("20-21: inorder energie physique")
    elif isinstance(s2021, tuple) and len(s2021) == 2:
        a, b = s2021
        if a == b:
            lines.append("20: %s" % a)
            lines.append("21: %s" % b)
        else:
            lines.append("20-21: inorder %s %s" % (a, b))
    else:
        lines.append(s2021)
    lines += ["22: en:open", "23: en:always", "24: win"]
    return lines


def write_tpl(path, header, by_pic, **tail_kw):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    body = ["# " + header]
    body += emit_prefix_lines(by_pic)
    body += frame_tail(**tail_kw)
    open(path, "w", encoding="utf-8").write("\n".join(body) + "\n")


# --- H1 rosters (captions OUT; IN is identical — verified) ---------------
h1_counts, h1_banned = get_counts(False, set(), False)
h1 = rosters_from(h1_counts)
assert len(h1) == 30

# captions IN check
h1_in, _ = get_counts(True, set(), False)
assert {r[1] for r in rosters_from(h1_in)} == {r[1] for r in h1}

# column-wise no-op on H1 (no futur)
h1_col, _ = get_counts(False, set(), True)
assert {r[1] for r in rosters_from(h1_col)} == {r[1] for r in h1}

# --- H3 unique prefixes --------------------------------------------------
h3_unique = []  # (tag, combo, words, by_pic)
seen_h3 = set()
for tag, fem, col in [
    ("mondial", {17}, False),
    ("futur", {116}, False),
    ("futur_col", {116}, True),
    ("both", {17, 116}, False),
    ("both_col", {17, 116}, True),
]:
    counts, _ = get_counts(False, fem, col)
    for combo, words, by_pic in rosters_from(counts):
        if words in seen_h3:
            continue
        seen_h3.add(words)
        h3_unique.append((tag, combo, words, by_pic))

# --- chapter openings for T4 / T5 ----------------------------------------
def bip39_seq(text):
    out = []
    for w in re.findall(r"[A-Za-zÀ-ÿ']+", text):
        f = fold(w)
        m = re.match(r"^(l|d|s|n|m|t|c|j|qu)'(.+)$", f)
        if m:
            f = m.group(2)
        if f in FR:
            out.append(f)
    return out


def load_chapter(n):
    if n == 1:
        return open(os.path.join(ROOT, "images_text/ch1_open.txt"), encoding="utf-8").read()
    if n == 11:
        return open(os.path.join(ROOT, "images_text/ch11_open.txt"), encoding="utf-8").read()
    path = os.path.join(ROOT, "chopen/c%02d.txt" % n)
    return open(path, encoding="utf-8").read()


def first_para(n, text):
    # ch11: first paragraph = first line (Larousse definition); others = full opening
    if n == 11:
        return text.split("\n", 1)[0]
    return text.strip()


chapters = {n: load_chapter(n) for n in range(1, 17)
            if n == 1 or n == 11 or os.path.exists(os.path.join(ROOT, "chopen/c%02d.txt" % n))}

# T4: first-2 BIP39 of every chapter that has ≥2, both orders (cheap; includes ch4/9/11)
t4_pairs = []
seen_p = set()
for n in sorted(chapters):
    seq = bip39_seq(first_para(n, chapters[n]))
    if len(seq) < 2:
        continue
    for pair in ((seq[0], seq[1]), (seq[1], seq[0])):
        if pair not in seen_p:
            seen_p.add(pair)
            t4_pairs.append(pair)

# T5: any ordered distinct pair from first-para unique words of ch4/9/11
t5_pairs = []
seen5 = set()
for n in (4, 9, 11):
    seq = bip39_seq(first_para(n, chapters[n]))
    uniq, s = [], set()
    for w in seq:
        if w not in s:
            s.add(w)
            uniq.append(w)
    for a, b in itertools.permutations(uniq, 2):
        if (a, b) not in seen5:
            seen5.add((a, b))
            t5_pairs.append((a, b))

# --- Olympic years ≤2048 (summer + winter) --------------------------------
summer = [y for y in range(1896, 2049, 4) if y not in (1916, 1940, 1944)]
winter = ([y for y in range(1924, 1993, 4) if y not in (1940, 1944)]
          + list(range(1994, 2047, 4)))
OLY_YEARS = sorted({y for y in summer + winter if 1 <= y <= 2048})
OLY_WORDS = [fold(L.fr[y - 1]) for y in OLY_YEARS]  # 1-based rank = year

# --- slot 17 pool: 558 book ∪ ranks 1–95 ---------------------------------
book558 = []
with open(TSV558, encoding="utf-8") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        w = fold(row["word"])
        if w in FR:
            book558.append(w)
dept95 = [fold(L.fr[i - 1]) for i in range(1, 96)]
SLOT17 = sorted(set(book558) | set(dept95))

# --- emit templates ------------------------------------------------------
stats = {"h1_banned_plurals": sorted(h1_banned),
         "h1_counts": {str(p): h1_counts[p] for p in sorted(h1_counts)},
         "h1_rosters": len(h1),
         "h3_unique": len(h3_unique),
         "t4_pairs": len(t4_pairs),
         "t5_pairs": len(t5_pairs),
         "oly_years": OLY_YEARS,
         "oly_n": len(OLY_YEARS),
         "slot17_n": len(SLOT17),
         "tests": {}}

# T1: H1 × frame
t1_dir = os.path.join(HERE, "t1")
for i, (combo, words, by_pic) in enumerate(h1, 1):
    write_tpl(os.path.join(t1_dir, "r%03d.txt" % i),
              "G25 T1 H1 roster #%d pics=%s" % (i, ",".join("p%d" % p for p in combo)),
              by_pic)
stats["tests"]["t1"] = {"templates": len(h1),
                        "prefixes": 30,
                        "phrase_formula": "30 × 2(cover) × 2(vv) × 20(som) × 1(2021) = 2400"}

# T4: H1 × 20–21 first-2 pairs
t4_dir = os.path.join(HERE, "t4")
n4 = 0
for i, (combo, words, by_pic) in enumerate(h1, 1):
    for j, pair in enumerate(t4_pairs, 1):
        n4 += 1
        write_tpl(os.path.join(t4_dir, "r%03d_p%02d.txt" % (i, j)),
                  "G25 T4 H1#%d × 20-21=%s,%s" % (i, pair[0], pair[1]),
                  by_pic, s2021=pair)
stats["tests"]["t4"] = {"templates": n4, "pairs_2021": len(t4_pairs),
                        "phrase_formula": "30 × 2 × 2 × 20 × %d = %d" % (
                            len(t4_pairs), 30 * 2 * 2 * 20 * len(t4_pairs))}

# T2: H3 unique on frame
t2_dir = os.path.join(HERE, "t2")
for i, (tag, combo, words, by_pic) in enumerate(h3_unique, 1):
    write_tpl(os.path.join(t2_dir, "r%03d_%s.txt" % (i, tag)),
              "G25 T2 H3/%s #%d pics=%s" % (tag, i, ",".join("p%d" % p for p in combo)),
              by_pic)
stats["tests"]["t2"] = {"templates": len(h3_unique),
                        "phrase_formula": "%d × 2 × 2 × 20 = %d" % (
                            len(h3_unique), len(h3_unique) * 80)}

# T5: H1 × first-para pairs ch4/9/11
t5_dir = os.path.join(HERE, "t5")
n5 = 0
for i, (combo, words, by_pic) in enumerate(h1, 1):
    for j, pair in enumerate(t5_pairs, 1):
        n5 += 1
        write_tpl(os.path.join(t5_dir, "r%03d_p%02d.txt" % (i, j)),
                  "G25 T5 H1#%d × 20-21=%s,%s" % (i, pair[0], pair[1]),
                  by_pic, s2021=pair)
stats["tests"]["t5"] = {"templates": n5, "pairs_2021": len(t5_pairs),
                        "phrase_formula": "30 × 2 × 2 × 20 × %d = %d" % (
                            len(t5_pairs), 30 * 80 * len(t5_pairs))}

# T7: H1 × slot 17 open
t7_dir = os.path.join(HERE, "t7")
for i, (combo, words, by_pic) in enumerate(h1, 1):
    write_tpl(os.path.join(t7_dir, "r%03d.txt" % i),
              "G25 T7 H1#%d × slot17 over 558∪dept1-95 (%d)" % (i, len(SLOT17)),
              by_pic, slot17=SLOT17)
stats["tests"]["t7"] = {"templates": len(h1), "slot17": len(SLOT17),
                        "phrase_formula": "30 × 2 × 2 × 20 × %d = %d" % (
                            len(SLOT17), 30 * 80 * len(SLOT17))}

# T6: H1 × olympic year pairs × 49 sommaire
t6_dir = os.path.join(HERE, "t6")
for i, (combo, words, by_pic) in enumerate(h1, 1):
    write_tpl(os.path.join(t6_dir, "r%03d.txt" % i),
              "G25 T6 H1#%d × oly%d × sommaire49" % (i, len(OLY_YEARS)),
              by_pic, years=OLY_WORDS, sommaire="49")
oly_pairs = len(OLY_YEARS) * (len(OLY_YEARS) - 1)  # pick = distinct ordered
stats["tests"]["t6"] = {"templates": len(h1), "oly_years": len(OLY_YEARS),
                        "oly_pairs": oly_pairs, "sommaire": 49,
                        "phrase_formula": "30 × 2(cover) × %d(oly) × 49(som) × 1(2021) = %d" % (
                            oly_pairs, 30 * 2 * oly_pairs * 49)}

# meta
open(os.path.join(HERE, "meta.json"), "w").write(json.dumps(stats, indent=2) + "\n")

# human summary
print("G25 generated")
print("H1 rosters:", len(h1), "banned plurals:", sorted(h1_banned))
print("H1 per-page:", {p: h1_counts[p] for p in sorted(h1_counts)})
print("H3 unique:", len(h3_unique))
print("T4 pairs:", len(t4_pairs), t4_pairs)
print("T5 pairs:", len(t5_pairs))
print("OLY years (%d):" % len(OLY_YEARS), OLY_YEARS)
print("SLOT17:", len(SLOT17))
for k, v in stats["tests"].items():
    print(k, v)
# counts of template files
for d in ("t1", "t4", "t2", "t5", "t7", "t6"):
    n = len([f for f in os.listdir(os.path.join(HERE, d)) if f.endswith(".txt")])
    print("files %s: %d" % (d, n))
