#!/usr/bin/env python3
"""Espior step 2: every French BIP39 word in the book, EXACT printed form only
(accents may be lost by OCR; plurals/feminines do NOT count), per page, flagged picture vs body.

  python3 extract_bip39.py work/NAME
Writes work/NAME/bip39_words.tsv  (where, page, printed, word, rank, english)
       work/NAME/bip39_summary.txt
"""
import sys, json, collections
from common import tokens, bip_exact, rank, L, load_json

def main(w):
    figs = load_json(f"{w}/figures.json", [])
    chapters = load_json(f"{w}/chapters.json", [])
    meta = load_json(f"{w}/meta.json", {})
    rows = []
    for pg in range(0, meta.get("pages", 0) + 1):
        try: t = open(f"{w}/pages/p{pg:04d}.txt", encoding="utf-8").read()
        except FileNotFoundError: continue
        for tok in tokens(t):
            b = bip_exact(tok)
            if b: rows.append(("body", pg, tok, b))
    for f in figs:
        where = "cover" if f["is_cover"] else ("picture" if f["include"] else "vector-candidate")
        got = set()
        for tok in tokens(f["ocr"]):
            b = bip_exact(tok)
            if b and b not in got:
                got.add(b); rows.append((where, f["page"], tok, b))
    with open(f"{w}/bip39_words.tsv", "w") as fh:
        fh.write("where\tpage\tprinted\tword\trank\tenglish\n")
        for r in rows:
            fh.write(f"{r[0]}\t{r[1]}\t{r[2]}\t{r[3]}\t{rank(r[3])}\t{L.en[rank(r[3])-1]}\n")
    body = collections.Counter(r[3] for r in rows if r[0] == "body")
    pic = collections.defaultdict(list)
    for r in rows:
        if r[0] in ("picture", "cover"): pic[r[3]].append(r[1])
    with open(f"{w}/bip39_summary.txt", "w") as fh:
        fh.write(f"distinct BIP39 words in body text: {len(body)}  (occurrences {sum(body.values())})\n")
        fh.write(f"distinct BIP39 words inside pictures/cover: {len(pic)}\n\n")
        for f in figs:
            if not f["include"]: continue
            ws = [r[3] for r in rows if r[0] in ("picture", "cover") and r[1] == f["page"]]
            fh.write(f"page {f['page']:>4} {'COVER ' if f['is_cover'] else ''}{f.get('kind','')[:40]}: {', '.join(ws) or '-'}\n")
    print(f"extract: {len(body)} distinct body words, {len(pic)} distinct picture words -> {w}/bip39_words.tsv")

if __name__ == "__main__":
    main(sys.argv[1])
