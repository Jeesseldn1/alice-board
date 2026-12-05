# Picture-12 hypothesis C — Hamming weight 1

Written 5 Dec 2026 (analysis only: no solver, no hunt.py, no address derivation). `clues/SETTLED.md` wins over this file. Status: **Open / untested**.

Sources for the inside-picture inventory (not re-invented): `texts/strict_trinity_2026-11-19.md` §1 (by-eye on the Everand screenshots) and `texts/seven_pictures_12_2026-11-19.md` §0.5. Official French BIP39 list: 2048 words, NFC, exact accents. Typography-tolerant matches (`Echelle` → `échelle`, unaccented `Energie` → `énergie`) follow those two files; case is ignored. Later-edition pictures p22, p24, p25, p41, p50, p67, p95 are out of the launch inventory.

## 1. Exact rule

Build a 7-bit vector for every exact French BIP39 word that appears in the chosen pictures; keep only the words whose Hamming weight is exactly 1 (they appear in precisely one of those pictures); list those words in picture-page order, and within a picture by first appearance.

Hamming weight counts **pictures, not occurrences**. A word printed twice inside one picture and nowhere else still has weight 1.

## 2. The 7 pictures selected (primary)

The seven word-bearing interior launch pictures, in page order:

**p17, p37, p116, p151, p158, p165, p244.**

(Front cover, p291, and the four wordless launch pictures are variants, not part of this primary bit set.)

## 3. Ordered surviving words (primary)

Primary choices, stated here so the list is well-defined: source-line credits count as inside the picture (as in §0.5); `énergie` and `physique` are reserved for words 20–21 and are dropped even if their weight is 1; plurals are not exact singular list words; `million` / `minutes` / `opinions` are already only present as plurals, so the named exclusion does not change the list.

**échelle libre fossile manuel bilan indice baguette acheter pluie soleil joindre métier**

Count: **12**. This is the same ordered list as the classic loose-12. Unique (one list, no slot sets).

Without the `énergie` / `physique` reservation, `physique` (p116 only, weight 1) also survives and the count is **13**:

échelle libre fossile manuel physique bilan indice baguette acheter pluie soleil joindre métier

`énergie` itself has weight 3 on the primary 7, so reservation does not affect it.

## 4. Words outside the classic 16-word pool or the p291 seven

Classic 16, recomputed here from the same inventory (SETTLED 1 Dec arithmetic: “only plurals banned” on the classic 7, with `énergie` / `physique` reserved, then the cover pair):

**échelle, source, libre, fossile, travail, manuel, bilan, indice, baguette, acheter, pluie, soleil, joindre, métier** (14 interior) **+ monnaie, pierre**.

p291 seven (exact singular list words inside the YIN/YANG table; `Nobles` is plural and is out): **automne, hiver, élève, silence, parole, recevoir, donner**.

- Primary 12: all 12 sit in the classic 16. None is from the p291 seven. The two classic-16 interior words that drop are `source` (weight 3: p17, p116, p158) and `travail` (weight 2: p116, p158).
- The 13-word no-reservation list adds `physique`, which is a classic-7 interior word but is **not** in the classic 16, because the 16 already reserves it.

## 5. Combination count

The primary 12 is a single ordered list (1). Variants below that do not yield 12 are not combinations of a 12; they are different counts.

## 6. Guesses / open choices

All of the following change the count or the list. None is settled.

- **Which pictures define the bits.** Primary = the seven word-bearing interiors. Including the cover and/or p291 is reported in §Variants. Including a wordless picture as one of the seven bits would mean dropping a word-bearing picture and would change weights; that is a different 7-subset and is not computed exhaustively here.
- **Source-line credits** (`Source : The Shift Project` on p17, `Source: Statista.` on p158). Primary counts them as inside (aligned with §0.5 and with H09 still open). If credits are out, `source` remains only on p116 and gets weight 1, so it joins the unique list: **13** with reservation, **14** without. The primary 12 then disappears.
- **`énergie` / `physique` reservation.** Only `physique` is at stake (weight 1). With it kept, the primary count is 13, not 12.
- **Typography.** `échelle` is printed `Echelle`, with no accent. If typography is refused, `échelle` drops. With reservation the count is **11**; without reservation it is a different **12**: libre fossile manuel physique bilan indice baguette acheter pluie soleil joindre métier.
- **p291 counting as a picture** is the user’s call, not a lock.
- Whether the four wordless launch pictures (p5 star, p74 yin-yang, p154 stamp, back-cover author photo) can carry a meaning-based word is left open; they contribute no exact printed list word, so they do not change any Hamming weight in this file.
- The back-cover **blurb** (running text: `énergie` ×6, `public` ×2, `monnaie`, `pierre`, `passion`, `science`, `théorie`, `économie`) is not treated as a picture here. The launch inventory’s back item is the wordless author photo. Treating the whole back as a picture would add `monnaie` / `pierre` as unique and would raise `énergie`’s weight further.

## Evidence: per-picture words and 7-bit vectors

Exact singular official-list words printed inside each primary picture, in first-appearance order. Plurals and feminine-only forms are listed in the notes and are not given a bit.

| Picture | Exact singular list words (credits in) | Notes |
|---|---|---|
| p17 | échelle, énergie, source | `Echelle` typography; `mondiale` ≠ `mondial`. `source` is the chart credit. |
| p37 | énergie, libre | Five unaccented `Energie` labels + accented `ÉNERGIE` under the brace = `énergie` ×6; `libre` ×1. The heading and definition paragraph are body text, not inside the bar. |
| p116 | source, énergie, fossile, travail, manuel, physique | `future` ×2 ≠ `futur`. |
| p151 | bilan | `bilan` ×2 (title + axis). `millions` is plural / clue-10 named. |
| p158 | indice, baguette, travail, acheter, source | Within-picture repeats: `baguette` ×3, `travail` ×2, `acheter` ×2. `minutes` is plural / clue-10 named. `source` is the chart credit. The caption’s second `indice` is outside the picture. |
| p165 | pluie, soleil | Header words are not on the list. |
| p244 | joindre, métier | `Achats`, `Opinions`, `passions` are plural. `Opinions` is the clue-10 named word. |

7-bit vectors on (p17, p37, p116, p151, p158, p165, p244). A 1 means the word appears in that picture at least once.

| Word | Vector | Weight | Kept in primary 12? |
|---|---|---|---|
| échelle | 1000000 | 1 | yes |
| énergie | 1110000 | 3 | no (weight; also reserved) |
| source | 1010100 | 3 | no |
| libre | 0100000 | 1 | yes |
| fossile | 0010000 | 1 | yes |
| travail | 0010100 | 2 | no |
| manuel | 0010000 | 1 | yes |
| physique | 0010000 | 1 | no (reserved); would be kept if reservation is off |
| bilan | 0001000 | 1 | yes (within-picture repeat does not raise the weight) |
| indice | 0000100 | 1 | yes |
| baguette | 0000100 | 1 | yes |
| acheter | 0000100 | 1 | yes |
| pluie | 0000010 | 1 | yes |
| soleil | 0000010 | 1 | yes |
| joindre | 0000001 | 1 | yes |
| métier | 0000001 | 1 | yes |

Plural-only prints, not in the table: `millions` (p151), `minutes` (p158), `Achats` / `Opinions` / `passions` (p244). Each would have had weight 1 if plurals counted; under “exact form, singular” they do not. The named exclusion is therefore redundant for these three on the launch pictures.

## Variants

Credits in, typography allowed, unless stated.

| Bit set | Reservation | Unique ordered words | Count |
|---|---|---|---|
| Primary 7 | on | échelle libre fossile manuel bilan indice baguette acheter pluie soleil joindre métier | **12** |
| Primary 7 | off | same, plus physique after manuel | **13** |
| Primary 7, credits out | on | échelle libre **source** fossile manuel bilan indice baguette acheter pluie soleil joindre métier | **13** |
| Primary 7, credits out | off | same, plus physique after manuel | **14** |
| Primary 7 + cover (8 bits) | on | **monnaie pierre** + the primary 12 | **14** |
| Primary 7 + cover | off | monnaie pierre + the 13 | **15** |
| Primary 7 + p291 (8 bits) | on | the primary 12 + **automne hiver élève silence parole recevoir donner** | **19** |
| Primary 7 + p291 | off | the 13 + the p291 seven | **20** |
| Primary 7 + cover + p291 (9 bits) | on | monnaie pierre + the primary 12 + the p291 seven | **21** |

Adding the cover does not change any interior weight: `énergie` is already weight 3, and `monnaie` / `pierre` appear only on the cover. Adding p291 does not change any interior weight: the seven table words are unique to p291 (`soleil` in the paragraph beside the table is not inside the table). Adding the four wordless pictures as extra bits, without dropping a word-bearing picture, also leaves every weight unchanged.

The only variants that produce a 12-word list on this rule are: (1) the primary, with reservation and credits in; (2) typography refused and reservation **off** (a different 12, with `physique` in and `échelle` out).
