#!/usr/bin/env python3
"""F6+ counter for Alice words 1-12. COUNTING ONLY: no PBKDF2, no addresses, no solver, no phrases written.

Definitions (see hypotheses/F6_plus.md):
  core  = classic 7 (p17 p37 p116 p151 p158 p165 p244), pool = ICA (Text inside + Caption + Sentence after),
          yield 1..3 per picture summing to 12 (266 compositions), reading-order subsequences, no repeat within 1-12.
  swap  = exactly ONE classic picture replaced by ONE wordless picture (p5/p74/p154) in page order; the wordless
          picture's pool is its HEDGE list.
  slip  = at most ONE documented fem/plural -> lemma correction in a classic ICA pool (clue-10 named words excluded).
  swap+slip = one swap and one slip (slip in a remaining classic picture).
  attach (alternative reading) = hedge words of one wordless picture appended to ONE classic picture's pool.
Run on the box (needs everand/text and book_bip39_exact_558.tsv under the data root).
"""
from __future__ import annotations
import importlib.util, itertools, json, re, sys, time
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("g", HERE.parent / "f4_f5_f6" / "generate_f4_f5_f6.py")
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
nf, fold, FR, FOLD, BOOK, CLUE10, ROOT = g.nf, g.fold, g.FR, g.FOLD, g.BOOK, g.CLUE10, g.ROOT
CL = g.CLASSIC7  # 17 37 116 151 158 165 244

# ---------------- hedge lists (wordless pictures), reading order, tags -----------------
# tag: ADJ = in caption / sentence before / sentence after of the figure block
#      PAGE = printed elsewhere on the same page (or derived from a printed plural of the lemma)
#      GUESS = pure meaning guess
HEDGE = {
    5:   [("énergie", "PAGE"), ("monnaie", "PAGE"), ("étoile", "GUESS"), ("astre", "GUESS"), ("symbole", "GUESS"), ("label", "GUESS")],
    74:  [("énergie", "ADJ"), ("cercle", "GUESS"), ("harmonie", "GUESS"), ("polaire", "GUESS"), ("symbole", "PAGE")],
    154: [("chiffre", "GUESS"), ("papier", "GUESS"), ("argent", "GUESS"), ("monnaie", "ADJ")],
}
import os
NOGUESS = os.environ.get("F6P_NOGUESS") == "1"   # variant: drop GUESS-tagged hedge words
HEDGE_W = {p: [nf(w) for w, t in v if not (NOGUESS and t == "GUESS")] for p, v in HEDGE.items()}
for p, ws in HEDGE_W.items():
    for w in ws:
        assert w in set(FR), (p, w)

# documented slips in the F6 (ICA) pools: (page, printed surface, lemma)
SLIPS = [(17, "mondiale", "mondial"), (116, "future", "futur"), (244, "Achats", "achat"), (244, "passions", "passion")]
SLIP_EXCLUDED_CLUE10 = [(151, "millions", "million"), (158, "minutes", "minute"), (244, "Opinions", "opinion")]

def ica_pool(p, slip=None):
    """ICA pool in reading order; optional one slip (surface,lemma) replaces that printed surface by its lemma."""
    d = g.fig_block(p)  # only for existence
    t = open(ROOT / f"everand/text/p{p:03d}.txt", encoding="utf8").read()
    blk = re.search(r"===== FIGURE.*", t, re.S).group(0)
    raws = []
    for k in ("Text inside", "Caption", "Sentence after"):
        mm = re.search(k + r":(.*)", blk)
        raws.append(mm.group(1) if mm else "")
    out = []
    for raw in raws:
        for x in re.findall(r"[\wÀ-ÿ]+", raw):
            w = FOLD.get(fold(x))
            if w and w in BOOK and (x.lower() == w or x.lower() == fold(w)):
                out.append(w)
            elif slip and x.lower() == slip[0].lower():
                out.append(nf(slip[1]))
    return g.uniq(out)

for p in CL:
    assert ica_pool(p) == g.pool_ica(p), p

# ---------------- 13-24 held frame (no-repeat joint) -----------------
S1314 = [("monnaie","pierre"),("pierre","monnaie"),("économie","monnaie"),("économie","passion"),("économie","pierre"),("économie","science"),("économie","théorie"),("monnaie","économie"),("monnaie","passion"),("monnaie","science"),("monnaie","théorie"),("passion","économie"),("passion","monnaie"),("passion","pierre"),("passion","science"),("passion","théorie"),("pierre","économie"),("pierre","passion"),("pierre","science"),("pierre","théorie"),("science","économie"),("science","monnaie"),("science","passion"),("science","pierre"),("science","théorie"),("théorie","économie"),("théorie","monnaie"),("théorie","passion"),("théorie","pierre"),("théorie","science")]
S1516 = [("vision","vitesse"),("vitesse","vision")]
S17 = ["accepter","abdiquer","adopter"]
SOM7 = ["amour","bonheur","économie","progrès","science","énergie","monnaie"]
S1819 = [(a,b) for a in SOM7 for b in SOM7 if a != b]
CH4 = ["énergie","physique","source","relatif"]; CH11 = ["monnaie","pièce","métal","mesure"]
S2021 = [(a,b) for a in CH4 for b in CH4 if a != b] + [(a,b) for a in CH11 for b in CH11 if a != b]
HELD = {nf(w) for pr in S1314+S1516+S1819+S2021 for w in pr} | {nf(w) for w in S17}

@lru_cache(maxsize=None)
def jcount(key):
    """Exact number of 13-24 completions (of 181,440 raw) avoiding the words in key (a frozenset of NFC words)."""
    used0 = set(key); n = 0
    for a in S1314:
        if used0 & set(map(nf, a)): continue
        u1 = used0 | set(map(nf, a))
        for b in S1516:
            if u1 & set(map(nf, b)): continue
            u2 = u1 | set(map(nf, b))
            for c in S17:
                if nf(c) in u2: continue
                u3 = u2 | {nf(c)}
                for d in S1819:
                    if u3 & set(map(nf, d)): continue
                    u4 = u3 | set(map(nf, d))
                    for e in S2021:
                        if u4 & set(map(nf, e)): continue
                        n += 1
    return n
assert jcount(frozenset()) == 103680

# ---------------- encoding -----------------
WID = {}
def wid(w):
    w = nf(w)
    if w not in WID: WID[w] = len(WID) + 1
    assert len(WID) < 64
    return WID[w]
WNAME = {}
def build_opts(pool):
    """k -> list of (packed, mask) for order-preserving k-subsets of pool."""
    ids = [wid(w) for w in pool]
    for w, i in WID.items(): WNAME[i] = w
    out = {}
    for k in (1, 2, 3):
        L = []
        for comb in itertools.combinations(ids, k):
            pk = 0; m = 0
            for i in comb:
                pk = (pk << 6) | i; m |= 1 << i
            L.append((pk, m))
        out[k] = L
    return out

_HELD_MASK = None
@lru_cache(maxsize=None)
def jmask(mask):
    return jcount(frozenset(WNAME[i] for i in range(1, 64) if mask >> i & 1 and WNAME.get(i) in HELD))

def make_sink(seen):
    acc = {"raw": 0, "new": 0, "newJ": 0, "sumJ": 0}
    return acc

def enum_roster(pools, seen, acc, kmax=(3,)*7):
    opts = [build_opts(p) for p in pools]
    for w, i in WID.items(): WNAME[i] = w
    heldmask = 0
    for w, i in WID.items():
        if w in HELD: heldmask |= 1 << i
    jm = {}
    def leafJ(mask):
        key = mask & heldmask
        v = jm.get(key)
        if v is None:
            v = jcount(frozenset(WNAME[i] for i in range(1, 64) if key >> i & 1))
            jm[key] = v
        return v
    o0, o1, o2, o3, o4, o5, o6 = opts
    def dfs(i, used, packed, s):
        if i == 6:
            need = 12 - s
            if need < 1 or need > kmax[6]: return
            for pk, m in o6[need]:
                if used & m: continue
                acc["raw"] += 1
                v = (packed << (6 * need)) | pk
                n0 = len(seen); seen.add(v)
                if len(seen) > n0:
                    acc["new"] += 1
                    J = leafJ(used | m)
                    if J: acc["newJ"] += 1; acc["sumJ"] += J
            return
        rest = 6 - i
        for k in range(1, kmax[i] + 1):
            if s + k + rest > 12 or s + k + 3 * rest < 12: continue
            for pk, m in opts[i][k]:
                if used & m: continue
                dfs(i + 1, used | m, (packed << (6 * k)) | pk, s + k)
    dfs(0, 0, 0, 0)

def roster_pools(swapW=None, swapX=None, slip=None, attach=None):
    """Build 7 pools in page order. swap: replace classic pic swapX by wordless swapW (hedge pool). slip: (page,surface,lemma)."""
    pools = {}
    for p in CL:
        sl = slip[1:] if (slip and slip[0] == p) else None
        pools[p] = ica_pool(p, sl)
    if swapW is not None:
        assert swapX in pools
        if slip: assert slip[0] != swapX
        del pools[swapX]
        pools[swapW] = list(HEDGE_W[swapW])
    if attach is not None:
        W, X = attach
        h = HEDGE_W[W]
        pools[X] = (h + pools[X]) if W < X else (pools[X] + h)
        pools[X] = g.uniq(pools[X])
    order = sorted(pools)
    return order, [pools[p] for p in order]

def run_component(name, specs, seen, kmax_W=3, log=None):
    acc = {"raw": 0, "new": 0, "newJ": 0, "sumJ": 0}
    t0 = time.time()
    for sp in specs:
        order, pools = roster_pools(**sp)
        km = tuple(kmax_W if (sp.get("swapW") == p) else 3 for p in order)
        enum_roster(pools, seen, acc, km)
    acc["secs"] = round(time.time() - t0, 1)
    acc["union_after"] = len(seen)
    if log: print(name, acc, flush=True)
    return acc

def specs_core(): return [dict()]
def specs_swap(): return [dict(swapW=W, swapX=X) for W in (5, 74, 154) for X in CL]
def specs_slip(): return [dict(slip=s) for s in SLIPS]
def specs_swapslip():
    return [dict(swapW=W, swapX=X, slip=s) for W in (5, 74, 154) for X in CL for s in SLIPS if s[0] != X]
def specs_attach(): return [dict(attach=(W, X)) for W in (5, 74, 154) for X in CL]

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "main"
    out = {"hedge": {str(p): HEDGE[p] for p in HEDGE}, "slips": SLIPS, "slips_excluded_clue10": SLIP_EXCLUDED_CLUE10}
    if mode == "check":
        seen = set(); a = run_component("core", specs_core(), seen, log=True)
        assert a["raw"] == 360510 and a["new"] == 319205, a
        print("core exact distinct tuples", len(seen))
        return
    if mode == "inside_regression":
        seen = set(); acc = {"raw":0,"new":0,"newJ":0,"sumJ":0}
        enum_roster([g.pool_inside(p) for p in CL], seen, acc)
        print("inside", acc); assert acc["raw"] == 2567 and acc["new"] == 1834
        return
    kW = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    seen = set()
    comps = {}
    comps["core"] = run_component("core", specs_core(), seen, log=True)
    comps["swap"] = run_component("swap", specs_swap(), seen, kmax_W=kW, log=True)
    comps["slip"] = run_component("slip", specs_slip(), seen, log=True)
    comps["swap_slip"] = run_component("swap_slip", specs_swapslip(), seen, kmax_W=kW, log=True)
    out["kmax_wordless"] = kW
    out["components_sequential_new"] = comps
    out["union_total"] = len(seen)
    out["union_lists_with_13_24_completion"] = sum(c["newJ"] for c in comps.values())
    out["union_joint_phrases_exact"] = sum(c["sumJ"] for c in comps.values())
    out["union_phrases_naive_x103680"] = len(seen) * 103680
    Path(HERE / f"counts_kW{kW}{"_noguess" if NOGUESS else ""}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print("UNION", len(seen), out["union_joint_phrases_exact"], flush=True)
    del seen
    if kW == 3:
        # alternative reading: hedge attaches to a classic picture (counted against core only)
        seen = set(); run_component("core", specs_core(), seen)
        att = run_component("attach", specs_attach(), seen, log=True)
        out["attach_alt"] = att
        Path(HERE / f"counts_kW{kW}{"_noguess" if NOGUESS else ""}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
