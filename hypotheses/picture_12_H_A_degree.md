# Picture-12 hypothesis A — lowest graph degree

Written 5 Dec 2026 (analysis only: no solver, no hunt.py, no address derivation). `clues/SETTLED.md` wins over this file. Status: **Open / untested**.

Sources and matching rules are the same as in `picture_12_H_C_hamming.md` (inventory from `texts/strict_trinity_2026-11-19.md` §1 and `texts/seven_pictures_12_2026-11-19.md` §0.5; NFC official list; typography-tolerant; later-edition pictures out). Classic 16 and p291 seven are restated in §4 of that file and are used again here.

## 1. Exact rule

Treat each launch picture as a node; draw an edge if two pictures share at least one exact singular French BIP39 word after plurals and the three clue-10 named words are out; keep the 7 pictures with the lowest degree; then list the ordered exact singular list words inside those 7 (page order, first appearance), dropping any word that still appears in two or more of the chosen 7.

## 2. The 7 pictures selected

This depends on the node universe. There is no single 7 until that universe is chosen. See §6.

**Primary universe (A1):** only the seven word-bearing interior launch pictures **p17, p37, p116, p151, p158, p165, p244**. The degree rule does not choose among them: there are already exactly 7 nodes, so the selected set is that 7 (vacuous selection).

Universes in which the rule actually chooses are in §Variants.

## 3. Ordered surviving words (primary A1)

Same filter choices as hypothesis C’s primary: credits in; `énergie` / `physique` reserved; typography allowed.

**échelle libre fossile manuel bilan indice baguette acheter pluie soleil joindre métier**

Count: **12**. Unique under A1 (one picture set, one list). This is again the classic loose-12: on these 7, `source` and `travail` are the cross-picture repeats and drop; `énergie` is both a repeat and reserved; `physique` is reserved.

Without reservation the loose list is the 13 with `physique` after `manuel`. If cross-picture repeats are *kept* (only plurals banned), A1 gives the 14 interior words of the classic 16 (reservation on) or all 16 interior exact singulars including `énergie` and `physique` (reservation off).

## 4. Words outside the classic 16-word pool or the p291 seven

- Primary A1 12: all in the classic 16; none from the p291 seven.
- The 12-word lists that appear once wordless pictures and/or p291 are allowed into the node set (below) add the whole p291 seven, and they drop most of the classic interior words, because the pictures that carry `échelle`, `fossile`, `manuel`, `indice`, `baguette` and `acheter` have higher degree and are not selected.

## 5. Combination count

A1: 1 picture set, 1 list of 12. Other universes: see §Variants (several have ties at the 7th place).

## 6. Guesses / open choices

- **If the Trinity filter is applied *before* edges** (also dropping words that appear in two or more pictures), then no two pictures still share a word, every degree is 0, and the rule cannot choose. All degrees and picture sets in this file are therefore computed on words **after plurals and the three named words are out, but before dropping cross-picture repeats**, as the fallback the brief asked for. After the 7 pictures are chosen, the reported “surviving words” *do* drop remaining cross-picture repeats inside that 7 (loose filter). The “all exact singular” count is also given so the other reading is visible.
- **Wordless nodes** (p5, p74, p154, back-cover author photo) have degree 0 and are picked first if they are in the universe. Results are reported both including and excluding them.
- **Cover and p291 as nodes:** both are optional. p291 counting is the user’s call. The cover pair is held as words 13–14, so including the cover inside a 12-word interior list mixes slots.
- **Tie-breaking at the 7th place.** When more than 7 nodes share the cutoff degree, every combination is listed or counted. No silent tie-break (page order is used only to *display* a set, not to pick the 7th picture).
- **`énergie` / `physique` reservation** changes the graph: `énergie` is the only word that connects the cover and p37 to other pictures. With it reserved, the cover and p37 fall to degree 0.
- **Source-line credits** (H09, still open). With credits in, `source` links p17–p116, p17–p158 and p116–p158. With credits out, the p17–p158 edge disappears; `travail` still links p116–p158.
- **Back-cover blurb vs author photo.** The photo is wordless (degree 0). Treating the blurb as the back-cover node would give it edges via `énergie`, `monnaie` and `pierre`. That reading is not used in the tables.
- Meaning-based words on wordless pictures are not invented and are not added.

## Evidence: the share-graph (credits in)

Exact singular list words per launch picture, after plurals and the three named words are out:

| Picture | Kind | Words (reservation off) | Words (reservation on) |
|---|---|---|---|
| cover p2 | front cover | énergie, monnaie, pierre | monnaie, pierre |
| p5 | wordless star | — | — |
| p17 | chart | échelle, énergie, source | échelle, source |
| p37 | energy bar | énergie, libre | libre |
| p74 | wordless yin-yang | — | — |
| p116 | table | source, énergie, fossile, travail, manuel, physique | source, fossile, travail, manuel |
| p151 | ECB chart | bilan | bilan |
| p154 | stamp, German only | — | — |
| p158 | baguette chart | indice, baguette, travail, acheter, source | indice, baguette, travail, acheter, source |
| p165 | decision tree | pluie, soleil | pluie, soleil |
| p244 | identity web | joindre, métier | joindre, métier |
| back photo | wordless | — | — |
| p291 | YIN/YANG table (optional) | automne, hiver, élève, silence, parole, recevoir, donner | same |

The only cross-picture shared words in the launch inventory are:

- `énergie`: cover, p17, p37, p116
- `source`: p17, p116, p158 (p17 and p158 only if credits count)
- `travail`: p116, p158

No p291 table word is shared with any other launch picture.

Degrees on the **full** launch node set (cover + 7 interiors + 4 wordless + p291), credits in:

| Picture | Degree, reservation off | Degree, reservation on |
|---|---|---|
| cover | 3 (p17, p37, p116) | 0 |
| p5, p74, p154, back | 0 | 0 |
| p17 | 4 (cover, p37, p116, p158) | 2 (p116, p158) |
| p37 | 3 (cover, p17, p116) | 0 |
| p116 | 4 (cover, p17, p37, p158) | 2 (p17, p158) |
| p151, p165, p244, p291 | 0 | 0 |
| p158 | 2 (p17, p116) | 2 (p17, p116) |

## Variants

After each selected 7, “loose N” means the ordered list after dropping words that still sit in two or more of those 7. Credits in, typography allowed.

### A1. Word-bearing interiors only (no cover, no p291, no wordless) — primary

7 nodes, vacuous selection: **p17 p37 p116 p151 p158 p165 p244**.

- Reservation on, loose: the 12 in §3. All-singular: the 14 interior words of the classic 16.
- Reservation off, loose: the 13 (plus `physique`). All-singular: 16 words.

### A2. Same 7 interiors + p291, wordless and cover excluded (8 nodes)

The rule now chooses 7 of 8.

**Reservation on.** Degrees: p37, p151, p165, p244, p291 = 0; p17, p116, p158 = 2. Forced 5 isolated pictures; 3 pictures tied at degree 2, need 2, **C(3,2) = 3 sets**. None yields 12:

| Dropped (the unused degree-2 picture) | Selected 7 | Loose count | Loose words |
|---|---|---|---|
| p158 | p17 p37 p116 p151 p165 p244 p291 | 17 | échelle libre fossile travail manuel bilan pluie soleil joindre métier + p291 seven |
| p116 | p17 p37 p151 p158 p165 p244 p291 | 18 | échelle libre bilan indice baguette travail acheter pluie soleil joindre métier + p291 seven |
| p17 | p37 p116 p151 p158 p165 p244 p291 | 18 | libre fossile manuel bilan indice baguette acheter pluie soleil joindre métier + p291 seven |

**Reservation off.** Degrees: p151, p165, p244, p291 = 0; p37, p158 = 2; p17, p116 = 3. Forced 6; 2 tied at degree 3, need 1, **C(2,1) = 2 sets**. Loose counts 18 and 19; neither is 12.

### A3. Same 7 interiors + cover, wordless and p291 excluded (8 nodes)

**Reservation on.** Cover and p37 fall to degree 0. Forced 5 (cover, p37, p151, p165, p244); 3 tied at degree 2 (p17, p116, p158), need 2, **C(3,2) = 3 sets**. One of those loose lists has length 12, but it includes the cover pair (held as words 13–14) and drops p158:

monnaie pierre échelle libre fossile travail manuel bilan pluie soleil joindre métier

The other two sets give 13 (one keeps p158 and drops p116; one keeps p158 and drops p17).

**Reservation off.** Cover stays at degree 3. The single selected set is forced to drop one of p17 / p116; loose counts are not 12.

### A4. Wordless included, p291 and cover excluded

Wordless nodes have degree 0 and are picked first.

**Reservation off.** Exactly 7 isolated nodes: p5, p74, p151, p154, p165, p244, back. Unique set. Loose words: **bilan pluie soleil joindre métier** (count 5). The connected pictures p17, p37, p116, p158 are all left out.

**Reservation on.** p37 also becomes isolated: 8 nodes at degree 0, need 7, **C(8,7) = 8 sets**. Every set drops one isolated picture. Loose counts are 3 to 6 (`libre` and/or `bilan` and/or `pluie soleil` and/or `joindre métier`, plus wordless padding). None is 12.

### A5. Wordless included, p291 included, cover excluded — first universe that can yield 12 by actually choosing

**Reservation off.** 8 isolated nodes (the A4 seven plus p291), need 7, **C(8,7) = 8 sets**:

- **4 sets** drop one wordless picture and keep p151, p165, p244 and p291. All four give the same **12**:

  **bilan pluie soleil joindre métier automne hiver élève silence parole recevoir donner**

  The four picture sets, in page order: (p5 p74 p151 p154 p165 p244 p291), (p5 p74 p151 p165 p244 p291 back), (p5 p151 p154 p165 p244 p291 back), (p74 p151 p154 p165 p244 p291 back).

- The other 4 sets (drop p151, or p165, or p244, or p291) give 5, 10 or 11 words, not 12.

Outside the classic 16: the whole p291 seven. Inside it: bilan, pluie, soleil, joindre, métier. This matches the already-recorded fact that every p291 12-word set under the hard filter needs two or more empty pictures.

**Reservation on.** p37 also isolated: 9 nodes at degree 0, need 7, **C(9,7) = 36 sets**. Two distinct 12-word lists appear, 4 picture sets each:

- libre pluie soleil joindre métier + the p291 seven (keeps p37, drops p151, plus two wordless / back, plus p165 p244 p291)
- bilan pluie soleil joindre métier + the p291 seven (same as the reservation-off 12; drops p37, keeps p151)

The other 28 sets give counts other than 12 (4, 5, 6, 9, 10, 11, 13).

### A6. Full launch node set (wordless + cover + p291)

**Reservation off.** Cover has degree 3, so it is not selected. The isolated set and the 12-word outcome are the same as A5 reservation-off (the 4-set 12 beginning with bilan).

**Reservation on.** Cover also has degree 0: 10 isolated nodes, need 7, **C(10,7) = 120 sets**. Six distinct loose 12-word lists appear, 4 sets each (24 of the 120). Four of those six include `monnaie pierre` plus one or two interior words plus the p291 seven. The other two are the same 12-word lists already in A5 reservation-on (no cover). The remaining 96 sets are not 12.

### Credits out (briefly)

Dropping the two `Source:` credits removes the p17–p158 `source` edge only. `travail` still connects p116 and p158. The isolated-node 12-word lists in A5 / A6 do not use p17 or p158, so those particular 12s are unchanged. Universes that keep p17 / p116 / p158 change their tie pattern (p17’s degree falls by 1 when the cover is absent and reservation is off). No new 12-word loose list on the word-bearing-only universes appears that was not already a 12 under credits in, other than length shifts of the already-too-long p291 lists.
