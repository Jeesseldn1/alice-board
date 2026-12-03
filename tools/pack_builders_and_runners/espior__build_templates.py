#!/usr/bin/env python3
"""Espior step 4: write focus13-style templates from the Trinity pools.

Anchors = clues 1-7 only; clues 8-14 give the format.
  1-12  pictures (Trinity survivors; '1-12: inorder' = every drop-one set in one file)
  13-14 cover survivors (perm)
  15-16 Olympic years -> ranks (main utopie/vitrine = 1960/2024; backups vipere 2012, vedette 1980,
        veston 1996, verser 1994)
  17    departement d'origine -> accepter (Creuse 23); backup pierre (first name)
  18-19 two words from the sommaire (chapter/part titles)
  20-21 two words from the opening of a central-theme chapter
  22-24 open always win (default); 'G' family = generic 'only clue 7' variant

  python3 build_templates.py work/NAME [--tiny]
Writes work/NAME/templates/*.txt and work/NAME/templates/manifest.tsv (run order, combinations).
"""
import os, re, sys, json, math, shutil, argparse
from common import tokens, bip_exact, plain, MARKERS, load_json

CH = re.compile(r"^\s*(\d{1,2})\s*[.)]\s+(.+?)\s*$")
OLY_MAIN = ["utopie", "vitrine"]
OLY_BACK = ["utopie", "vitrine", "vipere", "vedette", "veston", "verser"]
TAIL = "22: en:open\n23: en:always\n24: win\n"
TAIL_G = "22-23: pick en:open en:always en:network en:end\n24: win always network end\n"

def bipwords(text, drop=()):
    out = []
    for t in tokens(text):
        b = bip_exact(t)
        if b and plain(b) not in out and plain(b) not in MARKERS and plain(b) not in drop:
            out.append(plain(b))
    return out

def npick(n, k): return math.perm(n, k) if n >= k else 0
def ncomb(n, k): return math.comb(n, k) if n >= k else 0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("work"); ap.add_argument("--tiny", action="store_true", help="dry-run batch only")
    a = ap.parse_args()
    W = a.work
    tri = load_json(f"{W}/trinity.json")
    chapters = [c for c in load_json(f"{W}/chapters.json", []) if c.get("page")]
    fwd = [plain(w) for w in tri["forward"]]; rev = [plain(w) for w in tri["reverse"]]
    cov = [plain(w) for w in tri["cover_survivors"]]
    cov_all = [plain(w) for w in tri["cover_all"]]
    # sommaire pool: only heading lines (numbered chapters, 'Partie ...', front/back matter titles)
    som_lines = [l for l in open(f"{W}/sommaire.txt", encoding="utf-8").read().splitlines()
                 if CH.match(l) or re.match(r"\s*(Partie|Avant|Introduction|Conclusion|Épilogue|Epilogue)", l, re.I)]
    som = bipwords("\n".join(som_lines))
    # central-theme chapters: title carries a cover word (énergie, monnaie ...)
    central = [c for c in chapters if set(bipwords(c["title"])) & set(cov_all)]
    T = f"{W}/templates"; shutil.rmtree(T, ignore_errors=True); os.makedirs(T)
    rows = []

    def emit(name, family, pics, olymp, w17, s2021, tail=TAIL, note=""):
        n12 = len(pics)
        if n12 < 12 or len(s2021) < 2: return
        if len(cov) == 2:
            l1314, c1314 = f"13-14: perm {' '.join(cov)}", 2
        else:
            l1314, c1314 = f"13-14: pick {' '.join(cov_all)}", npick(len(cov_all), 2)
        l1516 = f"15-16: perm {' '.join(olymp)}" if len(olymp) == 2 else f"15-16: pick {' '.join(olymp)}"
        body = (f"# espior {name}  ({note})\n1-12: inorder {' '.join(pics)}\n{l1314}\n{l1516}\n"
                f"17: {' '.join(w17)}\n18-19: pick {' '.join(som)}\n20-21: pick {' '.join(s2021)}\n{tail}")
        combos = (ncomb(n12, 12) * c1314 * npick(len(olymp), 2) * len(w17) * npick(len(som), 2)
                  * npick(len(s2021), 2) * (len(tail.split("\n")[1].split()) - 1 if tail == TAIL_G else 1)
                  * (npick(4, 2) if tail == TAIL_G else 1))
        fn = f"{len(rows)+1:03d}_{name}.txt"
        open(f"{T}/{fn}", "w").write(body)
        rows.append((fn, family, combos, note))

    def opening_sets(c):
        return [("s1", bipwords(c.get("first_sentence", ""))),
                ("s2", bipwords(c.get("first_two_sentences", ""))),
                ("p1", bipwords(c.get("epigraph", "") + " " + c.get("first_paragraph", "")))]

    # ---- A: central chapters, main olympic pair, accepter|pierre, forward then reverse
    for c in central:
        seen = set()
        for tag, ws in opening_sets(c):
            if tuple(ws) in seen or len(ws) < 2: continue
            seen.add(tuple(ws))
            for dirn, pics in (("fwd", fwd), ("rev", rev)):
                emit(f"A_{dirn}_ch{c['num']:02d}_{tag}", "A-central", pics, OLY_MAIN, ["accepter", "pierre"], ws,
                     note=f"ch{c['num']} {c['title']} {tag} {dirn}")
            if a.tiny: break          # dry run: first usable opening set per central chapter
    if not a.tiny:
        # ---- B: central chapters with backup olympic words
        for c in central:
            for tag, ws in opening_sets(c)[1:]:
                emit(f"B_fwd_ch{c['num']:02d}_{tag}", "B-oly-backup", fwd, OLY_BACK, ["accepter", "pierre"], ws,
                     note=f"ch{c['num']} {tag} olympic backups")
        # ---- C: every other chapter opening (in case 'central theme' is not energie/monnaie)
        for c in chapters:
            if c in central: continue
            for tag, ws in opening_sets(c)[1:]:
                for dirn, pics in (("fwd", fwd), ("rev", rev)):
                    emit(f"C_{dirn}_ch{c['num']:02d}_{tag}", "C-all-chapters", pics, OLY_MAIN, ["accepter", "pierre"],
                         ws, note=f"ch{c['num']} {c['title']} {tag} {dirn}")
        # ---- G: generic 'only clue 7' tail on the central chapters
        for c in central:
            emit(f"G_fwd_ch{c['num']:02d}_s2", "G-generic-tail", fwd, OLY_MAIN, ["accepter", "pierre"],
                 opening_sets(c)[1][1], tail=TAIL_G, note=f"ch{c['num']} generic clue-7 tail")
    with open(f"{T}/manifest.tsv", "w") as fh:
        fh.write("file\tfamily\tcombinations\tnote\n")
        for r in rows: fh.write("\t".join(map(str, r)) + "\n")
    tot = sum(r[2] for r in rows)
    print(f"templates: {len(rows)} files, {tot:,} combinations total")
    print(f"   sommaire pool (18-19): {' '.join(som)}")
    print(f"   central chapters (20-21): {', '.join(f'ch{c['num']} {c['title']}' for c in central) or 'NONE'}")
    for c in central:
        for tag, ws in opening_sets(c): print(f"      ch{c['num']} {tag}: {' '.join(ws)}")
    fam = {}
    for r in rows: fam[r[1]] = (fam.get(r[1], (0, 0))[0] + 1, fam.get(r[1], (0, 0))[1] + r[2])
    for f, (n, c) in fam.items(): print(f"   family {f}: {n} templates, {c:,} combos")

if __name__ == "__main__":
    main()
