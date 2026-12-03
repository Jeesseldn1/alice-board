# recon33 — one lock off

Built 23 Nov 2026 Asia/Singapore (UTC+8). Dry-run only on the box; Termux runs the search.

## Idea
Picture strings in P may be right while **exactly one** of the meaning locks for slots 15–21 is wrong. Each family opens one block and holds the rest.

## Picture set P (83 strings)
1. Classic loose 12 (first).
2. The 76 H1 front (`a1f`) strings from recon32 (A2 / p291 skipped).
3. The 6 recon30 single-swap std strings (fold-deduped into the set).

13–14 always `perm monnaie pierre`. Cap not needed (projected 724k ≪ 1.5M).

## Held frame (when a block is not under test)
- 15–16: `perm vision vitesse`
- 17: `accepter`
- 18–19: `pick amour bonheur economie progres science` (20)
- 20–21: `inorder energie physique`
- 22–24: `en:open` / `en:always` / `win`

## Families (runner order: cheapest first)

| Fam | Open block | Templates | Phrases | Notes |
|---|---|---:|---:|---|
| **F3** | 17 = 30 §3 book words (accepter dropped) | 83 | 199,200 | |
| **F4** | 18–19 = 22 sommaire7 pairs not in the 5-pool | 1,826 | 7,304 | one inorder pair per tpl |
| **F2** | 15–16 = pick of 10 book year-words (90 pairs) | 83 | 298,800 | 2/90 are held vision/vitesse overlap |
| **F5** | 20–21 = 33 ordered pairs (see below) | 2,739 | 219,120 | held énergie/physique dropped |
| **total** | | **4,731** | **724,424** | |

### F5 justification (2 lines)
Clue 13 points at the *start* of a central-theme chapter, so F5 takes the first two BIP39 words at the openings of ch4, ch9 and ch11 (and of Partie I/II, which share those same first words) in both orders, plus `pick 2` of the six theme words {énergie, physique, monnaie, économie, pierre, science}. That stays modest (33 pairs after dropping held énergie/physique) and avoids re-burning G21’s full ch4×19 pool.

## Dropped / already covered
- **F2:** held vision/vitesse both orders sit inside the 90-pick (2/90 overlap, harmless redo). G7/G8/G25-T6/G26-a year sweeps used different 1–12 bases or open 18–19/20–21 — not phrase-deduped here.
- **F3:** `accepter` (held). I1 was Claude-12 only (160). G11/G25-T7 opened much larger 17-pools against classic or H1 under the held frame; a1f × open-17 is the new cross.
- **F4:** the 20 pairs already in the 5-word sommaire pool. G8 opened all 42 against classic × Olympic years.
- **F5:** held `énergie/physique`. G21 burned ch4×19 against loose-12+physique-in-1–12; G25-T4/T5 and G26-a opened first-2 / first-para against H1 × other blocks — P × held × these pairs is new.
- **P:** A2 / p291 strings skipped per brief. Back-cover 13–14 not in this pack (recon31/32 already 0).

## How to run (Termux)
```bash
cd ~/noizat-hunt 2>/dev/null || cd "$(dirname "$(find ~ -name hunt.py -not -path '*/.*' | head -1)")"
mv ~/storage/downloads/recon33.tar.gz . && tar xzf recon33.tar.gz
bash recon33/run_recon33.sh
grep -c '"address_match": true' ~/searches.log; ls -l ~/FOUND_SECRET.txt
```
Needs `~/.huntpw` and a C compiler for `--fast`. Output: `recon33/run_recon33.out` (template name + total/hit lines only). No seeds printed.
