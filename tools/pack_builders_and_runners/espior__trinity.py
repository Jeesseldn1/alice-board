#!/usr/bin/env python3
"""Espior step 3: the agreed 'Trinity' filter for words 1-14 (pictures; 13-14 = cover).

Rules (agreed, unchanged):
  * text INSIDE the picture only (no captions, no body text)
  * exact BIP39 form only (plural/feminine-only forms do not count = R3)
  * R1: drop any word printed in more than one picture (cover included)
  * markers million / minute / opinion are out (clue 10)
  * pictures with no surviving word are not counted (stamp, yin-yang, logo)
Pictures are taken in page order (forward = main), and reversed (side check).

  python3 trinity.py work/NAME [--exclude-pages 22,24,...] [--only-pages 17,37,...]
Writes work/NAME/trinity.json and prints a short report.
"""
import sys, json, argparse, itertools
from common import tokens, bip_exact, MARKERS, plain, rank, save_json, load_json

def picture_words(text):
    out = []
    for t in tokens(text):
        b = bip_exact(t)
        if b and b not in out and plain(b) not in MARKERS:
            out.append(b)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("work")
    ap.add_argument("--exclude-pages", default="")
    ap.add_argument("--only-pages", default="")
    ap.add_argument("--slots", type=int, default=12)
    a = ap.parse_args()
    ex = {int(x) for x in a.exclude_pages.split(",") if x}
    only = {int(x) for x in a.only_pages.split(",") if x}
    figs = [f for f in load_json(f"{a.work}/figures.json", []) if f["include"]]
    cover = next((f for f in figs if f["is_cover"]), None)
    inner = [f for f in figs if not f["is_cover"] and f["page"] not in ex and (not only or f["page"] in only)]
    inner.sort(key=lambda f: f["page"])
    if cover is None:
        try: cover = {"page": 0, "ocr": open(f"{a.work}/cover_text.txt").read(), "is_cover": True}
        except FileNotFoundError: cover = {"page": 0, "ocr": "", "is_cover": True}
    pics = [(f["page"], picture_words(f["ocr"])) for f in inner]
    cov_words = picture_words(cover["ocr"])
    count = {}
    for _, ws in pics + [("cover", cov_words)]:
        for w in ws: count[w] = count.get(w, 0) + 1
    dropped_r1 = sorted(w for w, c in count.items() if c > 1)
    surv_pics = [(p, [w for w in ws if count[w] == 1]) for p, ws in pics]
    surv_pics = [(p, ws) for p, ws in surv_pics if ws]
    fwd = [w for _, ws in surv_pics for w in ws]
    rev = [w for _, ws in reversed(surv_pics) for w in ws]
    cov_surv = [w for w in cov_words if count[w] == 1]
    n, k = len(fwd), a.slots
    res = {"pictures_used": [p for p, _ in surv_pics], "pictures_with_words": len(surv_pics),
           "per_picture": {str(p): ws for p, ws in surv_pics},
           "forward": fwd, "reverse": rev, "survivors": n, "slots": k,
           "dropped_R1": dropped_r1, "cover_all": cov_words, "cover_survivors": cov_surv,
           "excluded_pages": sorted(ex), "drop_sets": n - k}
    if n > k and n - k <= 2:
        res["drop_options"] = [list(c) for c in itertools.combinations(fwd, n - k)]
    save_json(res, f"{a.work}/trinity.json")
    print(f"trinity: {len(surv_pics)} pictures with words (+cover), {n} survivors for {k} slots")
    for p, ws in surv_pics:
        print(f"   p{p:>4}: {', '.join(ws)}")
    print(f"   cover: all={cov_words}  after R1={cov_surv}")
    print(f"   dropped by R1 (in >1 picture): {', '.join(dropped_r1) or '-'}")
    if n == k + 1:
        print(f"   13 survivors -> 13 drop-one sets (one template line '1-12: inorder ...' covers all 13)")
    elif n != k:
        print(f"   WARNING: {n} survivors, expected {k} or {k+1}. Check figures_review.txt before trusting results.")
    if len(surv_pics) != 7:
        print(f"   NOTE: expected 7 interior pictures with words (8 images incl. cover per clue 1), got {len(surv_pics)}")

if __name__ == "__main__":
    main()
