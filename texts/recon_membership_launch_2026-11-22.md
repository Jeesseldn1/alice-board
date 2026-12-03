# Launch-print membership recon — 22 Nov 2026 ~23:44 SGT (Asia/Singapore, UTC+8)

Analysis + pack only. No seed search run here. Never prints phrases.

## 1. Launch-print picture pool

Sources: by-eye visual audit (`visual_audit_clue10_2026-11-20.md`, `/workspace/va/enumx.py`), Richot editions file, hunter consensus (JVC #97–#98, gabrielbtc21, SoloBlockHunt). **Not** `figures.json` (dedupes within page).

**Launch text images:** cover (8th → words 13–14) + interiors below. Later-edition OUT: p22, p24, p25, p41, p50, p67, p95.

| Page | Role | BIP39 inside (print counts, reading order) | Notes |
|---|---|---|---|
| p17 | scatter | échelle×1, mondiale(fem)×1, énergie×1, source×1 (cred) | |
| p37 | energy bar | énergie×6, libre×1 | |
| p116 | money table | source×1, énergie×5, fossile×1, travail×1, manuel×1, physique×1, future(fem)×2 | |
| p151 | ECB chart | bilan×2, millions(pl)×1 | |
| p154 | Weimar stamp | German *Millionen* only; FR millions in **caption** | usually dropped |
| p158 | baguette | indice×1, baguette×3, travail×2, acheter×2, minutes(pl)×1, source×1 (cred) | |
| p165 | tree | pluie×1, soleil×1 | |
| p244 | identity | Achats(pl), Opinions(pl), passions(pl), joindre×1, métier×1 | |

Reserved outside 1–12: énergie/physique (20–21), monnaie/pierre (cover 13–14).

## 2. Exact-12 from 7 launch interiors

Pool for choosing 7: `{p17,p37,p116,p151,p154,p158,p165,p244}` (C(8,7)=8).

Filter definitions:
- **(a) H1 / LOOSE:** drop plurals + words appearing in >1 picture (across-image). Keep within-picture repeats.
- **(b) tight:** drop plurals + total uses >1 (across or within).
- **(c) USER (20 Nov):** drop plurals + within-picture repeats; cross-picture singles OK (kept at first appearance).

### Counts

| Filter | # of 7-page sets with exactly 12 survivors | Sets / 12-word roster |
|---|---:|---|
| (a) H1/LOOSE | **1** | classic 7 (no stamp): `échelle libre fossile manuel bilan indice baguette acheter pluie soleil joindre métier` |
| (b) tight | **0** | max under classic 7 = 9 (or 10 with tolerate-bilan) |
| (c) USER | **0** | classic 7 → 10: `échelle source libre fossile manuel indice pluie soleil joindre métier` |

Stamp (p154) contributes 0 under all three filters. Swapping stamp in for any classic page never helps reach 12 under (b) or (c); under (a) the only hit is the classic 7 without stamp.

### Smallest rule bends that make classic 7 hit 12 under USER-family rules

Named in the visual audit; rechecked here:

| Bend | 12-word roster (page order) | 20–21 lock? |
|---|---|---|
| **D: travail_single + mondial (fem)** | échelle mondial source libre fossile travail manuel indice pluie soleil joindre métier | **kept** |
| E: tolerate_bilan + mondial | échelle mondial source libre fossile manuel bilan indice pluie soleil joindre métier | kept |
| A: travail_single + un-reserve physique | échelle source libre fossile travail manuel physique indice pluie soleil joindre métier | **broken** |
| B: travail_single + tolerate_bilan | échelle source libre fossile travail manuel bilan indice pluie soleil joindre métier | kept |
| C: LOOSE + physique, drop bilan (stamp↔p151) | échelle libre fossile manuel physique indice baguette acheter pluie soleil joindre métier | broken |

`travail_single` = a within-picture double kills only that picture’s copies; a single copy on another page survives (travail lives at p116 when p158’s doubles are skipped). Motivated by the fact that clue 10’s three examples never show a within-picture repeat.

## 3. Tested vs never-tested

| Roster | Standard-frame tests | Verdict |
|---|---|---|
| (a) classic-7 held 12 | G1–G8, G5a/b (48 within-pic), G19, G23 (48×6-cover×42), focus13 drops, … | **Exhausted, 0** |
| A (travail+physique, no mondial) | G24 t039 (U-min) with locked 20–21 (physique doubled) | Tested circular form, 0. Clean open-20–21 form not the priority. |
| B (travail+bilan) | G24 t040 (U-min), 0 | **Dead** |
| C (LOOSE+physique drop bilan) | G20 P1 choose-12 (one of 13), open 20–21, 0 | **Dead** |
| **D (mondial+travail_single)** | **No exact-pool template in 13k scanned files** | **NEVER tested** |
| **E (mondial+tolerate_bilan)** | **No exact-pool template** | **NEVER tested** |
| D credits=caption (source at p116) | none | **NEVER tested** |

G25 H1/H3 and G26a never emit D/E: their across-image pre-filter kills `source` and `travail` before feminine/`travail_single` can revive them. I1’s mondial+mesure needs later-edition p24 — different roster.

## 4. Promoted lead (single)

**Lead D — launch classic 7, USER + travail_single + mondiale→mondial, physique reserved.**

- **Rule:** plurals out; within-picture doubles skip that picture’s copies only; feminine lemma allowed; cross-picture OK at first hit; énergie/physique/monnaie/pierre reserved as today.
- **Pages:** p17, p37, p116, p151, p158, p165, p244 (p151 contributes 0; stamp optional +0).
- **1–12:** `échelle mondial source libre fossile travail manuel indice pluie soleil joindre métier` (inorder).
- **Frame:** 13–14 perm monnaie pierre ×2; 15–16 perm vision vitesse ×2 (also pack variant with vedette/vipère); 17 accepter; 18–19 pick 5 =20 (also ×49); 20–21 énergie physique; open always win.
- **Phrase count:** 80 on standard frame; pack total **916** (see §5).
- **Evidence:** (1) only launch-only path to 12 that keeps every lock; (2) visuelle audit’s “smallest change”; (3) mondiale is printed on p17; (4) H3 already legitimised feminine→lemma; (5) zero prior templates.
- **What refutes it:** if clue 10’s “au pluriel **ou** plusieurs fois” is read as killing the whole lemma on any within-picture multi-print (strict USER without travail_single); if feminines are banned; if credits-as-captions moves source and the inorder D miss while D-cap hits (pack covers both).

Runner-up E is in the same pack (tolerate bilan instead of travail_single). Weaker: special-cases bilan while still dropping baguette/acheter for the same within-picture property.

## 5. Pack built

`/workspace/noizat-hunt/recon15/` + `recon15.tar.gz`

| File | What | Phrases |
|---|---|---:|
| d1_standard.txt | Lead D × standard frame | 80 |
| d2_sommaire49.txt | Lead D × 49 sommaire | 196 |
| d3_years4.txt | Lead D × pick {vision,vitesse,vedette,vipère} | 480 |
| dcap_standard.txt | Lead D credits=caption order × standard | 80 |
| e1_standard.txt | Lead E × standard | 80 |
| **Total** | | **916** |

Runner: `bash recon15/run_recon15.sh` (Termux; needs `~/.huntpw`). Hits → FOUND_SECRET only.

## 6. Hard wall (what this does *not* claim)

Under the three named filters with **no** rule bends, launch-print membership has a hard wall: only LOOSE classic-7 hits 12, and that roster is exhausted. Any further launch-only 12 requires bending USER (travail_single and/or tolerate_bilan and/or feminine). Lead D is the cheapest untested bend that preserves 13–14 / 17 / 20–21.
