# recon35 — credit-line eye-slip (source at p116 header)

Built 23 Nov 2026 Asia/Singapore (UTC+8). **Dry-run / pack only. No address search on box.**

## Idea
If Noizat checked pictures by eye and skipped tiny credit lines (« Source : The Shift Project », « Source: Statista »), then `source` stops being a cross-picture repeat. Its only real print is the p116 four-money table header. That inserts `source` between `libre` and `fossile` and gives **13** launch-print interior words:

`échelle libre source fossile manuel bilan indice baguette acheter pluie soleil joindre métier`

Clue 1 + clue 10 still fix **exactly 14 phrase slots** from pictures (12 interior + cover pair, or 13 interior + one cover word). Pool > 14; slots = 14.

## Families
| Fam | Rule | Templates | Phrases |
|---|---|---:|---:|
| **P1** | drop exactly one of the 13 (skip drop-source = classic, already tested) × standard frame | 12 | 960 |
| **P2** | all 13 as words 1–13 + one of {monnaie, pierre} at 14 × rest of frame (no cover perm) | 2 | 80 |
| **total** | | **14** | **1040** |

Standard frame: `perm monnaie pierre` × `perm vision vitesse` × `accepter` × sommaire5 × `énergie physique` × open/always/win = 80.

## Evidence grade
- Source printed as p116 header: **A** (visual_audit)
- Credits skipped by eye: **C** (speculation; matches hunter/Claude eye-slip talk)
- Drop-one to keep 12: **B** (forced by clue 10's 12 interior + 2 cover)
- Spill (13+1 cover): **C** (fights « Les 13e et 14e mots sont sur la couverture »)

## Already tested
- Classic (drop source): yes, everywhere.
- `échelle source libre…` (source at p17 credit): USER/recon15 path — different order.
- `échelle libre source fossile…` as fixed 1–12: **not found** in prior packs (grep 23 Nov).

## Run (Termux)
```bash
cd ~
# place recon35.tar.gz in Downloads first
bash ~/noizat-hunt/recon35/run_recon35.sh
# or after unpack:
bash recon35/run_recon35.sh
```
Labels: `RECON35_<relpath with / -> _>`. Counter: `RECON35 i/N (run r)`. Stops on FOUND_SECRET with label only.
