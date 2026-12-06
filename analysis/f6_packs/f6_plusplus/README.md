# F6++ main hedges (with guesses), wordless yield exactly 1 + slip

Variant id: `f6_plusplus` · label prefix `F6PP`

NEXT IMPORTANT TARGET. Full hedge lists including GUESS tags; each wordless picture contributes exactly 1 word.

## Counts (exact distinct ordered 1–12 lists)

| | |
|---|---:|
| Distinct 1–12 lists | **33,513,561** |
| Exact joint phrases (no-repeat vs held 13–24) | **1,025,915,249,952** |
| Naive ×103,680 | 3,474,686,004,480 |

Held 13–24 = SETTLED frame **30 / 2 / 3 / 42 / 24 / open always win** (raw 181,440 → no-repeat 103,680). Words 15–21 are the reworked sets: vision/vitesse; accepter|abdiquer|adopter; sommaire-7 pick; ch4∪ch11 24 pairs.

## Runtime (gated)

Measured gate throughput on this box (2026-12-06): **~9.59×10⁵ combos/s** via `stream_run.py --gate-only` (hunt.py has no gate-only mode; `--dry-run` does not search). Assumed round number **1×10⁶/s** used in docs.

| | at measured 9.59e5/s | at 1e6/s |
|---|---:|---:|
| Exact joint | 297.2 h | 285.0 h |
| Naive ×103,680 | 1006.5 h | 965.2 h |

No-gate @7k/s would be ~1696 days on exact joint — not the plan for these packs.

## How to run (only after user says go)

Box:
```bash
/workspace/noizat-hunt/f6_packs/common/run_box.sh f6_plusplus
# optional: --gate-only   --max-shards 1   --force-restart
```

Resume is automatic via `f6_packs/f6_plusplus/progress.json` (skip-already-completed lists).

## Files

- `../common/stream_run.py` — streaming generator + batched fastsolve
- `../common/enumerate_lists.py` — distinct 1–12 list enumerator
- `../common/held.py` — SETTLED 13–24
- `progress.json` / `searches.log` — created at run time
