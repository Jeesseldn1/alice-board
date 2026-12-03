# Tight Trinity rescan (no repeats inside a single picture)

Written 19 Nov 2026, about 5:02 PM SGT (UTC+8). Analysis only: no seed or address tests, no hunt.py, no fastsolve.

This is a recount of every picture under a **tighter** reading of clue 10 than the looser filter used in `seven_pictures_12_2026-11-19.md`. Picture counts are taken from the by-eye inventory in `strict_trinity_2026-11-19.md` (Everand screenshots in `everand/pages/`), not from raw OCR. `trinity_full/occ.json` and `everand/figures/figures.json` were used only as a cross-check. Where those files disagree with the by-eye report, the by-eye report wins:

- `sphère` is **not** printed on the front cover. The half-sphere is only a graphic (`figures.json` had wrongly listed it).
- English `Animals` on p41 is **not** the French plural `animaux` and is not counted (`figures.json` had tagged it as a plural of `animal`).
- `mesure` on p25 sits in the caption, not inside the picture.
- The p154 stamp is German `Millionen`, not a French list word; French `millions` is in the caption only.

Word list: `wordlists/french.txt`, 2048 words, NFD on disk. A token counts as the list word if it matches that spelling, case ignored. A missing accent on the same letters is typography (`Echelle` → `échelle`, `Energie` → `énergie`) and is counted; a different form is not (`mondiale` ≠ `mondial`, `future` ≠ `futur`, `mesuré` ≠ `mesure`).

---

## 0. Tight rule

Clue 10 (supporting): « Les mots million, minutes et opinions ne font pas partie de la solution car utilisés plusieurs fois dans les images ou au pluriel. »

Applied to **pictures only** (source-line credits under a chart are counted as inside the picture, as in the by-eye file’s main line). An alternative for those credits is noted in §2.

A list word is **kept** only if all of the following are true:

1. It appears in **exact list form** (typography-tolerant) **exactly once** across the pictures under consideration.
2. It is **not printed 2 or more times inside any one picture**. A double print on a single chart drops the word even if it never appears on another page.
3. It does **not** appear on two or more different pictures.
4. It does **not** appear **only in the plural** (or only as a feminine / other inexact form).
5. It is not one of the named exclusions `million(s)`, `minutes`, `opinions`.

This is the same “no double prints at all” reading as variant A-global in `strict_trinity_2026-11-19.md`, with one wording difference called out below for `outil`.

**About `outil` on p50.** The picture prints exact-form `outil` once (« Chaque outil peut être soit : ») and the plural `outils` twice (« 2 outils », « 5 outils »). Under the wording “only in plural”, the singular is present, so `outil` can stay. The earlier strict report dropped it because any plural of the lemma was treated as fatal. Both tallies are given; the difference is only this one word. Classic-7 counts are the same either way.

The front cover (p2) is one of the 19 picture pages. The May 2024 paperback also has a wordless author photo on the back cover, which is not in this ebook set and cannot add a BIP39 picture word. Back-cover *text* is handled separately in §3.

The 19 Everand picture pages are: p2, p5, p17, p22, p24, p25, p37, p41, p50, p67, p74, p95, p116, p151, p154, p158, p165, p244, p291.

The classic seven interior pictures are: **p17, p37, p116, p151, p158, p165, p244**.

---

## 1. Every picture page: words, counts, kept or dropped

Counts are of exact list-form prints **inside that picture**. Inexact forms (plural, feminine, English, German) are listed so the drop reason is visible, but they do not count as an exact-form print. “Kept / dropped” is judged under the **global** tight rule (all 19 pictures together, source credits inside, `outil` kept on the “only in plural” reading).

| Page | What it is | BIP39 in the picture (exact form unless noted) | Count in this picture | Tight rule | Reason |
|---|---|---|---|---|---|
| **p2** | Front cover | énergie (`L'ÉNERGIE`) | 1 | dropped | Cross-picture: also p17, p37, p116. Book total **13**. |
| p2 | | monnaie (`MONNAIE`) | 1 | **kept** | Exact form once in all pictures (cover only). |
| p2 | | pierre (`PIERRE`) | 1 | **kept** | Exact form once in all pictures (cover only). |
| **p5** | Publisher star on the copyright page | — | — | — | Wordless. Not a real illustration. |
| **p17** | Scatter chart, “Echelle mondiale” | échelle (printed `Echelle`) | 1 | **kept** | Exact form once in all pictures. Typography only. |
| p17 | | énergie (`Consommation d'énergie`) | 1 | dropped | Cross-picture (book total 13). |
| p17 | | source (`Source : The Shift Project`, credit under the chart) | 1 | dropped | Cross-picture: also p95 credit, p116 header, p158 credit (total **4**). |
| p17 | | mondiale (feminine of mondial) | 1 inexact | dropped | Not exact list form. |
| **p22** | Dot box, 10 blue molecules | — | — | — | Wordless. |
| **p24** | Molecule box + 1-4-6-4-1 stacks with callout | mesure (in the callout only) | 1 | dropped | Cross-picture: also once in the p95 callout (total **2**). |
| **p25** | Red bell curve | — | — | — | Wordless inside. `Probabilité`, `Nombre de particules` are not in the list. Caption has `mesure` once, outside the picture. |
| **p37** | Grey energy-form bar, brace « ÉNERGIE LIBRE » | énergie | **6** (five labels `Energie` + accented `ÉNERGIE` under the brace) | dropped | Within-picture repeat, and cross-picture (book total 13). |
| p37 | | libre | 1 | **kept** | Exact form once in all pictures. |
| **p41** | Tree of life | séquence (« Changement de séquence ») | 1 | **kept** | Exact form once in all pictures. Later-edition picture. |
| p41 | | English `Animals` | not counted | dropped | Not the French list word `animal` / `animaux`. |
| **p50** | Tools / states diagram | outil (« Chaque outil peut être soit : ») | 1 exact | **kept*** | Exact form once in all pictures. Plural `outils` is also on this page — see the note in §0. |
| p50 | | outils (plural of outil) | 2 inexact | dropped | Plural only, as a form; it does not itself survive. |
| p50 | | nombreux (« Trop nombreux pour être énumérés ! ») | 1 | **kept** | Exact form once in all pictures. Later-edition picture. |
| **p67** | Photo of Rudolf Clausius | — | — | — | Wordless. No caption. |
| **p74** | Yin-yang symbol | — | — | — | Wordless. |
| **p95** | River / FRED devaluation chart, 2000–2025 | ampleur (« L'ampleur réelle de la dévaluation du dollar ») | 1 | **kept** | Exact form once in all pictures. Later-edition picture; axis runs to 2025. |
| p95 | | mesure (« La mesure « officielle » des variations de prix ») | 1 | dropped | Cross-picture: also p24 (total **2**). |
| p95 | | source (`Source: FRED`) | 1 | dropped | Cross-picture (total **4**). |
| **p116** | Four-money table | source (header `Source d'énergie`) | 1 | dropped | Cross-picture (total **4**). |
| p116 | | énergie | **5** (accented header + four cells `Energie`) | dropped | Within-picture repeat, and cross-picture (book total 13). |
| p116 | | fossile | 1 | **kept** | Exact form once in all pictures. |
| p116 | | travail | 1 | dropped | Cross-picture: also twice inside p158 (total **3**). |
| p116 | | manuel | 1 | **kept** | Exact form once in all pictures. |
| p116 | | physique | 1 | **kept** | Exact form once in all pictures. |
| p116 | | future (feminine of futur) | 2 inexact | dropped | Not exact list form. |
| **p151** | ECB balance-sheet chart, 2006–2023 | bilan | **2** (title « Évolution du bilan de la BCE » + sideways axis « Bilan, en millions d'euros ») | dropped | **Within-picture repeat.** This is the tight-rule change vs the looser filter. |
| p151 | | millions (plural of million) | 1 inexact | dropped | Plural only; named clue-10 exclusion. |
| **p154** | Weimar stamp photo | — | — | — | No French list word inside. Stamp is German `Millionen`. Caption has `millions` (plural), outside the picture. |
| **p158** | Baguette-index chart, 1970–2021 | indice (title only) | 1 | **kept** | Exact form once in all pictures. The second `indice` is in the caption, outside the picture. |
| p158 | | baguette | **3** (title, subtitle « une baguette », label « une baguette ») | dropped | **Within-picture repeat.** Tight-rule change vs the looser filter. |
| p158 | | travail | **2** (subtitle + label) | dropped | Within-picture repeat, and cross-picture with p116 (total **3**). |
| p158 | | acheter | **2** (subtitle « pour en acheter une » + label « pour acheter ») | dropped | **Within-picture repeat.** Tight-rule change vs the looser filter. |
| p158 | | minutes (plural of minute) | 1 inexact | dropped | Plural only; named clue-10 exclusion. |
| p158 | | source (`Source: Statista.`) | 1 | dropped | Cross-picture (total **4**). |
| **p165** | Decision tree | pluie | 1 | **kept** | Exact form once in all pictures. |
| p165 | | soleil | 1 | **kept** | Exact form once in all pictures. |
| **p244** | Identity web | joindre (« où me joindre ») | 1 | **kept** | Exact form once in all pictures. |
| p244 | | métier (« Quel est mon métier ») | 1 | **kept** | Exact form once in all pictures. |
| p244 | | Achats (plural of achat) | 1 inexact | dropped | Plural only. |
| p244 | | Opinions (plural of opinion) | 1 inexact | dropped | Plural only; named clue-10 exclusion. |
| p244 | | passions (plural of passion) | 1 inexact | dropped | Plural only. |
| **p291** | YIN / YANG table in the end matter | automne | 1 | **kept** | Exact form once in all pictures. Typographic table, not a drawn illustration; hunters disagree on whether it counts as an “image”. |
| p291 | | hiver | 1 | **kept** | Exact form once in all pictures. |
| p291 | | élève | 1 | **kept** | Exact form once in all pictures. |
| p291 | | silence | 1 | **kept** | Exact form once in all pictures. |
| p291 | | parole | 1 | **kept** | Exact form once in all pictures. |
| p291 | | recevoir | 1 | **kept** | Exact form once in all pictures. |
| p291 | | donner | 1 | **kept** | Exact form once in all pictures. |
| p291 | | Nobles (plural of noble) | 1 inexact | dropped | Plural only. Every other cell (`Terres`, `Ciel`, `Été`, `Nuit`, `Jour`, `Stock`, `Ministre`, `Père`, `Fils`, `Maître`, `Pair`, …) was checked and is not in the French list. |

\*If any plural of the lemma is treated as fatal, `outil` is dropped and p50 keeps only `nombreux`. That is the earlier strict-report reading.

The three clue-10 exclusion pictures remain p151 + p154 (million(s)), p158 (minutes), and p244 (opinions). In each case the exclusion word is plural, as the clue says.

---

## 2. Global survivors (all 19 pictures)

Words that appear in exact list form **exactly once** across every picture, with no double print inside any picture, and not only in plural.

**Cover pair, kept:** `monnaie`, `pierre`.

**Non-cover survivors, in page order — 21 words** (or **20** if `outil` is dropped for the plural on p50):

`échelle` (p17), `libre` (p37), `séquence` (p41), `nombreux` `outil` (p50), `ampleur` (p95), `fossile` `manuel` `physique` (p116), `indice` (p158), `pluie` `soleil` (p165), `joindre` `métier` (p244), `automne` `hiver` `élève` `silence` `parole` `recevoir` `donner` (p291).

**Including the cover: 23 words** (or **22** without `outil`).

Dropped exact-form or lemma words, with the prints that kill them:

| Word | Exact-form prints in pictures | Why dropped |
|---|---|---|
| énergie | 13 | Repeated: cover 1, p17 1, p37 6, p116 5. Also a within-picture double on p37 and on p116. |
| source | 4 | p17 credit, p95 credit, p116 table header, p158 credit. |
| mesure | 2 | p24 callout and p95 callout. |
| travail | 3 | p116 1 and p158 2 (within-picture double on p158 as well). |
| bilan | 2 | Both inside the p151 chart (title + axis). Tight-rule drop. |
| baguette | 3 | All three inside the p158 chart. Tight-rule drop. |
| acheter | 2 | Both inside the p158 chart. Tight-rule drop. |
| outil | 1 singular + 2 plural | Stays under “only in plural”; drops if any plural of the lemma is fatal. |
| million, minute, opinion, achat, passion, noble | plural only | Includes the three clue-10 markers. |
| mondial, futur | feminine only | `mondiale`, `future`. |

**Source-credit alternative.** If the three `Source :` lines (p17, p95, p158) are treated as captions rather than picture text, `source` is left with a single inside print (the p116 header) and would join the survivors. That is the only word whose fate depends on this choice. Non-cover survivors would then be **22** (or **21** without `outil`).

If unaccented typography is refused (`Echelle` ≠ `échelle`), `échelle` falls out. `énergie` is still a repeat, because p17’s x-axis and p37’s brace are accented.

---

## 3. Front cover excluded; back cover treated separately

If p2 is removed from the picture corpus, `monnaie` and `pierre` disappear from the picture-survivor list. They never appear inside any interior picture. Nothing else changes: `énergie` is still printed on p17, p37 and p116, so it stays out.

**Picture survivors without p2, in page order — 21 words** (or **20** without `outil`), the same non-cover list as in §2:

`échelle`, `libre`, `séquence`, `nombreux`, `outil`, `ampleur`, `fossile`, `manuel`, `physique`, `indice`, `pluie`, `soleil`, `joindre`, `métier`, `automne`, `hiver`, `élève`, `silence`, `parole`, `recevoir`, `donner`.

If the p291 table is also left out (uncertain as an “image”), the interior-illustration list is **14 words** (or **13** without `outil`):

`échelle`, `libre`, `séquence`, `nombreux`, `outil`, `ampleur`, `fossile`, `manuel`, `physique`, `indice`, `pluie`, `soleil`, `joindre`, `métier`.

**Back cover: `monnaie` and `pierre` are text, not picture words.** The May 2024 back cover has a wordless photo of the author. The BIP39 words sit in the printed blurb around that photo (`backcover.txt`), not inside the photo itself. Exact list-form counts in that text:

| Word | Count in back-cover text | Note |
|---|---|---|
| énergie | 6 | Repeated; out as a back-cover word. |
| public | 2 | Repeated; out. |
| monnaie | 1 | Once; first of the two once-only words that also appear on the front cover. |
| pierre | 1 | Once; in « Pierre Noizat ». |
| passion | 1 | Once, but not on the front cover. |
| science | 1 | Once, but not on the front cover. |
| théorie | 1 | Once, but not on the front cover. |
| économie | 1 | Once, but not on the front cover. |

`physiques` in « les liens physiques entre énergie et information » is not the list word `physique`. So the back-cover text still yields `monnaie` then `pierre` as the unique pair it shares with the front cover, but those two words come from **running text on the hidden side of the book**, not from a picture. They should not be mixed into the picture-survivor counts in §2 and §4.

---

## 4. Classic seven pictures alone

The classic seven are p17, p37, p116, p151, p158, p165, p244.

Applying the tight rule **only inside those seven** (A-subset), or taking the global survivors that happen to sit on them (A-global), gives the **same 10 words**. No clash that is unique to a left-out page is revived, because `énergie`, `source` and `travail` already clash inside this set, and `mesure`, `séquence`, `nombreux`, `outil` and `ampleur` are not on these pages.

**10 survivors, in page order:**

`échelle` (p17), `libre` (p37), `fossile` `manuel` `physique` (p116), `indice` (p158), `pluie` `soleil` (p165), `joindre` `métier` (p244).

What this set loses under the tight rule, page by page:

- p17 keeps `échelle`; `énergie` and `source` clash with later pages in the seven.
- p37 keeps `libre`; `énergie` is printed 6 times here alone.
- p116 keeps `fossile`, `manuel`, `physique`; `énergie` is printed 5 times, `source` and `travail` clash with p17 / p158.
- p151 keeps **nothing**: `bilan` is printed twice in the same chart, and `millions` is plural.
- p158 keeps only `indice`: `baguette` ×3, `acheter` ×2 and `travail` ×2 are within-picture repeats; `minutes` is plural; `source` clashes.
- p165 keeps `pluie`, `soleil`.
- p244 keeps `joindre`, `métier`; the other web words are plural.

The true total on the classic seven under the tight rule is therefore **10**, not 12. This file does not pad the set or add later pictures to force a total of 12. (Counting the two cover words on top of these 10 would be a different corpus, not a classic-seven result.) This agrees with the unpadded count in `strict_trinity_2026-11-19.md` §2b.

---

## 5. Compared with the old looser 13

The old 13, from the looser reading (within-picture repeats allowed, and only the seven Trinity interior pictures):

`échelle`, `libre`, `fossile`, `manuel`, `physique`, `bilan`, `indice`, `baguette`, `acheter`, `pluie`, `soleil`, `joindre`, `métier`.

Under the tight rule, on those same seven pictures:

| Fate | Words |
|---|---|
| **Stay (10)** | `échelle`, `libre`, `fossile`, `manuel`, `physique`, `indice`, `pluie`, `soleil`, `joindre`, `métier` |
| **Drop (3)** | `bilan` (p151 ×2), `baguette` (p158 ×3), `acheter` (p158 ×2) |

No word from the old 13 is added, and none of the three drops is close: each is a clear within-picture double print on a launch-edition chart. The new global survivors (`séquence`, `nombreux`, `outil`, `ampleur`, and the seven p291 table words) all come from pictures that were not in the classic seven.

---

## 6. Short verdict

- **All 19 pictures, global tight rule, page order:** 23 survivors including the front-cover pair (22 if `outil` is dropped for its plural), of which 21 (or 20) are non-cover: `monnaie`, `pierre`, then `échelle`, `libre`, `séquence`, `nombreux`, `outil`, `ampleur`, `fossile`, `manuel`, `physique`, `indice`, `pluie`, `soleil`, `joindre`, `métier`, `automne`, `hiver`, `élève`, `silence`, `parole`, `recevoir`, `donner`.
- **Classic seven alone, page order:** **10** survivors: `échelle`, `libre`, `fossile`, `manuel`, `physique`, `indice`, `pluie`, `soleil`, `joindre`, `métier`.
- The tight rule is what knocks `bilan`, `baguette` and `acheter` out of the old 13, which is why the classic-seven total falls from 13 to 10. No pictures were added or removed to chase a target of 12.
- Excluding the front cover does not change those 10, and does not revive `énergie`. `monnaie` and `pierre` then come only from **back-cover text**, not from a picture.
