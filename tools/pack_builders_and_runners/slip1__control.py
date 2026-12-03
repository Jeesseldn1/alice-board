import sys, random, hashlib
import os; sys.argv_t = os.environ["T"]; sys.argv = ["x"]
import slip1, hunt
L = slip1.L
blocks, final = hunt.parse_template(L, sys.argv_t)
for s in (5, 17, 23):
    lists = slip1.slot_lists(blocks, s)
    pick = [random.choice(l) for l in lists]
    v = 0
    for c in pick: v |= c
    ci = []
    for b in range(8):
        ci.append((b << 8) | hashlib.sha256(((v << 3) | b).to_bytes(32, "big")).digest()[0])
    eight = {L.en[i] for i in ci}
    if len(eight) != 8: print("degenerate, rerun"); continue
    saved = hunt.AUTHOR_EIGHT; hunt.AUTHOR_EIGHT = eight
    total, hits = slip1.search(lists)
    hunt.AUTHOR_EIGHT = saved
    want = [(v >> slip1.SH(q)) & 2047 for q in range(1, 24)]
    print("slot", s, "total", total, "hits", len(hits), "planted found:", want in hits)
