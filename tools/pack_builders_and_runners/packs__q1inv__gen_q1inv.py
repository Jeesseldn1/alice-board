#!/usr/bin/env python3
"""Q1INV: Q1 frame with picture words 1-12 in REVERSED order. Writes word LISTS only (no phrase)."""
import itertools, math, sys, shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))
TPL = HERE / "tpl"
if TPL.exists(): shutil.rmtree(TPL)
TPL.mkdir()

# credits-IN groups in print order (first-appearance picture), credits-OUT: source moves p17 -> p116 (before fossile)
IN_G  = [["echelle","energie","source"],["libre"],["fossile","travail","manuel","physique"],["bilan"],
         ["indice","baguette","acheter"],["pluie","soleil"],["joindre","metier"]]
OUT_G = [["echelle","energie"],["libre"],["source","fossile","travail","manuel","physique"],["bilan"],
         ["indice","baguette","acheter"],["pluie","soleil"],["joindre","metier"]]
IN  = [w for g in IN_G for w in g]
OUT = [w for g in OUT_G for w in g]
assert len(IN) == 16 and sorted(IN) == sorted(OUT)
PAIRS = [("energie","physique"),("physique","source"),("monnaie","piece"),("piece","metal")]  # each: perm = both orders
SOM7 = "energie economie monnaie progres amour bonheur science"
TAIL = ("13-14: perm monnaie pierre\n15-16: perm vision vitesse\n17: accepter\n18-19: pick %s\n"
        "{p20}\n22: en:open\n23: en:always\n24: win\n") % SOM7

def vectors(sizes, total):
    def go(i, left):
        if i == len(sizes):
            if left == 0: yield ()
            return
        for k in range(0, min(sizes[i], left) + 1):
            for rest in go(i+1, left-k): yield (k,)+rest
    yield from go(0, total)

def seg_lines(segs):
    """segs: list of ('grp', words, k) or ('fix', word). Returns template lines for positions 1-12."""
    pos, lines = 1, []
    for s in segs:
        if s[0] == "fix":
            lines.append("%d: %s" % (pos, s[1])); pos += 1
        else:
            _, words, k = s
            if k == 0: continue
            rng = str(pos) if k == 1 else "%d-%d" % (pos, pos+k-1)
            lines.append("%s: inorder %s" % (rng, " ".join(words))); pos += k
    assert pos == 13
    return lines

jobs = []   # (tier, name, lines, nsets)
# reversed groups
RIN_G = [list(reversed(g)) for g in reversed(IN_G)]      # p244 .. p17, each reversed
for vec in vectors([len(g) for g in RIN_G], 12):
    every = all(k >= 1 for k in vec)
    nsets = math.prod(math.comb(len(g), k) for g, k in zip(RIN_G, vec))
    segs = [("grp", g, k) for g, k in zip(RIN_G, vec)]
    jobs.append((1 if every else 4, "rin_" + "".join(map(str, vec)), seg_lines(segs), nsets))
# ROUT-only: sets containing BOTH source and libre; ROUT puts 'source libre' (reverse of OUT order ... source libre ...)
OTH = [list(reversed(OUT_G[6])), list(reversed(OUT_G[5])), list(reversed(OUT_G[4])), list(reversed(OUT_G[3])),
       [w for w in reversed(OUT_G[2]) if w != "source"], None, list(reversed(OUT_G[0]))]   # None = fixed pair
sizes = [len(g) for g in OTH if g is not None]
for vec in vectors(sizes, 10):
    v = list(vec)
    ks = v[:5] + [None] + v[5:]
    # OUT-credits every-picture: p244,p165,p158,p151 >=1 and p17-others >=1 (p37 libre, p116 source always present)
    every = all(k >= 1 for k in v[:4]) and v[5] >= 1
    nsets = math.prod(math.comb(len(g), k) for g, k in zip([g for g in OTH if g is not None], vec))
    segs = []
    for g, k in zip(OTH, ks):
        if g is None:
            segs += [("fix", "source"), ("fix", "libre")]
        else:
            segs.append(("grp", g, k))
    jobs.append((2 if every else 3, "rout_" + "".join(map(str, vec)), seg_lines(segs), nsets))

jobs.sort(key=lambda j: (j[0], j[1]))
manifest = []
for tier, name, lines, nsets in jobs:
    for a, b in PAIRS:
        fn = "t%d_%s_%s_%s" % (tier, name, a, b)
        (TPL / (fn + ".txt")).write_text("# Q1INV tier %d %s 20-21 %s/%s\n%s\n%s" % (
            tier, name, a, b, "\n".join(lines), TAIL.format(p20="20-21: perm %s %s" % (a, b))), encoding="utf-8")
        manifest.append((fn, nsets * 2 * 2 * 42 * 2))
(HERE / "manifest.tsv").write_text("".join("%s\t%d\n" % m for m in manifest))
print("templates", len(manifest), "phrases", sum(m[1] for m in manifest))
for t in (1,2,3,4):
    js = [j for j in jobs if j[0]==t]
    print("tier", t, "templates", len(js)*4, "12-sets", sum(j[3] for j in js), "phrases", sum(j[3] for j in js)*336)
