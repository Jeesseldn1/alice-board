# F4 inside-only (yield sequence)

Variant id: `f4_inside` · label prefix `F4I` · user decision 6 Dec 2026: **text printed inside each picture only** (no caption, no nearby sentence).

Classic 7 pictures (p17 p37 p116 p151 p158 p165 p244). Each picture yields 1–3 words, Σ = 12 (266 compositions); words keep reading order. Pool per picture = BIP39 words in its "Text inside" (clue-10 named words out; a word printed twice inside one picture is in the pool once). No word from two different pictures; no BIP39 word twice in 1–12.

| | |
|---|---:|
| Distinct ordered 1–12 lists | **1,834** |
| Exact joint phrases (no-repeat vs held 13–24 frame) | **76,397,040** |
| Naive ×103,680 | 190,149,120 |
| Lists with zero held completions | 0 |
| Inside lists already in F6 Core (319,205) | **1,834 of 1,834** (also in Core + slip) |

So F4 inside-only is a strict **subset** of F6 Core. It adds no new phrases beyond what F6 Core + slip covers; it is a small, fast, independent run.

## Runtime (gated)
Box gate throughput ~9.6×10⁵ combos/s → **~80 s**. Phone is much slower (several minutes to tens of minutes depending on the CPU).

## Box
```bash
/workspace/noizat-hunt/f6_packs/common/run_box.sh f4_inside   # optional: --gate-only --max-shards 1 --force-restart
```
Resume is automatic via `f6_packs/f4_inside/progress.json`.

## Files
- `../common/f4_lists.py` — F4 enumerator (distinct lists, no big seen-set)
- `../common/stream_run.py`, `enumerate_lists.py`, `held.py` — shared with the F6 packs
- `../../analysis/f4_f5_f6/f4_inside_lists.txt` (repo) — the same 1,834 lists
