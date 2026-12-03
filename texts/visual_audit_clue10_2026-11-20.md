# Visual audit: clue 10 picture words (Alice), 20 Nov 2026, about 1:45 PM SGT (UTC+8)

This is analysis only. No seeds or addresses were derived, nothing was brute-forced, and no phrase was written anywhere.

**Method.** I looked at all 140 Everand screens by eye: 18 contact sheets first, then a full-resolution, upscaled crop of every picture, including rotated axis labels. Each printed token was then checked against `audit/conv/fr_official.txt`, with case ignored and a missing accent on a capital tolerated.

**Other sources.**
- I looked at all 40 `att_preview/img*` photos, which are a second, independent capture of the same pictures (IMG01–17) plus the cover, the sommaire and the back cover (IMG38).
- I also checked `sample/p001–p020`, `cover.png`, `recon_media/*` (cover photos only) and the `xbook/contact.png` sheet.
- **xbook:** no picture appears there that isn't already in Everand. The coloured "dot" pages at its end are just the notes pages.

Screenshots win over the earlier inventories wherever they disagree.

## 1. Every picture, in reading order (inside the picture only)

Notation: `w×n` is an exact list word printed n times. `pl:` marks a plural, `fem:` a feminine, and `(cred)` a credit line set inside the graphic block.

| Page | Picture | List words INSIDE, in reading order | Outside the picture (caption or body), notes |
|---|---|---|---|
| p2 | Front cover | énergie×1 (`L'ÉNERGIE`), monnaie×1, pierre×1 (`PIERRE NOIZAT`) | `FACE CACHÉE`, `KONSENSUS NETWORK` are not list words |
| back cover (IMG38, print only) | Blurb + author photo (the photo has no words) | Text, in order: public, énergie, énergie, public, énergie, monnaie, énergie, **pierre** (« Pierre Noizat »), passion, science, énergie, énergie, théorie, économie. Totals: public×**2**, énergie×6, monnaie×1, pierre×1, passion×1, science×1, théorie×1, économie×1. Plurals: physiques, méconnus, sociaux, exemples | This is running text, not inside a picture |
| p5 | Publisher star | none | |
| p17 | Scatter chart | échelle×1 (`Echelle`, no accent) → fem: `mondiale` → y-axis « PIB constant par habitant, en milliards de dollars » has no list word → énergie×1 (x-axis) → source×1 (cred « Source : The Shift Project ») | |
| p22 | Molecule box | none | |
| p24 | Dice stacks + callout | mesure×1 (« …la même mesure de pression. ») | |
| p25 | Bell curve | none (`Probabilité`, `Nombre de particules`) | A small caption is set in the chart's own font directly under the axis: « …au fur et à **mesure**… ». Earlier files treat it as a caption. If it counts as inside, mesure is printed in p24, p25 and p95 |
| p37 | Energy-form bar | énergie×6 (5 `Energie` labels + `ÉNERGIE` under the brace), then libre×1 | The heading « Énergie libre » above the bar is body text |
| p41 | Tree of life | séquence×1 (legend « ARNr Changement de séquence ») | 2nd legend line « Ordre de ramification non résolu » has no list word. `Animals` is English, not French |
| p50 | Tools diagram | pl: outils×2 (two box titles), nombreux×1 (« Trop nombreux… »), outil×1 (« Chaque outil peut être… ») | `sorti/sortie/sortent` are not `sortir`; `États` is not a list word |
| p67 | Clausius photo | none | |
| p74 | Yin-yang | none | |
| p95 | FRED/River chart (axis to 2025) | ampleur×1 → mesure×1 → source×1 (cred) | |
| p116 | Four-money table (row by row) | source×1 (header) → énergie (header) → énergie (Bitcoin row) → fossile, travail, manuel (`Fossile + travail manuel`) → énergie → physique → énergie, fem: future → énergie, fem: future. Totals: énergie×5, source×1, fossile×1, travail×1, manuel×1, physique×1, fem: future×2 | Body has millions (plural), not inside |
| p151 | ECB balance-sheet chart | bilan×1 (title « Évolution du bilan de la BCE ») → bilan×1 + pl: millions×1 (y-axis « Bilan, en millions d'euros ») | Total: bilan×2 |
| p154 | Weimar stamp | **no French**. The stamp reads German `Deutsches Reich / 2 Millionen / MARK` | **Caption**, italic beside the stamp: « …modifiée en 2 **millions** de marks… ». The French `millions` is in the CAPTION, not in the picture |
| p158 | Baguette-index chart | indice×1 → baguette (title) → baguette (subtitle) → travail → acheter (« pour en acheter une ») → travail (label) → acheter (« pour acheter ») → baguette (« une baguette, ») → pl: minutes×1 → source×1 (cred). Totals: indice×1, baguette×3, travail×2, acheter×2, minutes×1 | The caption below repeats indice, baguette, travail, acheter. `Temps`×2 and `premier` are not list words |
| p165 | Decision tree | pluie×1 → soleil×1 | The header words and `parapluie` are not list words |
| p244 | Identity web | Left column, top to bottom: … pl: Achats. Right column: pl: Opinions, pl: passions, joindre×1 (« Comment et où me joindre »), métier×1 (« Quel est mon métier… »). joindre comes before métier in either reading order | `travaille` is a verb, not `travail` |
| p291 | YIN/YANG table (typographic) | Row by row: automne, hiver, pl: Nobles, élève, silence, parole, recevoir, donner (×1 each) | Column by column: automne hiver élève silence recevoir \| parole donner. The table ends at Recevoir/Donner; the right column carries on as text |

## 2. The three excluded words (clue 10)

| Word | Where, exactly | Inside / caption | Plural? | Repeated inside one picture? | Repeated across pictures? |
|---|---|---|---|---|---|
| million | p151 y-axis `millions` (×1) | inside | yes | **no** (the title says « bilan », not millions) | Only if p154 counts. There the French `millions` is in the **caption**, and the stamp itself has the **German** `Millionen` |
| minutes | p158 label « en minutes* » (×1) | inside | yes | no | no |
| opinions | p244 `Opinions` (×1) | inside | yes | no | no |

**What this shows:**
- **All three are plural-only (c).** That property alone excludes every one of them.
- **None is repeated inside one picture (b).** There is no example of (b) at all.
- **Only million can be "several times in the pictures" (a).** It needs p151 plus p154, by the caption or the German stamp word. « plusieurs fois dans les images » therefore fits only a **cross-picture** repeat by million.

**Consistency with the three rules:**
- **LOOSE:** fully consistent. Million is cross-picture and plural; minutes and opinions are plural.
- **STRICT:** consistent, but its extra within-picture ban has no witness among the three words.
- **USER:** logically consistent, because plural alone kills all three. But under USER, the author's « plusieurs fois dans les images » clause matches none of his own example words, since cross-picture repeats are allowed and within-picture repeats don't occur among the three. So the author's words lean toward LOOSE, not USER, without excluding USER.

## 3. Applying the properties to every picture word

Word-level facts used below (exact list form):
- **Cross-picture:** énergie (cover, p17, p37, p116), source (p17, p95, p116, p158), mesure (p24, p95), travail (p116, p158).
- **Within one picture:** énergie (p37 ×6, p116 ×5), bilan (p151 ×2), baguette (p158 ×3), acheter (p158 ×2), travail (p158 ×2).
- **Plural only:** million, minute, opinion, achat, passion, noble.
- **Mixed:** outil (p50 has plural ×2 and singular ×1).
- **Feminine only:** mondial, futur.

Reserved words, never counted toward 1–12: énergie, physique (slots 20–21), monnaie, pierre (slots 13–14, cover).

### LOOSE (drop cross-picture repeats and plural-only; keep within-picture repeats)
All pictures, in page order: [cover: monnaie, pierre reserved] **échelle** (p17), **libre** (p37), **séquence** (p41), **nombreux**, (outil?) (p50), **ampleur** (p95), **fossile, manuel**, [physique reserved] (p116), **bilan** (p151), **indice, baguette, acheter** (p158), **pluie, soleil** (p165), **joindre, métier** (p244), **automne, hiver, élève, silence, parole, recevoir, donner** (p291).
- That is **22 non-reserved words** (23 with outil). outil survives only if "plural-only" is read literally; any plural print kills it.
- **Classic seven: exactly 12**, which is our current 12. It is the same whether repeats are counted over all pictures or only within the seven.

### STRICT (LOOSE, plus drop within-picture repeats)
In page order: échelle, libre, séquence, nombreux, ampleur, fossile, manuel, [physique], indice, pluie, soleil, joindre, métier, + 7 p291 words.
- That is **19 non-reserved words**.
- **Classic seven: 9** (échelle, libre, fossile, manuel, indice, pluie, soleil, joindre, métier). Bilan, baguette and acheter are lost.

### USER rule (a cross-picture repeat is allowed and kept at its first appearance; drop a word printed more than once in any single picture, and drop plural-only)
All pictures, in page order: [cover: monnaie, pierre reserved; énergie out for its p37/p116 repeats] **échelle, source** (p17), **mesure** (p24), **libre** (p37), **séquence** (p41), **nombreux** (p50), **ampleur** (p95; its mesure and source are already taken), **fossile, manuel**, [physique] (p116), **indice** (p158), **pluie, soleil** (p165), **joindre, métier** (p244), + 7 p291 words.
- That is **21 non-reserved words**.
- **Dropped:** travail (×2 on p158), bilan, baguette, acheter, outil, énergie.
- **Classic seven: 10**: échelle, source, libre, fossile, manuel, indice, pluie, soleil, joindre, métier. p151 contributes nothing.

USER counts for other sets (each extra picture adds this to the classic seven's 10):
- **+1 each:** p24 (mesure), p41 (séquence), p50 (nombreux).
- **+2:** p95 (ampleur, mesure). mesure counts only once even when p24 is also in the set.
- **+7:** p291.
- **+0:** p151.

**Picture sets that give exactly 12 non-reserved words under USER:**
- **p17, p37, p95, p116, p158, p165, p244** (p95 replaces p151): échelle, source, libre, ampleur, mesure, fossile, manuel, indice, pluie, soleil, joindre, métier. **Caveat:** p95's axis runs to 2025, so it is likely in the later edition only.
- **Classic seven + p24 + p41** (8 pictures): échelle, source, mesure, libre, séquence, fossile, manuel, indice, pluie, soleil, joindre, métier. p24 + p50 and p41 + p50 work the same way. Dropping p151 gives the same words.

Sensitivities for USER:
1. **If credits count as captions,** source exists only once, in the p116 header. The classic seven still give 10, but in a different order: … libre, source, fossile, manuel …
2. **If a within-picture repeat kills only that picture's occurrence, not the whole word,** travail survives at p116 and énergie at the cover. Classic seven: échelle, source, libre, fossile, travail, manuel, indice, pluie, soleil, joindre, métier = **11**, or **12 with physique**, which clashes with the 20–21 lock. énergie would become a third cover word.

## 4. Our current 12, checked by eye

| Word | Picture | Count inside | Shares a property with million / minutes / opinions? |
|---|---|---|---|
| échelle | p17 | 1 (`Echelle`, no accent) | no (only the typography flag) |
| libre | p37 | 1 | no |
| fossile | p116 | 1 | no |
| manuel | p116 | 1 | no |
| bilan | p151 | **2** (title + y-axis) | within-picture repeat (b), a property none of the three has |
| indice | p158 | 1 | no |
| baguette | p158 | **3** | within-picture repeat (b) |
| acheter | p158 | **2** | within-picture repeat (b) |
| pluie | p165 | 1 | no |
| soleil | p165 | 1 | no |
| joindre | p244 | 1 | no |
| métier | p244 | 1 | no |

All 12 are really printed in those pictures. **None of the 12 is plural (c) or repeated across pictures (a)**, so none shares a property the author's three words actually show. Bilan, baguette and acheter have property (b) only, which the author never demonstrated.

## 5. Corrections and additions to the earlier inventories

1. **Back cover: public ×2**, not once (« préoccupations du public », « débat public »). `tight_trinity` already has this right; the chat summary was wrong. Under the whole-wrap reading of "couverture", **monnaie and pierre are each printed twice** (front + back), and énergie 7 times.
2. **p154:** the French `millions` is caption text, not inside the stamp. The stamp itself says German `Millionen`. So million's "several pictures" depends on counting the caption or the German word.
3. **p17 y-axis** (« PIB constant par habitant, en milliards de dollars »): read now; no list word. **p41's second legend line:** no list word.
4. **p25:** the « au fur et à mesure » line is set in the chart's font right under the axis. It is borderline inside the picture; the earlier files called it a caption.
5. **outil (p50):** the TSV lists only `p50:1` under picture words, but the picture also prints plural `outils` ×2. It is a mixed plural/singular word, with 3 prints of the lemma in one picture.
6. **No picture is missing.** Everand's 19 items match the independent att_preview capture (IMG01–17 + cover + back cover), and xbook adds nothing new.

---

## 6. Hard constraint: exactly 12 words from exactly 7 interior pictures (USER rule)

I enumerated all C(18,7) = 31,824 subsets of the 18 interior picture pages with `/workspace/va/enum2.py` (the inventory is in `/workspace/va/enumx.py`). The pages are p5, p17, p22, p24, p25, p37, p41, p50, p67, p74, p95, p116, p151, p154, p158, p165, p244, p291. Énergie, physique, monnaie and pierre are excluded.

I also required that **every one of the 7 pictures gives at least one surviving word**. Without that filter there are 2,343 hits, and nearly all of them are padded with wordless pages (p5, p22, p25, p67, p74), with p151 or p154 (which give nothing under USER), or with p291 (7 words alone). Those padded sets really draw the 12 words from fewer than 7 pictures.

Pages that give nothing under USER:
- **Wordless:** p5, p22, p25, p67, p74.
- **No surviving word inside:** p151 (bilan ×2, millions plural) and p154 (German stamp only).

**p291 can never qualify.** Its 7 words plus at least one each from 6 other pictures is 13 or more.

**Edition flags:** the launch-edition pictures are p17, p37, p116, p151, p154, p158, p165 and p244. Later-edition additions: p22, p24, p25, p41, p50, p67, p95, with p95's axis running to 2025. p291 is uncertain and is a text table.

### Plain answer
- **The classic seven (p17 p37 p116 p151 p158 p165 p244) give 10 under strict USER**: échelle, source, libre, fossile, manuel, indice, pluie, soleil, joindre, métier.
- **No 7-picture set made only of launch-edition pages reaches 12.** The maximum is 10.
- **Every qualifying set uses at least one later-edition page.**

Two scopes were tested for the within-picture kill:
- **GLOBAL:** a word printed twice in any picture of the book is dead, so travail is always dead.
- **SUBSET:** only the 7 chosen pictures count, so travail survives at p116 when p158 is not chosen.

### GLOBAL scope (10 qualifying sets; every one needs p95)
| # | Pictures | 12 words, in page and within-picture order |
|---|---|---|
| G1 | p17 p37 **p95** p116 p158 p165 p244 | échelle source libre ampleur mesure fossile manuel indice pluie soleil joindre métier |
| G2 | p17 p37 **p41 p95** p116 p165 p244 | échelle source libre séquence ampleur mesure fossile manuel pluie soleil joindre métier |
| G3 | p17 p37 **p50 p95** p116 p165 p244 | échelle source libre nombreux ampleur mesure fossile manuel pluie soleil joindre métier |
| G4 | p17 **p41 p95** p116 p158 p165 p244 | échelle source séquence ampleur mesure fossile manuel indice pluie soleil joindre métier |
| G5 | p17 **p50 p95** p116 p158 p165 p244 | échelle source nombreux ampleur mesure fossile manuel indice pluie soleil joindre métier |
| G6 | p17 **p41 p50 p95** p116 p165 p244 | échelle source séquence nombreux ampleur mesure fossile manuel pluie soleil joindre métier |
| G7 | p37 **p41 p95** p116 p158 p165 p244 | libre séquence ampleur mesure source fossile manuel indice pluie soleil joindre métier |
| G8 | p37 **p50 p95** p116 p158 p165 p244 | libre nombreux ampleur mesure source fossile manuel indice pluie soleil joindre métier |
| G9 | p37 **p41 p50 p95** p116 p165 p244 | libre séquence nombreux ampleur mesure source fossile manuel pluie soleil joindre métier |
| G10 | **p41 p50 p95** p116 p158 p165 p244 | séquence nombreux ampleur mesure source fossile manuel indice pluie soleil joindre métier |

### SUBSET scope (19 sets)

This is 6 of the GLOBAL sets (G1, G4, G5, G7, G8, G10) plus 13 sets where travail survives because p158 is left out. G2, G3, G6 and G9 drop out under SUBSET, because travail revives and pushes them to 13 words.
| # | Pictures | 12 words |
|---|---|---|
| S1 | p17 **p24** p37 **p41** p116 p165 p244 | échelle source mesure libre séquence fossile travail manuel pluie soleil joindre métier |
| S2 | p17 **p24** p37 **p50** p116 p165 p244 | échelle source mesure libre nombreux fossile travail manuel pluie soleil joindre métier |
| S3 | p17 **p24** p37 **p95** p116 p165 p244 | échelle source mesure libre ampleur fossile travail manuel pluie soleil joindre métier |
| S4 | p17 **p24 p41 p50** p116 p165 p244 | échelle source mesure séquence nombreux fossile travail manuel pluie soleil joindre métier |
| S5 | p17 **p24 p41 p95** p116 p165 p244 | échelle source mesure séquence ampleur fossile travail manuel pluie soleil joindre métier |
| S6 | p17 **p24 p50 p95** p116 p165 p244 | échelle source mesure nombreux ampleur fossile travail manuel pluie soleil joindre métier |
| S7 | p17 p37 **p41 p50** p116 p165 p244 | échelle source libre séquence nombreux fossile travail manuel pluie soleil joindre métier |
| S8 | p17 p37 **p41 p50 p95** p116 p165 | échelle source libre séquence nombreux ampleur mesure fossile travail manuel pluie soleil |
| S9 | p17 p37 **p41 p50 p95** p116 p244 | échelle source libre séquence nombreux ampleur mesure fossile travail manuel joindre métier |

S1–S9 keep source at p17. The other 4 travail sets drop p17, where source comes from the p116 header: p24 p37 p41 p50 p116 p165 p244, p24 p37 p41 p95 p116 p165 p244, p24 p37 p50 p95 p116 p165 p244, and p24 p41 p50 p95 p116 p165 p244. The full list is in `enum2.py`'s output.

**Treating the "Source :" credits as captions gives the same sets.** Only the position of `source` changes: it moves to the p116 header, just before fossile.

### Ranking by plausibility
1. **G1: p17 p37 p95 p116 p158 p165 p244.** Six of the classic seven with one swap (p151 → p95). It qualifies under both scopes and both credit treatments. **Weakness:** p95's chart runs to 2025, after clue 10 (Dec 2024), so it is very likely not in the hunt edition.
2. **S7: p17 p37 p41 p50 p116 p165 p244** (SUBSET only). Five classic pictures plus p41 and p50, and no p95. **Weaknesses:** both p41 and p50 are later additions, and it drops p151 and p158, the baguette and ECB charts that hunters treat as core.
3. **S1, S2, S4** (p24 combined with p41 or p50, plus p17 p37/p116 p165 p244). Same profile as S7, with p24's callout in place of a classic picture.
4. **The other p95 sets** (G2–G10, S3, S5, S6, S8, S9). Each adds more later-edition pages or drops more classic pictures.

### The smallest change that makes the CLASSIC seven (launch edition only) give exactly 12
A single change is never enough. You need two:
- **(a) travail single-copy plus un-reserving physique:** échelle source libre fossile travail manuel physique indice pluie soleil joindre métier. This clashes with the 20–21 lock.
- **(b) travail single-copy plus tolerating bilan's double print on p151:** échelle source libre fossile travail manuel bilan indice pluie soleil joindre métier.
- **Credits as captions changes the count by 0.** source still comes from the p116 header.
- **A missed word cannot be the fix.** The rescan found no picture word that the earlier inventories missed.
