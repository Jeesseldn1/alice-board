# Back-cover filter count — 2 Dec 2026, 12:00 Asia/Singapore (UTC+8)

Analysis only. Enumerator: `analysis/backcover_filter_count.py`. Machine-readable set lists: `analysis/backcover_filter_count_2026-12-02.json`. No solver, no pack, no seed phrases.

## Method

- Picture tokens from `analysis/enum_t769.py` `PICS` (exact French BIP39 lemmas, per-picture counts, plural / feminine flags). Credits IN (p17 and p158 `source` is a credit; p116 `source` is not). p154 caption out.
- Standing filter on every variant, from the back cover (USER_HYPOTHESES #40, corrected 2 Dec): **within-picture repeats out**, and **plurals out** (clue 10: million / minutes / opinions). The within-ban uses the same rule as `enum_t769` `rep=within`: a lemma is out if its *maximum multiplicity in any one chosen picture* is greater than 1, so the ban is global to the 8-set, not local to that page’s other once-only print.
- Pool: cover, p5, p17, p37, p74, p116, p151, p154, p158, p165, p244, back-cover author photo; p291 as a separate variant. Later-edition pages p22 p24 p25 p41 p50 p67 p95 out. Every 8-set **includes the cover**, so 13–14 can come from it (clue 10).
- Cover source: **A** front only (énergie, monnaie, pierre once each); **B** back blurb alone (énergie×6, public×2, then once-each monnaie, pierre, passion, science, théorie, économie); **C** front+back as one « couverture » (énergie×7, monnaie×2, pierre×2, public×2, then once-each passion, science, théorie, économie).
- Crossed: cross-picture repeats allowed vs banned; feminine-only in vs out (list forms `mondial` / `futur`; printed mondiale / future); énergie / physique reserved for 20–21 vs not; without p291 vs only sets that include p291; all 8 contribute vs padding allowed.
- Word order: interior pictures page-ascending, cover words last. Cover B/C order is first appearance in the blurb after the within-ban (B: monnaie pierre passion science théorie économie; C: passion science théorie économie). Official French BIP39 forms, with accents.
- Padding pictures are the five that this filter always empties: p5, p74, p151, p154, backphoto. `C(5,k)` of them fill an 8-set that already has `8-k` contributing pictures.

## Standing effects

- p151 is always empty (bilan×2 dies, million is plural). baguette×3 and acheter×2 die on p158. The held loose-12, which keeps those three, **cannot arise** under this filter.
- Because the within-ban is lemma-global, **including p37 (énergie×6) or p116 (énergie×5) also knocks énergie off the front cover and off p17**. **Including p158 (travail×2) also knocks travail off p116**. p37 still contributes libre; p158 still contributes indice; p116 still contributes its other once-only singulars.
- `futur` (future×2 on p116) already dies under the within-ban. The fem in/out switch only affects `mondial` (mondiale, once on p17).
- Always-empty: p5, p74, p154, backphoto, p151. Can still contribute: cover, p17, p37, p116, p158, p165, p244, and p291.
- Without p291 there are only **7** pictures that can contribute. An 8-set therefore cannot have all 8 contributing unless p291 is included.
- With p291 there is exactly **one** all-contributing 8-set: cover + p17 + p37 + p116 + p158 + p165 + p244 + p291.
- Under a cross-picture ban, if p244 is in the set, back-cover **passion** also dies (it appears only as a plural on p244). Cross-ban also kills source when it occurs on more than one of p17 / p116 / p158.

## Headline

- **No variant produced an all-contributing 8-set with exactly 14 lemmas.** The unique all-contribute 8-set (the one that includes p291) has **18–25** lemmas, depending on the flags.
- Exact-14 happens only with padding (wordless pages and/or empty p151).
- Without p291, only cover A in one flag cell yields a conventional 12+2 split. Cover B yields 8+6 or 9+5; cover C yields 10+4 or 11+3.
- Those two no-p291 12+2 strings (front cover, monnaie / pierre) are **new**. The held classic loose-12 + monnaie/pierre is exhausted, but it is a different 12.
- Six p291 12+2 strings with monnaie/pierre were already searched in recon32 (0 hits). The other 25 distinct 12+2 rosters are new. No 8+6, 9+5, 10+4, or 11+3 roster was searched as a fixed 14 (existing packs always used a 12+2 slot split; recon31/32 only picked 2 of the back-cover words for 13–14, on other 1–12 prefixes).

## 7-picture contributing core (and that core plus p291)

Core without p291: cover + p17 + p37 + p116 + p158 + p165 + p244. The 8-core adds p291’s seven singulars (noble out as plural). travail is already dead in both cores because p158 is in.

| cover | cross | fem | reserve | 7-core | split | 7-core interiors | cover words | 8-core |
|---|---|---|---|---:|---|---|---|---:|
| A_front | ALLOW | IN | NO | 14 | 12+2 | échelle mondial source libre fossile manuel physique indice pluie soleil joindre métier | monnaie pierre | 21 |
| A_front | ALLOW | IN | YES | 13 | 11+2 | échelle mondial source libre fossile manuel indice pluie soleil joindre métier | monnaie pierre | 20 |
| A_front | ALLOW | OUT | NO | 13 | 11+2 | échelle source libre fossile manuel physique indice pluie soleil joindre métier | monnaie pierre | 20 |
| A_front | ALLOW | OUT | YES | 12 | 10+2 | échelle source libre fossile manuel indice pluie soleil joindre métier | monnaie pierre | 19 |
| A_front | BAN | IN | NO | 13 | 11+2 | échelle mondial libre fossile manuel physique indice pluie soleil joindre métier | monnaie pierre | 20 |
| A_front | BAN | IN | YES | 12 | 10+2 | échelle mondial libre fossile manuel indice pluie soleil joindre métier | monnaie pierre | 19 |
| A_front | BAN | OUT | NO | 12 | 10+2 | échelle libre fossile manuel physique indice pluie soleil joindre métier | monnaie pierre | 19 |
| A_front | BAN | OUT | YES | 11 | 9+2 | échelle libre fossile manuel indice pluie soleil joindre métier | monnaie pierre | 18 |
| B_back | ALLOW | IN | NO | 18 | 12+6 | échelle mondial source libre fossile manuel physique indice pluie soleil joindre métier | monnaie pierre passion science théorie économie | 25 |
| B_back | ALLOW | IN | YES | 17 | 11+6 | échelle mondial source libre fossile manuel indice pluie soleil joindre métier | monnaie pierre passion science théorie économie | 24 |
| B_back | ALLOW | OUT | NO | 17 | 11+6 | échelle source libre fossile manuel physique indice pluie soleil joindre métier | monnaie pierre passion science théorie économie | 24 |
| B_back | ALLOW | OUT | YES | 16 | 10+6 | échelle source libre fossile manuel indice pluie soleil joindre métier | monnaie pierre passion science théorie économie | 23 |
| B_back | BAN | IN | NO | 16 | 11+5 | échelle mondial libre fossile manuel physique indice pluie soleil joindre métier | monnaie pierre science théorie économie | 23 |
| B_back | BAN | IN | YES | 15 | 10+5 | échelle mondial libre fossile manuel indice pluie soleil joindre métier | monnaie pierre science théorie économie | 22 |
| B_back | BAN | OUT | NO | 15 | 10+5 | échelle libre fossile manuel physique indice pluie soleil joindre métier | monnaie pierre science théorie économie | 22 |
| B_back | BAN | OUT | YES | 14 | 9+5 | échelle libre fossile manuel indice pluie soleil joindre métier | monnaie pierre science théorie économie | 21 |
| C_wrap | ALLOW | IN | NO | 16 | 12+4 | échelle mondial source libre fossile manuel physique indice pluie soleil joindre métier | passion science théorie économie | 23 |
| C_wrap | ALLOW | IN | YES | 15 | 11+4 | échelle mondial source libre fossile manuel indice pluie soleil joindre métier | passion science théorie économie | 22 |
| C_wrap | ALLOW | OUT | NO | 15 | 11+4 | échelle source libre fossile manuel physique indice pluie soleil joindre métier | passion science théorie économie | 22 |
| C_wrap | ALLOW | OUT | YES | 14 | 10+4 | échelle source libre fossile manuel indice pluie soleil joindre métier | passion science théorie économie | 21 |
| C_wrap | BAN | IN | NO | 14 | 11+3 | échelle mondial libre fossile manuel physique indice pluie soleil joindre métier | science théorie économie | 21 |
| C_wrap | BAN | IN | YES | 13 | 10+3 | échelle mondial libre fossile manuel indice pluie soleil joindre métier | science théorie économie | 20 |
| C_wrap | BAN | OUT | NO | 13 | 10+3 | échelle libre fossile manuel physique indice pluie soleil joindre métier | science théorie économie | 20 |
| C_wrap | BAN | OUT | YES | 12 | 9+3 | échelle libre fossile manuel indice pluie soleil joindre métier | science théorie économie | 19 |

The 7-core is already 14 in four cells (A ALLOW / fem IN / reserve NO; B BAN / fem OUT / reserve YES; C ALLOW / fem OUT / reserve YES; and C BAN / fem IN / reserve NO). Adding p291 always overshoots (minimum 8-core is 18).

## Headline grid — 8-sets with exactly 14 lemmas

Cover is required. `all-contrib` = every chosen picture yields at least one surviving lemma. `padOK` allows the five always-empty pictures. Credits IN.

| cover | cross | fem | reserve | p291 | all-contrib | padOK | rosters |
|---|---|---|---|---|---:|---:|---:|
| A_front | ALLOW | IN | NO | out | 0 | 15 | 2 |
| A_front | ALLOW | IN | NO | in | 0 | 66 | 10 |
| A_front | ALLOW | IN | YES | out | 0 | 0 | 0 |
| A_front | ALLOW | IN | YES | in | 0 | 65 | 8 |
| A_front | ALLOW | OUT | NO | out | 0 | 0 | 0 |
| A_front | ALLOW | OUT | NO | in | 0 | 81 | 12 |
| A_front | ALLOW | OUT | YES | out | 0 | 0 | 0 |
| A_front | ALLOW | OUT | YES | in | 0 | 100 | 11 |
| A_front | BAN | IN | NO | out | 0 | 0 | 0 |
| A_front | BAN | IN | NO | in | 0 | 86 | 12 |
| A_front | BAN | IN | YES | out | 0 | 0 | 0 |
| A_front | BAN | IN | YES | in | 0 | 100 | 12 |
| A_front | BAN | OUT | NO | out | 0 | 0 | 0 |
| A_front | BAN | OUT | NO | in | 0 | 111 | 14 |
| A_front | BAN | OUT | YES | out | 0 | 0 | 0 |
| A_front | BAN | OUT | YES | in | 0 | 115 | 12 |
| B_back | ALLOW | IN | NO | out | 0 | 65 | 8 |
| B_back | ALLOW | IN | NO | in | 0 | 1 | 1 |
| B_back | ALLOW | IN | YES | out | 0 | 65 | 8 |
| B_back | ALLOW | IN | YES | in | 0 | 1 | 1 |
| B_back | ALLOW | OUT | NO | out | 0 | 70 | 9 |
| B_back | ALLOW | OUT | NO | in | 0 | 1 | 1 |
| B_back | ALLOW | OUT | YES | out | 0 | 65 | 7 |
| B_back | ALLOW | OUT | YES | in | 0 | 1 | 1 |
| B_back | BAN | IN | NO | out | 0 | 55 | 7 |
| B_back | BAN | IN | NO | in | 0 | 2 | 2 |
| B_back | BAN | IN | YES | out | 0 | 50 | 5 |
| B_back | BAN | IN | YES | in | 0 | 2 | 2 |
| B_back | BAN | OUT | NO | out | 0 | 60 | 7 |
| B_back | BAN | OUT | NO | in | 0 | 2 | 2 |
| B_back | BAN | OUT | YES | out | 0 | 25 | 3 |
| B_back | BAN | OUT | YES | in | 0 | 2 | 2 |
| C_wrap | ALLOW | IN | NO | out | 0 | 60 | 6 |
| C_wrap | ALLOW | IN | NO | in | 0 | 16 | 4 |
| C_wrap | ALLOW | IN | YES | out | 0 | 20 | 2 |
| C_wrap | ALLOW | IN | YES | in | 0 | 16 | 4 |
| C_wrap | ALLOW | OUT | NO | out | 0 | 40 | 4 |
| C_wrap | ALLOW | OUT | NO | in | 0 | 25 | 5 |
| C_wrap | ALLOW | OUT | YES | out | 0 | 15 | 2 |
| C_wrap | ALLOW | OUT | YES | in | 0 | 25 | 5 |
| C_wrap | BAN | IN | NO | out | 0 | 15 | 2 |
| C_wrap | BAN | IN | NO | in | 0 | 26 | 6 |
| C_wrap | BAN | IN | YES | out | 0 | 0 | 0 |
| C_wrap | BAN | IN | YES | in | 0 | 31 | 7 |
| C_wrap | BAN | OUT | NO | out | 0 | 0 | 0 |
| C_wrap | BAN | OUT | NO | in | 0 | 50 | 8 |
| C_wrap | BAN | OUT | YES | out | 0 | 0 | 0 |
| C_wrap | BAN | OUT | YES | in | 0 | 55 | 9 |

All-contribute exact-14, every cell: **0**.

## Exact-14 without p291 (padded)

Five always-empty pads: p5, p74, p151, p154, backphoto. A line with “+ k pad(s) → n sets” means the listed contributing pictures plus every combination of k pads among those five (`C(5,k)=n`).

### Cover A (front) — only one cell hits

Only **cross allowed, fem in, reserve no**: 15 padded 8-sets, 2 rosters, both **new** 12+2 with monnaie / pierre. These are the only conventional 1–12 / 13–14 strings this filter produces without p291.

1. `échelle mondial source libre fossile manuel physique indice pluie soleil joindre métier` || `monnaie pierre`
   - contributing core: cover + p17 + p37 + p116 + p158 + p165 + p244 (the 7-core) + 1 pad → 5 sets.
   - Versus the held loose-12: bilan, baguette, acheter are out; source, mondial and physique are in.
2. `échelle mondial source libre fossile travail manuel physique pluie soleil joindre métier` || `monnaie pierre`
   - p158 dropped, so travail returns from p116 and indice is lost; 2 pads → 10 sets.

The other 7 flag cells for cover A, p291 out, are zero (the 7-core is then 11–13, and dropping p158 only swaps travail for indice).

### Cover B (back blurb alone)

All 8 flag cells have padded exact-14 hits (25–70 sets per cell; 455 cell-hits, 54 cell-roster lines, **40 unique interior||cover lists** after global dedupe). None is a 12+2. Typical split is **8 interiors + the 6 back survivors** (`monnaie pierre passion science théorie économie`). When the cross-ban is on and p244 is in the set, passion dies and the split becomes **9+5** with cover words `monnaie pierre science théorie économie`.

These 14-word lists were not searched as fixed phrases. recon31 J1 and recon32 A1/A2-back only took **two** of {science, théorie, économie} (J1 also allowed passion) as 13–14, on other 1–12 prefixes, and those runs were 0 hits.

Contributing cores (cover plus 3–6 interiors, plus 1–4 pads) are listed in the JSON. Every roster is flagged `NEW (not a 12+2)`.

### Cover C (front+back as one couverture)

5 of 8 flag cells hit (15–60 sets; 150 set-occurrences). Zero in the three cells that under-count the 7-core to 12–13 (cross ban plus fem out and/or reserve). Splits are **10+4** with cover words `passion science théorie économie`, or **11+3** under the cross-ban with p244 (`science théorie économie`, passion out). The 7-core itself is already 14 in two of the hitting cells:

- ALLOW / fem OUT / reserve YES: interiors `échelle source libre fossile manuel indice pluie soleil joindre métier` || `passion science théorie économie`, + 1 pad → 5 sets, plus a 2-pad sibling that drops p158 and brings travail back (10 sets).
- BAN / fem IN / reserve NO: interiors `échelle mondial libre fossile manuel physique indice pluie soleil joindre métier` || `science théorie économie`, + 1 pad → 5 sets, plus a 2-pad sibling that drops p158 / brings travail (10 sets).

All of these are `NEW (not a 12+2)`.

## Exact-14 with p291 (always padded)

The unique all-contribute 8-set never hits 14 (8-core 18–25). Exact-14 needs p291 plus a short interior selection, plus pads. 29 distinct 12+2 rosters appear in this slice (all with cover words monnaie / pierre, i.e. cover A). **6 already tested** in recon32 (A2-style p291 interiors × front perm monnaie/pierre, 0 hits). **23 new**. Cover B/C plus p291 produce only 8+6, 9+5, 10+4, or 11+3 lists, none searched as a fixed 14.

Already tested 12+2 (all || `monnaie pierre`, all include the seven p291 singulars `automne hiver élève silence parole recevoir donner`):

1. `libre pluie soleil joindre métier` + p291-7
2. `fossile manuel indice joindre métier` + p291-7
3. `fossile manuel indice pluie soleil` + p291-7
4. `échelle libre fossile manuel indice` + p291-7
5. `échelle libre indice joindre métier` + p291-7
6. `échelle libre indice pluie soleil` + p291-7

The 23 new p291 12+2 rosters, the two no-p291 12+2 rosters above, and all non-12+2 rosters are in the JSON, each with contributing pages and pad counts.

## Unique 14-word lists, overall

- **106** distinct interior||cover rosters across the whole grid.
- Splits: 12+2: 31, 11+3: 12, 10+4: 21, 9+5: 12, 8+6: 30
- Tested status: {'NEW': 25, 'NEW (not a 12+2)': 75, 'TESTED': 6}.
- Held classic loose-12 × monnaie/pierre is in the scanned packs and exhausted, but it does not appear as a roster here.

## Sommaire overlap (words 18–19)

Sommaire 5: amour, bonheur, **économie**, progrès, **science**. Cover B’s six survivors and cover C’s four both include économie and science. If those words are already in the 14, using them again at 18–19 would repeat them in the phrase. Cover A does not introduce either word (13–14 stay monnaie / pierre).

## Credits sensitivity

Primary counts above use credits IN. Turning credits OUT only changes a lemma set when p116 is *out* (so `source` is not supplied by p116) and p17 or p158 is in. The main effect: under a **cross-ban**, credits IN often put `source` on two pages and kill it; credits OUT can leave `source` only on one page, so it survives. That is enough to create cover-A / cross-ban / p291-out exact-14s that are zero with credits IN (15 padded sets in that cell when credits are out). The two headline cover-A 12+2 strings both include p116, so they are stable under credits OUT.

## Tested-prefix scan

Scanned 6705 hunt templates with a fixed 1–12 (252 distinct prefixes) in recon15/30/31/32, recon33 F2–F5, recon34 G23/G25/G35, G25, I1, M1, and the smaller q*/p* packs. 13–14 was recorded as a pair or as a pick/perm pool; 15–24 were ignored. Held classic loose-12 × monnaie/pierre: present in the scan (exhausted, 0 hits).

## Surprises

1. The within-ban is stronger than “drop the extras on that page, keep a once-only print elsewhere.” énergie dies on the front cover as soon as p37 or p116 is in the 8. travail dies on p116 as soon as p158 is in. So cover A usually contributes only monnaie / pierre, even if énergie is not reserved for 20–21.
2. There is **no** all-contributing 8-set with exactly 14 words. p151 cannot help fill the eighth slot.
3. The held loose-12 is not merely untested under this filter; it is unreachable.
4. Without p291, a clean 12+2 exists only for the front cover, and only if feminine `mondial` is kept, énergie/physique are *not* reserved, and cross-picture repeats are allowed. That is a tight corner of the grid, and both resulting 12s are new.
5. Taking the back blurb as the cover (the user’s actual #40) never produces a 12+2: the cover already holds 6 (or 5) words, so interiors must supply 8 or 9, and those 14s have not been run as fixed phrases. économie / science also collide with the sommaire 18–19 pool.

No pack built, no solver run.
