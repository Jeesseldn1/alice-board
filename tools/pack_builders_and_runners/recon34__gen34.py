#!/usr/bin/env python3
"""recon34 — two locks off. Dry-run only on the box. Never print seeds."""
from __future__ import annotations
import itertools, json, os, re, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent
os.chdir(ROOT)

def fold(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.strip().lower())
    return "".join(c for c in s if not unicodedata.combining(c))

def fpair(a, b):
    return (fold(a), fold(b))

# --- picture set P: classic loose 12 + 6 recon30 single swaps (7 strings) ---
CLASSIC = [
    "échelle", "libre", "fossile", "manuel", "bilan", "indice",
    "baguette", "acheter", "pluie", "soleil", "joindre", "métier",
]

def load_recon30_swaps() -> list[list[str]]:
    out = []
    for p in sorted((ROOT / "recon30").glob("a*_std.txt")):
        words = {}
        for line in p.read_text(encoding="utf-8").splitlines():
            line = line.split("#", 1)[0].strip()
            m = re.match(r"^(\d+):\s+(\S+)$", line)
            if m:
                words[int(m.group(1))] = m.group(2)
        if len(words) >= 12:
            out.append([words[i] for i in range(1, 13)])
    return out

def uniq_fold(seqs: list[list[str]]) -> list[list[str]]:
    seen, out = set(), []
    for s in seqs:
        key = tuple(fold(w) for w in s)
        if key in seen:
            continue
        seen.add(key)
        out.append(s)
    return out

P_full = uniq_fold([CLASSIC] + load_recon30_swaps())
assert len(P_full) == 7, len(P_full)

# --- pools (same sources as recon33) ---
YEAR10 = [
    "traction", "train", "union", "uranium", "vetuste",
    "vision", "vitesse", "voisin", "voter", "voyage",
]
YEAR8 = [w for w in YEAR10 if w not in ("vision", "vitesse")]
assert len(YEAR8) == 8

held_1516 = {("vision", "vitesse"), ("vitesse", "vision")}
year90 = list(itertools.permutations(YEAR10, 2))
assert len(year90) == 90
year88 = [p for p in year90 if fpair(*p) not in {fpair(*h) for h in held_1516}]
assert len(year88) == 88

S3_31 = [
    "abdiquer", "abolir", "aboutir", "absence", "absolu", "absurde", "académie",
    "accepter", "accuser", "achat", "acheter", "acier", "acquérir", "actif",
    "adepte", "admettre", "adopter", "adresse", "adulte", "affaire", "affecter",
    "affiche", "agréable", "aider", "aimable", "aisance", "ajouter", "ajuster",
    "alerte", "amateur", "pierre",
]
assert len(S3_31) == 31
s3_30 = [w for w in S3_31 if fold(w) != "accepter"]
assert len(s3_30) == 30

# recon33 F5 33 pairs (ch4/9/11 first-2 both orders + pick2 of theme6, held dropped)
ch_pairs = [
    ("energie", "physique"), ("physique", "energie"),
    ("monnaie", "octobre"), ("octobre", "monnaie"),
    ("monnaie", "piece"), ("piece", "monnaie"),
]
theme6 = ["energie", "physique", "monnaie", "economie", "pierre", "science"]
theme_pairs = list(itertools.permutations(theme6, 2))
held_2021 = {fpair("energie", "physique")}
f5_raw = ch_pairs + theme_pairs
seen, f5_33 = set(), []
for a, b in f5_raw:
    k = fpair(a, b)
    if k in seen or k in held_2021:
        continue
    seen.add(k)
    f5_33.append((a, b))
assert len(f5_33) == 33, len(f5_33)
# 34 = 33 + held énergie/physique (used only to describe the open pool before drop)
f5_34 = [("energie", "physique")] + f5_33

SOMmaire5 = ["amour", "bonheur", "economie", "progres", "science"]

# --- projected counts (after dropping one-lock-off / fully-held slices) ---
# 13-14 perm = 2; 18-19 pick5 = 20; 22-24 fixed = 1
# G35: held 15-16 perm=2; open 17=30; open 20-21=33
# G23: open 15-16=88; open 17=30; held 20-21=1
# G25: open 15-16=88; held 17=1; open 20-21=33
per_string = {
    "G35": 2 * 2 * 30 * 20 * 33,   # 79,200
    "G23": 2 * 88 * 30 * 20,        # 105,600
    "G25": 2 * 88 * 20 * 33,        # 116,160
}
cost_per = sum(per_string.values())
CAP = 3_000_000
trimmed = False
P = list(P_full)
if len(P) * cost_per > CAP:
    P = [P_full[0]]  # classic only
    trimmed = True

projected = {k: v * len(P) for k, v in per_string.items()}
grand = sum(projected.values())
print("|P|:", len(P), "(trimmed)" if trimmed else "(no trim)")
print("per_string:", per_string)
print("projected:", projected, "grand:", grand)
assert grand <= CAP, grand

# --- year-pair template fragments (88 pairs, no vision/vitesse either order) ---
# 5 compact templates cover the 88:
#   y8:    15-16 pick YEAR8                          -> 56
#   vis_l: 15 vision / 16 YEAR8                      -> 8
#   vit_l: 15 vitesse / 16 YEAR8                     -> 8
#   vis_r: 15 YEAR8 / 16 vision                      -> 8
#   vit_r: 15 YEAR8 / 16 vitesse                     -> 8
YEAR8_LINE = " ".join(YEAR8)
year_frags = [
    ("y8",    [f"15-16: pick {YEAR8_LINE}"]),
    ("vis_l", ["15: vision", f"16: {YEAR8_LINE}"]),
    ("vit_l", ["15: vitesse", f"16: {YEAR8_LINE}"]),
    ("vis_r", [f"15: {YEAR8_LINE}", "16: vision"]),
    ("vit_r", [f"15: {YEAR8_LINE}", "16: vitesse"]),
]
s3_line = "17: " + " ".join(s3_30)
held_1516_line = "15-16: perm vision vitesse"
held_17_line = "17: accepter"
held_2021_line = "20-21: inorder energie physique"
held_1819_line = "18-19: pick amour bonheur economie progres science"

def write_tpl(path: Path, words12: list[str], lines_extra: list[str], comment: str):
    body = [f"# {comment}"]
    for i, w in enumerate(words12, 1):
        body.append(f"{i}: {w}")
    body.append("13-14: perm monnaie pierre")
    body.extend(lines_extra)
    body.append("22: en:open")
    body.append("23: en:always")
    body.append("24: win")
    path.write_text("\n".join(body) + "\n", encoding="utf-8")

for fam in ("g35", "g23", "g25"):
    d = OUT / fam
    d.mkdir(parents=True, exist_ok=True)
    for old in d.glob("*.txt"):
        old.unlink()

n_tpl = {"G35": 0, "G23": 0, "G25": 0}

# G35: 17 = 30 §3 (accepter dropped) × 20-21 = 33 F5 (held énergie/physique dropped)
# held 15-16 vision/vitesse
for i, words12 in enumerate(P, 1):
    for j, (a, b) in enumerate(f5_33, 1):
        write_tpl(
            OUT / "g35" / f"p{i:03d}_q{j:02d}.txt",
            words12,
            [
                held_1516_line,
                s3_line,
                held_1819_line,
                f"20-21: inorder {a} {b}",
            ],
            f"recon34 G35 p{i:03d} q{j:02d} open-17 (30 §3) × 20-21 {a}/{b}; held 15-16",
        )
        n_tpl["G35"] += 1

# G23: 15-16 = 88 year pairs × 17 = 30 §3; held 20-21 énergie physique
for i, words12 in enumerate(P, 1):
    for tag, frag in year_frags:
        write_tpl(
            OUT / "g23" / f"p{i:03d}_{tag}.txt",
            words12,
            frag + [
                s3_line,
                held_1819_line,
                held_2021_line,
            ],
            f"recon34 G23 p{i:03d} {tag} open-15-16 (88 book-year, held vision/vitesse dropped) × open-17 (30 §3)",
        )
        n_tpl["G23"] += 1

# G25: 15-16 = 88 year pairs × 20-21 = 33 F5; held 17 accepter
for i, words12 in enumerate(P, 1):
    for tag, frag in year_frags:
        for j, (a, b) in enumerate(f5_33, 1):
            write_tpl(
                OUT / "g25" / f"p{i:03d}_{tag}_q{j:02d}.txt",
                words12,
                frag + [
                    held_17_line,
                    held_1819_line,
                    f"20-21: inorder {a} {b}",
                ],
                f"recon34 G25 p{i:03d} {tag} q{j:02d} open-15-16 (88) × 20-21 {a}/{b}; held 17 accepter",
            )
            n_tpl["G25"] += 1

manifest = {
    "idea": "two locks off on strongest picture strings (classic + 6 recon30 swaps)",
    "P": len(P),
    "trimmed_to_classic_only": trimmed,
    "P_cap": CAP,
    "P_list": P,
    "P_list_folded": [[fold(w) for w in s] for s in P],
    "held": {
        "13-14": "perm monnaie pierre",
        "18-19": "pick amour bonheur economie progres science (20)",
        "22-24": "en:open / en:always / win",
    },
    "pools": {
        "YEAR10": YEAR10,
        "YEAR8": YEAR8,
        "year88": len(year88),
        "s3_31": S3_31,
        "s3_30": s3_30,
        "f5_33": [list(p) for p in f5_33],
        "f5_34_incl_held": [list(p) for p in f5_34],
    },
    "families": {
        "G35": {
            "open": "17 × 20-21",
            "held_also": "15-16 perm vision vitesse",
            "templates": n_tpl["G35"],
            "phrases": projected["G35"],
            "note": "30 §3 (accepter dropped) × 33 F5 pairs (énergie/physique dropped)",
        },
        "G23": {
            "open": "15-16 × 17",
            "held_also": "20-21 inorder energie physique",
            "templates": n_tpl["G23"],
            "phrases": projected["G23"],
            "note": "88 book-year pairs (vision/vitesse both orders dropped) × 30 §3 (accepter dropped)",
        },
        "G25": {
            "open": "15-16 × 20-21",
            "held_also": "17 accepter",
            "templates": n_tpl["G25"],
            "phrases": projected["G25"],
            "note": "88 book-year pairs × 33 F5 pairs",
        },
    },
    "phrases_total": grand,
    "templates_total": sum(n_tpl.values()),
    "runner_order": ["G35", "G23", "G25"],
    "dropped": {
        "G35": "accepter × all 34 F5 (incl. held énergie/physique) = recon33 F5 or fully held; "
               "30 other §3 × énergie/physique = recon33 F3",
        "G23": "vision/vitesse both orders × all 31 §3 = recon33 F3 or fully held; "
               "accepter × 88 other year pairs = recon33 F2",
        "G25": "vision/vitesse both orders × all 34 F5 = recon33 F5 or fully held; "
               "88 other year pairs × énergie/physique = recon33 F2",
        "earlier": "G7/G8/G25-T6/G26-a multi-block year or 20-21 sweeps used different 1-12 "
                   "and/or also opened 18-19 — not phrase-deduped here",
        "P": "classic + 6 recon30 single-swap std strings; a1f/H1 and A2/p291 not in this pack",
    },
}
(OUT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("TOTAL phrases:", grand)
print("templates:", n_tpl, "sum", sum(n_tpl.values()))
print("trimmed:", trimmed)
