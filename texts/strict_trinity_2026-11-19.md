# Strict Trinity re-run (no double prints), full Everand picture pages

Written 19 Nov 2026, about 2:40 PM SGT (UTC+8). Analysis only: no seed/address tests, no hunt.py, no fastsolve, print7p not touched. Every picture count below was checked by eye on the Everand screenshots in `everand/pages/` (each file is one two-column screen, 2340×1080), with zoomed crops of the charts. OCR (`everand/text/pNNN.txt` and `trinity_full/occ.json`) was used for running text on those same pages, then checked against the screenshot.

Word list: `wordlists/french.txt`, 2048 words, accents kept. A token counts as the list word if it matches that spelling, case ignored. A missing accent on the same letters is flagged as typography (`Echelle` → `échelle`) and is counted in the main line; a different accented word is not (`vétusté` ≠ `vétuste`, and `mesuré` is not `mesure`). English `Animals` is not the French plural `animaux` and is not counted.

---

## 0. Rules used

Clue 10 (supporting): « Les mots million, minutes et opinions ne font pas partie de la solution car utilisés plusieurs fois dans les images ou au pluriel. »

**Strict Trinity, variant A** (pictures only):

- A word is kept only if it appears in exact list form (typography-tolerant) **exactly once** across the pictures under consideration, including two prints inside one picture.
- A word is dropped if it appears in the pictures in the plural, or only as a feminine form (`mondiale`, `future`).

**Variant B:** the same strict rule, but the count is of picture + running text + caption on the picture pages, taken together.

**Two ways to apply “across the images” for A**, because clue 10 says “dans les images du livre” (in the book’s pictures) while clue 1 asks for eight pictures:

- **A-global:** first apply the strict rule to *every* picture in the book, then see what a 7- or 8-picture choice can still hold. A clash on a picture you do not choose still kills the word.
- **A-subset:** apply the strict rule only inside the chosen 7 or 8 pictures. Leaving a clashing picture out can revive `mesure`, `travail` or `source`.

The earlier full-ebook report (`trinity_full_2026-11-19.md`) used A-global, and allowed within-picture repeats. This file uses the stricter “no double prints at all” reading the user asked for.

Source credits printed under a chart (`Source : The Shift Project`, `Source: FRED`, `Source: Statista.`) are counted as **inside the picture** in the main line, because they sit in the graphic block. An alternative is noted.

The front cover is one of the pictures. `monnaie` and `pierre` are the cover pair. `énergie` on the cover is repeated in later pictures, so it is never a cover word under these rules. The Everand p2 screen also shows the start of the sommaire beside the cover; those sommaire words are not picture words, and they are left out of variant B (in the print book they are a different page).

---

## 1. Every page with a picture

19 items in the Everand inventory (`everand/figures/figures.json`). The May 2024 paperback also has a wordless author photo on the back cover, which we do not have in this ebook set and which cannot add a BIP39 picture word.

| Everand page | What it is | BIP39 inside the picture (exact list form, typography-tolerant) | Same-page text (body + caption), exact list form only | Notes from the screenshot |
|---|---|---|---|---|
| **p2** | Front cover (left column of the screen) | **énergie** 1× (`L'ÉNERGIE`), **monnaie** 1× (`MONNAIE`), **pierre** 1× (`PIERRE`) | Right column is the start of the sommaire (not cover text): énergie, monnaie, économie, progrès, plus the title again | No printed word `sphère`. The half-sphere is only a graphic. `FACE`, `CACHÉE`, `NOIZAT`, `KONSENSUS`, `NETWORK` are not in the list. |
| **p5** | Tiny publisher star on the copyright page | none | Title again: énergie, monnaie | Not a real illustration. No text in the star. |
| **p17** | Scatter chart, “Echelle mondiale” | **échelle** 1× (printed `Echelle`, no accent), **énergie** 1× (`Consommation d'énergie`, accented), `mondiale` (feminine of mondial, not exact). Credit: **source** 1× | Body: énergie 7×, mesure 2×, monnaie 2×, richesse 2×, économie, chapitre, optique. Caption/credit: source | The chart title is clearly `Echelle` without an accent; the x-axis `énergie` has one. `Source : The Shift Project` sits just under the chart. |
| **p22** | Dot box, 10 blue molecules | none | système 3×, caisson 3×, étanche 2×, laisser, prédire | Confirmed wordless. |
| **p24** | (a) molecule box, no text; (b) 1-4-6-4-1 stacks with a callout | **mesure** 1×, in the callout « Toutes les combinaisons dans la même colonne conduisent à la même mesure de pression. » | nature, théorie, caisson | The left-hand box has no words. Only the callout carries a list word. |
| **p25** | Red bell curve | none inside (`Probabilité`, `Nombre de particules` are not in the list) | Caption contains **mesure** once, inside the phrase « au fur et à mesure ». Body has système, grand, observer, durable, stable, etc. | `mesure` here is caption, not picture. |
| **p37** | Grey energy-form bar, brace « ÉNERGIE LIBRE » | **énergie** 6× (five labels printed `Energie` without accent, plus accented `ÉNERGIE` under the brace), **libre** 1× | Body, including the section heading « Énergie libre » and the paragraph that follows: énergie many times, **libre** several times, plus article, essence, hélium, mystère, médecin, tangible, école, chaleur, esprit, … | The five labels really are unaccented; the brace label is accented. The heading above the bar is body text, not part of the figure. |
| **p41** | Tree of life | **séquence** 1×, in the tiny legend « Changement de séquence ». English `Animals` is not counted | Body: énergie several times, and other running-text words | `l'origine`, `Bactéries`, and the taxonomic names are not in the list. Legend confirmed by zooming the lower left of the tree. |
| **p50** | Tools / states diagram | **outils** 2× (plural), **outil** 1× (« Chaque outil peut être soit : »), **nombreux** 1× (« Trop nombreux pour être énumérés ! ») | Body already uses outils and outil in the paragraph above the figure, plus système, mesure, recevoir, énergie, éléphant, évidence, magasin, … | `Marteau`, `Scie`, `états`, `Complexité` are not in the list. |
| **p67** | Photo of Rudolf Clausius | none | Body includes physique, vitesse, adulte, bonheur, système, mesure, … | No caption on the photo. The sentences above and below are running text. |
| **p74** | Yin-yang symbol | none | Body includes physique, vitesse, observer, énergie, … | Confirmed wordless. |
| **p95** | River / FRED devaluation chart, 2000–2025 | **ampleur** 1× (« L'ampleur réelle de la dévaluation du dollar »), **mesure** 1× (« La mesure « officielle » des variations de prix »). Credit: **source** 1× (`Source: FRED`) | Body (left column + under the chart): monnaie, acheter (in « d'acheter »), usage, achat, acquérir, actif, … | Chart year axis runs to **2025** (revised ebook). Callout text confirmed by zooming the two boxes. |
| **p116** | Four-money table | **source** 1× (header `Source d'énergie`), **énergie** 5× (accented header + four cells printed `Energie`), **fossile** 1×, **travail** 1×, **manuel** 1×, **physique** 1×, `future` 2× (feminine of futur, not exact) | Body starts with « Les maîtres du temps »: énergie, vision, futur, argent, monnaie, millions (plural), système, … | Header `énergie` has the accent; the four `Energie` cells do not. `Actions`, `Entreprise`, `Emprunteur`, `Mathématique`, `Juridique` are not in the list. |
| **p151** | ECB balance-sheet chart, 2006–2023 | **bilan** 2× (title « Évolution du **bilan** de la BCE » + sideways axis « **Bilan**, en millions d'euros »), **millions** 1× (plural, the clue-10 marker) | Left column is the start of ch. 15, and includes **acheter** in the opening definition. Under the chart: actif, nombreux, monnaie, … | Both `bilan` prints are inside the chart. Confirmed by zooming the title and the y-axis. |
| **p154** | Weimar stamp photo | none in French (stamp reads German `Millionen`) | Caption: **millions** (plural). Body: bilan, énergie, monnaie, acquérir, progrès, … | The clue-10 word `million` is in the caption, not in the stamp. |
| **p158** | Baguette-index chart, 1970–2021 | **indice** 1× (title only), **baguette** 3× (title, subtitle « une baguette », label « une baguette »), **travail** 2× (subtitle + label), **acheter** 2× (subtitle « pour en acheter une » + label « pour acheter »), **minutes** 1× (plural, the clue-10 marker, « en minutes* »). Credit: **source** 1× (`Source: Statista.`) | Left column is only the ch. 16 definition (chose, …). Caption under the chart, which runs on to the next screen: « L'**indice** **baguette** représente le temps de **travail** nécessaire pour **acheter** » | All three baguette prints, both acheter prints, and both travail prints are inside the chart, not in the caption. The second `indice` is in the caption, outside the picture. |
| **p165** | Decision tree | **pluie** 1×, **soleil** 1×. Header words (`Evènement`, `Probabilités`, `Réalisation`, `Décisions`, `Conséquences`, `Temps`, `parapluie`) are not in the list | Body under the tree uses **fossile** once and **bilan** many times (« bilan carbone »), plus énergie, travail, amateur, … | `Pluie` and `Soleil` each appear once, clearly. |
| **p244** | Identity web | **Achats** (plural of achat), **Opinions** (plural of opinion, the clue-10 marker), **passions** (plural of passion), **joindre** 1× (« où me joindre »), **métier** 1× (« Quel est mon métier ») | Caption: « Qu'est-ce qui définit notre identité ? » (identité is not in the list). Body, including ch. 28 opening: **animal** 1×, science, énergie, prédire, image, source, futur, … | `travaille` is a verb, not `travail`. No other exact list word is in the web. |
| **p291** | YIN / YANG table in the end matter | **automne**, **hiver**, **élève**, **silence**, **parole**, **recevoir**, **donner** (1× each); **Nobles** (plural of noble). Every other cell (`Terres`, `Ciel`, `Été`, `Nuit`, `Jour`, `Stock`, `Ministre`, `Père`, `Fils`, `Maître`, `Pair`, …) was checked and is **not** in the French list | Text around the table: soleil, chaleur, analyse, aspect, usage, mutuel, symbole, atome, physique 2×, théorie 2×, langage | This is a typographic table, not a drawn illustration. Hunters disagree on whether it counts as one of the “images”. It is listed here so the effect of including it is visible. |

The three clue-10 exclusion pictures are therefore:

- **million(s):** p151 (inside, plural) and p154 (caption, plural; stamp is German).
- **minutes:** p158 (inside, plural).
- **opinions:** p244 (inside, plural).

No screenshot disagreed with the earlier figure inventory on a missed or extra exact list word, once `sphère` (never printed), English `Animals`, and the p158 “sentence continues…” comment were set aside. The only typography flags are the unaccented `Echelle` / `Energie` already noted.

---

## 2. Variant A — pictures only, no double prints

### 2a. A-global (strict rule on every picture in the book)

Cover pair, kept: **monnaie**, **pierre**.

Non-cover survivors, in page order, **20 words**:

`échelle` (p17), `libre` (p37), `séquence` (p41), `nombreux` (p50), `ampleur` (p95), `fossile` `manuel` `physique` (p116), `indice` (p158), `pluie` `soleil` (p165), `joindre` `métier` (p244), `automne` `hiver` `élève` `silence` `parole` `recevoir` `donner` (p291).

Dropped, with the reason and the exact prints:

| Word | Count | Why dropped |
|---|---|---|
| énergie | 13 singular | Repeated: cover 1, p17 1, p37 6, p116 5 |
| source | 4 singular | p17 credit, p95 credit, p116 table header, p158 credit |
| mesure | 2 singular | p24 callout and p95 callout |
| travail | 3 singular | p116 1 and p158 2 |
| bilan | 2 singular | Both inside the p151 chart (title + axis) |
| baguette | 3 singular | All three inside the p158 chart |
| acheter | 2 singular | Both inside the p158 chart |
| outil | 1 singular + 2 plural | Plural `outils` already kills it |
| million, minute, opinion, achat, passion, noble | plural only | Includes the three clue-10 markers |
| mondial, futur | feminine only | `mondiale`, `future` |

If the three `Source :` credits are treated as captions rather than picture text, `source` is left with a single inside print (the p116 header) and would join the survivors (**21** non-cover words). That is the only word whose fate depends on this choice.

If unaccented typography is refused (`Echelle` ≠ `échelle`), `échelle` falls out and the non-cover list is **19**. `énergie` is still a repeat, because p17’s x-axis and p37’s brace are accented.

### 2b. Compared with the previous 13 survivors

The old 13, from the lenient reading (within-picture repeats allowed, and only the seven Trinity interior pictures):  
`échelle, libre, fossile, manuel, physique, bilan, indice, baguette, acheter, pluie, soleil, joindre, métier`.

Under strict A-global:

- **Lost from those 13:** `bilan`, `baguette`, `acheter` (all double-printed inside one picture).
- **Still standing from those 13:** the other 10: `échelle, libre, fossile, manuel, physique, indice, pluie, soleil, joindre, métier`.
- **New, from pictures that were not in the Trinity seven:** `séquence` (p41), `nombreux` (p50), `ampleur` (p95), and the seven p291 table words.

So the classic seven interior pictures (p17, p37, p116, p151, p158, p165, p244), plus the cover, give **10 non-cover words + monnaie/pierre**. That is 12 phrase slots filled if you only needed 12 from the pictures including the cover, but clue 1 wants **14** picture words (12 interior + 2 cover). The classic set does **not** give 12 interior words under the strict rule. The earlier report already flagged this: the strict reading left that set on 10.

### 2c. Can any 7- or 8-picture choice give exactly 12 non-cover survivors?

**Under A-global (the stricter, “all images of the book” reading):**

The 13 non-cover, non-p291 survivors are spread across nine pictures: p17, p37, p41, p50, p95, p116 (three words), p158, p165 (two), p244 (two). A 7-picture choice can take at most p116 + p165 + p244 + four one-word pictures = **11**. So:

- **7 interior pictures, no p291 table: 12 is impossible.** Maximum is 11. This agrees with the earlier “strict variant is impossible” result for a 7-picture set.
- **8 interior pictures, no p291 table: 12 is possible.** Take those nine pictures and drop any one of the one-word pages. One clean set is:

  p17, p37, p41, p50, p116, p158, p165, p244  
  → `échelle, libre, séquence, nombreux, fossile, manuel, physique, indice, pluie, soleil, joindre, métier` (12).

  Substituting p95 (`ampleur`) for p41 or p50 also works. The launch-edition set that hunters name (p17, p37, p116, p151, p154, p158, p165, p244) still has only **10**, because p151 and p154 add nothing once double prints and plurals are out, and p41 / p50 / p95 are the later-edition pictures.
- **With the p291 table:** 12 is easy, because that table alone adds seven clean words. A 7-picture choice can be p291 plus any pictures that add exactly five more of the global survivors (for example p116 + p165 + two one-word pages, padded or not). This only counts if the glossary table is accepted as one of the “images”.

**Under A-subset (rule applied only inside the chosen pictures):**

12 becomes possible on 7 pictures even without p291, because leaving out a clashing page can revive `mesure`, `travail` or `source`. There are **22** such 7-picture sets that use no wordless padding and no p291. They are listed here in full:

| 7 pictures | 12 words |
|---|---|
| p17, p24, p37, p41, p116, p165, p244 | échelle, mesure, libre, séquence, fossile, manuel, physique, travail, pluie, soleil, joindre, métier |
| p17, p24, p37, p50, p116, p165, p244 | échelle, mesure, libre, nombreux, fossile, manuel, physique, travail, pluie, soleil, joindre, métier |
| p17, p24, p41, p50, p116, p165, p244 | échelle, mesure, séquence, nombreux, fossile, manuel, physique, travail, pluie, soleil, joindre, métier |
| p17, p37, p41, p50, p95, p116, p165 | échelle, libre, séquence, nombreux, ampleur, mesure, fossile, manuel, physique, travail, pluie, soleil |
| p17, p37, p41, p50, p95, p116, p244 | échelle, libre, séquence, nombreux, ampleur, mesure, fossile, manuel, physique, travail, joindre, métier |
| p17, p37, p41, p50, p116, p165, p244 | échelle, libre, séquence, nombreux, fossile, manuel, physique, travail, pluie, soleil, joindre, métier |
| p17, p37, p95, p116, p151, p165, p244 | échelle, libre, ampleur, mesure, fossile, manuel, physique, travail, pluie, soleil, joindre, métier |
| **p17, p37, p95, p116, p158, p165, p244** | **échelle, libre, ampleur, mesure, fossile, manuel, physique, indice, pluie, soleil, joindre, métier** |
| p17, p41, p95, p116, p151, p165, p244 | échelle, séquence, ampleur, mesure, fossile, manuel, physique, travail, pluie, soleil, joindre, métier |
| p17, p41, p95, p116, p158, p165, p244 | échelle, séquence, ampleur, mesure, fossile, manuel, physique, indice, pluie, soleil, joindre, métier |
| p17, p50, p95, p116, p151, p165, p244 | échelle, nombreux, ampleur, mesure, fossile, manuel, physique, travail, pluie, soleil, joindre, métier |
| p17, p50, p95, p116, p158, p165, p244 | échelle, nombreux, ampleur, mesure, fossile, manuel, physique, indice, pluie, soleil, joindre, métier |
| p24, p37, p41, p116, p151, p165, p244 | mesure, libre, séquence, fossile, manuel, physique, source, travail, pluie, soleil, joindre, métier |
| p24, p37, p50, p116, p151, p165, p244 | mesure, libre, nombreux, fossile, manuel, physique, source, travail, pluie, soleil, joindre, métier |
| p24, p41, p50, p116, p151, p165, p244 | mesure, séquence, nombreux, fossile, manuel, physique, source, travail, pluie, soleil, joindre, métier |
| p37, p41, p50, p116, p151, p165, p244 | libre, séquence, nombreux, fossile, manuel, physique, source, travail, pluie, soleil, joindre, métier |
| p37, p41, p95, p116, p151, p165, p244 | libre, séquence, ampleur, mesure, fossile, manuel, physique, travail, pluie, soleil, joindre, métier |
| p37, p41, p95, p116, p158, p165, p244 | libre, séquence, ampleur, mesure, fossile, manuel, physique, indice, pluie, soleil, joindre, métier |
| p37, p50, p95, p116, p151, p165, p244 | libre, nombreux, ampleur, mesure, fossile, manuel, physique, travail, pluie, soleil, joindre, métier |
| p37, p50, p95, p116, p158, p165, p244 | libre, nombreux, ampleur, mesure, fossile, manuel, physique, indice, pluie, soleil, joindre, métier |
| p41, p50, p95, p116, p151, p165, p244 | séquence, nombreux, ampleur, mesure, fossile, manuel, physique, travail, pluie, soleil, joindre, métier |
| p41, p50, p95, p116, p158, p165, p244 | séquence, nombreux, ampleur, mesure, fossile, manuel, physique, indice, pluie, soleil, joindre, métier |

The set in bold is the closest to the classic seven: it keeps the baguette chart (for `indice` only), drops the ECB chart (which had nothing left once `bilan` was doubled), and brings in the River chart for `ampleur` and `mesure`. It uses one picture (p95) that hunters treat as a later-edition addition, and whose axis runs to 2025.

Every one of these 22 sets uses at least one of p24, p41, p50, p95 — the later-edition pictures. **No 7-picture choice made only from the launch-edition pictures reaches 12 under either reading of the strict rule.**

If wordless pages (p5, p22, p25, p67, p74, p154) are allowed as padding, the raw combination counts are large (2,277 seven-picture subsets and 3,140 eight-picture subsets hit 12), but most of those are the cores above plus empty pages, or they lean on p291’s seven words. Those raw counts should not be read as 2,277 distinct word lists.

---

## 3. Variant B — picture + same-page text, same strict rule

The corpus is every exact list-form singular on a picture page: inside the figure, the source credit, the caption, and the running text on that same Everand screen. The p2 sommaire is excluded, as noted above. The rule is then applied to this combined corpus (A-global style: all picture pages together).

**This does not give 12 words. It gives 88.** Adding the running text pulls in dozens of words that happen to appear once on these pages, and it also kills several picture survivors that are reused in the prose.

Picture words that **die in B** because they also appear in the text of a picture page:

| Word | What happens |
|---|---|
| monnaie | Many times in body, and on the cover |
| énergie | Many times in body and in pictures |
| libre | The p37 section heading and paragraph repeat it |
| fossile | Once in the p165 body, « stock d'énergie (fossile) » |
| physique | In the body of p37, p67, p74 and p291 |
| indice | The p158 caption repeats it, so picture + caption = 2 |
| baguette, acheter, travail, bilan | Already doubled in the pictures, and the caption or body repeats them again |
| soleil | Once in the p291 body, « le soleil » |
| nombreux | Once in the p151 body, « de nombreux cas » |
| recevoir | In the p50 body |

Picture-origin words that **still survive in B** (14, including the cover name `pierre`):  
`pierre`, `échelle`, `séquence`, `ampleur`, `manuel`, `pluie`, `joindre`, `métier`, and from p291: `automne`, `hiver`, `élève`, `silence`, `parole`, `donner`.  
(`recevoir` falls out; `libre`, `fossile`, `physique`, `indice`, `soleil`, `nombreux` fall out.)

New words that appear only in the running text, once across all picture pages (75 of the 88). These are ordinary prose words, not picture clues. A sample: `chapitre, optique, économie, laisser, durable, essence, hélium, mystère, école, capter, éléphant, évidence, adulte, bonheur, flèche, vision, argent, progrès, amateur, science, animal, image, rivière, analyse, aspect, mutuel`.

Restricted to the classic seven picture pages only, variant B still gives **52** non-cover words, not 12. So “include the text on the picture pages, then apply no-double-prints” does not cut the pool down to 12. It opens it.

---

## 4. Verdict

- The picture inventory is complete for the ebook. The million / minutes / opinions pictures are p151+p154, p158, and p244, and the exclusion words are plural there, as clue 10 says.
- Under the strict “no double prints anywhere” reading, the classic 13 loses `bilan`, `baguette` and `acheter`, and the classic seven interior pictures are left with **10** words. That set cannot give 12.
- **12 non-cover survivors is reachable**, but only by changing the picture set, and only in these cases:
  - **A-global, 8 pictures, no p291:** yes, by adding two of {p41, p50, p95} and dropping the ECB chart (and not using the wordless pages as if they added words). One set is p17, p37, p41, p50, p116, p158, p165, p244.
  - **A-global, 7 pictures, no p291:** no. Maximum is 11.
  - **A-subset, 7 pictures, no p291:** yes, 22 unpadded sets, all of them using at least one later-edition picture. The nearest to the classic seven is p17, p37, p95, p116, p158, p165, p244.
  - **With the p291 table treated as a picture:** yes, easily, on 7 or 8 pictures.
  - **Launch-edition pictures only:** no, under either reading. Those pictures max out at 10 once double prints are out.
- **Variant B does not help.** It produces 88 (or 52 on the classic pages), not 12, and it knocks out several of the remaining picture words.

Nothing in this file is a phrase to test. The open choice for the next hand step is which reading of “dans les images” to keep (all book pictures, or only the eight), and whether p41 / p50 / p95 or the p291 table are allowed into the eight.
