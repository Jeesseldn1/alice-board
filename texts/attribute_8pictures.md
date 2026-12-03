# Which attribute picks the 8 pictures? (7 interior + cover → 14 words)

Date: 18 Nov 2026, 00:10 Asia/Singapore. **PROVISIONAL.** We only have 140 of the 299 Everand pages, so 159 pages are missing. The real 2024 book may contain pictures we have never seen, so treat every result below as provisional until the whole book file arrives.

## Method

- I looked at every figure: the 19 Everand figures, the cover, and the 2024 cover photo. I marked 28 yes/no attributes by eye, then built each attribute's opposite ("NOT …").
- I searched every single attribute and every pair of attributes joined with AND (about 1,500 combinations).
- For each resulting picture set I applied **Trinity inside that set**:
  - exact BIP39 form only;
  - text inside the picture only;
  - R1, which drops a word that appears in more than one picture of the set, cover included;
  - million, minute and opinion are always out.
- The target is **12 interior + 2 cover = 14**.
- Scripts and results are in `attr/`: `attr.py`, `attr_results.json`, `exact14.json`, `cover_feat.py` and `cover_feat.json`.

## Attribute matrix (main columns)

Key: dualX = explicit duality, dual = any duality, FRtxt = French text inside, BIP = a BIP39 word inside, capt = caption below, src = source credit, 2024 = the picture is in the hunters' first-print image list (Jomak's Kindle dump: cover, star, scatter, énergie libre, yin-yang, money table, ECB, stamp, baguette, decision tree, identity).

| p | dualX | dual | FRtxt | BIP | chart | diag | table | photo | colour | capt | src | borrow | author | nums | money | energy | title | circle | 2024 | BIP inside |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cover | ● | ● | ● | ● |  |  |  |  | ● |  |  |  | ● |  | ● | ● | ● | ● | ● | énergie, monnaie, pierre |
| 5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ● |  |
| 17 |  | ● | ● | ● | ● |  |  |  |  | ● | ● | ● |  | ● | ● | ● | ● |  | ● | échelle, énergie |
| 22 | ● | ● |  |  |  | ● |  |  | ● |  |  |  | ● |  |  |  |  | ● |  |  |
| 24 | ● | ● | ● | ● |  | ● |  |  | ● |  |  |  | ● | ● |  |  |  | ● |  | mesure |
| 25 |  |  | ● |  | ● |  |  |  | ● | ● |  | ● |  | ● |  |  |  |  |  |  |
| 37 |  | ● | ● | ● |  | ● |  |  |  |  |  |  | ● |  |  | ● |  |  | ● | énergie, libre |
| 41 |  |  | ● | ● |  | ● |  |  | ● |  |  | ● |  |  |  |  |  |  |  | séquence |
| 50 |  | ● | ● | ● |  | ● |  |  |  |  |  |  | ● | ● |  |  |  |  |  | nombreux, outil |
| 67 |  |  |  |  |  |  |  | ● |  |  |  | ● |  |  |  |  |  |  |  |  |
| 74 | ● | ● |  |  |  | ● |  |  |  |  |  | ● |  |  |  |  |  | ● | ● |  |
| 95 |  | ● | ● | ● | ● |  |  |  | ● |  | ● | ● |  | ● | ● |  | ● |  |  | ampleur, mesure, source |
| 116 |  | ● | ● | ● |  |  | ● |  |  |  |  |  | ● |  | ● | ● |  |  | ● | source, énergie, fossile, travail, manuel, physique |
| 151 |  |  | ● | ● | ● |  |  |  |  |  |  |  |  | ● | ● |  | ● |  | ● | bilan |
| 154 |  | ● |  |  |  |  |  | ● |  | ● |  | ● |  | ● | ● |  |  |  | ● |  |
| 158 |  | ● | ● | ● | ● |  |  |  |  | ● | ● | ● |  | ● | ● |  | ● |  | ● | indice, baguette, travail, acheter, source |
| 165 |  | ● | ● | ● |  | ● |  |  |  |  |  |  | ● | ● |  |  |  |  | ● | pluie, soleil |
| 244 |  | ● | ● | ● |  | ● |  |  |  | ● |  |  | ● |  |  |  |  |  | ● | joindre, métier |
| 291 | ● | ● | ● | ● |  |  | ● |  |  |  |  |  | ● |  |  |  |  |  |  | automne, hiver, élève, silence, parole, recevoir, donner |

Other attributes I marked: years, arrows, grey/black-and-white, Part I / II / III, top of page, chapter title is a BIP39 word.

## Result 1: no single attribute selects exactly 8 pictures including the cover

All 10 distinct exactly-8 sets come from **pairs** of attributes.

| Interior + cover words | Pages | Attributes | Comment |
|---|---|---|---|
| **13+2** | cover, 17, 37, 116, 151, 158, 165, 244 | **French text AND 2024**, or **BIP39 inside AND 2024** | The most natural one. It is "the 8 first-print pictures with French text". The stamp (German text), yin-yang and star drop out by themselves. This is our known Trinity set: **13 survivors, one too many.** |
| 11+2 | cover, 5, 116, 151, 154, 158, 165, 244 | NOT Part I AND 2024 | Contains the star and the stamp. Unnatural. |
| 10+2 | cover, 5, 37, 74, 116, 154, 165, 244 | NOT chart AND 2024 | Unnatural. |
| 15–20 +2 | various sets that mix in p291 or 2025 figures | NOT Part II AND BIP39, author-drawn AND …, etc. | Too many words. These also break the first-print evidence. |

**No 8-picture set gives exactly 12+2.** The closest natural set gives 13+2. That is the same "13 survivors for 12 slots" problem we already had.

## Result 2: sets that give exactly 12+2 (any size)

| Pictures | Attributes | Words, in page order |
|---|---|---|
| **cover + 17, 37, 74, 116, 154, 158, 165, 244** (8 interior) | **any duality AND 2024** | échelle, libre, fossile, manuel, physique, indice, baguette, acheter, pluie, soleil, joindre, métier · cover: monnaie, pierre |
| cover + 5, 17, 37, 74, 151, 154, 158, 165, 244 | NOT table AND 2024 | brings back source and travail. Unnatural. |
| cover + 116, 291 / cover + 22, 37, 50, 244, 291 | author-drawn combinations | use p291 (end matter) or 2025 figures. Rejected. |

**The duality set is the best fit to the user's theory.** Duality applied to the first print removes only **p151 (ECB balance, one plain line)**, which is the least dual picture. That leaves exactly 12 interior words plus 2 on the cover.

- The count is 8 interior + cover = 9 images if the **stamp p154** counts as dual (old value against new value).
- If the stamp is judged **not dual** (it is a photo of an object), the set is exactly **7 interior + cover = 8 images → 12 + 2 = 14 words**. That is word for word what clue 1 says.
- Both readings give the same 12 words, because the yin-yang and the stamp add no BIP39 words.

## Result 3: features taken from the cover (the cover as the example)

Each feature of the cover was tested on all Everand pictures, and on the first-print (2024) pictures only.

| Cover feature | Interior pictures that share it (all / 2024 only) | Interior + cover words |
|---|---|---|
| Circle / disc shape | 22, 24, 74, 154 / 74, 154 | 1+3 / 0+3 |
| Split into two halves | 22, 24, 37, 74 / 37, 74 | 2+2 / 1+2 |
| Two-colour contrast | 22, 24, 74, 95, 158 / 74, 158 | 5+3 |
| Energy against money (the title's theme) | 17, 95, 116, 158 / 17, 116, 158 | 9+2 / 7+2 |
| Energy **or** money theme | **17, 37, 95, 116, 151, 154, 158 = exactly 7** / 6 in 2024 | **11+2** / 9+2 |
| A title word (énergie, monnaie, pierre) printed inside | 17, 37, 116 | 7+2 |
| Cover colours (yellow/gold or blue) | 22, 24, 41, 95 / none | 3+3 |
| Network lines from nodes (like the gold mesh) | 41, 165, 244 / 165, 244 | 5+3 |
| Dots pattern | 17, 22, 24, 41 / 17 | 3+2 |
| Star symbol (Konsensus logo) | 5 | 0+3 |
| Object in the centre | 74, 154, 244 | 2+3 |
| Dark against light (black-and-white contrast) | 37, 74, 158, 165 | 8+2 |
| **Any duality** (the cover itself is the duality example) | 13 / **8: 17, 37, 74, 116, 154, 158, 165, 244** | 22+2 / **12+2 ✔** |

- Only one feature selects exactly 7 interior pictures: **energy or money theme, across all Everand pictures**. It gives **11+2** (échelle, libre, ampleur, mesure, fossile, manuel, physique, bilan, indice, baguette, acheter). It needs p95, which is a 2025 figure, so it fails on the edition.
- Only one cover feature reaches **12+2**: **duality, inside the first print**. Cover-derived and duality-derived reasoning point to the same set.

## Engine test of the 12+2 duality set

- **Words 1–12:**
  - forward order: échelle libre fossile manuel physique indice baguette acheter pluie soleil joindre métier
  - reverse picture order: joindre métier pluie soleil indice baguette acheter fossile manuel physique libre échelle
- **Words 13–14:** monnaie/pierre, or énergie/monnaie, both orders.
- **Words 15–16:** utopie/vitrine, both orders.
- **Word 17:** accepter.
- **Words 18–19:** sommaire pick (7 words → 42 ordered pairs).
- **Words 20–21:** ch4 and ch11 openings (first sentences and first paragraph).
- **Words 22–24:** open always win.

**Result: 20 templates, 244,608 combinations, 0 hits** (Espior engine copy, nice 15, logged as `attr8_*` in `espior/searches.log`).

Note: forward order with bilan dropped was already covered by the overnight drop-one runs (`A_inorder_drop05_bilan`). This run adds the reverse order and the énergie/monnaie cover pair for this exact set.

## Ranking: how naturally the author could mean each set

1. **"The 8 pictures with French text"** (cover + 17, 37, 116, 151, 158, 165, 244). Very natural, and it matches a hunter's "8 images avec du texte". But it gives **13+2**, so one word must still be dropped.
2. **"The dual pictures"** (cover + 17, 37, 74, 116, 158, 165, 244, with or without the stamp). It fits the user's theme and the cover-as-example idea, and it is the **only natural set that gives exactly 12+2**. Its weaknesses:
   - it counts the wordless yin-yang as one of the 8 images;
   - it depends on judging p151 not dual (true by eye: one line) and the stamp not dual;
   - the engine test gave 0 hits on our Everand text.
3. Energy-or-money theme: 7 interior pictures, but it gives 11+2 and needs a 2025 figure. Unlikely.
4. All other exactly-8 sets mix in the star, the stamp, p291 or 2025 figures. Not natural.

## Honest bottom line

- No single attribute cleanly gives 8 pictures and 14 words.
- The theory **does** have one clean solution: **duality on the first print** (it drops p151 bilan). Read that way, "duality" is the reason the 13th word goes.
- It failed on the templates we can build today. The most likely reasons are the edition (our sommaire and chapter openings come from the Everand/revised text) or a different slot 20–21.
- When the whole 2024 book arrives:
  1. Rerun the attribute matrix to check for unseen pictures.
  2. Run Espior with `1-12` fixed to the duality 12 (forward and reverse).
