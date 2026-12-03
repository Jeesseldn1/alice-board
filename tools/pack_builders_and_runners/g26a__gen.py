#!/usr/bin/env python3
"""G26-a template generator — author-year three-block (ss/sw/ww/hm). No search is run here.

Membership helpers (get_counts, rosters_from, emit_prefix_lines) and chapter
helpers (bip39_seq, load_chapter, first_para) are copied verbatim from
g25/gen.py so H1 rosters stay identical. Do not edit those independently.
"""
from __future__ import annotations
import itertools, json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hunt import Lists, fold

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FIGS = os.path.join(ROOT, "everand/figures/figures.json")

L = Lists()
FR = L.frmap

# --- picture inventory from figures.json (copied from g25/gen.py) ----------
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


# --- G26-a year ranks (1-based FR BIP39; fold/ASCII as hunt.py does) ------
YEAR_WORDS = {
    2018: "vision",
    2022: "vitesse",
    1980: "vedette",
    2012: "vipere",
    1960: "utopie",
}
STRONG = ["vision", "vitesse"]       # 2018, 2022 — in book (558) + bio
WEAK = ["vedette", "vipere"]         # 1980, 2012 — bio only, not in book
HAIL = "utopie"                      # 1960 — registry birth year
PRIMARY4 = STRONG + WEAK

SOMMAIRE7 = "energie economie monnaie progres amour bonheur science"


def year_at(year):
    raw_w = L.fr[year - 1]
    return fold(raw_w)


def verify_year_map():
    for y, expected in YEAR_WORDS.items():
        got = year_at(y)
        assert got == expected, "year %d: expected %s, got %s (raw %s)" % (y, expected, got, L.fr[y - 1])
        assert FR[got] + 1 == y, "frmap mismatch for %s" % got


def s2021_pairs():
    """First-2 BIP39 tokens of first-para of ch4, ch9, ch11, both orders, deduped."""
    pairs = []
    seen = set()
    sources = []
    for n in (4, 9, 11):
        seq = bip39_seq(first_para(n, load_chapter(n)))
        assert len(seq) >= 2, "chapter %d first-para has <2 BIP39 tokens: %s" % (n, seq)
        a, b = seq[0], seq[1]
        sources.append({"chapter": n, "first_two": [a, b]})
        for pair in ((a, b), (b, a)):
            if pair not in seen:
                seen.add(pair)
                pairs.append(pair)
    return pairs, sources


def tier_year_pairs():
    ss = [(STRONG[0], STRONG[1]), (STRONG[1], STRONG[0])]
    sw = []
    for a in STRONG:
        for b in WEAK:
            sw.append((a, b))
    for a in WEAK:
        for b in STRONG:
            sw.append((a, b))
    ww = [(WEAK[0], WEAK[1]), (WEAK[1], WEAK[0])]
    hm = []
    for b in PRIMARY4:
        hm.append((HAIL, b))
    for a in PRIMARY4:
        hm.append((a, HAIL))
    assert len(ss) == 2 and len(sw) == 8 and len(ww) == 2 and len(hm) == 8
    # no overlap across tiers; union is P(5,2)=20
    allp = ss + sw + ww + hm
    assert len(allp) == 20 and len(set(allp)) == 20
    return {"ss": ss, "sw": sw, "ww": ww, "hm": hm}


def write_tpl(path, header, by_pic, year_pair, s2021):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    a, b = year_pair
    c, d = s2021
    body = ["# " + header]
    body += emit_prefix_lines(by_pic)
    body.append("13-14: perm monnaie pierre")
    body.append("15-16: inorder %s %s" % (a, b))
    body.append("17: accepter")
    body.append("18: %s" % SOMMAIRE7)
    body.append("19: %s" % SOMMAIRE7)
    if c == d:
        body.append("20: %s" % c)
        body.append("21: %s" % d)
    else:
        body.append("20-21: inorder %s %s" % (c, d))
    body += ["22: en:open", "23: en:always", "24: win"]
    open(path, "w", encoding="utf-8").write("\n".join(body) + "\n")


def clean_tier_dir(name):
    d = os.path.join(HERE, name)
    if os.path.isdir(d):
        for fn in os.listdir(d):
            if fn.endswith(".txt"):
                os.remove(os.path.join(d, fn))
    else:
        os.makedirs(d, exist_ok=True)
    return d


def main():
    verify_year_map()
    tiers = tier_year_pairs()
    pairs_2021, ch_sources = s2021_pairs()
    assert len(pairs_2021) == 6, pairs_2021

    h1_counts, h1_banned = get_counts(False, set(), False)
    h1 = rosters_from(h1_counts)
    assert len(h1) == 30, len(h1)
    # lock against the G25 H1 membership result
    expected_counts = {
        17: ["echelle"],
        37: ["libre"],
        41: ["sequence"],
        50: ["nombreux"],
        95: ["ampleur"],
        116: ["fossile", "manuel", "physique"],
        151: ["bilan"],
        158: ["indice", "baguette", "acheter"],
        165: ["pluie", "soleil"],
        244: ["joindre", "metier"],
    }
    assert h1_counts == expected_counts, h1_counts

    cover = 2
    som = 49
    per_tpl = cover * som  # year pair and 20-21 pair are fixed per file
    assert per_tpl == 98

    stats = {
        "pack": "g26a",
        "built": "2026-11-22 Asia/Singapore (UTC+8)",
        "note": "T7' skipped (99-word name list subset of finished G25-T7). G25-T6 already covered author years against locked energie physique; new value is opening 20-21.",
        "h1_rosters": len(h1),
        "h1_banned_plurals": sorted(h1_banned),
        "year_ranks": YEAR_WORDS,
        "strong": STRONG,
        "weak": WEAK,
        "hail_mary": HAIL,
        "year_pairs": {k: [list(p) for p in v] for k, v in tiers.items()},
        "pairs_2021": [list(p) for p in pairs_2021],
        "pairs_2021_sources": ch_sources,
        "sommaire": 49,
        "sommaire_pool": SOMMAIRE7.split(),
        "phrases_per_template": per_tpl,
        "phrase_formula_per_template": "2(cover perm) × 1(year inorder) × 1(accepter) × 7×7(sommaire) × 1(20-21 inorder) = 98",
        "tiers": {},
        "totals": {},
    }

    order = ("ss", "sw", "ww", "hm")
    total_tpl = 0
    total_phr = 0
    primary_tpl = 0
    primary_phr = 0
    for tname in order:
        ypairs = tiers[tname]
        d = clean_tier_dir(tname)
        n = 0
        for i, (combo, words, by_pic) in enumerate(h1, 1):
            for yi, yp in enumerate(ypairs, 1):
                for ki, sp in enumerate(pairs_2021, 1):
                    n += 1
                    write_tpl(
                        os.path.join(d, "r%03d_y%02d_p%02d.txt" % (i, yi, ki)),
                        "G26-a %s H1#%d × 15-16=%s,%s × 20-21=%s,%s" % (
                            tname, i, yp[0], yp[1], sp[0], sp[1]),
                        by_pic, yp, sp)
        phr = n * per_tpl
        expected_n = len(h1) * len(ypairs) * len(pairs_2021)
        assert n == expected_n, (tname, n, expected_n)
        stats["tiers"][tname] = {
            "year_pairs": [list(p) for p in ypairs],
            "year_pair_n": len(ypairs),
            "pairs_2021": len(pairs_2021),
            "templates": n,
            "phrases": phr,
            "phrase_formula": "30 × %d(years) × %d(2021) × 2(cover) × 49(som) = %d" % (
                len(ypairs), len(pairs_2021), phr),
        }
        total_tpl += n
        total_phr += phr
        if tname != "hm":
            primary_tpl += n
            primary_phr += phr
        print("%s: %d templates, %d phrases, year pairs=%s" % (tname, n, phr, ypairs))

    stats["totals"] = {
        "primary_ss_sw_ww": {"templates": primary_tpl, "phrases": primary_phr},
        "with_hm": {"templates": total_tpl, "phrases": total_phr},
    }
    assert primary_tpl == 2160 and primary_phr == 211680, (primary_tpl, primary_phr)
    assert total_tpl == 3600 and total_phr == 352800, (total_tpl, total_phr)

    open(os.path.join(HERE, "meta.json"), "w", encoding="utf-8").write(
        json.dumps(stats, indent=2, ensure_ascii=False) + "\n")
    print("H1 rosters:", len(h1))
    print("20-21 pairs (%d):" % len(pairs_2021), pairs_2021)
    print("primary templates/phrases:", primary_tpl, primary_phr)
    print("with hm templates/phrases:", total_tpl, total_phr)
    print("G26-a generated")


if __name__ == "__main__":
    main()
