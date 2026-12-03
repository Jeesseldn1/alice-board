#!/usr/bin/env python3
"""Build Q1-Q5 templates (heavy research 4 Dec). Lists only, no phrase written."""
from pathlib import Path
import re
Q = Path(__file__).resolve().parent; M = Q.parent
IN  = "echelle energie source libre fossile travail manuel physique bilan indice baguette acheter pluie soleil joindre metier"
OUT = "echelle energie libre source fossile travail manuel physique bilan indice baguette acheter pluie soleil joindre metier"
RES = "echelle source libre fossile travail manuel bilan indice baguette acheter pluie soleil joindre metier"  # A0 reserve 14
SOM7 = "energie economie monnaie progres amour bonheur science"
SOM5 = "amour bonheur economie progres science"
PAIRS = [("energie","physique"),("physique","energie"),("physique","source"),("source","physique"),
         ("monnaie","piece"),("piece","monnaie"),("piece","metal"),("metal","piece")]
TAIL = "22: en:open\n23: en:always\n24: win\n"
def w(path, header, body):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("# %s\n%s%s" % (header, body, TAIL), encoding="utf-8")
n = 0
# Q1: Fork A N=16 (credits IN and OUT) x widened frame
for oname, pool in (("in", IN), ("out", OUT)):
    for a, b in PAIRS:
        body = ("1-12: inorder %s\n13-14: perm monnaie pierre\n15-16: perm vision vitesse\n17: accepter\n"
                "18-19: pick %s\n20: %s\n21: %s\n") % (pool, SOM7, a, b)
        w(Q/"q1"/("q1_%s_%s_%s.txt" % (oname, a, b)), "Q1 ForkA N16 credits-%s x som7 x 20-21 %s/%s" % (oname, a, b), body); n += 1
# Q4: back-cover 13-14
w(Q/"q4"/"q4_in.txt", "Q4 ForkA N16 credits-IN x back-cover 13-14 pick science theorie economie x held 80",
  "1-12: inorder %s\n13-14: pick science theorie economie\n15-16: perm vision vitesse\n17: accepter\n18-19: pick %s\n20-21: perm energie physique\n" % (IN, SOM5)); n += 1
# Q5: word 17 adopter on reserve 91
w(Q/"q5"/"q5_res.txt", "Q5 A0 reserve 91 x 17 adopter x held",
  "1-12: inorder %s\n13-14: perm monnaie pierre\n15-16: perm vision vitesse\n17: adopter\n18-19: pick %s\n20-21: perm energie physique\n" % (RES, SOM5)); n += 1
# Q2: no-gate base (reserve 91 x held 160) + extension (reserve 91 x 8 pairs x 2 x 2 x 20)
w(Q/"q2"/"q2_base.txt", "Q2 no-gate A0 reserve 91 x held 160",
  "1-12: inorder %s\n13-14: perm monnaie pierre\n15-16: perm vision vitesse\n17: accepter\n18-19: pick %s\n20-21: perm energie physique\n" % (RES, SOM5)); n += 1
for a, b in PAIRS:
    w(Q/"q2"/("q2_ext_%s_%s.txt" % (a, b)), "Q2 ext no-gate reserve 91 x 20-21 %s/%s" % (a, b),
      "1-12: inorder %s\n13-14: perm monnaie pierre\n15-16: perm vision vitesse\n17: accepter\n18-19: pick %s\n20: %s\n21: %s\n" % (RES, SOM5, a, b)); n += 1
# Q3: p291 pool (N=23, noreserve, credits-IN shards from forka) x Q1 frame
for shard in sorted((M/"forka"/"a0_p291_noreserve").glob("s*.txt")):
    lines = [l for l in shard.read_text(encoding="utf-8").splitlines() if re.match(r"^\d+(-\d+)?:", l)]
    pre = [l for l in lines if int(l.split(":")[0].split("-")[0]) <= 12]
    for a, b in PAIRS:
        body = "\n".join(pre) + ("\n13-14: perm monnaie pierre\n15-16: perm vision vitesse\n17: accepter\n18-19: pick %s\n20: %s\n21: %s\n" % (SOM7, a, b))
        w(Q/"q3"/("q3_%s_%s_%s.txt" % (shard.stem, a, b)), "Q3 p291 %s x Q1 frame %s/%s" % (shard.stem, a, b), body); n += 1
print("templates", n)
