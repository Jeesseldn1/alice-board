# Next three 1–12 frames (location-constrained)

Written 5 Dec 2026 (analysis only: **no solver, no hunt.py, no nogate_c, no derivation, no checksum, no 24-word phrase**; only 12-word lists). `clues/SETTLED.md` wins over this file. Status of all three: **Tested (all 0 hits)** on 5 Dec 2026 18:38 SGT under the held 15–24 frame (see Tested section). Requested by the user (t992u).

**Context restated.** Clue 10: words 1–14 are « contenus dans les images, prises dans l'ordre »; 13–14 are monnaie / pierre on the cover; million / minutes / opinions are out. So words 1–12 come from the interior pictures in picture order, and within a picture in reading order. Pool: the exact French BIP39 words printed in the book (`book_bip39_exact_558.tsv`, locations in `book_bip39_558_locations_2026-11-19.tsv` and the Everand page text `everand/text/pNNN.txt`). Later-edition pictures (p22, p24, p25, p41, p50, p67, p95) are out. The classic loose-12 (`échelle libre fossile manuel bilan indice baguette acheter pluie soleil joindre métier`) is **not** reused. Hypothesis A's new 12 (`bilan pluie soleil joindre métier` + the p291 seven) is **not** reused.

Pictures and reading order (Everand page numbers): p17 → p37 → p116 → p151 → p158 → p165 → p244 → (p291 in the end matter, only if it counts as a picture: user's call, not a lock).

**Every frame carries this line:** "If the author hand-picked the pictures, this mechanical 12 may be irrelevant."

Weaknesses are noted with concrete evidence only. A picture that gives no word is **not** treated as evidence against a frame (user rule, t983u).

---

## Frame 1 — W1 sibling: within-picture repeat ban, énergie reserved, `Source d'énergie` header kept

**Rule (mechanical, stated up front).** User hypothesis #27 / W1 family: a word is dropped if it is printed **more than once inside the same picture**, or only in the plural. Cross-picture repeats are fine. `énergie` is reserved for slots 20–21 (held frame). Everything else that survives is listed in picture order, first appearance, no duplicates. This differs from the tested W1 prefix (`échelle énergie libre fossile travail manuel physique indice pluie soleil joindre métier`), which dropped the « Source » labels and kept énergie: here the p116 table header « Source d'énergie » is counted as a word inside the table and énergie is the one reserved. Exactly one word differs from W1 (source in place of énergie).

If the author hand-picked the pictures, this mechanical 12 may be irrelevant.

**Pictures used (7):**

| picture | what it is | words it gives this frame |
|---|---|---|
| p17 | scatter chart, PIB vs energy consumption (Everand screen p17) | échelle |
| p37 | grey bar diagram of energy forms (p37) | libre |
| p116 | 4-row money table (p116) | source fossile travail manuel physique |
| p151 | line chart, ECB balance sheet (p151) | none: bilan is printed twice inside it, so it drops (GUESS: the picture simply gives 0) |
| p158 | « indice baguette » line chart (p158) | indice |
| p165 | rain/sun decision tree (p165) | pluie soleil |
| p244 | identity mind-map (p244) | joindre métier |

**Ordered 12 (slots 1–12):**

`échelle libre source fossile travail manuel physique indice pluie soleil joindre métier`

Verified programmatically: 12 words, 12 distinct, all in `french.txt` (NFC), all in `book_bip39_exact_558.tsv`. Differs from the classic loose-12 by **3** word(s): adds physique, source, travail; drops acheter, baguette, bilan.

**Evidence per word:**

| # | word | picture / page | where in the picture | prints inside that picture | book total (TSV) | TSV `picture_pages` |
|---|---|---|---|---|---|---|
| 1 | **échelle** | p17 | chart title « Echelle mondiale » (typographic: capital E without accent) | 1 | 18 | p17:1 |
| 2 | **libre** | p37 | bar label « ÉNERGIE LIBRE » under the brace (the heading « Énergie libre » above the bar and the prose are outside the figure) | 1 | 37 | p37:1 |
| 3 | **source** | p116 | table header cell « Source d'énergie » (top-left) | 1 | 22 | p17:1;p95:1;p116:1;p158:1 |
| 4 | **fossile** | p116 | cell « Fossile + travail manuel » (row Or, column Temporalité) | 1 | 7 | p116:1 |
| 5 | **travail** | p116 | same cell « Fossile + travail manuel » | 1 | 80 | p116:1;p158:2 |
| 6 | **manuel** | p116 | same cell « Fossile + travail manuel » | 1 | 2 | p116:1 |
| 7 | **physique** | p116 | cell « Physique » (row Or, column Preuve) | 1 | 35 | p116:1 |
| 8 | **indice** | p158 | chart title « L'« indice baguette » au fil des années » | 1 | 4 | p158:1 |
| 9 | **pluie** | p165 | tree leaf « 0,6 Pluie » | 1 | 2 | p165:1 |
| 10 | **soleil** | p165 | tree leaf « 0,4 Soleil » | 1 | 4 | p165:1 |
| 11 | **joindre** | p244 | node « Coordonnées / Comment et où me joindre » | 1 | 1 | p244:1 |
| 12 | **métier** | p244 | node « Profession / Quel est mon métier et où je travaille » | 1 | 2 | p244:1 |

**Within-picture counts that decide the survivors** (from the Everand figure text): p37 énergie ×6 (dropped, and reserved anyway); p116 énergie ×5; p151 bilan ×2; p158 baguette ×3, acheter ×2, travail ×2 — but travail is printed once in p116, so it survives there (the ban is local to each picture, not global).

**GUESS flags:**
- GUESS: the p17 credit « Source : The Shift Project » is **not** counted (source comes only from the p116 header). If credits count, p17 supplies source before libre: `échelle source libre fossile travail manuel physique indice pluie soleil joindre métier` (same 12 words, different order, differs only in slots 2–3). Not a separate frame.
- GUESS: the p116 header « Source d'énergie » is a picture word.
- GUESS: énergie reserved. Without the reservation the p17 « Consommation d'énergie » gives a 13-word list (énergie after échelle).
- GUESS: p151 gives no word.

**Weaknesses (concrete):** physique is used in slot 7 and held 20–21 also use physique, so the phrase would repeat that word (allowed by BIP39, but a tension with a one-use-per-word reading). p151 and the within-ban give 0 words from the picture that « Évolution du bilan » sits on.

---

## Frame 2 — Rarity: the 12 rarest words printed inside the 8 launch pictures (p291 counted)

**Rule (mechanical, stated up front).** Take every exact singular French BIP39 word printed inside the eight pictures p17, p37, p116, p151, p158, p165, p244, **p291** (23 distinct words). Rank them by how often each word occurs anywhere in the book (the `total_count` column of the 558 TSV). Keep the 12 rarest. List them in picture order, then table order inside p291. Idea: the author wanted words that point at a picture and are not drowned in running text.

If the author hand-picked the pictures, this mechanical 12 may be irrelevant.

Ranking (book total): joindre 1; manuel 2, pluie 2, métier 2, automne 2, hiver 2; indice 4, soleil 4, silence 4, recevoir 4, donner 4; **élève 5** (12th); then fossile 7, baguette 8, parole 9, acheter 12, bilan 13, échelle 18, source 22, physique 35, libre 37, travail 80, énergie 626. There is **no tie at the cut** (5 vs 7).

**Pictures used (8 candidate pictures; 5 contribute):**

| picture | what it is | words it gives this frame |
|---|---|---|
| p17 | scatter chart, PIB vs energy consumption (Everand screen p17) | none (échelle 18, source 22, énergie 626 are not rare enough) |
| p37 | grey bar diagram of energy forms (p37) | none (libre 37, énergie 626) |
| p116 | 4-row money table (p116) | manuel |
| p151 | line chart, ECB balance sheet (p151) | none (bilan 13) |
| p158 | « indice baguette » line chart (p158) | indice |
| p165 | rain/sun decision tree (p165) | pluie soleil |
| p244 | identity mind-map (p244) | joindre métier |
| p291 | YIN/YANG table in the end matter (p291) | automne hiver élève silence recevoir donner (parole 9 is cut) |

**Ordered 12 (slots 1–12):**

`manuel indice pluie soleil joindre métier automne hiver élève silence recevoir donner`

Verified programmatically: 12 words, 12 distinct, all in `french.txt` (NFC), all in `book_bip39_exact_558.tsv`. Differs from the classic loose-12 by **6** word(s): adds automne, donner, hiver, recevoir, silence, élève; drops acheter, baguette, bilan, fossile, libre, échelle. Not Hypothesis A's list (that keeps parole, bilan/libre, etc.). Not one of the 12 p291 hard-filter lists either: those are whole-picture unions, whereas this frame cuts inside p116 (manuel but not fossile) and inside p291 (no parole).

**Evidence per word:**

| # | word | picture / page | where in the picture | prints inside that picture | book total (TSV) | TSV `picture_pages` |
|---|---|---|---|---|---|---|
| 1 | **manuel** | p116 | same cell « Fossile + travail manuel » | 1 | 2 | p116:1 |
| 2 | **indice** | p158 | chart title « L'« indice baguette » au fil des années » | 1 | 4 | p158:1 |
| 3 | **pluie** | p165 | tree leaf « 0,6 Pluie » | 1 | 2 | p165:1 |
| 4 | **soleil** | p165 | tree leaf « 0,4 Soleil » | 1 | 4 | p165:1 |
| 5 | **joindre** | p244 | node « Coordonnées / Comment et où me joindre » | 1 | 1 | p244:1 |
| 6 | **métier** | p244 | node « Profession / Quel est mon métier et où je travaille » | 1 | 2 | p244:1 |
| 7 | **automne** | p291 | table row « Automne | Printemps » | 1 | 2 | p291:1 |
| 8 | **hiver** | p291 | table row « Hiver | Été » | 1 | 2 | p291:1 |
| 9 | **élève** | p291 | table row « Élève | Maître » | 1 | 5 | p291:1 |
| 10 | **silence** | p291 | table row « Silence | Parole » | 1 | 4 | p291:1 |
| 11 | **recevoir** | p291 | table row « Recevoir | Donner » | 1 | 4 | p291:1 |
| 12 | **donner** | p291 | table row « Recevoir | Donner » | 1 | 4 | p291:1 |

**Reading-order check for p291.** Row-major and column-major reading give the same order for these six words (YIN column: Automne, Hiver, Élève, Silence, Recevoir; YANG column: Donner). The only word whose position would move is parole, which is cut.

**GUESS flags:**
- GUESS: p291 counts as one of the pictures (user's call, not a lock).
- GUESS: rarity of the Everand text is the author's yardstick; the May 2024 print has not been seen and p95 shows the ebook is a later edition.
- GUESS: 3 of the 8 pictures (p17, p37, p151) give no word.
- GUESS: a cut at exactly 12 words is meaningful (élève 5 vs fossile 7 is a small margin).

**Weaknesses (concrete):** the cut splits two pictures (fossile 7 stays out while manuel 2 stays in on p116; parole 9 out while recevoir 4 in on p291). fossile, baguette, parole are within 2–4 occurrences of the cut.

---

## Frame 3 — Two words per picture (14 = 7 × 2), énergie reserved, credits in

**Rule (mechanical, stated up front).** Hand-pick hypothesis made mechanical: « huit images en valent quatorze ». If the cover gives 2 (monnaie, pierre) and each of the seven interior pictures gave **at most two** words, the cap is 7 × 2 = 14 words from the interiors alone; the cover would then be extra. With a cap of **two new words per picture** (first two in reading order that were not already taken by an earlier picture), the seven interiors give exactly **12** because p37 and p151 can only give one each once énergie is reserved (libre; bilan). So 12 + cover 2 = 14, which is what clue 1 and clue 10 say. `énergie` is reserved for 20–21. Credits count as inside the picture (p17 « Source : … »).

If the author hand-picked the pictures, this mechanical 12 may be irrelevant.

**Pictures used (7):**

| picture | what it is | words it gives this frame |
|---|---|---|
| p17 | scatter chart, PIB vs energy consumption (Everand screen p17) | échelle source (credit line) |
| p37 | grey bar diagram of energy forms (p37) | libre (only one new word once énergie is reserved) |
| p116 | 4-row money table (p116) | fossile travail (source already taken at p17; manuel and physique fall past the cap) |
| p151 | line chart, ECB balance sheet (p151) | bilan (only word; both prints are the same word) |
| p158 | « indice baguette » line chart (p158) | indice baguette (travail already taken; acheter falls past the cap) |
| p165 | rain/sun decision tree (p165) | pluie soleil |
| p244 | identity mind-map (p244) | joindre métier |

**Ordered 12 (slots 1–12):**

`échelle source libre fossile travail bilan indice baguette pluie soleil joindre métier`

Verified programmatically: 12 words, 12 distinct, all in `french.txt` (NFC), all in `book_bip39_exact_558.tsv`. Differs from the classic loose-12 by **2** word(s): adds source, travail; drops acheter, manuel.

**Evidence per word:**

| # | word | picture / page | where in the picture | prints inside that picture | book total (TSV) | TSV `picture_pages` |
|---|---|---|---|---|---|---|
| 1 | **échelle** | p17 | chart title « Echelle mondiale » (typographic: capital E without accent) | 1 | 18 | p17:1 |
| 2 | **source** | p17 | credit line under the chart « Source : The Shift Project » | 1 | 22 | p17:1;p95:1;p116:1;p158:1 |
| 3 | **libre** | p37 | bar label « ÉNERGIE LIBRE » under the brace (the heading « Énergie libre » above the bar and the prose are outside the figure) | 1 | 37 | p37:1 |
| 4 | **fossile** | p116 | cell « Fossile + travail manuel » (row Or, column Temporalité) | 1 | 7 | p116:1 |
| 5 | **travail** | p116 | same cell « Fossile + travail manuel » | 1 | 80 | p116:1;p158:2 |
| 6 | **bilan** | p151 | chart title « Évolution du bilan de la BCE » and vertical-axis label « Bilan, en millions d'euros » | 2 | 13 | p151:2 |
| 7 | **indice** | p158 | chart title « L'« indice baguette » au fil des années » | 1 | 4 | p158:1 |
| 8 | **baguette** | p158 | chart title, subtitle « prix d'une baguette de 250 grammes », axis label « …pour acheter une baguette » | 3 | 8 | p158:3 |
| 9 | **pluie** | p165 | tree leaf « 0,6 Pluie » | 1 | 2 | p165:1 |
| 10 | **soleil** | p165 | tree leaf « 0,4 Soleil » | 1 | 4 | p165:1 |
| 11 | **joindre** | p244 | node « Coordonnées / Comment et où me joindre » | 1 | 1 | p244:1 |
| 12 | **métier** | p244 | node « Profession / Quel est mon métier et où je travaille » | 1 | 2 | p244:1 |

**GUESS flags:**
- GUESS: the cap is exactly 2 words per picture (3 or 1 gives other lists).
- GUESS: « first two in reading order » decides which words survive (manuel and acheter lose only because of position).
- GUESS: the p17 credit counts (credits in). With credits out, p17 gives only échelle and the count drops to 11 under this cap.
- GUESS: énergie reserved. Without the reservation the same rule gives `échelle énergie libre source fossile bilan indice baguette pluie soleil joindre métier` (a sibling, not a frame).

**Weaknesses (concrete):** source is taken from a credit line and travail from the p116 cell « Fossile + travail manuel », while the p158 chart prints travail twice and acheter twice; position alone decides which of these the author would keep. The first-two rule has no support in the clues.

---

## Status against spent pools (not a test; set membership only)

- Frame 1: all 12 words ⊂ classic N=16 pool.
- Frame 2: all 12 words ⊂ classic + p291 N=23 pool (not ⊂ N=16).
- Frame 3: all 12 words ⊂ classic N=16 pool.

Per `SETTLED.md` (4 Dec) every picture-order 12-subset of the N=16 and N=23 pools was cleared under the held 15–24 frame **with the clue-9 gate**, so these three are only open (a) if clue 9's eight words or the held 15–24 frame are wrong, or (b) as no-gate checks. I grepped `tested/` for these exact word sequences (accent-folded) and found no fixed-prefix record of any of them. This is a text search, not a re-run. Nothing was run to produce this file.

None of these three reaches outside the Everand picture pool, so they do not touch the other live axes (print-vs-ebook pictures, words outside the pool).


## Tested 5 Dec 2026 18:38 SGT (user go t993u)

Box run, pack `nf_frames/`. Held 15–24 ×160 on each 12. Hardened hunt.py `--fast` (C, gap 1) and `nogate_batch_v2` (gap 5, seed-reuse). No phrases logged. No FOUND_SECRET.

- Frame 1 (W1 sibling): gated 160, 0 gate survivors, 0 hits; no-gate 160 derived (gap 5), 0 hits.
- Frame 1 alternate (source in slot 2): gated 160, 0 gate survivors, 0 hits; no-gate 160 derived (gap 5), 0 hits.
- Frame 2 (rarity): gated 160, 0 gate survivors, 0 hits; no-gate 160 derived (gap 5), 0 hits.
- Frame 3 (two words per picture): gated 160, 0 gate survivors, 0 hits; no-gate 160 derived (gap 5), 0 hits.

Total: 640 gated + 640 no-gate (3,200 addresses). Status: **Tested (all 0 hits)** under the held 15–24 frame, both with and without the clue-9 gate. Duplicate convention: Frame 1 and the alternate kept held 20–21 as énergie/physique even though physique is already in the 12, same as W1; hunt.py does not drop cross-slot repeats.

## Sources

`book_bip39_exact_558.tsv`; `book_bip39_558_locations_2026-11-19.tsv` (picture_pages, total_count); Everand figure blocks in `everand/text/p017, p037, p116, p151, p158, p165, p244, p291.txt`; `images_text/*.txt`; `USER_HYPOTHESES.md` #27, #39, #40; `analysis/rework_1to12_2026-12-04.md`; `analysis/p291_hard_trinity_2026-12-05.md`; `tested/packs/w1/README.md`; `tested/packs/forka/README.md`; `hypotheses/picture_12_H_A_degree.md`, `picture_12_H_C_hamming.md`. Script used to enumerate and verify (word lists only): `analysis/next_frames/` in the working box.
