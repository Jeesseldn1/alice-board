#!/usr/bin/env python3
"""Alice F4/F5/F6 — enumerate/count words 1–12 only. No PBKDF2, no addresses, no seeds."""
from __future__ import annotations
import argparse, itertools, json, math, re, unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
nf = lambda s: unicodedata.normalize("NFC", s)
fold = lambda s: "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")

def load_fr():
    candidates = [
        ROOT / "wordlists" / "french.txt",
        ROOT / "bip39" / "wordlist" / "french.txt",
        ROOT / "audit_kernel/.venv/lib/python3.13/site-packages/bip_utils/bip/bip39/wordlist/french.txt",
    ]
    p = next((c for c in candidates if c.exists()), None)
    if p is None:
        p = next(ROOT.glob("**/bip39/wordlist/french.txt"), None)
    if p is None:
        raise FileNotFoundError("French BIP39 wordlist not found under %s" % ROOT)
    return [nf(w.strip()) for w in p.read_text(encoding="utf8").splitlines() if w.strip()]

FR = load_fr()
FOLD = {fold(w): w for w in FR}
BOOK = {nf(l.split("\t")[1]) for l in (ROOT / "book_bip39_exact_558.tsv").read_text(encoding="utf8").splitlines()[1:]}
CLUE10 = {nf(w) for w in ("million", "minutes", "opinions")}
CLASSIC7 = [17, 37, 116, 151, 158, 165, 244]
LAUNCH_INTERIORS = [5, 17, 37, 74, 116, 151, 154, 158, 165, 244, "backphoto", 291]
ORDER_IDX = {p: i for i, p in enumerate(LAUNCH_INTERIORS)}
COMPS = [c for c in itertools.product(range(1, 4), repeat=7) if sum(c) == 12]
assert len(COMPS) == 266

def toks(s):
    out = []
    for x in re.findall(r"[\wÀ-ÿ]+", s):
        w = FOLD.get(fold(x))
        if w and w in BOOK and (x.lower() == w or x.lower() == fold(w)):
            out.append(w)
    return out

def fig_block(p):
    empty = {k: [] for k in ("Text inside", "Caption", "Sentence before", "Sentence after", "page")}
    if p == "backphoto":
        return empty
    path = ROOT / f"everand/text/p{int(p):03d}.txt"
    if not path.exists():
        return empty
    t = path.read_text(encoding="utf8")
    d = {"page": toks(t)}
    m = re.search(r"===== FIGURE.*", t, re.S)
    blk = m.group(0) if m else ""
    for k in ("Text inside", "Caption", "Sentence before", "Sentence after"):
        mm = re.search(k + r":(.*)", blk) if blk else None
        d[k] = toks(mm.group(1)) if mm else []
    return d

def uniq(seq):
    seen, out = set(), []
    for w in seq:
        w = nf(w)
        if w in CLUE10 or w in seen:
            continue
        seen.add(w); out.append(w)
    return out

def pool_near(p):
    d = fig_block(p)
    return uniq(d["Sentence before"] + d["Text inside"] + d["Caption"] + d["Sentence after"])

def pool_inside(p):
    return uniq(fig_block(p)["Text inside"])

def pool_ica(p):
    d = fig_block(p)
    return uniq(d["Text inside"] + d["Caption"] + d["Sentence after"])

def pool_full(p):
    d = fig_block(p)
    inside = uniq(d["Text inside"])
    near = [w for w in uniq(d["Sentence before"] + d["Caption"] + d["Sentence after"]) if w not in set(inside)]
    rest = [w for w in uniq(d["page"]) if w not in set(inside) and w not in set(near)]
    return inside + near + rest

def bit_exact_count(pools):
    univ = []
    for pool in pools:
        for w in pool:
            if w not in univ:
                univ.append(w)
    idx = {w: i for i, w in enumerate(univ)}
    bitpools = [
        {k: [sum(1 << idx[w] for w in comb) for comb in itertools.combinations(pool, k)] for k in (1, 2, 3)}
        for pool in pools
    ]
    total = 0
    for comp in COMPS:
        dp = {0: 1}
        for i, k in enumerate(comp):
            opts = bitpools[i][k]
            if not opts:
                dp = {}
                break
            nd = defaultdict(int)
            for mask, ways in dp.items():
                for om in opts:
                    if mask & om:
                        continue
                    nd[mask | om] += ways
            dp = nd
        total += sum(dp.values())
    raw = any_raw = 0
    for comp in COMPS:
        pr = pa = 1
        okr = oka = True
        for i, k in enumerate(comp):
            L = len(pools[i])
            cr = math.comb(L, k) if k <= L else 0
            ca = math.perm(L, k) if k <= L else 0
            if not cr: okr = False
            if not ca: oka = False
            pr *= cr; pa *= ca
        if okr: raw += pr
        if oka: any_raw += pa
    return total, raw, any_raw

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write-json", action="store_true")
    args = ap.parse_args()
    near = [pool_near(p) for p in CLASSIC7]
    inside = [pool_inside(p) for p in CLASSIC7]
    ica = [pool_ica(p) for p in CLASSIC7]
    print("comps", len(COMPS))
    print("near pools", {p: near[i] for i, p in enumerate(CLASSIC7)})
    cn = bit_exact_count(near)
    ci = bit_exact_count(inside)
    cc = bit_exact_count(ica)
    print("F4 near exact/raw_r/raw_any", cn)
    print("F4 inside", ci)
    print("F6 ICA", cc)
    print("phrases near @103680", cn[0] * 103680)
    print("phrases ICA @103680", cc[0] * 103680)
    if args.write_json:
        out = {
            "near_exact": cn[0], "near_raw_r": cn[1], "near_raw_any": cn[2],
            "inside_exact": ci[0], "ica_exact": cc[0],
            "pools_near": {str(p): near[i] for i, p in enumerate(CLASSIC7)},
            "pools_ica": {str(p): ica[i] for i, p in enumerate(CLASSIC7)},
        }
        Path(__file__).with_name("counts_quick.json").write_text(json.dumps(out, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
