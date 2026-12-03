# recon32 — clue-10 hard on §1, meaning locks on §2–5

Built 23 Nov 2026 Asia/Singapore (UTC+8). Dry-run only on the box; Termux runs the search.

## Slot map
- 1–14: A1 (H1) / A2 (tight) inside-picture survivors, picture page order, cover last
- 15–16: perm vision vitesse
- 17: accepter
- 18–19: pick amour bonheur economie progres science (20)
- 20–21: inorder energie physique
- 22–24: en:open / en:always / win

## 13–14 pairs
- **front (a1f/a2f):** `perm monnaie pierre` (2)
- **back (a1b/a2b):** `pick science theorie economie` (6). Passion dropped (plural inside p244).

## Counts
| batch | 12-word strings | phrases/string | phrases |
| --- | ---: | ---: | ---: |
| a2f A2×front | 84 | 80 | 6720 |
| a2b A2×back | 84 | 240 | 20160 |
| a1f A1×front | 76 | 80 | 6080 |
| a1b A1×back | 82 | 240 | 19680 |
| **total** | | | **52640** |

A1 raw exact-12 before dedupe: 86. A2: 84.
A2 has **no** zero-empty 7-page roster (p151 empties under A2; without p291 max sum of 7 nonempty pages is 10). Every A2 string uses p291.

## Dropped as already tested
- A1 front: 10 (including classic12 and recon30/31/g24 fixed swaps)
- A1 back: 4 (1–12 already in recon31 j1, which covered pick passion science theorie economie)
- A2 front/back: 0

See plan.json for the dropped word lists.
