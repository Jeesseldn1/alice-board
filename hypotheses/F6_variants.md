# F6 variants — four run packs (6 Dec 2026)

**Build only. No solver / nogate / address derivation until the user says go.**  
Held 13–24 = SETTLED **30 / 2 / 3 / 42 / 24 / open always win** (raw 181,440 → no-repeat **103,680**).  
Words **15–21 use the reworked sets** (vision/vitesse; accepter|abdiquer|adopter; sommaire-7 pick; ch4∪ch11 24 pairs).

Repeat rule (confirmed): a word printed more than once inside one picture stays in that picture’s pool once; no word may be picked from two different pictures; standing no-repeat across all 24 still applies. We do **not** drop a word merely because it appears in 2+ pictures’ pools.

Generators live on the box under `/workspace/noizat-hunt/f6_packs/` and are mirrored in this repo under `analysis/f6_packs/` (generators + defs + counts only — never giant list dumps or secrets).

## Throughput

`hunt.py` has **no** gate-only search mode (`--dry-run` only prints the block table). Throughput was measured with `f6_packs/common/stream_run.py --gate-only` on this box: **~9.59×10⁵ combos/s**. Docs also quote the round **1×10⁶/s** assumption.

## The four variants

| # | Name | Distinct 1–12 | Exact joint phrases | Gated @1e6/s (exact) | Pack (box) | Status |
|---|---|---:|---:|---:|---|---|
| 1 | **F6 Core + one slip** | **1,721,990** | **51,873,094,944** | **~14.4 h** | `f6_packs/f6_core_slip/` | Run **today** |
| 2 | **F6+** evidence-only + swap + slip | **9,225,285** | **228,021,389,568** | **~2.6 d** | `f6_packs/f6_plus_evidence/` | Run soon |
| 3 | **F6++** hedges w/ guesses, yield exactly 1 + slip | **33,513,561** | **1,025,915,249,952** | **~11.9 d** | `f6_packs/f6_plusplus/` | **Next important target** |
| 4 | **F6 Hail Mary** full union | **106,533,028** | **3,267,126,550,560** | **~37.8 d** | `f6_packs/f6_hail_mary/` | Hail Mary project |

Component split (from `analysis/f6_plus/counts_*.json`, sequential de-dup):

- Core alone: 319,205 lists / 9,975,958,704 joint.  
- Variant 1 = core ∪ slip = 319,205 + 1,402,785.  
- Variant 2 = no-GUESS union (counts_kW3_noguess.json).  
- Variant 3 = counts_kW1.json (main hedges, wordless k=1).  
- Variant 4 = counts_kW3.json (main hedges, k≤3).

### Variant 1 detail

Classic 7, ICA pools, at most one slip ∈ {mondial@p17, futur@p116, achat@p244, passion@p244}. No wordless swaps.

Naive ×103,680 = 178,535,923,200 (~49.6 h @1e6/s). Prefer the **exact joint** for planning (~14.4 h; ~15.0 h at measured 9.59e5/s).

### Variant 2 detail

Evidence-only hedges: p74 `{énergie, symbole}`, p154 `{monnaie}`, p5 `{énergie, monnaie}` + one-swap + ≤1 slip, yields ≤3.

### Variant 3 detail

Full hedge lists (including GUESS-tagged words); wordless picture contributes **exactly one** word; + slips. Marked **next important target** in `texts/ROADMAP.md`.

### Variant 4 detail

See [`HAIL_MARY.md`](HAIL_MARY.md).

## Runner design

Streaming generator (`f6_packs/common/stream_run.py`):

1. Enumerates distinct 1–12 lists (`enumerate_lists.py`) with the same roster/slip/swap rules as `analysis/f6_plus/f6_plus.py`.
2. Expands each list against the full SETTLED 13–24 frame with no-repeat pruning.
3. Batches into `hunt.fastsolve` (clue-9 gate). On hits (when not `--gate-only`), derives addresses like `solvefile`.
4. Skip-already-completed resume via `progress.json`; per-shard lines in pack `searches.log`.

No giant list files are committed.

## Commands (do not execute until go)

**Box (variant 1):** see `f6_packs/f6_core_slip/BOX_CMD.txt`  
**Termux (variant 1):** see `f6_packs/f6_core_slip/TERMUX.txt` (one pasteable block).
