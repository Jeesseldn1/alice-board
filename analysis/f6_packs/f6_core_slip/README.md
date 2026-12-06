# F6 Core + one slip

Variant id: `f6_core_slip` · label prefix `F6C`

Classic 7 ICA + at most one documented slip (mondial/futur/achat/passion). No wordless swaps. Planned TODAY.

## Counts (exact distinct ordered 1–12 lists)

| | |
|---|---:|
| Distinct 1–12 lists | **1,721,990** |
| Exact joint phrases (no-repeat vs held 13–24) | **51,873,094,944** |
| Naive ×103,680 | 178,535,923,200 |

Held 13–24 = SETTLED frame **30 / 2 / 3 / 42 / 24 / open always win** (raw 181,440 → no-repeat 103,680). Words 15–21 are the reworked sets: vision/vitesse; accepter|abdiquer|adopter; sommaire-7 pick; ch4∪ch11 24 pairs.

## Runtime (gated)

Measured gate throughput on this box (2026-12-06): **~9.59×10⁵ combos/s** via `stream_run.py --gate-only` (hunt.py has no gate-only mode; `--dry-run` does not search). Assumed round number **1×10⁶/s** used in docs.

| | at measured 9.59e5/s | at 1e6/s |
|---|---:|---:|
| Exact joint | 15.0 h | 14.4 h |
| Naive ×103,680 | 51.7 h | 49.6 h |

No-gate @7k/s would be ~86 days on exact joint — not the plan for these packs.

## How to run (only after user says go)

Box:
```bash
/workspace/noizat-hunt/f6_packs/common/run_box.sh f6_core_slip
# optional: --gate-only   --max-shards 1   --force-restart
```

Resume is automatic via `f6_packs/f6_core_slip/progress.json` (skip-already-completed lists).

## Files

- `../common/stream_run.py` — streaming generator + batched fastsolve
- `../common/enumerate_lists.py` — distinct 1–12 list enumerator
- `../common/held.py` — SETTLED 13–24
- `progress.json` / `searches.log` — created at run time
