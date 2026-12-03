#!/usr/bin/env python3
"""Dry-run every recon34 template. Prints name + total only. No seeds."""
from __future__ import annotations
import concurrent.futures as cf
import json, os, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent
os.chdir(ROOT)

def one(path: Path):
    r = subprocess.run(
        [sys.executable, "hunt.py", "solvefile", str(path), "--dry-run"],
        capture_output=True, text=True,
    )
    m = re.search(r"total combinations:\s*(\d+)", r.stdout)
    if r.returncode != 0 or not m:
        return {"file": str(path), "ok": False, "err": (r.stderr or r.stdout)[-500:], "n": None}
    return {"file": str(path), "ok": True, "n": int(m.group(1)), "err": None}

files = []
for fam in ("g35", "g23", "g25"):  # runner order, cheapest first
    files.extend(sorted((OUT / fam).glob("*.txt")))
print(f"dry-running {len(files)} templates...", flush=True)

results = []
fail = []
by = {f: {"n_tpl": 0, "phrases": 0} for f in ("g35", "g23", "g25")}
with cf.ThreadPoolExecutor(max_workers=32) as ex:
    for i, res in enumerate(ex.map(one, files), 1):
        results.append(res)
        if not res["ok"]:
            fail.append(res)
        else:
            fam = Path(res["file"]).parent.name
            by[fam]["n_tpl"] += 1
            by[fam]["phrases"] += res["n"]
        if i % 200 == 0 or i == len(files):
            print(f"  {i}/{len(files)} done; fail={len(fail)}", flush=True)

out = {"by_fam": by, "grand_total": sum(v["phrases"] for v in by.values()),
       "fail": fail, "n_files": len(files)}
(OUT / "dryrun.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
print("FAIL:", len(fail))
print("by_fam:", json.dumps(by, indent=2))
print("grand_total:", out["grand_total"])
if fail:
    print("first fail:", fail[0])
    sys.exit(1)
