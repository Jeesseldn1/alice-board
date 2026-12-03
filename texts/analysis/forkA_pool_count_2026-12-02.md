# Fork A pool count — 2 Dec 2026, 12:36 PM Asia/Singapore (UTC+8)

t784u. **Counting / analysis only.** No hunt.py, no nogate.py, no fastsolve, no pack, no seeds. Script: `analysis/forkA_pool_count.py`. Machine-readable cells: `analysis/forkA_pool_count_2026-12-02.json`.

Fork A: clue 10 bans only *million / minutes / opinions* (or the reasons named there). The author then **chose 12** interior words from the leftover pool, in picture order, for slots 1–12. Cover *monnaie / pierre* = 13–14, both orders. This measures how big that leftover pool is. It does not pick the 12.

## Method

- Pictures: front cover + classic 7 interiors (p17, p37, p116, p151, p158, p165, p244). Later-edition pages out. A second series adds p291 (user’s call, not a lock).
- Inventory: `enum_t769.py` PICS, checked against `images_text/` and `visual_audit_clue10_2026-11-20.md`. **Inside the graphic only.** Page-text around the pictures (#41 part 2) is a note at the end, not in the pool.
- Default: exact French BIP39 forms only. Feminine-only *mondiale / future* out. Plural-only out. The three named clue-10 lemmas are also banned explicitly (they are already plural-only).
- Filters on the interiors (cover is in the repeat scope, but its words are not in the 1–12 pool):
  - **A0** — only the three named words out; other exact forms kept, including repeats.
  - **A1** — plurals out (already from exact forms).
  - **A2** — within-picture repeats kept, cross-picture out.
  - **A3** — cross kept, within out (lemma-global: `max_in > 1` kills the word everywhere).
  - **A4** — both out.
- Each cell is crossed with reserve *énergie / physique* for 20–21 (yes/no) and *source* credits on p17 and p158 (in/out). The p116 header *Source d'énergie* is not a credit; it stays unless a switch drops it.
- Print order is known (visual audit / `images_text`). So each 12-subset has **one** picture-order listing: the ordered count **equals** `C(N,12)`. If within-picture order were ignored, multiply a subset by `k!` on each page that contributes `k` words; those inflated counts are noted, not used.
- Phrase scale uses the held 15–24 frame only: *vision / vitesse* (×2) × *accepter* × sommaire 5 `P(5,2)=20` × *énergie / physique* (×2) × *open always win* (the *always / open* swap has never been run) = **80**, times **×2** for 13–14 = **160 phrases per 12**. No 15–24 list is written below.
- Already-tested flags use the same template scanner as the back-cover count: 6,705 templates, 252 distinct **fixed** 1–12 prefixes, all 252 also searched with *monnaie / pierre*. **Limitation:** packs that write 1–12 as `inorder` / `perm` ranges (W1 is the important one) are not in that 252. They are called out by hand.

## Headline

**#41 part 1 is right for the picture words.** Under A0/A1, the classic 7 already leave **16** exact interior words, or **14** if *énergie* and *physique* are reserved. That is already more than 14, and the cover still has to supply 13–14. The only way the classic 7 plus cover collapse to a single 12+2 is A2 with the reserve and credits in — and that unique 12 is the held classic list, already exhausted.

**A0 and A1 are the same pool** under exact forms. The three named words never appear as exact singulars, and no other exact form is a plural-only token.

**A3 and A4 cannot form a 12 from the classic 7.** *bilan* ×2 dies, p151 is empty, and the leftover pool is 9–11 words. Those variants need p291, or a different reading of the within-ban (see W1 below).

Every one of the 7 classic interiors can still contribute under **A0/A1 and A2**. Under **A3/A4**, p151 cannot. Adding p291 does not revive p151, so all 8 interiors never contribute together once the within-ban is on.

## Pools (classic 7, exact forms, fem out)

Credits in or out do **not** change A0/A1 size: *source* still appears as the p116 header. They do change first-appearance order (*source* sits on p17 if the credits count, on p116 if they do not) and therefore how many 12s give every picture a first-appearance word.

- **A0/A1, no reserve (N=16):** échelle, énergie, source, libre, fossile, travail, manuel, physique, bilan, indice, baguette, acheter, pluie, soleil, joindre, métier. (Credits out: *source* moves after *libre*.)
- **A0/A1, reserve (N=14):** the same list without énergie and physique. This is hypothesis #38’s 14 interior words (held 12 + source + travail).
- **A2, no reserve, credits in (N=13):** held classic 12 + physique. Cross kills énergie, source, travail.
- **A2, no reserve, credits out (N=14):** held 12 + source + physique. *source* is no longer a cross-picture word.
- **A2, reserve, credits in (N=12):** exactly the held classic 12: échelle, libre, fossile, manuel, bilan, indice, baguette, acheter, pluie, soleil, joindre, métier.
- **A2, reserve, credits out (N=13):** held 12 + source.
- **A3, no reserve (N=11):** échelle, source, libre, fossile, manuel, physique, indice, pluie, soleil, joindre, métier. p151 empty. *travail* dies because it is ×2 on p158, even at its ×1 on p116.
- **A4, no reserve:** N=10 (credits in) or 11 (credits out, *source* returns at p116). p151 empty.

p291 always adds the same 7 exact words, in row-by-row order: automne, hiver, élève, silence, parole, recevoir, donner. It shares no exact interior lemma with the classic 7, so it does not change which classic words are cross-killed. (*soleil* in the p291 running text is outside the table and is not in PICS.)

## Counts

Phrases = `C(N,12) × 160`. “All-contrib” = 12-subsets that include at least one first-appearance word from every interior in the set. Print order known, so `C(N,12)` is the number of ordered 12s.

### Classic 7 interiors

| Filter | Reserve | Credits | N | C(N,12) | All 7 contrib | Phrases | Every pic? | Tested 12s with monnaie/pierre (fixed prefixes) |
|---|---|---|---|---|---|---|---|---|
| A0 = A1 | no | IN | 16 | 1,820 | 847 | 291,200 | yes | 3 exact order; 11 same 12, credits-OUT order; 1,806 new |
| A0 = A1 | no | OUT | 16 | 1,820 | 795 | 291,200 | yes | 14 tested; 1,806 new |
| A0 = A1 | yes | IN | 14 | 91 | 63 | 14,560 | yes | 2 exact; 11 other order; 78 new |
| A0 = A1 | yes | OUT | 14 | 91 | 53 | 14,560 | yes | 13 tested; 78 new |
| A2 | no | IN | 13 | 13 | 10 | 2,080 | yes | 2 tested (held classic; M1: physique for bilan); 11 new |
| A2 | no | OUT | 14 | 91 | 53 | 14,560 | yes | 14 tested; 77 new |
| A2 | yes | IN | 12 | **1** | 1 | 160 | yes | **1 / 1, held classic, exhausted** |
| A2 | yes | OUT | 13 | 13 | 10 | 2,080 | yes | **13 / 13, exhausted** (p1_dropone and the Q packs) |
| A3 | no | either | 11 | 0 | 0 | 0 | no, p151 | — |
| A3 | yes | either | 10 | 0 | 0 | 0 | no, p151 | — |
| A4 | no | IN / OUT | 10 / 11 | 0 | 0 | 0 | no, p151 | — |
| A4 | yes | IN / OUT | 9 / 10 | 0 | 0 | 0 | no, p151 | — |

### Classic 7 + p291 (8 interiors)

| Filter | Reserve | Credits | N | C(N,12) | All 8 contrib | Phrases | Every pic? | Tested (fixed) |
|---|---|---|---|---|---|---|---|---|
| A0 = A1 | no | IN / OUT | 23 | 1,352,078 | 119,518 / 102,508 | 216,332,480 | yes | 18 / 29 tested; 11 other-order on IN; ~1,352,049 new |
| A0 = A1 | yes | IN / OUT | 21 | 293,930 | 32,543 / 22,540 | 47,028,800 | yes | 17 / 28 tested; ~293,902 new |
| A2 | no | IN | 20 | 125,970 | 11,914 | 20,155,200 | yes | 17 tested; 125,953 new |
| A2 | no | OUT | 21 | 293,930 | 22,540 | 47,028,800 | yes | 29 tested; 293,901 new |
| A2 | yes | IN | 19 | 50,388 | 5,530 | 8,062,080 | yes | 16 tested; 50,372 new |
| A2 | yes | OUT | 20 | 125,970 | 11,914 | 20,155,200 | yes | 28 tested; 125,942 new |
| A3 | no | either | 18 | 18,564 | 0 | 2,970,240 | no, p151 | 12 tested (recon32 stubs); 18,552 new |
| A3 | yes | either | 17 | 6,188 | 0 | 990,080 | no, p151 | 12 tested; 6,176 new |
| A4 | no | IN / OUT | 17 / 18 | 6,188 / 18,564 | 0 | 990,080 / 2,970,240 | no, p151 | 12 tested; rest new |
| A4 | yes | IN / OUT | 16 / 17 | 1,820 / 6,188 | 0 | 291,200 / 990,080 | no, p151 | 12 tested; rest new |

The 12 already-tested p291 strings that show up across A3/A4 are the recon32 (and some recon33/f2–f5) stubs that keep a short classic head and take all seven p291 words. None of those 12s can make all 8 interiors contribute, because p151 is empty.

## Termux scale

- Classic A0/A1, no reserve: **291,200** phrases. Comfortable, same order of size as a medium Termux pack. The all-contribute slice is 847 or 795 × 160 ≈ **135,000 or 127,000**.
- Classic A0/A1, reserve: **14,560** phrases (91 lists). Small. 13 of those 91 that keep *source* in credits-OUT order are already 0; the held classic 12 is already 0.
- A2 reserve + credits in: **160** phrases, already run (held classic).
- A2 reserve + credits out: **2,080** phrases, already run in full.
- A0/A1 + p291, no reserve: **216 million** phrases. Too big for a fully derived Termux pass; only a clue-9 `--fast` fingerprint pass would be in the historical “tens of millions to billions” band, and those zeros do not clear a set unless the eight checksum words are trusted.
- A3/A4 + p291, no reserve: about **1.0–3.0 million** phrases, in the recon34 / W1Y neighbourhood, but every list pads p151.

If within-picture order were unknown, classic A0 no-reserve would jump from 1,820 to **269,712** ordered 12s (about 43 million phrases). That multiplier is not needed: print order is known.

p291 column-major reading (visual audit alternative) only swaps *parole* and *recevoir*. Of the A0 no-reserve p291 12s, **352,716** contain both; those would double if both readings were tried. It does not change `C(N,12)`.

When the reserve is off, a 12 can still contain *énergie* or *physique* and the held 20–21 frame would repeat them. BIP39 allows a repeated word; it is just an odd phrase. Those lists sit in the no-reserve cells above.

## Already tested (what the scan actually saw)

Held classic 12 + *monnaie / pierre* + the standard frame is **exhausted** (recon30, recon31, recon33/34 slices, f2–f5, g23, g25, g35, and others). Almost every later-slot zero sat on this prefix.

The other fully cleared Fork A cell is **A2 + reserve + credits out**: all 13 ways to drop one word from “held 12 + source” were searched (p1_dropone, q2_years, q3_name17, q4_ch2021, and one p2_spill).

M1 already searched the A2 no-reserve credits-in 12 that swaps *physique* in for *bilan* (p151 out).

The large A0/A1 spaces are almost untouched: 1,806 of 1,820 classic 16-choose-12 lists, in this picture order, have not been run with *monnaie / pierre* as a fixed prefix. The 14 that have been run are the held 12, M1, the p37-out “échelle source …” list, and the p1_dropone family (those last ones appear in credits-OUT order, with *source* after *libre*).

**W1 is a special case the scanner missed.** W1 writes 1–12 as `inorder` ranges, so it is not in the 252 fixed prefixes. The W1 12 is exactly one Fork A cousin:

> A3, but the within-ban is **local** (a repeat kills only that picture’s copies; *énergie* survives at p17, *travail* at p116) **and** every *source* is out, including the p116 header.

That unique 12 is: échelle, énergie, libre, fossile, travail, manuel, physique, indice, pluie, soleil, joindre, métier. p151 is empty. It was searched on 27 Nov as W1, but with 13–14 = *énergie / monnaie*, not *monnaie / pierre*. So this 12 + *monnaie / pierre* + the standard frame is still untested (160 phrases). W1A / W1Y also used the *énergie / monnaie* cover.

## Switches (fem, credits, other plurals, local within)

- **Credits.** Size-neutral on A0/A1. Material on A2/A4, because *source* is a cross-picture word only when the p17 and p158 credits count. All-contribute counts also drop when credits are out, because p17 then has only *échelle* and (if not reserved) *énergie*.
- **Feminine in** (credits in): adds *mondial* (p17) and, where the within-ban is off, *futur* (p116, ×2). Classic A0 no-reserve goes 16 → 18 (`C=18,564`). Under A3/A4, *futur* still dies (within), so only *mondial* is added. The one exact-12 this creates is A3, no reserve, fem in, classic 7: N=12, p151 still empty, and the list needs the non-exact *mondial*. New, and weak on the exact-form rule.
- **Other plurals kept** (achat, passion; plus noble if p291), i.e. “only the three named are out” read without exact forms: classic A0 no-reserve goes 16 → 18, same `C=18,564` scale as fem-in. These are not exact BIP39 surface forms (*Achats, passions, Nobles*).
- **Local within-ban** (W1-style), classic 7, no reserve: N=13 with *source* kept (13 untested 12s, all pad p151), or N=12 with all sources out (the W1 12 itself). Reserve then drops the pool below 12 unless p291 is added. A4-local never reaches 12 on the classic 7.

## Surprises

1. **#41 part 1 holds, and it is specific.** “Filters leave more than 14” is true of A0/A1 (16, or 14 + cover) and of A2 without the reserve. It is false of A2 + reserve + credits in, which is just the exhausted held 12, and false of A3/A4 on the classic 7, which fall **below** 12.
2. Two Fork A cells are already fully burned: the held classic 12, and every 12 drawn from held 12 + *source* in credits-OUT order.
3. **A3/A4 do not fail because the pool is too big. They fail because it is too small**, once *bilan* dies.
4. Credits are a red herring for A0 size, but they decide whether A2 + reserve is one exhausted list or 13 exhausted lists.
5. The W1 12 is a clean, already-written Fork A cousin (local within-ban, all *source* out) whose *monnaie / pierre* pairing was never run. That is a 160-phrase gap, not a large pack.
6. *énergie* is a cross-picture word among the interiors alone (p17, p37, p116). Including the cover in the repeat scope does not change A2/A4.
7. #41 part 2 (page text) is still a wider net, and this count does not support it. Inside vs outside is already settled for the usual extras: p37 prose *chaleur, utile, travail* are not in the bar graphic; p291 *soleil, chaleur* are in the running text, not the yin/yang table. If those counted, *travail* would already be on p37 (changing several cross/within calls) and *soleil* would become a p165/p291 cross.

No pack was built. Nothing was run.
