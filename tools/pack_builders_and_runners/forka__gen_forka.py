#!/usr/bin/env python3
"""Build Fork A Termux pack. Dry-run / generate only. Never print seeds."""
from __future__ import annotations

import itertools
import json
import math
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HUNT = ROOT.parent / "hunt.py"

# Soft A0 pools, credits-IN, fem-OUT, exact BIP39 ascii (fold forms)
CLASSIC16 = [
    "echelle", "energie", "source", "libre", "fossile", "travail", "manuel", "physique",
    "bilan", "indice", "baguette", "acheter", "pluie", "soleil", "joindre", "metier",
]
CLASSIC14_RESERVE = [
    "echelle", "source", "libre", "fossile", "travail", "manuel",
    "bilan", "indice", "baguette", "acheter", "pluie", "soleil", "joindre", "metier",
]
P291 = ["automne", "hiver", "eleve", "silence", "parole", "recevoir", "donner"]

# W1 local-within 12 (all source out); gap = monnaie/pierre cover
W1_12 = [
    "echelle", "energie", "libre", "fossile", "travail", "manuel",
    "physique", "indice", "pluie", "soleil", "joindre", "metier",
]

FRAME = """13-14: perm monnaie pierre
15-16: perm vision vitesse
17: accepter
18-19: pick amour bonheur economie progres science
20-21: perm energie physique
22: en:open
23: en:always
24: win
"""

# 2 * 2 * 1 * 20 * 2 * 1 = 160
PHRASES_PER_12 = 160


def write_tpl(path: Path, header: str, body_lines: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = f"# {header}\n" + "\n".join(body_lines) + "\n" + FRAME
    path.write_text(text, encoding="utf-8")


def classic_inorder(path: Path, label: str, pool: list[str]) -> dict:
    n = len(pool)
    c = math.comb(n, 12)
    write_tpl(
        path,
        f"ForkA {label}; soft A0 credits-IN fem-OUT; 1-12 inorder C({n},12)={c}",
        [f"1-12: inorder {' '.join(pool)}"],
    )
    return {"label": label, "file": str(path.relative_to(ROOT)), "n12": c, "phrases": c * PHRASES_PER_12, "pool": pool}


def w1_gap(path: Path) -> dict:
    lines = [f"{i+1}: {w}" for i, w in enumerate(W1_12)]
    write_tpl(path, "ForkA W1-gap; W1 12 + monnaie/pierre (was energie/monnaie in W1)", lines)
    return {"label": "w1_gap", "file": str(path.relative_to(ROOT)), "n12": 1, "phrases": PHRASES_PER_12, "pool": W1_12}


def p291_shards(outdir: Path, classic: list[str], tag: str) -> list[dict]:
    """One template per subset S of p291 words; force all of S into the 12."""
    meta = []
    outdir.mkdir(parents=True, exist_ok=True)
    shard_i = 0
    for k in range(0, 8):
        for S in itertools.combinations(P291, k):
            m = 12 - k  # classic words needed
            if m < 0 or m > len(classic):
                continue
            c = math.comb(len(classic), m)
            # name: k and which p291 bits
            bits = "".join("1" if w in S else "0" for w in P291)
            name = f"s{shard_i:03d}_k{k}_{bits}.txt"
            path = outdir / name
            body = []
            if m > 0 and k > 0:
                body.append(f"1-{m}: inorder {' '.join(classic)}")
                body.append(f"{m+1}-12: inorder {' '.join(S)}")
            elif k == 0:
                body.append(f"1-12: inorder {' '.join(classic)}")
            else:  # m == 0, all 12 from p291 — impossible since only 7 p291
                raise RuntimeError("unreachable")
            write_tpl(
                path,
                f"ForkA {tag} shard {shard_i}; k={k} p291={list(S) or '-'}; C({len(classic)},{m})={c}",
                body,
            )
            meta.append({
                "label": f"{tag}_{name[:-4]}",
                "file": str(path.relative_to(ROOT)),
                "n12": c,
                "phrases": c * PHRASES_PER_12,
                "k_p291": k,
                "p291": list(S),
            })
            shard_i += 1
    return meta


def dry_run(path: Path) -> int:
    """Return total combinations from hunt.py --dry-run. No search."""
    r = subprocess.run(
        [sys.executable, str(HUNT), "solvefile", str(path), "--dry-run", "--fast",
         "--path", "m/84'/0'/0'/0/0", "--gap", "1", "--label", "DRY"],
        capture_output=True, text=True, cwd=str(HUNT.parent),
    )
    if r.returncode != 0:
        print(r.stdout)
        print(r.stderr, file=sys.stderr)
        raise SystemExit(f"dry-run failed for {path}: {r.returncode}")
    total = None
    for line in r.stdout.splitlines():
        if line.startswith("total combinations:"):
            total = int(line.split(":")[1].strip())
    if total is None:
        raise SystemExit(f"no total in dry-run for {path}:\n{r.stdout}")
    return total


def main() -> None:
    manifest = {
        "name": "forka",
        "built": "2026-12-02",
        "filter": "soft A0 = million/minutes/opinions out; exact BIP39; fem out; credits-IN order",
        "frame": "13-14 perm monnaie pierre; 15-16 perm vision vitesse; 17 accepter; "
                 "18-19 pick amour bonheur economie progres science; 20-21 perm energie physique; "
                 "22-24 open always win",
        "phrases_per_12": PHRASES_PER_12,
        "slices": [],
    }

    # 1) classic reserve — small, run first
    m = classic_inorder(ROOT / "a0_classic_reserve" / "pool14.txt", "a0_classic_reserve", CLASSIC14_RESERVE)
    manifest["slices"].append({**m, "stage": "01_classic_reserve", "note": "C(14,12)=91; ~14.5k phrases"})

    # 2) classic no-reserve
    m = classic_inorder(ROOT / "a0_classic_noreserve" / "pool16.txt", "a0_classic_noreserve", CLASSIC16)
    manifest["slices"].append({**m, "stage": "02_classic_noreserve", "note": "C(16,12)=1820; ~291k phrases"})

    # 3) W1 gap bonus
    m = w1_gap(ROOT / "w1_gap" / "w1_monnaie_pierre.txt")
    manifest["slices"].append({**m, "stage": "00_w1_gap", "note": "160 phrases; W1 12 was run with energie/monnaie only"})

    # 4) p291 no-reserve shards (216M)
    shards = p291_shards(ROOT / "a0_p291_noreserve", CLASSIC16, "a0_p291")
    n12 = sum(s["n12"] for s in shards)
    ph = sum(s["phrases"] for s in shards)
    manifest["slices"].append({
        "label": "a0_p291_noreserve",
        "stage": "03_p291_noreserve",
        "n_shards": len(shards),
        "n12": n12,
        "phrases": ph,
        "shards": shards,
        "note": f"C(23,12)={math.comb(23,12)}; ~216M phrases; {len(shards)} shards",
    })

    # 5) p291 reserve shards (47M) — labeled, optional after 03
    shards_r = p291_shards(ROOT / "a0_p291_reserve", CLASSIC14_RESERVE, "a0_p291r")
    n12r = sum(s["n12"] for s in shards_r)
    phr = sum(s["phrases"] for s in shards_r)
    manifest["slices"].append({
        "label": "a0_p291_reserve",
        "stage": "04_p291_reserve",
        "n_shards": len(shards_r),
        "n12": n12r,
        "phrases": phr,
        "shards": shards_r,
        "note": f"C(21,12)={math.comb(21,12)}; ~47M phrases; {len(shards_r)} shards",
    })

    # Dry-run spot checks (no search)
    checks = [
        ROOT / "w1_gap" / "w1_monnaie_pierre.txt",
        ROOT / "a0_classic_reserve" / "pool14.txt",
        ROOT / "a0_classic_noreserve" / "pool16.txt",
        ROOT / "a0_p291_noreserve" / "s000_k0_0000000.txt",  # k=0 = classic only
        ROOT / "a0_p291_noreserve" / sorted((ROOT / "a0_p291_noreserve").glob("s*_k1_*.txt"))[0],
        ROOT / "a0_p291_noreserve" / sorted((ROOT / "a0_p291_noreserve").glob("s*_k7_*.txt"))[0],
    ]
    dry = {}
    for p in checks:
        tot = dry_run(p)
        dry[str(p.relative_to(ROOT))] = tot
        print(f"dry-run {p.relative_to(ROOT)}: {tot}")
    manifest["dry_run_spotchecks"] = dry

    # Expected
    assert dry["w1_gap/w1_monnaie_pierre.txt"] == 160
    assert dry["a0_classic_reserve/pool14.txt"] == 91 * 160
    assert dry["a0_classic_noreserve/pool16.txt"] == 1820 * 160
    assert dry["a0_p291_noreserve/s000_k0_0000000.txt"] == 1820 * 160
    assert n12 == math.comb(23, 12), (n12, math.comb(23, 12))
    assert n12r == math.comb(21, 12), (n12r, math.comb(21, 12))
    assert ph == math.comb(23, 12) * 160
    assert phr == math.comb(21, 12) * 160

    (ROOT / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print("OK", json.dumps({
        "w1": 160,
        "classic_reserve": 91 * 160,
        "classic_noreserve": 1820 * 160,
        "p291_noreserve": ph,
        "p291_reserve": phr,
        "n_shards_p291": len(shards),
        "n_shards_p291r": len(shards_r),
    }))


if __name__ == "__main__":
    main()
