# recon34 — two locks off

Built 23 Nov 2026 Asia/Singapore (UTC+8). Dry-run only on the box; Termux runs the search.

## Idea
The 7 strongest picture strings may be right while **exactly two** of the meaning locks for slots 15–17 / 20–21 are wrong. Each family opens two blocks and holds the rest (including sommaire 18–19 and 22–24).

## Picture set P (7 strings)
1. Classic loose 12 (first).
2. The 6 recon30 single-swap std strings (p41 or p95 in for p37 or p151, or p17 dropped).

13–14 always `perm monnaie pierre`. No trim: projected 2,106,720 ≪ 3M, so all 7 strings are kept.

## Held frame (when a block is not under test)
- 15–16: `perm vision vitesse`
- 17: `accepter`
- 18–19: `pick amour bonheur economie progres science` (20) — always held
- 20–21: `inorder energie physique`
- 22–24: `en:open` / `en:always` / `win`

## Families (runner order: cheapest first = G35, G23, G25)

| Fam | Open blocks | Templates | Phrases | Notes |
|---|---|---:|---:|---|
| **G35** | 17 = 30 §3 (accepter dropped) × 20–21 = 33 F5 pairs (énergie/physique dropped) | 231 | 554,400 | 15–16 held |
| **G23** | 15–16 = 88 book-year pairs × 17 = 30 §3 | 35 | 739,200 | 20–21 held |
| **G25** | 15–16 = 88 book-year pairs × 20–21 = 33 F5 pairs | 1,155 | 813,120 | 17 held |
| **total** | | **1,421** | **2,106,720** | |

Open pools before the drop were 90 year pairs (YEAR10 pick, including vision/vitesse), 31 §3 words (accepter included), and 34 F5 pairs (recon33's 33 + énergie/physique). One-lock-off and fully-held slices are removed below.

G23/G25 use 5 compact year templates per picture (pick of the 8 non-held year-words, then vision or vitesse on the left or the right against those 8) so the 88 pairs don't need 88 files.

## Dropped / already covered
- **G35:** `accepter` × all 34 F5 pairs (recon33 F5, or fully held when 20–21 is énergie/physique); 30 other §3 × énergie/physique (recon33 F3).
- **G23:** vision/vitesse both orders × all 31 §3 (recon33 F3, or fully held when 17 is accepter); accepter × the other 88 year pairs (recon33 F2).
- **G25:** vision/vitesse both orders × all 34 F5 (recon33 F5, or fully held); the other 88 year pairs × énergie/physique (recon33 F2).
- **Earlier multi-block packs** (G7/G8/G25-T6/G26-a) used a different 1–12 and/or also opened 18–19 — not phrase-deduped here.
- **P:** a1f / H1 and A2 / p291 strings are not in this pack (recon33 already opened one lock on the wider 83).

## How to run (Termux)
```bash
cd ~/noizat-hunt 2>/dev/null || cd "$(dirname "$(find ~ -name hunt.py -not -path '*/.*' | head -1)")"
mv ~/storage/downloads/recon34.tar.gz . && tar xzf recon34.tar.gz
bash recon34/run_recon34.sh
grep -c '"address_match": true' ~/searches.log; ls -l ~/FOUND_SECRET.txt
```
Needs `~/.huntpw` and a C compiler for `--fast`. Output: `recon34/run_recon34.out` (template name + total/hit lines only). No seeds printed.
