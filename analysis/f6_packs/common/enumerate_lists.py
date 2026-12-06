#!/usr/bin/env python3
"""Stream distinct ordered 1-12 lists for F6 variants. BUILD / COUNT only — never writes 24-word phrases.

Repeat rule (confirmed 6 Dec 2026): a word printed more than once inside one picture stays in that
picture's pool (once). No word may be picked from two different pictures. Standing no-repeat across
all 24 still applies. Do NOT drop a word merely because it appears in 2+ pictures' pools.
"""
from __future__ import annotations
import importlib.util
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "analysis" / "f4_f5_f6"))

spec = importlib.util.spec_from_file_location("f6p", ROOT / "analysis" / "f6_plus" / "f6_plus.py")
f6p = importlib.util.module_from_spec(spec)
# Allow NOGUESS via env before exec? We'll patch HEDGE_W after load.
spec.loader.exec_module(f6p)
nf = f6p.nf

VARIANTS = {
    "f6_core_slip": ("F6C", "core_slip", 3, False),
    "f6_plus_evidence": ("F6P", "plus_evidence", 3, True),
    "f6_plusplus": ("F6PP", "plusplus", 1, False),
    "f6_hail_mary": ("F6HM", "hail_mary", 3, False),
    # F4 yield sequence (see f4_lists.py): kind "f4" is not used by iter_packed_lists
    "f4_inside": ("F4I", "f4", 3, False),
}

def _set_hedge(noguess: bool):
    if noguess:
        f6p.HEDGE_W = {p: [nf(w) for w, t in f6p.HEDGE[p] if t != "GUESS"] for p in f6p.HEDGE}
    else:
        f6p.HEDGE_W = {p: [nf(w) for w, _ in f6p.HEDGE[p]] for p in f6p.HEDGE}

def _groups(kind: str):
    if kind == "core_slip":
        return [f6p.specs_core(), f6p.specs_slip()]
    return [f6p.specs_core(), f6p.specs_swap(), f6p.specs_slip(), f6p.specs_swapslip()]

def iter_packed_lists(variant: str):
    """Yield newly-seen packed 12-id values (6 bits each, MSB = word 1). Fills f6p.WID/WNAME."""
    label, kind, kW, noguess = VARIANTS[variant]
    _set_hedge(noguess)
    seen = set()
    for group in _groups(kind):
        for sp in group:
            order, pools = f6p.roster_pools(**sp)
            km = tuple(kW if (sp.get("swapW") == p) else 3 for p in order)
            opts = [f6p.build_opts(p) for p in pools]
            stack = [(0, 0, 0, 0)]  # i, used, packed, s
            while stack:
                i, used, packed, s = stack.pop()
                if i == 6:
                    need = 12 - s
                    if 1 <= need <= km[6]:
                        for pk, m in opts[6][need]:
                            if used & m:
                                continue
                            v = (packed << (6 * need)) | pk
                            if v not in seen:
                                seen.add(v)
                                yield v
                    continue
                rest = 6 - i
                # push in reverse so k=1 explored first (stable-ish)
                for k in range(km[i], 0, -1):
                    if s + k + rest > 12 or s + k + 3 * rest < 12:
                        continue
                    for pk, m in opts[i][k]:
                        if used & m:
                            continue
                        stack.append((i + 1, used | m, (packed << (6 * k)) | pk, s + k))

def packed_to_words(packed: int):
    ids = []
    x = packed
    for _ in range(12):
        ids.append(x & 63)
        x >>= 6
    ids.reverse()
    return [f6p.WNAME[i] for i in ids]

def iter_word_lists(variant: str):
    if variant.startswith("f4_"):
        from f4_lists import iter_f4
        yield from iter_f4(variant)
        return
    for packed in iter_packed_lists(variant):
        yield packed_to_words(packed)

def count_lists(variant: str) -> int:
    return sum(1 for _ in iter_packed_lists(variant))

if __name__ == "__main__":
    v = sys.argv[1] if len(sys.argv) > 1 else "f6_core_slip"
    mode = sys.argv[2] if len(sys.argv) > 2 else "sample"
    if mode == "count":
        print(v, count_lists(v))
    else:
        n = int(mode) if mode.isdigit() else 3
        for i, ws in enumerate(iter_word_lists(v)):
            print(i, " ".join(ws))
            if i + 1 >= n:
                break
