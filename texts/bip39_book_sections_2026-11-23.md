# BIP39 words in the book, by slot — 23 Nov 2026, Asia/Singapore (UTC+8)

Reference file for Pierre Noizat’s hunt in *L'énergie, face cachée de la monnaie*. **Analysis only. No seed phrases, no address tests, no `FOUND_SECRET`.**

## How to read this

The 21 French words of the phrase come from five buckets, in this order:

| Section | Slots | How many words in the phrase | Where they come from |
|---|---|---:|---|
| 1 | 1–14 | 14 | Picture pages: words inside the pictures, plus (in this file) body or caption text on those same pages. The cover is one of the eight images and gives 13–14. |
| 2 | 15–16 | 2 | BIP39 words whose 1-based French rank is an Olympic year, tied to the author’s biography. |
| 3 | 17 | 1 | A French-département word (or a name-play word) tied to the author. |
| 4 | 18–19 | 2 | BIP39 words in the table of contents (sommaire). |
| 5 | 20–21 | 2 | BIP39 words in the Energy and Monnaie chapters, at the start of a central-theme chapter. |
| — | 22–24 | 3 English | Fixed as `open`, `always`, `win`. They are not in this file. |

This is a **candidate list**, not a finished phrase. Under each section I mark what we already **lock or prefer** versus what is still **open**.

Rules of the list:

- A printed token counts only in **exact** French BIP39 form (accents may be missing on a capital, as in `Echelle` → `échelle`). Plurals and other forms do not count. Where a picture prints a close form, I note it under that page so clue 10’s exclusions are not forgotten.
- Page numbers are **Everand pages** (« PAGE X OF 299 »), not paperback folios.
- Source of truth for locations: `book_bip39_558_locations_2026-11-19.tsv` (558 exact words on the 140 captured pages), plus the 20 Nov visual audit for what sits inside a picture, plus the print back-cover extract.
- **Coverage limit:** only 140 of 299 Everand pages were photographed. All 19 pictures and the full sommaire were captured, so interior-picture counts are complete by eye. Body-text counts are a **lower bound**. Words that appear only on a missing page are not here.
- French is taken from the original. English is the official BIP39 word at the **same 1-based rank** (that is how words 1–21 are converted).
- A word may sit in more than one section. Overlaps are listed at the end.
- Do not paste a seed or open `FOUND_SECRET.txt`.

## Section 1 — slots 1–14 (picture pages)

**Clue 10 (original):** « Les 14 premiers mots sont contenus dans les images du livre, prises dans l'ordre. Les mots million, minutes et opinions ne font pas partie de la solution car utilisés plusieurs fois dans les images ou au pluriel. Les 13e et 14e mots sont sur la couverture. »

**Clue 1:** « Une image vaut mille mots mais huit images en valent quatorze. » So eight images give fourteen words: seven interior pictures give 1–12, and the cover (the eighth image) gives 13–14.

This section lists every exact list word that is **inside a picture** or in **text on the same page** as a picture, including later-edition pictures, the front and back covers, the Weimar stamp, and the wordless pages (listed as empty inside). Clue 10 itself points at words **inside the images**. The same-page body and caption list is the wider net you asked for; it is not, by itself, an official 1–14 source.

### Lock / prefer

- **1–12, classic-7 LOOSE reading (strong hold, already run many times, 0 hits):** `échelle`, `libre`, `fossile`, `manuel`, `bilan`, `indice`, `baguette`, `acheter`, `pluie`, `soleil`, `joindre`, `métier`.
- **1–12, USER reading of the classic 7 (10 words, not 12):** the same list without `bilan`, `baguette`, `acheter`, and with `source` kept. Needs two extra later-edition words, or another rule, to reach 12.
- **13–14, current hold:** `monnaie` / `pierre`, both orders. These are the only two front-cover image words that are pictured once and are not already reserved for 20–21 (`énergie` is on the cover but also in later pictures).
- **13–14, open back-cover alternative (recon31):** `passion`, `science`, `théorie`, `économie` — once-only words if the whole wrap (front + back) is treated as the couverture and repeats are dropped. These four are text on the back, not inside a picture.
- Later-edition interiors (p22, p24, p25, p41, p50, p67, p95) are included below because we no longer trust edition claims. They are still the weaker pictures: the address was funded on 15 Aug 2024, and p95’s chart runs to 2025, after clue 10.

**Unique exact list words in this section: 166.** Of those, 30 appear inside a picture on at least one page.

### Pages, in reading order

#### p2 — Front cover

_launch; the 8th image; slots 13–14_

- **(a) Inside the image:** `énergie` (#670 → `father`); `monnaie` (#1265 → `own`); `pierre` (#1482 → `rice`)
  - Visual-audit reading: énergie×1 (L'ÉNERGIE), monnaie×1, pierre×1 (PIERRE NOIZAT).
- **(b) Body / caption / other text on this page** (4 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| économie | 618 | essay | sommaire |
| énergie | 670 | father | sommaire×3 |
| monnaie | 1265 | own | sommaire×3 |
| progrès | 1555 | seat | sommaire |

p2 is a split screen: the cover image on one side and the start of the sommaire on the other. The sommaire heading is next to the cover, not inside it. Title-page reprints of `énergie` and `monnaie` also appear on p3 (not a picture page, so not listed here).

#### Back cover (print IMG38; not an Everand page)

_print blurb; running text, not inside a picture. The author photo has no words._

- **(a) Inside the image:** none. The author photo has no words.
- **(b) Blurb text (print only; not in the Everand TSV as a page):**

| French | Rank | English | Count in the blurb |
| --- | --- | --- | --- |
| économie | 618 | essay | ×1 |
| énergie | 670 | father | ×6 |
| monnaie | 1265 | own | ×1 |
| passion | 1438 | recipe | ×1 |
| pierre | 1482 | rice | ×1 |
| public | 1568 | sentence | ×2 |
| science | 1728 | subject | ×1 |
| théorie | 1878 | turkey | ×1 |

In order of appearance in the blurb: public, énergie, énergie, public, énergie, monnaie, énergie, pierre (« Pierre Noizat »), passion, science, énergie, énergie, théorie, économie. Plurals in the blurb (`physiques`, `méconnus`, `sociaux`, `exemples`) are not list words.

#### p5 — Publisher star on the copyright page

_launch front matter; wordless glyph_

- **(a) Inside the image:** _none_
  - Visual-audit reading: none (black star only).
- **(b) Body / caption / other text on this page** (2 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| énergie | 670 | father | copyright title |
| monnaie | 1265 | own | copyright title |

#### p17 — Scatter chart (PIB / énergie)

_classic 7 / launch; also the start of chapter 1_

- **(a) Inside the image:** `échelle` (#612 → `erase`); `énergie` (#670 → `father`); `source` (#1802 → `thrive`)
  - Visual-audit reading: échelle×1 (Echelle, no accent) → mondiale (feminine, not exact) → énergie×1 (x-axis) → source×1 (credit « Source : The Shift Project »).
  - Printed but **not exact**, so not in the 558: feminine `mondiale` (not `mondial`).
- **(b) Body / caption / other text on this page** (7 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| chapitre | 370 | comfort | body |
| économie | 618 | essay | body |
| énergie | 670 | father | body×7 |
| mesure | 1237 | once | body×3 |
| monnaie | 1265 | own | body×2 |
| optique | 1386 | pudding | body |
| richesse | 1662 | soul | body×2 |

#### p22 — Molecule / gas-box diagram

_later edition; wordless inside_

- **(a) Inside the image:** _none_
  - Visual-audit reading: none.
- **(b) Body / caption / other text on this page** (5 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| caisson | 313 | check | body×3 |
| étanche | 734 | forum | body×2 |
| laisser | 1110 | melt | body |
| prédire | 1540 | scatter | body |
| système | 1843 | town | body×3 |

#### p24 — Dice stacks + pressure callout

_later edition_

- **(a) Inside the image:** `mesure` (#1237 → `once`)
  - Visual-audit reading: mesure×1 (« …la même mesure de pression. »).
- **(b) Body / caption / other text on this page** (3 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| caisson | 313 | check | body |
| nature | 1303 | people | body |
| théorie | 1878 | turkey | body |

#### p25 — Bell curve

_later edition; wordless inside_

- **(a) Inside the image:** _none_
  - Visual-audit reading: none inside (Probabilité, Nombre de particules are not list words). mesure sits in a caption under the axis, in « au fur et à mesure ».
- **(b) Body / caption / other text on this page** (7 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| durable | 606 | entry | body |
| froid | 877 | horn | body |
| grand | 937 | insect | body×2 |
| mesure | 1237 | once | caption |
| observer | 1352 | pottery | body |
| stable | 1810 | timber | body×2 |
| système | 1843 | town | body×2 |

#### p37 — Energy-form bar (« Énergie libre »)

_classic 7 / launch; inside chapter 4_

- **(a) Inside the image:** `énergie` (#670 → `father`) ×6; `libre` (#1135 → `miss`)
  - Visual-audit reading: énergie×6, then libre×1. The heading « Énergie libre » above the bar is body text, not a caption.
- **(b) Body / caption / other text on this page** (23 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| article | 148 | bar | body |
| chaleur | 367 | column | body |
| école | 617 | escape | body |
| énergie | 670 | father | body×20 |
| esprit | 723 | fog | body |
| essence | 726 | follow | body |
| général | 903 | ignore | body |
| grand | 937 | insect | body |
| hélium | 970 | junior | body |
| langage | 1116 | merge | body |
| libre | 1135 | miss | body×3 |
| limite | 1144 | moment | body |
| matière | 1211 | nuclear | body×3 |
| médecin | 1220 | observe | body |
| mystère | 1295 | peace | body |
| nature | 1303 | people | body |
| niveau | 1322 | pioneer | body |
| ouvrage | 1406 | quick | body |
| physique | 1478 | reward | body |
| siècle | 1763 | sword | body |
| tangible | 1853 | travel | body |
| travail | 1914 | upset | body |
| utile | 1959 | visit | body |

#### p41 — Tree of life

_later edition_

- **(a) Inside the image:** `séquence` (#1751 → `suspect`)
  - Visual-audit reading: séquence×1 (legend « ARNr Changement de séquence »). English Animals is not French animal.
  - Printed but **not exact**, so not in the 558: English `Animals` (not French `animal`).
- **(b) Body / caption / other text on this page** (6 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| capter | 333 | civil | body |
| cycle | 494 | diet | body×2 |
| énergie | 670 | father | body×6 |
| espèce | 720 | fly | body×2 |
| explorer | 775 | general | body |
| milieu | 1248 | orbit | body |

#### p50 — Tools / workshop diagram

_later edition_

- **(a) Inside the image:** `nombreux` (#1329 → `plastic`); `outil` (#1404 → `quarter`)
  - Visual-audit reading: outils×2 (plural, not exact) , nombreux×1, outil×1 (singular, exact).
  - Printed but **not exact**, so not in the 558: plural `outils` ×2 (singular `outil` is counted separately).
- **(b) Body / caption / other text on this page** (21 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| affecter | 56 | alone | body |
| atelier | 160 | become | body×2 |
| avenir | 179 | bind | body |
| boutique | 274 | captain | body×4 |
| éléphant | 642 | expand | body |
| énergie | 670 | father | body×4 |
| équipe | 713 | flip | body×2 |
| évidence | 754 | funny | body |
| exemple | 766 | garden | body |
| magasin | 1180 | nature | body |
| mesure | 1237 | once | body×2 |
| niveau | 1322 | pioneer | body |
| outil | 1404 | quarter | body |
| puiser | 1570 | service | body |
| recevoir | 1604 | silent | body |
| rentrer | 1638 | smile | body |
| simple | 1770 | tag | body |
| stable | 1810 | timber | body |
| système | 1843 | town | body×4 |
| travail | 1914 | upset | body |
| voyage | 2040 | year | body |

#### p67 — Clausius photograph

_later edition; wordless inside_

- **(a) Inside the image:** _none_
  - Visual-audit reading: none.
- **(b) Body / caption / other text on this page** (17 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| adulte | 51 | alien | body |
| bonheur | 261 | calm | body |
| diminuer | 567 | egg | body |
| énergie | 670 | father | body |
| enfance | 671 | fatigue | body×2 |
| flèche | 840 | happy | body |
| lointain | 1158 | mouse | body |
| mémoire | 1227 | off | body |
| mesure | 1237 | once | body |
| montagne | 1268 | oyster | body |
| niveau | 1322 | pioneer | body×2 |
| nouveau | 1336 | plunge | body |
| physique | 1478 | reward | body |
| semaine | 1743 | supply | body |
| système | 1843 | town | body×5 |
| vertu | 1995 | welcome | body |
| vitesse | 2022 | witness | body |

#### p74 — Yin-yang glyph

_launch, but not one of the classic 7; wordless inside_

- **(a) Inside the image:** _none_
  - Visual-audit reading: none.
- **(b) Body / caption / other text on this page** (16 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| atome | 161 | beef | body |
| chose | 389 | correct | body |
| décrire | 513 | divorce | body |
| domaine | 581 | embrace | body |
| énergie | 670 | father | body×4 |
| exemple | 766 | garden | body |
| géant | 899 | icon | body |
| lumière | 1173 | myth | body |
| magique | 1182 | neck | body |
| observer | 1352 | pottery | body |
| physique | 1478 | reward | body×2 |
| pratique | 1538 | scan | body |
| primitif | 1547 | scout | body |
| univers | 1951 | video | body×5 |
| usage | 1955 | violin | body |
| vitesse | 2022 | witness | body |

#### p95 — FRED / River chart (axis to 2025)

_later edition (the 2025 axis is after clue 10)_

- **(a) Inside the image:** `ampleur` (#100 → `arrest`); `mesure` (#1237 → `once`); `source` (#1802 → `thrive`)
  - Visual-audit reading: ampleur×1 → mesure×1 → source×1 (credit).
- **(b) Body / caption / other text on this page** (16 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| achat | 29 | adjust | body |
| acheter | 30 | admit | body |
| acquérir | 34 | aerobic | body |
| bourse | 272 | capable | body |
| émission | 653 | face | body |
| général | 903 | ignore | body |
| limite | 1144 | moment | body |
| meilleur | 1223 | occur | body |
| monnaie | 1265 | own | body×4 |
| nature | 1303 | people | body |
| ouvrage | 1406 | quick | body |
| payer | 1445 | region | body |
| petit | 1470 | response | body×2 |
| posséder | 1526 | salt | body |
| unique | 1949 | vicious | body |
| usage | 1955 | violin | body |

#### p116 — Four-money table

_classic 7 / launch; inside chapter 11 Monnaie_

- **(a) Inside the image:** `énergie` (#670 → `father`) ×5; `fossile` (#856 → `helmet`); `manuel` (#1199 → `noise`); `physique` (#1478 → `reward`); `source` (#1802 → `thrive`); `travail` (#1914 → `upset`)
  - Visual-audit reading: source×1, énergie×5, fossile×1, travail×1, manuel×1, physique×1, plus feminine future×2 (not exact).
  - Printed but **not exact**, so not in the 558: feminine `future` ×2 (not `futur`).
- **(b) Body / caption / other text on this page** (16 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| ajuster | 73 | animal | body×2 |
| argent | 136 | axis | body |
| assurer | 156 | beach | body×2 |
| central | 358 | coach | body |
| énergie | 670 | father | body×9 |
| exemple | 766 | garden | body |
| futur | 888 | humble | body |
| mesure | 1237 | once | body |
| miracle | 1256 | ostrich | body×2 |
| monnaie | 1265 | own | body×7 |
| nature | 1303 | people | body |
| réserve | 1645 | snow | body |
| risque | 1670 | spawn | body×2 |
| service | 1757 | swear | body |
| système | 1843 | town | body×3 |
| vision | 2018 | wire | body |

#### p151 — ECB balance-sheet chart

_classic 7 / launch; also the start of chapter 15 Spéculation_

- **(a) Inside the image:** `bilan` (#234 → `brush`) ×2
  - Visual-audit reading: bilan×2 (title + y-axis), plus plural millions×1 (clue-10 exclusion, not exact singular).
  - Printed but **not exact**, so not in the 558: plural `millions` ×1 — clue 10 named exclusion, not exact `million`.
- **(b) Body / caption / other text on this page** (17 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| acheter | 30 | admit | body |
| actif | 37 | afraid | body |
| bénéfice | 221 | breeze | body×2 |
| désigner | 545 | dune | body×2 |
| exemple | 766 | garden | body |
| futur | 888 | humble | body |
| horizon | 990 | knife | body |
| langage | 1116 | merge | body |
| lointain | 1158 | mouse | body |
| monnaie | 1265 | own | body |
| nombreux | 1329 | plastic | body |
| public | 1568 | sentence | body |
| réaliser | 1602 | sight | body |
| service | 1757 | swear | body |
| temporel | 1866 | truck | body |
| trésor | 1917 | usage | body |
| utile | 1959 | visit | body |

#### p154 — Weimar stamp

_launch; no French inside the stamp_

- **(a) Inside the image:** _none_
  - Visual-audit reading: no French. Stamp is German Deutsches Reich / 2 Millionen / MARK. Caption has French millions (plural, not exact).
  - Printed but **not exact**, so not in the 558: German `Millionen` on the stamp; French `millions` in the caption — neither is exact `million`.
- **(b) Body / caption / other text on this page** (23 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| acquérir | 34 | aerobic | body |
| assurer | 156 | beach | body |
| bilan | 234 | brush | body |
| capable | 329 | cinnamon | body |
| classe | 408 | cream | body |
| désert | 544 | dumb | body |
| énergie | 670 | father | body |
| esprit | 723 | fog | body |
| exact | 758 | gadget | body |
| exemple | 766 | garden | body |
| hasard | 969 | jungle | body |
| maintien | 1185 | neglect | body |
| mémoire | 1227 | off | body |
| monnaie | 1265 | own | body×2 |
| montagne | 1268 | oyster | body |
| parler | 1431 | ready | body |
| payer | 1445 | region | body |
| progrès | 1555 | seat | body |
| risque | 1670 | spawn | body |
| siècle | 1763 | sword | body |
| stable | 1810 | timber | body |
| succès | 1823 | toilet | body |
| utile | 1959 | visit | body×2 |

#### p158 — Baguette-index chart

_classic 7 / launch; also the start of chapter 16 Utilité_

- **(a) Inside the image:** `acheter` (#30 → `admit`) ×2; `baguette` (#194 → `blouse`) ×3; `indice` (#1030 → `level`); `source` (#1802 → `thrive`); `travail` (#1914 → `upset`) ×2
  - Visual-audit reading: indice×1, baguette×3, travail×2, acheter×2, minutes×1 (clue-10 exclusion, not exact singular), source×1 (credit). Caption below repeats indice, baguette, travail, acheter.
  - Printed but **not exact**, so not in the 558: plural `minutes` ×1 — clue 10 named exclusion, not exact `minute`.
- **(b) Body / caption / other text on this page** (5 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| acheter | 30 | admit | caption, body |
| baguette | 194 | blouse | caption, body |
| chose | 389 | correct | body×3 |
| indice | 1030 | level | caption, body |
| travail | 1914 | upset | caption, body |

The p158 caption continues onto **missing p159**, so caption counts are from the visible line only.

#### p165 — Decision tree

_classic 7 / launch_

- **(a) Inside the image:** `pluie` (#1506 → `rotate`); `soleil` (#1783 → `tell`)
  - Visual-audit reading: pluie×1, soleil×1. Header words and parapluie are not list words.
- **(b) Body / caption / other text on this page** (15 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| actif | 37 | afraid | body |
| amateur | 89 | arch | body |
| bilan | 234 | brush | body×6 |
| carbone | 336 | clarify | body×2 |
| décider | 510 | distance | body |
| dicter | 560 | echo | body |
| énergie | 670 | father | body×10 |
| exemple | 766 | garden | body |
| fossile | 856 | helmet | body |
| logique | 1157 | mountain | body |
| opérer | 1381 | prosper | body |
| situer | 1776 | target | body |
| système | 1843 | town | body |
| travail | 1914 | upset | body |
| utile | 1959 | visit | body×4 |

#### p244 — Identity web

_classic 7 / launch; also the start of chapter 28 Identité_

- **(a) Inside the image:** `joindre` (#1083 → `mansion`); `métier` (#1241 → `only`)
  - Visual-audit reading: joindre×1, métier×1. Plurals only (not exact): Achats, Opinions (clue-10 exclusion), passions. travaille is not travail.
  - Printed but **not exact**, so not in the 558: plurals `Achats`, `Opinions` (clue 10 named exclusion), `passions` — not exact `achat` / `opinion` / `passion`.
- **(b) Body / caption / other text on this page** (23 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| angle | 108 | aspect | body |
| animal | 111 | assist | body |
| appuyer | 129 | avoid | body |
| énergie | 670 | father | body |
| enseigne | 685 | few | body |
| futur | 888 | humble | body |
| groupe | 948 | island | body |
| humain | 998 | lake | body×2 |
| image | 1012 | lazy | body |
| mémoire | 1227 | off | body |
| motif | 1275 | palm | body |
| nature | 1303 | people | body |
| observer | 1352 | pottery | body |
| océan | 1358 | predict | body |
| prédire | 1540 | scatter | body |
| prénom | 1543 | school | body |
| propre | 1560 | seed | body |
| rester | 1649 | sock | body |
| rivière | 1673 | speed | body |
| science | 1728 | subject | body |
| semaine | 1743 | supply | body |
| source | 1802 | thrive | body |
| système | 1843 | town | body×3 |

#### p291 — YIN/YANG typographic table (end matter / glossary notes)

_hunters disagree whether this counts as an image; not in the classic 7_

- **(a) Inside the image:** `automne` (#174 → `between`); `donner` (#586 → `empty`); `élève` (#643 → `expect`); `hiver` (#982 → `kingdom`); `parole` (#1432 → `real`); `recevoir` (#1604 → `silent`); `silence` (#1768 → `table`)
  - Visual-audit reading: automne, hiver, élève, silence, parole, recevoir, donner (×1 each), plus plural Nobles (not exact).
  - Printed but **not exact**, so not in the 558: plural `Nobles` (not `noble`).
- **(b) Body / caption / other text on this page** (11 exact words):

| French | Rank | English | Where on the page |
| --- | --- | --- | --- |
| analyse | 102 | arrow | body |
| aspect | 149 | barely | body |
| atome | 161 | beef | body |
| chaleur | 367 | column | body |
| langage | 1116 | merge | body |
| mutuel | 1292 | pause | body |
| physique | 1478 | reward | body×2 |
| soleil | 1783 | tell | body |
| symbole | 1839 | total | body |
| théorie | 1878 | turkey | body×2 |
| usage | 1955 | violin | body |

### Unique Section 1 inventory

One line per word. « Inside » means at least one exact print inside a picture.

| French | Rank | English | Inside a picture? | Locations |
| --- | --- | --- | --- | --- |
| achat | 29 | adjust | no | body p95 |
| acheter | 30 | admit | yes | inside p158×2; caption p158; body p95; body p151; body p158 |
| acquérir | 34 | aerobic | no | body p95; body p154 |
| actif | 37 | afraid | no | body p151; body p165 |
| adulte | 51 | alien | no | body p67 |
| affecter | 56 | alone | no | body p50 |
| ajuster | 73 | animal | no | body p116×2 |
| amateur | 89 | arch | no | body p165 |
| ampleur | 100 | arrest | yes | inside p95 |
| analyse | 102 | arrow | no | body p291 |
| angle | 108 | aspect | no | body p244 |
| animal | 111 | assist | no | body p244 |
| appuyer | 129 | avoid | no | body p244 |
| argent | 136 | axis | no | body p116 |
| article | 148 | bar | no | body p37 |
| aspect | 149 | barely | no | body p291 |
| assurer | 156 | beach | no | body p154; body p116×2 |
| atelier | 160 | become | no | body p50×2 |
| atome | 161 | beef | no | body p291; body p74 |
| automne | 174 | between | yes | inside p291 |
| avenir | 179 | bind | no | body p50 |
| baguette | 194 | blouse | yes | inside p158×3; caption p158; body p158 |
| bénéfice | 221 | breeze | no | body p151×2 |
| bilan | 234 | brush | yes | inside p151×2; body p154; body p165×6 |
| bonheur | 261 | calm | no | body p67 |
| bourse | 272 | capable | no | body p95 |
| boutique | 274 | captain | no | body p50×4 |
| caisson | 313 | check | no | body p22×3; body p24 |
| capable | 329 | cinnamon | no | body p154 |
| capter | 333 | civil | no | body p41 |
| carbone | 336 | clarify | no | body p165×2 |
| central | 358 | coach | no | body p116 |
| chaleur | 367 | column | no | body p291; body p37 |
| chapitre | 370 | comfort | no | body p17 |
| chose | 389 | correct | no | body p158×3; body p74 |
| classe | 408 | cream | no | body p154 |
| cycle | 494 | diet | no | body p41×2 |
| décider | 510 | distance | no | body p165 |
| décrire | 513 | divorce | no | body p74 |
| désert | 544 | dumb | no | body p154 |
| désigner | 545 | dune | no | body p151×2 |
| dicter | 560 | echo | no | body p165 |
| diminuer | 567 | egg | no | body p67 |
| domaine | 581 | embrace | no | body p74 |
| donner | 586 | empty | yes | inside p291 |
| durable | 606 | entry | no | body p25 |
| échelle | 612 | erase | yes | inside p17 |
| école | 617 | escape | no | body p37 |
| économie | 618 | essay | no | body p17; sommaire heading on p2 (next to the cover, not inside it); back-cover blurb (print only; running text) |
| éléphant | 642 | expand | no | body p50 |
| élève | 643 | expect | yes | inside p291 |
| émission | 653 | face | no | body p95 |
| énergie | 670 | father | yes | inside p17; inside p2; inside p37×6; inside p116×5; body p154; body p165×10; body p67; body p50×4; body p116×9; body p244; body p37×20; body p74×4; body p41×6; body p17×7; sommaire heading on p2×3 (next to the cover, not inside it); copyright-page title on p5 (front-matter title, recorded in TSV notes); back-cover blurb×6 (print only; running text) |
| enfance | 671 | fatigue | no | body p67×2 |
| enseigne | 685 | few | no | body p244 |
| équipe | 713 | flip | no | body p50×2 |
| espèce | 720 | fly | no | body p41×2 |
| esprit | 723 | fog | no | body p154; body p37 |
| essence | 726 | follow | no | body p37 |
| étanche | 734 | forum | no | body p22×2 |
| évidence | 754 | funny | no | body p50 |
| exact | 758 | gadget | no | body p154 |
| exemple | 766 | garden | no | body p151; body p154; body p165; body p50; body p116; body p74 |
| explorer | 775 | general | no | body p41 |
| flèche | 840 | happy | no | body p67 |
| fossile | 856 | helmet | yes | inside p116; body p165 |
| froid | 877 | horn | no | body p25 |
| futur | 888 | humble | no | body p151; body p116; body p244 |
| géant | 899 | icon | no | body p74 |
| général | 903 | ignore | no | body p95; body p37 |
| grand | 937 | insect | no | body p37; body p25×2 |
| groupe | 948 | island | no | body p244 |
| hasard | 969 | jungle | no | body p154 |
| hélium | 970 | junior | no | body p37 |
| hiver | 982 | kingdom | yes | inside p291 |
| horizon | 990 | knife | no | body p151 |
| humain | 998 | lake | no | body p244×2 |
| image | 1012 | lazy | no | body p244 |
| indice | 1030 | level | yes | inside p158; caption p158; body p158 |
| joindre | 1083 | mansion | yes | inside p244 |
| laisser | 1110 | melt | no | body p22 |
| langage | 1116 | merge | no | body p151; body p291; body p37 |
| libre | 1135 | miss | yes | inside p37; body p37×3 |
| limite | 1144 | moment | no | body p95; body p37 |
| logique | 1157 | mountain | no | body p165 |
| lointain | 1158 | mouse | no | body p151; body p67 |
| lumière | 1173 | myth | no | body p74 |
| magasin | 1180 | nature | no | body p50 |
| magique | 1182 | neck | no | body p74 |
| maintien | 1185 | neglect | no | body p154 |
| manuel | 1199 | noise | yes | inside p116 |
| matière | 1211 | nuclear | no | body p37×3 |
| médecin | 1220 | observe | no | body p37 |
| meilleur | 1223 | occur | no | body p95 |
| mémoire | 1227 | off | no | body p154; body p67; body p244 |
| mesure | 1237 | once | yes | inside p95; inside p24; caption p25; body p67; body p50×2; body p116; body p17×3 |
| métier | 1241 | only | yes | inside p244 |
| milieu | 1248 | orbit | no | body p41 |
| miracle | 1256 | ostrich | no | body p116×2 |
| monnaie | 1265 | own | yes | inside p2; body p95×4; body p151; body p154×2; body p116×7; body p17×2; sommaire heading on p2×3 (next to the cover, not inside it); copyright-page title on p5 (front-matter title, recorded in TSV notes); back-cover blurb (print only; running text) |
| montagne | 1268 | oyster | no | body p154; body p67 |
| motif | 1275 | palm | no | body p244 |
| mutuel | 1292 | pause | no | body p291 |
| mystère | 1295 | peace | no | body p37 |
| nature | 1303 | people | no | body p95; body p116; body p244; body p37; body p24 |
| niveau | 1322 | pioneer | no | body p67×2; body p50; body p37 |
| nombreux | 1329 | plastic | yes | inside p50; body p151 |
| nouveau | 1336 | plunge | no | body p67 |
| observer | 1352 | pottery | no | body p244; body p74; body p25 |
| océan | 1358 | predict | no | body p244 |
| opérer | 1381 | prosper | no | body p165 |
| optique | 1386 | pudding | no | body p17 |
| outil | 1404 | quarter | yes | inside p50; body p50 |
| ouvrage | 1406 | quick | no | body p95; body p37 |
| parler | 1431 | ready | no | body p154 |
| parole | 1432 | real | yes | inside p291 |
| passion | 1438 | recipe | no | back-cover blurb (print only; running text) |
| payer | 1445 | region | no | body p95; body p154 |
| petit | 1470 | response | no | body p95×2 |
| physique | 1478 | reward | yes | inside p116; body p67; body p291×2; body p37; body p74×2 |
| pierre | 1482 | rice | yes | inside p2; back-cover blurb (print only; running text) |
| pluie | 1506 | rotate | yes | inside p165 |
| posséder | 1526 | salt | no | body p95 |
| pratique | 1538 | scan | no | body p74 |
| prédire | 1540 | scatter | no | body p244; body p22 |
| prénom | 1543 | school | no | body p244 |
| primitif | 1547 | scout | no | body p74 |
| progrès | 1555 | seat | no | body p154; sommaire heading on p2 (next to the cover, not inside it) |
| propre | 1560 | seed | no | body p244 |
| public | 1568 | sentence | no | body p151; back-cover blurb×2 (print only; running text) |
| puiser | 1570 | service | no | body p50 |
| réaliser | 1602 | sight | no | body p151 |
| recevoir | 1604 | silent | yes | inside p291; body p50 |
| rentrer | 1638 | smile | no | body p50 |
| réserve | 1645 | snow | no | body p116 |
| rester | 1649 | sock | no | body p244 |
| richesse | 1662 | soul | no | body p17×2 |
| risque | 1670 | spawn | no | body p154; body p116×2 |
| rivière | 1673 | speed | no | body p244 |
| science | 1728 | subject | no | body p244; back-cover blurb (print only; running text) |
| semaine | 1743 | supply | no | body p67; body p244 |
| séquence | 1751 | suspect | yes | inside p41 |
| service | 1757 | swear | no | body p151; body p116 |
| siècle | 1763 | sword | no | body p154; body p37 |
| silence | 1768 | table | yes | inside p291 |
| simple | 1770 | tag | no | body p50 |
| situer | 1776 | target | no | body p165 |
| soleil | 1783 | tell | yes | inside p165; body p291 |
| source | 1802 | thrive | yes | inside p158; inside p95; inside p17; inside p116; body p244 |
| stable | 1810 | timber | no | body p154; body p50; body p25×2 |
| succès | 1823 | toilet | no | body p154 |
| symbole | 1839 | total | no | body p291 |
| système | 1843 | town | no | body p165; body p67×5; body p50×4; body p116×3; body p244×3; body p22×3; body p25×2 |
| tangible | 1853 | travel | no | body p37 |
| temporel | 1866 | truck | no | body p151 |
| théorie | 1878 | turkey | no | body p291×2; body p24; back-cover blurb (print only; running text) |
| travail | 1914 | upset | yes | inside p158×2; inside p116; caption p158; body p158; body p165; body p50; body p37 |
| trésor | 1917 | usage | no | body p151 |
| unique | 1949 | vicious | no | body p95 |
| univers | 1951 | video | no | body p74×5 |
| usage | 1955 | violin | no | body p95; body p291; body p74 |
| utile | 1959 | visit | no | body p151; body p154×2; body p165×4; body p37 |
| vertu | 1995 | welcome | no | body p67 |
| vision | 2018 | wire | no | body p116 |
| vitesse | 2022 | witness | no | body p67; body p74 |
| voyage | 2040 | year | no | body p50 |

## Section 2 — slots 15–16 (Olympic years)

**Clue 2:** « Puis ce sont 2 années olympiques. » / « Deux années olympiques. »

**Clue 11 (original):** « Les années olympiques sont en lien avec la biographie de l'auteur (15e et 16e mots). Attention, il y a de fausses infos sur certain sites peu fiables. Le 17e mot est en lien avec le nom de l'auteur. »

**Mapping:** the French BIP39 word whose **1-based rank equals the year**. So year 2018 → `vision`, year 2022 → `vitesse`. The English column is the official English word at that same rank (the conversion used for words 1–21). It is not a second year-code.

**Common mix-up:** `vedette` is **1980**, not 1984. `véloce` is 1984. Both are absent from the book.

Winter Games years count unless the author said otherwise (he never did). The 50-year list used in G25 is every Summer and Winter year from 1896 to 2048, skipping the cancelled Games (1916, 1940, 1944). 2021 is optional only, and is listed separately.

### Lock / prefer

- **SOLID / preferred pair:** `vision` (2018, Pyeongchang) and `vitesse` (2022, Beijing), either order. Both are printed in the book as exact French, and both years have an author-side company event (Blockchain.io ICO; Paymium relaunch / merge).
- **Weak (bio only; words not in the book):** `vedette` (1980, enters l’X) and `vipère` (2012, first Bitcoin books and talks).
- **Hail Mary:** `utopie` (1960, registry birth year). Not on the author’s own pages, and the word is not in the book.
- **Dropped from the primary pair:** `vitrine` (2024, the book and the Paris Games).
- Earlier sweeps also opened `verser` (1994), `veston` (1996), `vital` (2021, only if the held-in-2021 reading is allowed), and other lifetime Olympic years. Those words are not in the book.

### Book-present year-words (10 of the 50 official Olympic years)

These are the only official Olympic-year ranks whose French word is in the 558. Only 2018 and 2022 also have a bio tie we have used.

| Year | Games | French | Rank | English | Count | Pages | Why |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1908 | London (summer) | traction | 1908 | unveil | 1 | p179 | in book, no used bio tie. No sourced author-bio tie used in our packs. |
| 1912 | Stockholm (summer) | train | 1912 | upon | 3 | p189, p233, p236 | in book, no used bio tie. No sourced author-bio tie used in our packs. |
| 1948 | London summer / St. Moritz winter | union | 1948 | vibrant | 5 | p86, p102, p185, p229, p231 | in book, no used bio tie. No sourced author-bio tie used in our packs. |
| 1952 | Helsinki summer / Oslo winter | uranium | 1952 | view | 1 | p86 | in book, no used bio tie. No sourced author-bio tie used in our packs. |
| 1998 | Nagano (winter) | vétuste | 1998 | whale | 1 | p88 | in book, no used bio tie. No sourced author-bio tie used in our packs. |
| 2018 | Pyeongchang (winter) | vision | 2018 | wire | 8 | p99, p116, p167, p207, p221, p246, p249, p272 | SOLID / preferred. SOLID / preferred. Blockchain.io founding and ICO. Word vision is in the book (8 exact prints). |
| 2022 | Beijing (winter) | vitesse | 2022 | witness | 18 | p19, p48, p59, p67, p69×3, p72×3, p74, p160×3, p162, p176, p251, p259 | SOLID / preferred. SOLID / preferred. Paymium 10-year relaunch; Blockchain.io merged into Paymium. Word vitesse is in the book (18 exact prints). Year digits also appear in the book. |
| 2030 | French Alps (winter; scheduled) | voisin | 2030 | world | 3 | p118, p133, p259 | in book, no used bio tie. No sourced author-bio tie used in our packs. |
| 2038 | winter, host not used in our packs | voter | 2038 | wrong | 1 | p128 | in book, no used bio tie. No sourced author-bio tie used in our packs. |
| 2040 | summer, host not used in our packs | voyage | 2040 | year | 3 | p50, p69, p72 | in book, no used bio tie. No sourced author-bio tie used in our packs. |

### Book-absent year-words (40 of the 50, plus 2021)

These ranks are Olympic years, but the French word was **not** found in exact form on the 140 captured pages. That includes every Summer-Games year from 1960 to 2024, and the weak bio words `vedette` and `vipère`.

| Year | Games | French | Rank | English | Why / status |
| --- | --- | --- | --- | --- | --- |
| 1896 | Athens (summer) | torche | 1896 | undo | No used bio tie; not printed. |
| 1900 | Paris (summer) | torrent | 1900 | uniform | No used bio tie; not printed. |
| 1904 | St. Louis (summer) | toucher | 1904 | unknown | No used bio tie; not printed. |
| 1920 | Antwerp (summer) | tribunal | 1920 | useful | No used bio tie; not printed. |
| 1924 | Paris summer / Chamonix winter | tripler | 1924 | vacant | No used bio tie; not printed. |
| 1928 | Amsterdam summer / St. Moritz winter | tronc | 1928 | valley | No used bio tie; not printed. |
| 1932 | Los Angeles summer / Lake Placid winter | tulipe | 1932 | vapor | No used bio tie; not printed. |
| 1936 | Berlin summer / Garmisch winter | tuteur | 1936 | vehicle | No used bio tie; not printed. |
| 1956 | Melbourne summer / Cortina winter | usine | 1956 | virtual | No used bio tie; not printed. |
| 1960 | Rome summer / Squaw Valley winter | utopie | 1960 | visual | used or proposed in our packs / bios. Hail Mary. Registry birth year (societe.com / pappers, May 1960). Not on the author's own sites. Word utopie is NOT in the book (only « dystopie » on p229). |
| 1964 | Tokyo summer / Innsbruck winter | vague | 1964 | voice | No bio tie found. vague is NOT in the 558; it appears only as a plural in the captured text. |
| 1968 | Mexico City summer / Grenoble winter | valable | 1968 | vote | No used bio tie; not printed. |
| 1972 | Munich summer / Sapporo winter | vampire | 1972 | wait | No used bio tie; not printed. |
| 1976 | Montreal summer / Innsbruck winter | vaseux | 1976 | want | No used bio tie; not printed. |
| 1980 | Moscow summer / Lake Placid winter | vedette | 1980 | wash | used or proposed in our packs / bios. WEAK. Enters Polytechnique, promo X80. High as a bio fact; word vedette is NOT in the book. Mapping is 1980, not 1984. |
| 1984 | Los Angeles summer / Sarajevo winter | véloce | 1984 | wave | used or proposed in our packs / bios. WEAK / unverified Télécom years. Word véloce is not in the book. Do not confuse with vedette (1980). |
| 1988 | Seoul summer / Calgary winter | venimeux | 1988 | wear | No used bio tie; not printed. |
| 1992 | Barcelona summer / Albertville winter | vernir | 1992 | wedding | Unverified (possible MBA end; Albertville has no sourced personal link). vernir not in the book. |
| 1994 | Lillehammer (winter; first staggered winter Games) | verser | 1994 | weird | used or proposed in our packs / bios. Author-side: return to France, joins RTL; DirecTV launch. Used in earlier year sweeps. verser is not in the book. |
| 1996 | Atlanta (summer) | veston | 1996 | west | used or proposed in our packs / bios. Author-side: TPS launch and Canal+ move. veston is not in the book. |
| 2000 | Sydney (summer) | vexer | 2000 | wheat | No used bio tie; not printed. |
| 2002 | Salt Lake City (winter) | viande | 2002 | when | No used bio tie; not printed. |
| 2004 | Athens (summer) | vidange | 2004 | whip | No used bio tie; not printed. |
| 2006 | Turin (winter) | vignette | 2006 | wide | No used bio tie; not printed. |
| 2008 | Beijing (summer) | vilain | 2008 | wife | No used bio tie; not printed. |
| 2010 | Vancouver (winter) | vinaigre | 2010 | will | No used bio tie; not printed. |
| 2012 | London (summer) | vipère | 2012 | window | used or proposed in our packs / bios. WEAK. First Bitcoin books and talks; leaves Ex Machina. High as a bio fact; word vipère is NOT in the book. |
| 2014 | Sochi (winter) | virtuose | 2014 | wing | used or proposed in our packs / bios. Medium: Bitcoin-Central renamed Paymium. virtuose not in the book. |
| 2016 | Rio (summer) | visage | 2016 | winner | No used bio tie; not printed. |
| 2020 | Tokyo (summer; held in 2021) | visuel | 2020 | wise | used or proposed in our packs / bios. Official Tokyo year; Games held in 2021. visuel not in the book. |
| 2024 | Paris (summer) | vitrine | 2024 | woman | used or proposed in our packs / bios. Book publication and Paris Games. High as a life event but a little circular. Word vitrine is not in the book. Dropped from the primary pair. Year digits appear in the book (p97, p264, p296, p298). |
| 2026 | Milano-Cortina (winter; scheduled) | vivipare | 2026 | wood | No used bio tie; not printed. |
| 2028 | Los Angeles (summer; scheduled) | voguer | 2028 | word | No used bio tie; not printed. |
| 2032 | Brisbane (summer; scheduled) | volaille | 2032 | worth | No used bio tie; not printed. |
| 2034 | Utah (winter; scheduled) | voltiger | 2034 | wreck | No used bio tie; not printed. |
| 2036 | summer, host not used in our packs | vorace | 2036 | wrist | No used bio tie; not printed. |
| 2042 | winter, host not used in our packs | wagon | 2042 | you | No used bio tie; not printed. |
| 2044 | summer, host not used in our packs | yacht | 2044 | youth | No used bio tie; not printed. |
| 2046 | winter, host not used in our packs | zénith | 2046 | zero | No used bio tie; not printed. |
| 2048 | summer, host not used in our packs | zoologie | 2048 | zoo | No used bio tie; not printed. |
| 2021 | Tokyo 2020 actually held (optional year) | vital | 2021 | wish | Optional only; not in the G25 50-year list. Optional only if « année olympique » may mean the year Tokyo 2020 was held. PSAN registration and a new Paymium company. Not in the G25 50-year list. vital is not in the book. |

`vague` (1964) is a special case: it is not in the 558 because only a plural was found. It is treated as absent for exact-form work.

### Other bio years that are not Olympic years

These ranks are years that show up in biographies or false bios, but they are **not** Olympic years, so they are not Section 2 candidates. Listed only so they are not mixed in by accident.

| Year | French | Rank | English | In book? | Note |
| --- | --- | --- | --- | --- | --- |
| 1965 | vaillant | 1965 | void | no | Figaro / Wikidata birth claim; after clue 11; conflicts with X80. `vaillant` not in the book. |
| 1974 | vapeur | 1974 | wall | yes | coinaute.com false birth year (« Né à Paris en 1974 »). The word `vapeur` is in the book once (p143), but 1974 is not an Olympic year. |
| 2005 | vidéo | 2005 | whisper | yes | Around the Orange period in some bios. `vidéo` is in the book once (p133). Not an Olympic year. |

## Section 3 — slot 17 (département / author’s name)

**Clue 3:** « Département d'origine. »

**Clue 11 (second sentence):** « Le 17e mot est en lien avec le nom de l'auteur. »

The usual combined reading is: the département most tied to the surname Noizat, then the BIP39 word whose rank equals that département number.

### Lock / prefer

- **LOCK / preferred:** `accepter` — rank 23, Creuse (23), the top INSEE cradle of « Noizat ». The word is in the book five times (p34, p102, p186, p193, p229). The author’s old pseudonym « Boussac » is also a Creuse town. This is the only reading that satisfies both clue 3 and clue 11 at once.
- The author has never said whether « département d'origine » means his own birthplace. No reliable source states where he was born. The Gouzon (Creuse) company sometimes attached to his registry file is a namesake trap, not proof that this Pierre lived there.
- Hunters often complain that the département clue and the name clue do not line up if 17 is taken as `pierre` alone.

### Name-related shortlist

| French | Rank | English | Status | In book? | Count | Pages | Why |
| --- | --- | --- | --- | --- | --- | --- | --- |
| accepter | 23 | actress | LOCK / preferred | yes | 5 | p34, p102, p186, p193, p229 | Creuse = 23, top INSEE cradle of the surname Noizat (1891–2000). Combines clue 3 (département) with clue 11 (name). Printed 5× in the book, including once at the opening of chapter 4 (p34). |
| abdiquer | 3 | able | open, weak | yes | 1 | p267 | Allier = 03, third INSEE cradle, spillover from northeast Creuse (Boussac / Gouzon), not an independent cradle. Printed once (p267, chapter 30). No public hunter post leads with this. |
| acteur | 36 | afford | open, not in book | no | — | — | Indre = 36, second INSEE cradle of the surname. The word is not in the captured book. |
| académie | 19 | across | open, weak | yes | 1 | p283 | Corrèze = 19, a département that borders Creuse. Printed once, end matter only (p283, bibliography). Geographic neighbour, not a surname cradle. |
| alchimie | 75 | announce | open, not in book | no | — | — | Paris = 75, only if département d'origine were a Paris birthplace. dallax implies Paris schooling (lycée Condorcet), not birth. coinaute's « Né à Paris en 1974 » is a false bio. Word not in the book. |
| agacer | 60 | alter | open, not in book | no | — | — | Oise = 60. A phonetic hunter stretch on the name, already logged as weak. Word not in the book. |
| amiral | 95 | armed | open, not in book | no | — | — | Val-d'Oise = 95. Same weak phonetic stretch. Word not in the book. |
| pierre | 1482 | rice | open, name-only | yes | 4 | p220, p251, p281 | The author's first name (clue 11 only; ignores clue 3). On the front cover and in the bio, always the given name, not the common noun « stone ». Hunters' common pick; prior D templates had 0 hits. |
| noisette | 1327 | place | open, not in book | no | — | — | Wordplay on Noizat ≈ noisette. Floated by hunters. In the French list (rank 1327) but not in the captured book. |
| querelle | 1580 | shell | open, not in book | no | — | — | Wordplay on Noizat → « noise » / querelle. In the French list (rank 1580) but not in the captured book. |
| creuser | 470 | deny | open, not in book | no | — | — | The verb of Creuse. Hunters noted that « creuse » is printed (p220, « creuse l'écart ») but that token is the verb form creuse, not the list word creuser. creuser itself is not in the 558. |
| accabler | 22 | actor | tested ±1, not in book | no | — | — | Rank 22, one below accepter. Not a département number that is tied to the name (Côtes-d'Armor is 22). Packed in recon30 as typo / 2015-style hand-error insurance. Not in the book. 0 hits. |
| acclamer | 24 | actual | tested ±1, not in book | no | — | — | Rank 24, one above accepter. Dordogne is département 24, which is not a Noizat cradle. Same recon30 insurance. Not in the book. 0 hits. |

### Wider catalogue: every book word whose rank is a département number

Most of these are almost certainly coincidences (for example `acheter` is rank 30 = Gard). They are listed so the catalogue is complete. They are **not** preferred for slot 17 unless a new name tie appears. Overseas codes 971–976 have no book hits in the 558.

| Dept | Département | French | Rank | English | Count | Pages | Name tie? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 03 | Allier | abdiquer | 3 | able | 1 | p267 | Allier cradle, weak |
| 05 | Hautes-Alpes | abolir | 5 | above | 2 | p215, p226 |  |
| 07 | Ardèche | aboutir | 7 | absorb | 3 | p30, p276, p293 |  |
| 14 | Calvados | absence | 14 | accuse | 19 | p78×2, p99, p125, p182, p186×4, p191×2, p209, p212×2, p218, p221×2, p224, p231 |  |
| 15 | Cantal | absolu | 15 | achieve | 6 | p48, p81, p133, p198×2, p264 |  |
| 16 | Charente | absurde | 16 | acid | 6 | p69, p186, p215×2, p224, p279 |  |
| 19 | Corrèze | académie | 19 | across | 1 | p283 | borders Creuse (Corrèze), weak |
| 23 | Creuse | accepter | 23 | actress | 5 | p34, p102, p186, p193, p229 | LOCK (Creuse) |
| 27 | Eure | accuser | 27 | addict | 1 | p78 |  |
| 29 | Finistère | achat | 29 | adjust | 7 | p88×2, p95, p104, p118, p264, p283 |  |
| 30 | Gard | acheter | 30 | admit | 12 | p72, p95, p107, p113, p130, p133×2, p151, p158 |  |
| 32 | Gers | acier | 32 | advance | 1 | p43 |  |
| 34 | Hérault | acquérir | 34 | aerobic | 4 | p95, p118, p154, p264 |  |
| 37 | Indre-et-Loire | actif | 37 | afraid | 2 | p151, p165 |  |
| 39 | Jura | adepte | 39 | age | 1 | p289 |  |
| 44 | Loire-Atlantique | admettre | 44 | air | 2 | p201, p293 |  |
| 46 | Lot | adopter | 46 | aisle | 3 | p262, p272, p289 |  |
| 49 | Maine-et-Loire | adresse | 49 | alcohol | 1 | p281 |  |
| 51 | Marne | adulte | 51 | alien | 3 | p15×2, p67 |  |
| 55 | Meuse | affaire | 55 | almost | 1 | p279 |  |
| 56 | Morbihan | affecter | 56 | alone | 1 | p50 |  |
| 57 | Moselle | affiche | 57 | alpha | 1 | p108 |  |
| 65 | Hautes-Pyrénées | agréable | 65 | amount | 1 | p267 |  |
| 67 | Bas-Rhin | aider | 67 | analyst | 1 | p233 |  |
| 70 | Haute-Saône | aimable | 70 | anger | 1 | p174 |  |
| 71 | Saône-et-Loire | aisance | 71 | angle | 2 | p72, p209 |  |
| 72 | Sarthe | ajouter | 72 | angry | 1 | p27 |  |
| 73 | Savoie | ajuster | 73 | animal | 4 | p86, p104, p116×2 |  |
| 76 | Seine-Maritime | alerte | 76 | annual | 1 | p212 |  |
| 89 | Yonne | amateur | 89 | arch | 1 | p165 |  |

## Section 4 — slots 18–19 (sommaire / table of contents)

The sommaire is on Everand p2 (right column, next to the cover) and p3 (left column). It was read by eye. Only **seven** headings are exact French BIP39 words. The other titles (`Liberté`, `Identité`, `Temps`, `Bitcoin`, `Inflation`, `Promesse`, and so on) are not in the French list, so they cannot be 18–19.

### Lock / prefer

- **Preferred pool (the one used in G24 / G25 / recon packs):** `amour`, `bonheur`, `économie`, `progrès`, `science` — 5 words, 20 ordered pairs, no repeats.
- **Wider sommaire pool:** the same five plus `énergie` and `monnaie` (they are in the sommaire, but `énergie` is already the preferred word 20 and `monnaie` is already a preferred word 13–14). That gives 7 words and 42 ordered pairs if repeats of the two reserved words are allowed, or 7×6 = 42 distinct-word pairs without a word repeating in 18–19.
- The 49-pair recon15 variant allowed a word to be used twice (`7×7` with repeats).
- Nothing in the sommaire is locked to a single pair. This block is small and has already been swept against many 1–17 frames, always 0 hits.

### The seven sommaire BIP39 words, in TOC order

| French | Rank | English | Status | Sommaire loc | Where in the TOC |
| --- | --- | --- | --- | --- | --- |
| énergie | 670 | father | in TOC, usually reserved for another slot | p2×3 | Book title on the sommaire page, and Partie I heading « Qu'est-ce que l'énergie ? », and chapter 4 title « Énergie » (p2, three exact prints in the sommaire column) |
| économie | 618 | essay | preferred 18–19 | p2 | Partie II heading « Économie et monnaie » (p2) |
| monnaie | 1265 | own | in TOC, usually reserved for another slot | p2×3 | Book title, and Partie II heading « Économie et monnaie », and chapter 11 title « Monnaie » (p2, three exact prints in the sommaire column) |
| progrès | 1555 | seat | preferred 18–19 | p2 | Chapter 12 title « Progrès » (p2) |
| amour | 97 | army | preferred 18–19 | p3 | Chapter 17 title « Amour » (p3) |
| bonheur | 261 | calm | preferred 18–19 | p3 | Chapter 18 title « Bonheur » (p3) |
| science | 1728 | subject | preferred 18–19 | p3 | Chapter 23 title « Science » (p3) |

## Section 5 — slots 20–21 (Energy and Monnaie chapters)

**Clue 7:** « 2 dans un chapitre qui traite d'un thème central du livre. »

**Clue 13 (original):** « Les 20e et 21e mots apparaissent au début d'un chapitre qui traite d'un thème central du livre. »

The book has both a clean pair of chapters and two larger parts:

- **Chapter 4** is titled « Énergie » and starts at Everand **p34** (ends p44, before chapter 5 at p45).
- **Chapter 11** is titled « Monnaie » and starts at **p108** (ends p135, before chapter 12 at p136).
- **Partie I**, « Qu'est-ce que l'énergie ? », is chapters 1–8, pages **p17–p77**.
- **Partie II**, « Économie et monnaie », is chapters 9–16, pages **p78–p170**.

Clue 13 points at the **start** of a central chapter, not at every word in the part. The full chapter and part catalogues below are the wider net (and the last-resort list you asked for). Body counts are lower bounds: many pages in these ranges were never photographed.

### Lock / prefer

- **LOCK / preferred:** `énergie` (rank 670 → EN `father`) then `physique` (rank 1478 → EN `reward`). These are the first two BIP39 words in the chapter 4 opening on p34: « Pourquoi écrire sur l'énergie ? C'est à la fois une abstraction et une réalité physique universelle… »
- **Open, chapter 11 opening (p108), in order of first appearance:** `monnaie` (#1265 → `own`), `pièce` (#1481 → `ribbon`), `métal` (#1238 → `one`), `mesure` (#1237 → `once`), `épargne` (#698 → `fire`), `argent` (#136 → `axis`), `cuivre` (#486 → `device`), `légal` (#1125 → `milk`), `papier` (#1424 → `rapid`), `dépenser` (#536 → `drill`). The current lock prefers chapter 4 because the book title leads with énergie; chapter 11 is the subtitle theme and was used as an alternative in earlier 20–21 sweeps (0 hits).
- **Open, chapter 9 Bitcoin opening (p78), also used in G26-a as a “first two words” alternative:** `monnaie`, `octobre`, `janvier`, `système`.
- `physique` is also printed inside the p116 table (chapter 11). That is the circularity: reserving it for 20–21 is what makes some 1–12 picture filters work. G20/G21 tested other 20–21 pairs and still missed.

### Tight catalogues — the two named chapters

#### Chapter 4 « Énergie » (p34–p44)

Everand p34–p44. Captured: 5 pages (p34, p37, p39, p41, p43). Missing: 6 pages (p35, p36, p38, p40, p42, p44). **68 unique exact BIP39 words** on the captured pages (lower bound).

| French | Rank | English | Captured pages in this range |
| --- | --- | --- | --- |
| accepter | 23 | actress | p34 |
| barrage | 210 | boss | p34 |
| charbon | 371 | comic | p34 |
| climat | 412 | cricket | p34 |
| émotion | 655 | fade | p34 |
| énergie | 670 | father | p34, p37, p39, p41, p43 |
| éthique | 740 | fragile | p34 |
| étude | 749 | frown | p34 |
| éviter | 755 | furnace | p34 |
| filière | 824 | group | p34 |
| ignorer | 1008 | law | p34 |
| impact | 1018 | left | p34 |
| nombreux | 1329 | plastic | p34 |
| perte | 1467 | resemble | p34 |
| physique | 1478 | reward | p34, p37, p39 |
| relatif | 1625 | slam | p34 |
| rester | 1649 | sock | p34 |
| sortir | 1794 | then | p34 |
| source | 1802 | thrive | p34 |
| unique | 1949 | vicious | p34 |
| article | 148 | bar | p37 |
| chaleur | 367 | column | p37, p39 |
| école | 617 | escape | p37 |
| esprit | 723 | fog | p37 |
| essence | 726 | follow | p37 |
| général | 903 | ignore | p37 |
| grand | 937 | insect | p37 |
| hélium | 970 | junior | p37 |
| langage | 1116 | merge | p37, p39 |
| libre | 1135 | miss | p37, p39 |
| limite | 1144 | moment | p37 |
| matière | 1211 | nuclear | p37 |
| médecin | 1220 | observe | p37 |
| mystère | 1295 | peace | p37 |
| nature | 1303 | people | p37 |
| niveau | 1322 | pioneer | p37, p39 |
| ouvrage | 1406 | quick | p37 |
| siècle | 1763 | sword | p37, p43 |
| tangible | 1853 | travel | p37 |
| travail | 1914 | upset | p37 |
| utile | 1959 | visit | p37, p39 |
| carbone | 336 | clarify | p39 |
| descente | 543 | duck | p39 |
| dioxyde | 568 | eight | p39 |
| exemple | 766 | garden | p39, p43 |
| exprimer | 777 | genre | p39 |
| isoler | 1068 | lyrics | p39 |
| libérer | 1134 | misery | p39 |
| lumière | 1173 | myth | p39 |
| mesure | 1237 | once | p39 |
| million | 1249 | orchard | p39 |
| moteur | 1274 | palace | p39 |
| oxygène | 1409 | quote | p39 |
| pratique | 1538 | scan | p39 |
| système | 1843 | town | p39 |
| capter | 333 | civil | p41, p43 |
| cycle | 494 | diet | p41 |
| espèce | 720 | fly | p41, p43 |
| explorer | 775 | general | p41 |
| milieu | 1248 | orbit | p41 |
| séquence | 1751 | suspect | p41 |
| acier | 32 | advance | p43 |
| échelle | 612 | erase | p43 |
| humain | 998 | lake | p43 |
| machine | 1179 | nation | p43 |
| métal | 1238 | one | p43 |
| service | 1757 | swear | p43 |
| tissu | 1886 | two | p43 |

#### Chapter 11 « Monnaie » (p108–p135)

Everand p108–p135. Captured: 12 pages (p108, p111, p113, p116, p118, p120, p123, p125, p128, p130, p133, p135). Missing: 16 pages (p109, p110, p112, p114, p115, p117, p119, p121, p122, p124, p126, p127, p129, p131, p132, p134). **130 unique exact BIP39 words** on the captured pages (lower bound).

| French | Rank | English | Captured pages in this range |
| --- | --- | --- | --- |
| affiche | 57 | alpha | p108 |
| argent | 136 | axis | p108, p116, p130 |
| assurer | 156 | beach | p108, p113, p116 |
| chose | 389 | correct | p108 |
| confier | 439 | cycle | p108 |
| crucial | 479 | design | p108 |
| cuivre | 486 | device | p108 |
| dépenser | 536 | drill | p108, p113 |
| énergie | 670 | father | p108, p111, p113, p116, p118, p123, p125, p130, p133, p135 |
| épargne | 698 | fire | p108, p118 |
| exécuter | 765 | garbage | p108 |
| exercer | 767 | garlic | p108 |
| financer | 829 | guide | p108, p128, p130 |
| histoire | 981 | kind | p108, p120, p123, p128 |
| légal | 1125 | milk | p108, p120 |
| mesure | 1237 | once | p108, p116, p133 |
| métal | 1238 | one | p108, p120 |
| monnaie | 1265 | own | p108, p111, p113, p116, p118, p120, p123, p125, p128, p130, p133 |
| papier | 1424 | rapid | p108 |
| parler | 1431 | ready | p108, p113, p130 |
| pièce | 1481 | ribbon | p108, p113, p123 |
| pouvoir | 1536 | say | p108, p111, p118, p128 |
| précieux | 1539 | scare | p108 |
| question | 1581 | sheriff | p108, p111, p113, p120, p123, p128, p133 |
| régalien | 1618 | sketch | p108 |
| richesse | 1662 | soul | p108 |
| siècle | 1763 | sword | p108 |
| social | 1778 | taste | p108, p128 |
| système | 1843 | town | p108, p113, p116, p120, p128, p130 |
| unique | 1949 | vicious | p108, p120, p123 |
| usage | 1955 | violin | p108, p118, p120, p123 |
| chapitre | 370 | comfort | p111 |
| harmonie | 967 | juice | p111 |
| phrase | 1477 | review | p111 |
| poésie | 1509 | route | p111 |
| revanche | 1658 | song | p111 |
| science | 1728 | subject | p111, p133 |
| travail | 1914 | upset | p111, p113, p116, p125, p130, p133 |
| univers | 1951 | video | p111 |
| acheter | 30 | admit | p113, p130, p133 |
| cadre | 310 | chase | p113, p125, p128 |
| futur | 888 | humble | p113, p116 |
| libérer | 1134 | misery | p113 |
| obtenir | 1354 | powder | p113, p118 |
| parvenir | 1437 | receive | p113 |
| payer | 1445 | region | p113 |
| période | 1463 | replace | p113, p120 |
| physique | 1478 | reward | p113, p116, p125 |
| propre | 1560 | seed | p113, p125 |
| réserve | 1645 | snow | p113, p116, p120, p125, p128 |
| service | 1757 | swear | p113, p116, p118, p130, p133 |
| tangible | 1853 | travel | p113 |
| théorie | 1878 | turkey | p113, p123 |
| ajuster | 73 | animal | p116 |
| central | 358 | coach | p116, p123, p128 |
| exemple | 766 | garden | p116 |
| fossile | 856 | helmet | p116 |
| manuel | 1199 | noise | p116 |
| miracle | 1256 | ostrich | p116 |
| nature | 1303 | people | p116, p118 |
| risque | 1670 | spawn | p116, p128 |
| source | 1802 | thrive | p116 |
| vision | 2018 | wire | p116 |
| achat | 29 | adjust | p118 |
| acquérir | 34 | aerobic | p118 |
| baguette | 194 | blouse | p118 |
| critère | 475 | deputy | p118 |
| échelle | 612 | erase | p118, p130 |
| enjeu | 679 | feel | p118, p133, p135 |
| envoyer | 694 | find | p118 |
| érosion | 715 | flock | p118 |
| grand | 937 | insect | p118 |
| groupe | 948 | island | p118, p135 |
| limite | 1144 | moment | p118, p123, p130 |
| liquide | 1150 | moral | p118, p120 |
| motif | 1275 | palm | p118, p133 |
| nouveau | 1336 | plunge | p118 |
| problème | 1551 | scrub | p118, p123 |
| public | 1568 | sentence | p118, p123 |
| voisin | 2030 | world | p118, p133 |
| carbone | 336 | clarify | p120 |
| espèce | 720 | fly | p120 |
| jaune | 1077 | make | p120 |
| objectif | 1349 | possible | p120 |
| remplir | 1632 | slogan | p120, p128 |
| stable | 1810 | timber | p120 |
| titre | 1888 | typical | p120, p125, p128 |
| usure | 1958 | visa | p120 |
| vouloir | 2039 | yard | p120 |
| cercle | 359 | coast | p123 |
| général | 903 | ignore | p123 |
| magique | 1182 | neck | p123, p130 |
| matière | 1211 | nuclear | p123 |
| mondial | 1263 | oven | p123, p133 |
| montagne | 1268 | oyster | p123 |
| peuple | 1472 | retire | p123 |
| réflexe | 1614 | situate | p123 |
| absence | 14 | accuse | p125 |
| appuyer | 129 | avoid | p125 |
| choisir | 388 | corn | p125, p128 |
| émission | 653 | face | p125 |
| étude | 749 | frown | p125 |
| imposer | 1021 | legend | p125 |
| jeton | 1080 | manage | p125 |
| niveau | 1322 | pioneer | p125, p130 |
| pratique | 1538 | scan | p125 |
| aveugle | 181 | bird | p128 |
| bénéfice | 221 | breeze | p128 |
| économie | 618 | essay | p128, p130 |
| logique | 1157 | mountain | p128 |
| présence | 1544 | science | p128 |
| sanction | 1711 | still | p128 |
| voter | 2038 | wrong | p128 |
| angle | 108 | aspect | p130 |
| trésor | 1917 | usage | p130 |
| absolu | 15 | achieve | p133 |
| chaleur | 367 | column | p133 |
| décider | 510 | distance | p133 |
| demander | 528 | draft | p133 |
| esprit | 723 | fog | p133 |
| humain | 998 | lake | p133 |
| labourer | 1105 | meat | p133 |
| matériel | 1210 | now | p133, p135 |
| négocier | 1312 | physical | p133 |
| nocif | 1324 | pistol | p133 |
| progrès | 1555 | seat | p133 |
| utile | 1959 | visit | p133 |
| vidéo | 2005 | whisper | p133 |
| attaque | 164 | behave | p135 |
| forcer | 852 | heavy | p135 |

### Wide catalogues — the two parts of the book

Use these only as a last-resort map of every Energy-part or Money-part word we have actually seen. Clue 13 does not say “anywhere in Partie I or II”.

#### Partie I « Qu'est-ce que l'énergie ? » — chapters 1–8 (p17–p77)

Everand p17–p77. Captured: 30 pages (p17, p18, p19, p22, p24, p25, p26, p27, p30, p32, p34, p37, p39, p41, p43, p45, p48, p50, p53, p55, p57, p59, p62, p64, p67, p69, p72, p73, p74, p77). Missing: 31 pages (p20, p21, p23, p28, p29, p31, p33, p35, p36, p38, p40, p42, p44, p46, p47, p49, p51, p52, p54, p56, p58, p60, p61, p63, p65, p66, p68, p70, p71, p75, p76). **207 unique exact BIP39 words** on the captured pages (lower bound).

| French | Rank | English | Captured pages in this range |
| --- | --- | --- | --- |
| chapitre | 370 | comfort | p17, p27 |
| échelle | 612 | erase | p17, p43, p64 |
| économie | 618 | essay | p17, p59, p62, p77 |
| énergie | 670 | father | p17, p18, p19, p27, p30, p32, p34, p37, p39, p41, p43, p45, … (23 pages) |
| mesure | 1237 | once | p17, p19, p24, p25, p30, p39, p45, p48, p50, p53, p59, p62, … (14 pages) |
| monnaie | 1265 | own | p17, p30, p59, p77 |
| optique | 1386 | pudding | p17 |
| richesse | 1662 | soul | p17, p57 |
| source | 1802 | thrive | p17, p19, p34, p45 |
| chaleur | 367 | column | p18, p19, p30, p37, p39, p48, p55 |
| libre | 1135 | miss | p18, p30, p37, p39, p48, p55 |
| système | 1843 | town | p18, p19, p22, p25, p27, p30, p39, p45, p48, p50, p55, p59, … (13 pages) |
| disposer | 572 | electric | p19 |
| exemple | 766 | garden | p19, p27, p30, p32, p39, p43, p45, p48, p50, p53, p57, p59, … (16 pages) |
| froid | 877 | horn | p19, p25, p26, p48 |
| niveau | 1322 | pioneer | p19, p30, p32, p37, p39, p50, p53, p55, p67, p72 |
| nombreux | 1329 | plastic | p19, p34, p50 |
| physique | 1478 | reward | p19, p34, p37, p39, p55, p67, p74 |
| prédire | 1540 | scatter | p19, p22, p26, p48 |
| revanche | 1658 | song | p19, p48 |
| théorie | 1878 | turkey | p19, p24, p27, p45, p62, p69 |
| travail | 1914 | upset | p19, p37, p50, p53, p55, p59 |
| vitesse | 2022 | witness | p19, p48, p59, p67, p69, p72, p74 |
| caisson | 313 | check | p22, p24 |
| étanche | 734 | forum | p22 |
| laisser | 1110 | melt | p22 |
| nature | 1303 | people | p24, p32, p37, p64, p72 |
| durable | 606 | entry | p25 |
| grand | 937 | insect | p25, p27, p37, p64 |
| observer | 1352 | pottery | p25, p55, p74 |
| stable | 1810 | timber | p25, p50 |
| ajouter | 72 | angry | p27 |
| article | 148 | bar | p27, p37 |
| chose | 389 | correct | p27, p64, p74 |
| cristal | 474 | depth | p27 |
| formuler | 854 | height | p27, p48 |
| général | 903 | ignore | p27, p37, p48 |
| aboutir | 7 | absorb | p30 |
| appareil | 126 | autumn | p30 |
| atome | 161 | beef | p30, p74 |
| capter | 333 | civil | p30, p41, p43, p53, p55, p64 |
| cercle | 359 | coast | p30 |
| choisir | 388 | corn | p30 |
| immobile | 1016 | leave | p30 |
| infini | 1035 | life | p30, p64, p72 |
| machine | 1179 | nation | p30, p43, p55 |
| moteur | 1274 | palace | p30, p32, p39 |
| précieux | 1539 | scare | p30, p59 |
| remarque | 1628 | slice | p30, p48, p55, p57 |
| rester | 1649 | sock | p30, p34 |
| voiture | 2031 | worry | p30 |
| propre | 1560 | seed | p32, p45, p72 |
| recevoir | 1604 | silent | p32, p50, p59 |
| univers | 1951 | video | p32, p64, p74 |
| accepter | 23 | actress | p34 |
| barrage | 210 | boss | p34 |
| charbon | 371 | comic | p34 |
| climat | 412 | cricket | p34 |
| émotion | 655 | fade | p34 |
| éthique | 740 | fragile | p34 |
| étude | 749 | frown | p34 |
| éviter | 755 | furnace | p34 |
| filière | 824 | group | p34 |
| ignorer | 1008 | law | p34, p55 |
| impact | 1018 | left | p34 |
| perte | 1467 | resemble | p34, p48, p55 |
| relatif | 1625 | slam | p34 |
| sortir | 1794 | then | p34, p64 |
| unique | 1949 | vicious | p34, p64 |
| école | 617 | escape | p37 |
| esprit | 723 | fog | p37, p57 |
| essence | 726 | follow | p37, p55 |
| hélium | 970 | junior | p37 |
| langage | 1116 | merge | p37, p39, p45, p72 |
| limite | 1144 | moment | p37, p53 |
| matière | 1211 | nuclear | p37, p69 |
| médecin | 1220 | observe | p37 |
| mystère | 1295 | peace | p37 |
| ouvrage | 1406 | quick | p37, p55, p57 |
| siècle | 1763 | sword | p37, p43 |
| tangible | 1853 | travel | p37 |
| utile | 1959 | visit | p37, p39, p62 |
| carbone | 336 | clarify | p39 |
| descente | 543 | duck | p39 |
| dioxyde | 568 | eight | p39 |
| exprimer | 777 | genre | p39 |
| isoler | 1068 | lyrics | p39 |
| libérer | 1134 | misery | p39, p45, p59, p62 |
| lumière | 1173 | myth | p39, p59, p69, p72, p74 |
| million | 1249 | orchard | p39 |
| oxygène | 1409 | quote | p39 |
| pratique | 1538 | scan | p39, p53, p55, p64, p72, p74 |
| cycle | 494 | diet | p41, p72 |
| espèce | 720 | fly | p41, p43, p64, p72 |
| explorer | 775 | general | p41, p45 |
| milieu | 1248 | orbit | p41, p45 |
| séquence | 1751 | suspect | p41 |
| acier | 32 | advance | p43 |
| humain | 998 | lake | p43, p55, p72 |
| métal | 1238 | one | p43 |
| service | 1757 | swear | p43 |
| tissu | 1886 | two | p43 |
| désert | 544 | dumb | p45 |
| partager | 1435 | rebuild | p45 |
| parvenir | 1437 | receive | p45 |
| pluie | 1506 | rotate | p45 |
| absolu | 15 | achieve | p48 |
| déplacer | 538 | drip | p48 |
| effort | 632 | exclude | p48 |
| évaluer | 751 | fruit | p48 |
| inscrire | 1047 | lizard | p48 |
| mélange | 1224 | ocean | p48, p64 |
| mérite | 1234 | olive | p48 |
| meuble | 1242 | open | p48 |
| nouveau | 1336 | plunge | p48, p64, p67, p69 |
| valise | 1969 | voyage | p48 |
| affecter | 56 | alone | p50 |
| atelier | 160 | become | p50 |
| avenir | 179 | bind | p50 |
| boutique | 274 | captain | p50 |
| éléphant | 642 | expand | p50 |
| équipe | 713 | flip | p50, p62 |
| évidence | 754 | funny | p50 |
| magasin | 1180 | nature | p50 |
| outil | 1404 | quarter | p50 |
| puiser | 1570 | service | p50 |
| rentrer | 1638 | smile | p50 |
| simple | 1770 | tag | p50, p53, p69 |
| voyage | 2040 | year | p50, p69, p72 |
| cadre | 310 | chase | p53 |
| danger | 499 | dinner | p53 |
| groupe | 948 | island | p53, p55, p57 |
| immuable | 1017 | lecture | p53 |
| logique | 1157 | mountain | p53 |
| méthode | 1240 | online | p53 |
| objectif | 1349 | possible | p53, p62 |
| paysage | 1446 | regret | p53 |
| présence | 1544 | science | p53 |
| proie | 1556 | second | p53 |
| question | 1581 | sheriff | p53 |
| rapide | 1594 | shrimp | p53, p72 |
| remise | 1630 | slight | p53 |
| binaire | 237 | budget | p55 |
| devenir | 554 | early | p55 |
| diminuer | 567 | egg | p55, p67 |
| obtenir | 1354 | powder | p55 |
| pouvoir | 1536 | say | p55, p72 |
| refaire | 1613 | sister | p55 |
| crucial | 479 | design | p57 |
| estime | 729 | force | p57 |
| mémoire | 1227 | off | p57, p67 |
| mensonge | 1231 | oil | p57 |
| rejeter | 1623 | skull | p57 |
| science | 1728 | subject | p57 |
| sommeil | 1787 | tent | p57, p69 |
| succès | 1823 | toilet | p57, p62 |
| titre | 1888 | typical | p57, p59 |
| cerveau | 363 | coil | p59, p69, p72 |
| frère | 872 | hollow | p59 |
| varier | 1975 | walnut | p59 |
| branche | 276 | carbon | p62 |
| critère | 475 | deputy | p62 |
| magique | 1182 | neck | p62, p74 |
| opérer | 1381 | prosper | p62 |
| opinion | 1382 | protect | p62 |
| public | 1568 | sentence | p62, p69 |
| chercher | 379 | consider | p64 |
| croire | 476 | derive | p64 |
| exister | 772 | gather | p64 |
| facile | 785 | ginger | p64 |
| flèche | 840 | happy | p64, p67, p69 |
| futur | 888 | humble | p64, p72 |
| hasard | 969 | jungle | p64 |
| lointain | 1158 | mouse | p64, p67, p69 |
| problème | 1551 | scrub | p64 |
| séparer | 1750 | survey | p64 |
| temporel | 1866 | truck | p64 |
| adulte | 51 | alien | p67 |
| bonheur | 261 | calm | p67 |
| enfance | 671 | fatigue | p67 |
| montagne | 1268 | oyster | p67 |
| semaine | 1743 | supply | p67, p69 |
| vertu | 1995 | welcome | p67 |
| absurde | 16 | acid | p69 |
| aveugle | 181 | bird | p69 |
| jeunesse | 1082 | mango | p69 |
| parler | 1431 | ready | p69 |
| période | 1463 | replace | p69 |
| petit | 1470 | response | p69 |
| racine | 1585 | ship | p69 |
| acheter | 30 | admit | p72 |
| aisance | 71 | angle | p72 |
| central | 358 | coach | p72 |
| dialogue | 558 | east | p72 |
| horloge | 991 | knock | p72 |
| paradoxe | 1427 | rather | p72 |
| réaliser | 1602 | sight | p72 |
| reculer | 1609 | simple | p72 |
| régulier | 1621 | skin | p72 |
| remonter | 1631 | slim | p72 |
| rythme | 1698 | stage | p72 |
| signal | 1767 | system | p72 |
| décrire | 513 | divorce | p74 |
| domaine | 581 | embrace | p74 |
| géant | 899 | icon | p74 |
| primitif | 1547 | scout | p74 |
| usage | 1955 | violin | p74 |

#### Partie II « Économie et monnaie » — chapters 9–16 (p78–p170)

Everand p78–p170. Captured: 41 pages (p78, p81, p83, p86, p88, p91, p92, p95, p97, p99, p102, p104, p107, p108, p111, p113, p116, p118, p120, p123, p125, p128, p130, p133, p135, p136, p139, p141, p143, p146, … (41 pages)). Missing: 52 pages (p79, p80, p82, p84, p85, p87, p89, p90, p93, p94, p96, p98, p100, p101, p103, p105, p106, p109, p110, p112, p114, p115, p117, p119, p121, p122, p124, p126, p127, p129, p131, p132, p134, p137, p138, p140, p142, p144, p145, p147, … (52 pages)). **263 unique exact BIP39 words** on the captured pages (lower bound).

| French | Rank | English | Captured pages in this range |
| --- | --- | --- | --- |
| absence | 14 | accuse | p78, p99, p125 |
| accuser | 27 | addict | p78 |
| anarchie | 104 | artefact | p78 |
| attaque | 164 | behave | p78, p135 |
| critère | 475 | deputy | p78, p118 |
| décider | 510 | distance | p78, p107, p133, p143, p165, p167 |
| échelle | 612 | erase | p78, p97, p118, p130, p139 |
| économie | 618 | essay | p78, p83, p88, p97, p99, p104, p107, p128, p130, p143, p156 |
| énergie | 670 | father | p78, p81, p83, p86, p92, p97, p99, p102, p104, p108, p111, p113, … (32 pages) |
| exemple | 766 | garden | p78, p83, p99, p104, p116, p141, p143, p146, p151, p154, p162, p165, … (13 pages) |
| janvier | 1074 | mail | p78 |
| libre | 1135 | miss | p78, p167 |
| limite | 1144 | moment | p78, p95, p118, p123, p130 |
| monnaie | 1265 | own | p78, p81, p83, p86, p88, p92, p95, p97, p99, p102, p104, p107, … (33 pages) |
| octobre | 1359 | prefer | p78 |
| physique | 1478 | reward | p78, p92, p113, p116, p125, p136, p141, p146, p149, p160 |
| pouvoir | 1536 | say | p78, p81, p83, p88, p91, p97, p104, p108, p111, p118, p128, p139, … (14 pages) |
| problème | 1551 | scrub | p78, p86, p104, p107, p118, p123, p141, p143, p156 |
| racine | 1585 | ship | p78, p143 |
| service | 1757 | swear | p78, p81, p88, p92, p97, p104, p113, p116, p118, p130, p133, p151, … (15 pages) |
| situer | 1776 | target | p78, p162, p165 |
| social | 1778 | taste | p78, p108, p128, p149 |
| succès | 1823 | toilet | p78, p154 |
| système | 1843 | town | p78, p81, p83, p88, p97, p108, p113, p116, p120, p128, p130, p136, … (18 pages) |
| théorie | 1878 | turkey | p78, p113, p123, p149 |
| travail | 1914 | upset | p78, p81, p83, p92, p102, p104, p111, p113, p116, p125, p130, p133, … (20 pages) |
| absolu | 15 | achieve | p81, p133 |
| climat | 412 | cricket | p81 |
| devenir | 554 | early | p81, p88 |
| diminuer | 567 | egg | p81, p86, p107 |
| domaine | 581 | embrace | p81 |
| étatique | 735 | forward | p81 |
| facile | 785 | ginger | p81, p92 |
| financer | 829 | guide | p81, p107, p108, p128, p130 |
| fossile | 856 | helmet | p81, p83, p99, p116, p165 |
| fusion | 887 | human | p81, p83 |
| futur | 888 | humble | p81, p99, p113, p116, p151 |
| position | 1525 | salon | p81, p86 |
| progrès | 1555 | seat | p81, p102, p104, p133, p136, p141, p154, p167 |
| public | 1568 | sentence | p81, p88, p99, p118, p123, p151 |
| source | 1802 | thrive | p81, p83, p95, p116, p158, p160 |
| chose | 389 | correct | p83, p91, p107, p108, p146, p158, p162 |
| déplacer | 538 | drip | p83 |
| désert | 544 | dumb | p83, p154 |
| émission | 653 | face | p83, p92, p95, p125 |
| étoile | 744 | friend | p83 |
| fameux | 789 | glad | p83 |
| humain | 998 | lake | p83, p133, p146 |
| matière | 1211 | nuclear | p83, p123, p146, p162 |
| obtenir | 1354 | powder | p83, p86, p113, p118, p141, p169 |
| rivière | 1673 | speed | p83 |
| signal | 1767 | system | p83 |
| utile | 1959 | visit | p83, p133, p151, p154, p156, p162, p165, p167 |
| ajuster | 73 | animal | p86, p104, p116 |
| enjeu | 679 | feel | p86, p118, p133, p135, p139, p146, p149, p160 |
| éviter | 755 | furnace | p86, p97, p169 |
| gagner | 889 | humor | p86, p141 |
| histoire | 981 | kind | p86, p88, p108, p120, p123, p128 |
| imposer | 1021 | legend | p86, p97, p125 |
| niveau | 1322 | pioneer | p86, p92, p102, p125, p130, p139, p146 |
| perte | 1467 | resemble | p86, p104, p107 |
| réaliser | 1602 | sight | p86, p151 |
| remarque | 1628 | slice | p86, p139, p141 |
| réserve | 1645 | snow | p86, p88, p99, p113, p116, p120, p125, p128 |
| richesse | 1662 | soul | p86, p97, p108, p143, p167 |
| union | 1948 | vibrant | p86, p102 |
| uranium | 1952 | view | p86 |
| achat | 29 | adjust | p88, p95, p104, p118 |
| chapitre | 370 | comfort | p88, p111 |
| diviser | 576 | elevator | p88 |
| maison | 1187 | nephew | p88 |
| mondial | 1263 | oven | p88, p123, p133 |
| motif | 1275 | palm | p88, p118, p133, p160 |
| parole | 1432 | real | p88 |
| peuple | 1472 | retire | p88, p92, p123, p143 |
| question | 1581 | sheriff | p88, p108, p111, p113, p120, p123, p128, p133, p141, p146, p149, p162 |
| usage | 1955 | violin | p88, p95, p99, p108, p118, p120, p123 |
| vétuste | 1998 | whale | p88 |
| bancaire | 201 | boil | p91, p92, p97, p162, p167 |
| dépenser | 536 | drill | p91, p108, p113 |
| disposer | 572 | electric | p91 |
| objectif | 1349 | possible | p91, p102, p120, p136 |
| revanche | 1658 | song | p91, p111, p143 |
| armement | 139 | bacon | p92 |
| banquier | 205 | book | p92, p99 |
| chercher | 379 | consider | p92 |
| exister | 772 | gather | p92, p162 |
| extraire | 780 | gesture | p92, p141 |
| période | 1463 | replace | p92, p97, p113, p120 |
| pièce | 1481 | ribbon | p92, p108, p113, p123, p146 |
| pratique | 1538 | scan | p92, p97, p104, p125, p141, p169 |
| risque | 1670 | spawn | p92, p107, p116, p128, p154, p156 |
| acheter | 30 | admit | p95, p107, p113, p130, p133, p151, p158 |
| acquérir | 34 | aerobic | p95, p118, p154 |
| ampleur | 100 | arrest | p95 |
| bourse | 272 | capable | p95, p156 |
| général | 903 | ignore | p95, p123, p160 |
| meilleur | 1223 | occur | p95, p139 |
| mesure | 1237 | once | p95, p102, p108, p116, p133, p139, p146, p149, p160, p162 |
| nature | 1303 | people | p95, p116, p118, p160 |
| ouvrage | 1406 | quick | p95 |
| payer | 1445 | region | p95, p99, p113, p154 |
| petit | 1470 | response | p95 |
| posséder | 1526 | salt | p95 |
| unique | 1949 | vicious | p95, p97, p108, p120, p123 |
| chiffre | 382 | cook | p97 |
| emprise | 660 | fame | p97, p141 |
| aspect | 149 | barely | p99 |
| cadre | 310 | chase | p99, p113, p125, p128 |
| demander | 528 | draft | p99, p133 |
| différer | 561 | ecology | p99 |
| durable | 606 | entry | p99, p136 |
| femme | 806 | gorilla | p99, p102, p139 |
| inutile | 1059 | lounge | p99, p167 |
| logique | 1157 | mountain | p99, p128, p165 |
| néfaste | 1309 | phone | p99 |
| prédire | 1540 | scatter | p99 |
| siècle | 1763 | sword | p99, p108, p143, p154 |
| sortir | 1794 | then | p99, p102 |
| ubuesque | 1943 | version | p99 |
| vision | 2018 | wire | p99, p116, p167 |
| accepter | 23 | actress | p102 |
| assurer | 156 | beach | p102, p108, p113, p116, p141, p154 |
| cercle | 359 | coast | p102, p123, p167 |
| correct | 452 | debris | p102 |
| décembre | 508 | disorder | p102 |
| devoir | 556 | earth | p102 |
| école | 617 | escape | p102 |
| espèce | 720 | fly | p102, p120, p136 |
| espoir | 722 | focus | p102 |
| garantir | 893 | hurdle | p102 |
| opinion | 1382 | protect | p102 |
| parler | 1431 | ready | p102, p108, p113, p130, p141, p154 |
| protéger | 1562 | segment | p102, p160, p167 |
| puiser | 1570 | service | p102 |
| résoudre | 1647 | soccer | p102 |
| argent | 136 | axis | p104, p107, p108, p116, p130 |
| bilan | 234 | brush | p104, p151, p154, p162, p165 |
| circuler | 398 | coyote | p104 |
| enrichir | 683 | fetch | p104 |
| magique | 1182 | neck | p104, p123, p130 |
| rapide | 1594 | shrimp | p104 |
| grand | 937 | insect | p107, p118, p162 |
| montagne | 1268 | oyster | p107, p123, p154 |
| nouveau | 1336 | plunge | p107, p118 |
| observer | 1352 | pottery | p107 |
| trésor | 1917 | usage | p107, p130, p151 |
| affiche | 57 | alpha | p108 |
| confier | 439 | cycle | p108 |
| crucial | 479 | design | p108 |
| cuivre | 486 | device | p108, p141 |
| épargne | 698 | fire | p108, p118 |
| exécuter | 765 | garbage | p108 |
| exercer | 767 | garlic | p108 |
| légal | 1125 | milk | p108, p120 |
| métal | 1238 | one | p108, p120, p141 |
| papier | 1424 | rapid | p108 |
| précieux | 1539 | scare | p108 |
| régalien | 1618 | sketch | p108 |
| harmonie | 967 | juice | p111 |
| phrase | 1477 | review | p111 |
| poésie | 1509 | route | p111 |
| science | 1728 | subject | p111, p133, p160 |
| univers | 1951 | video | p111 |
| libérer | 1134 | misery | p113, p167 |
| parvenir | 1437 | receive | p113 |
| propre | 1560 | seed | p113, p125 |
| tangible | 1853 | travel | p113 |
| central | 358 | coach | p116, p123, p128, p136 |
| manuel | 1199 | noise | p116 |
| miracle | 1256 | ostrich | p116 |
| baguette | 194 | blouse | p118, p158, p160 |
| envoyer | 694 | find | p118, p167 |
| érosion | 715 | flock | p118 |
| groupe | 948 | island | p118, p135 |
| liquide | 1150 | moral | p118, p120 |
| voisin | 2030 | world | p118, p133 |
| carbone | 336 | clarify | p120, p139, p165 |
| jaune | 1077 | make | p120 |
| remplir | 1632 | slogan | p120, p128 |
| stable | 1810 | timber | p120, p154 |
| titre | 1888 | typical | p120, p125, p128, p156 |
| usure | 1958 | visa | p120 |
| vouloir | 2039 | yard | p120 |
| réflexe | 1614 | situate | p123 |
| appuyer | 129 | avoid | p125 |
| choisir | 388 | corn | p125, p128 |
| étude | 749 | frown | p125 |
| jeton | 1080 | manage | p125 |
| aveugle | 181 | bird | p128 |
| bénéfice | 221 | breeze | p128, p151, p167 |
| présence | 1544 | science | p128, p146 |
| sanction | 1711 | still | p128 |
| voter | 2038 | wrong | p128 |
| angle | 108 | aspect | p130 |
| chaleur | 367 | column | p133 |
| esprit | 723 | fog | p133, p154 |
| labourer | 1105 | meat | p133, p162 |
| matériel | 1210 | now | p133, p135 |
| négocier | 1312 | physical | p133 |
| nocif | 1324 | pistol | p133 |
| vidéo | 2005 | whisper | p133 |
| forcer | 852 | heavy | p135 |
| arriver | 144 | ball | p136 |
| enfance | 671 | fatigue | p136 |
| erreur | 716 | floor | p136 |
| fléau | 839 | hand | p136 |
| guide | 954 | jaguar | p136 |
| nombreux | 1329 | plastic | p136, p146, p151 |
| soleil | 1783 | tell | p136, p165 |
| décrire | 513 | divorce | p139 |
| dioxyde | 568 | eight | p139 |
| élève | 643 | expect | p139, p143 |
| goutte | 933 | innocent | p139 |
| impact | 1018 | left | p139, p146 |
| pénurie | 1458 | renew | p139, p146 |
| surface | 1831 | tooth | p139 |
| élargir | 639 | exist | p141 |
| humble | 999 | lamp | p141 |
| machine | 1179 | nation | p143 |
| moteur | 1274 | palace | p143 |
| vapeur | 1974 | wall | p143 |
| calculer | 314 | cheese | p146, p160 |
| fourmi | 861 | high | p146 |
| homogène | 985 | kitchen | p146 |
| soldat | 1782 | team | p146 |
| vertu | 1995 | welcome | p146 |
| estime | 729 | force | p149 |
| infini | 1035 | life | p149 |
| actif | 37 | afraid | p151, p165 |
| désigner | 545 | dune | p151 |
| horizon | 990 | knife | p151 |
| langage | 1116 | merge | p151 |
| lointain | 1158 | mouse | p151 |
| temporel | 1866 | truck | p151 |
| capable | 329 | cinnamon | p154 |
| classe | 408 | cream | p154 |
| exact | 758 | gadget | p154 |
| hasard | 969 | jungle | p154 |
| maintien | 1185 | neglect | p154 |
| mémoire | 1227 | off | p154 |
| jugement | 1093 | mass | p156 |
| suspect | 1837 | tortoise | p156 |
| indice | 1030 | level | p158, p160 |
| intuitif | 1058 | loud | p160 |
| lumière | 1173 | myth | p160 |
| vitesse | 2022 | witness | p160, p162 |
| double | 595 | engage | p162 |
| fluctuer | 845 | hat | p162 |
| meuble | 1242 | open | p162 |
| plafond | 1495 | river | p162 |
| amateur | 89 | arch | p165 |
| dicter | 560 | echo | p165 |
| opérer | 1381 | prosper | p165 |
| pluie | 1506 | rotate | p165 |
| capter | 333 | civil | p167 |
| exprimer | 777 | genre | p167 |
| million | 1249 | orchard | p167 |
| moderne | 1261 | outside | p167 |
| recruter | 1608 | similar | p167 |
| barque | 209 | borrow | p169 |
| bateau | 214 | boy | p169 |
| finir | 830 | guilt | p169 |

## Counts

| Section | Slots needed | Unique exact candidates in this file | Notes |
|---|---|---:|---|
| 1 picture pages | 14 | 166 | 30 of them appear inside a picture; the rest are same-page text, sommaire-on-p2, p5 title, or back-cover blurb |
| 2 Olympic years | 2 | 10 in the book (40 official year-words absent, plus `vital` / 2021) | Only `vision` and `vitesse` are both in-book and bio-tied |
| 3 département / name | 1 | 31 in the book (shortlist + every in-book département-number word) | Only `accepter` is the preferred lock |
| 4 sommaire | 2 | 7 | All seven TOC BIP39 words; preferred pool is five |
| 5 Energy / Monnaie | 2 | tight (ch4 ∪ ch11): 170; wide (Partie I ∪ II): 351 | Preferred is just `énergie` + `physique` |
| Whole captured book | — | 558 | Lower bound; 159 Everand pages not photographed |

### Words in Section 1 that also appear in Section 4 or Section 5

**Section 1 ∩ Section 4 (sommaire words that also sit on a picture page)** (6):

`amour` is the only sommaire BIP39 word that does **not** also appear on a picture page (or the back-cover blurb) in the captured set.


| French | Rank | English | Sections | Section 1 locations (short) |
| --- | --- | --- | --- | --- |
| bonheur | 261 | calm | S1, S4, S5-wide | body p67 |
| économie | 618 | essay | S1, S4, S5-tight, S5-wide | body p17; sommaire heading on p2 (next to the cover, not inside it); back-cover blurb (print only; running text) |
| énergie | 670 | father | S1, S4, S5-tight, S5-wide | inside p17; inside p2; inside p37×6; inside p116×5 |
| monnaie | 1265 | own | S1, S4, S5-tight, S5-wide | inside p2; body p95×4; body p151; body p154×2 |
| progrès | 1555 | seat | S1, S4, S5-tight, S5-wide | body p154; sommaire heading on p2 (next to the cover, not inside it) |
| science | 1728 | subject | S1, S4, S5-tight, S5-wide | body p244; back-cover blurb (print only; running text) |

**Section 1 ∩ Section 5 tight (also in chapter 4 or chapter 11)** (84):

| French | Rank | English | Sections | Section 1 locations (short) |
| --- | --- | --- | --- | --- |
| achat | 29 | adjust | S1, S3, S5-tight, S5-wide | body p95 |
| acheter | 30 | admit | S1, S3, S5-tight, S5-wide | inside p158×2; caption p158; body p95; body p151 |
| acquérir | 34 | aerobic | S1, S3, S5-tight, S5-wide | body p95; body p154 |
| ajuster | 73 | animal | S1, S3, S5-tight, S5-wide | body p116×2 |
| angle | 108 | aspect | S1, S5-tight, S5-wide | body p244 |
| appuyer | 129 | avoid | S1, S5-tight, S5-wide | body p244 |
| argent | 136 | axis | S1, S5-tight, S5-wide | body p116 |
| article | 148 | bar | S1, S5-tight, S5-wide | body p37 |
| assurer | 156 | beach | S1, S5-tight, S5-wide | body p154; body p116×2 |
| baguette | 194 | blouse | S1, S5-tight, S5-wide | inside p158×3; caption p158; body p158 |
| bénéfice | 221 | breeze | S1, S5-tight, S5-wide | body p151×2 |
| capter | 333 | civil | S1, S5-tight, S5-wide | body p41 |
| carbone | 336 | clarify | S1, S5-tight, S5-wide | body p165×2 |
| central | 358 | coach | S1, S5-tight, S5-wide | body p116 |
| chaleur | 367 | column | S1, S5-tight, S5-wide | body p291; body p37 |
| chapitre | 370 | comfort | S1, S5-tight, S5-wide | body p17 |
| chose | 389 | correct | S1, S5-tight, S5-wide | body p158×3; body p74 |
| cycle | 494 | diet | S1, S5-tight, S5-wide | body p41×2 |
| décider | 510 | distance | S1, S5-tight, S5-wide | body p165 |
| échelle | 612 | erase | S1, S5-tight, S5-wide | inside p17 |
| école | 617 | escape | S1, S5-tight, S5-wide | body p37 |
| économie | 618 | essay | S1, S4, S5-tight, S5-wide | body p17; sommaire heading on p2 (next to the cover, not inside it); back-cover blurb (print only; running text) |
| émission | 653 | face | S1, S5-tight, S5-wide | body p95 |
| énergie | 670 | father | S1, S4, S5-tight, S5-wide | inside p17; inside p2; inside p37×6; inside p116×5 |
| espèce | 720 | fly | S1, S5-tight, S5-wide | body p41×2 |
| esprit | 723 | fog | S1, S5-tight, S5-wide | body p154; body p37 |
| essence | 726 | follow | S1, S5-tight, S5-wide | body p37 |
| exemple | 766 | garden | S1, S5-tight, S5-wide | body p151; body p154; body p165; body p50 |
| explorer | 775 | general | S1, S5-tight, S5-wide | body p41 |
| fossile | 856 | helmet | S1, S5-tight, S5-wide | inside p116; body p165 |
| futur | 888 | humble | S1, S5-tight, S5-wide | body p151; body p116; body p244 |
| général | 903 | ignore | S1, S5-tight, S5-wide | body p95; body p37 |
| grand | 937 | insect | S1, S5-tight, S5-wide | body p37; body p25×2 |
| groupe | 948 | island | S1, S5-tight, S5-wide | body p244 |
| hélium | 970 | junior | S1, S5-tight, S5-wide | body p37 |
| humain | 998 | lake | S1, S5-tight, S5-wide | body p244×2 |
| langage | 1116 | merge | S1, S5-tight, S5-wide | body p151; body p291; body p37 |
| libre | 1135 | miss | S1, S5-tight, S5-wide | inside p37; body p37×3 |
| limite | 1144 | moment | S1, S5-tight, S5-wide | body p95; body p37 |
| logique | 1157 | mountain | S1, S5-tight, S5-wide | body p165 |
| lumière | 1173 | myth | S1, S5-tight, S5-wide | body p74 |
| magique | 1182 | neck | S1, S5-tight, S5-wide | body p74 |
| manuel | 1199 | noise | S1, S5-tight, S5-wide | inside p116 |
| matière | 1211 | nuclear | S1, S5-tight, S5-wide | body p37×3 |
| médecin | 1220 | observe | S1, S5-tight, S5-wide | body p37 |
| mesure | 1237 | once | S1, S5-tight, S5-wide | inside p95; inside p24; caption p25; body p67 |
| milieu | 1248 | orbit | S1, S5-tight, S5-wide | body p41 |
| miracle | 1256 | ostrich | S1, S5-tight, S5-wide | body p116×2 |
| monnaie | 1265 | own | S1, S4, S5-tight, S5-wide | inside p2; body p95×4; body p151; body p154×2 |
| montagne | 1268 | oyster | S1, S5-tight, S5-wide | body p154; body p67 |
| motif | 1275 | palm | S1, S5-tight, S5-wide | body p244 |
| mystère | 1295 | peace | S1, S5-tight, S5-wide | body p37 |
| nature | 1303 | people | S1, S5-tight, S5-wide | body p95; body p116; body p244; body p37 |
| niveau | 1322 | pioneer | S1, S5-tight, S5-wide | body p67×2; body p50; body p37 |
| nombreux | 1329 | plastic | S1, S5-tight, S5-wide | inside p50; body p151 |
| nouveau | 1336 | plunge | S1, S5-tight, S5-wide | body p67 |
| ouvrage | 1406 | quick | S1, S5-tight, S5-wide | body p95; body p37 |
| parler | 1431 | ready | S1, S5-tight, S5-wide | body p154 |
| payer | 1445 | region | S1, S5-tight, S5-wide | body p95; body p154 |
| physique | 1478 | reward | S1, S5-tight, S5-wide | inside p116; body p67; body p291×2; body p37 |
| pratique | 1538 | scan | S1, S5-tight, S5-wide | body p74 |
| progrès | 1555 | seat | S1, S4, S5-tight, S5-wide | body p154; sommaire heading on p2 (next to the cover, not inside it) |
| propre | 1560 | seed | S1, S5-tight, S5-wide | body p244 |
| public | 1568 | sentence | S1, S5-tight, S5-wide | body p151; back-cover blurb×2 (print only; running text) |
| réserve | 1645 | snow | S1, S5-tight, S5-wide | body p116 |
| rester | 1649 | sock | S1, S5-tight, S5-wide | body p244 |
| richesse | 1662 | soul | S1, S5-tight, S5-wide | body p17×2 |
| risque | 1670 | spawn | S1, S5-tight, S5-wide | body p154; body p116×2 |
| science | 1728 | subject | S1, S4, S5-tight, S5-wide | body p244; back-cover blurb (print only; running text) |
| séquence | 1751 | suspect | S1, S5-tight, S5-wide | inside p41 |
| service | 1757 | swear | S1, S5-tight, S5-wide | body p151; body p116 |
| siècle | 1763 | sword | S1, S5-tight, S5-wide | body p154; body p37 |
| source | 1802 | thrive | S1, S5-tight, S5-wide | inside p158; inside p95; inside p17; inside p116 |
| stable | 1810 | timber | S1, S5-tight, S5-wide | body p154; body p50; body p25×2 |
| système | 1843 | town | S1, S5-tight, S5-wide | body p165; body p67×5; body p50×4; body p116×3 |
| tangible | 1853 | travel | S1, S5-tight, S5-wide | body p37 |
| théorie | 1878 | turkey | S1, S5-tight, S5-wide | body p291×2; body p24; back-cover blurb (print only; running text) |
| travail | 1914 | upset | S1, S5-tight, S5-wide | inside p158×2; inside p116; caption p158; body p158 |
| trésor | 1917 | usage | S1, S5-tight, S5-wide | body p151 |
| unique | 1949 | vicious | S1, S5-tight, S5-wide | body p95 |
| univers | 1951 | video | S1, S5-tight, S5-wide | body p74×5 |
| usage | 1955 | violin | S1, S5-tight, S5-wide | body p95; body p291; body p74 |
| utile | 1959 | visit | S1, S5-tight, S5-wide | body p151; body p154×2; body p165×4; body p37 |
| vision | 2018 | wire | S1, S2, S5-tight, S5-wide | body p116 |

Section 1 ∩ Section 5 wide (also anywhere in Partie I or II): **150** words. That is most of Section 1, because many picture pages themselves sit in those two parts. The tight overlap above is the useful one.

**Other useful overlaps:**

- Section 2 ∩ Section 1 (year-words also on a picture page): `vision`, `vitesse`, `voyage`.
- Section 2 ∩ Section 5 tight: `vision`, `voisin`, `voter`.
- Section 3 preferred `accepter` is in chapter 4 (p34 opening page), so it is also in Section 5 tight. It is not on a picture page.
- Section 4 ∩ Section 5 tight: `économie`, `énergie`, `monnaie`, `progrès`, `science`.

### Orphans — in the book, but in none of the five sections

A word is an orphan here if it is in the 558 and is not in Section 1, not an Olympic-year word, not a Section 3 département/name catalogue word, not a sommaire word, and not in the **wide** Energy/Monnaie parts (p17–p170).

- Orphans against the wide Section 5: **176** words.
- Orphans if Section 5 is only chapters 4 and 11 (tight): **283** words — too many to list, because most of Partie I/II would fall out. Top 20 of that tight-orphan list by frequency are included second, for honesty.

#### Wide orphans: 176 words — top 20 by frequency

| French | Rank | English | Count | Body pages | Other |
| --- | --- | --- | --- | --- | --- |
| famille | 790 | glance | 5 | p203, p224, p267×2, p270 |  |
| membre | 1226 | odor | 5 | p186, p215×2, p231, p241 |  |
| résultat | 1650 | soda | 5 | p179, p212, p221, p229, p296 | end matter (p281–p298): p296:1 |
| époque | 708 | flash | 4 | p7, p270, p286×2 | end matter (p281–p298): p286:2 |
| illusion | 1011 | layer | 4 | p207, p226, p229, p276 |  |
| lecture | 1124 | midnight | 4 | p6, p7, p193, p204 |  |
| sphère | 1808 | tiger | 4 | p201, p249, p259, p262 | not printed on the front cover; the half-sphere is only a graphic (figures.json  |
| talent | 1848 | tragic | 4 | p7, p186, p221, p264 |  |
| ancien | 106 | artwork | 3 | p198, p204, p209 |  |
| arbitre | 132 | away | 3 | p236×3 |  |
| canal | 324 | chronic | 3 | p286×2, p289 | exact form found only in end matter (p281+) |
| censurer | 357 | clutch | 3 | p215×2, p218 |  |
| débattre | 502 | dirt | 3 | p7, p256, p279 |  |
| douter | 597 | enhance | 3 | p186, p204×2 |  |
| effacer | 629 | excess | 3 | p201, p224×2 |  |
| électron | 640 | exit | 3 | p191×2, p212 |  |
| heureux | 977 | key | 3 | p176×2, p264 |  |
| négation | 1310 | photo | 3 | p186, p198, p272 |  |
| olivier | 1372 | problem | 3 | p226, p231, p283 | end matter (p281–p298): p283:1 |
| sagesse | 1704 | stay | 3 | p185, p224×2 |  |

The top 20 are first. The complete list of 176 follows immediately after. A word is a wide orphan if it is in the 558 and is not an in-book row of TSV sections 1, 2 (`IN_BOOK`), 3, 4 or 5. (The TSV also contains some Section 2 and Section 3 words that are *not* in the book; those are not orphans, they were just never printed.)


#### Wide orphans, complete list (176)

| French | Rank | English | Count | Body pages | Other |
| --- | --- | --- | --- | --- | --- |
| famille | 790 | glance | 5 | p203, p224, p267×2, p270 |  |
| membre | 1226 | odor | 5 | p186, p215×2, p231, p241 |  |
| résultat | 1650 | soda | 5 | p179, p212, p221, p229, p296 | end matter (p281–p298): p296:1 |
| époque | 708 | flash | 4 | p7, p270, p286×2 | end matter (p281–p298): p286:2 |
| illusion | 1011 | layer | 4 | p207, p226, p229, p276 |  |
| lecture | 1124 | midnight | 4 | p6, p7, p193, p204 |  |
| sphère | 1808 | tiger | 4 | p201, p249, p259, p262 | not printed on the front cover; the half-sphere is only a graphic (figures.json  |
| talent | 1848 | tragic | 4 | p7, p186, p221, p264 |  |
| ancien | 106 | artwork | 3 | p198, p204, p209 |  |
| arbitre | 132 | away | 3 | p236×3 |  |
| canal | 324 | chronic | 3 | p286×2, p289 | exact form found only in end matter (p281+) |
| censurer | 357 | clutch | 3 | p215×2, p218 |  |
| débattre | 502 | dirt | 3 | p7, p256, p279 |  |
| douter | 597 | enhance | 3 | p186, p204×2 |  |
| effacer | 629 | excess | 3 | p201, p224×2 |  |
| électron | 640 | exit | 3 | p191×2, p212 |  |
| heureux | 977 | key | 3 | p176×2, p264 |  |
| négation | 1310 | photo | 3 | p186, p198, p272 |  |
| olivier | 1372 | problem | 3 | p226, p231, p283 | end matter (p281–p298): p283:1 |
| sagesse | 1704 | stay | 3 | p185, p224×2 |  |
| annonce | 113 | asthma | 2 | p176, p226 |  |
| asservir | 153 | basic | 2 | p236, p259 |  |
| attirer | 166 | believe | 2 | p221, p224 |  |
| bétail | 228 | broccoli | 2 | p201×2 |  |
| chasseur | 372 | common | 2 | p259×2 |  |
| cohésion | 425 | crush | 2 | p221, p249 |  |
| corpus | 451 | debate | 2 | p7, p198 |  |
| dopamine | 587 | enable | 2 | p238×2 |  |
| écarter | 610 | equip | 2 | p207, p262 |  |
| entendre | 687 | fiction | 2 | p189, p207 |  |
| fontaine | 851 | heart | 2 | p10, p256 |  |
| fragile | 862 | hill | 2 | p201, p259 |  |
| humour | 1001 | laptop | 2 | p215, p272 |  |
| justice | 1097 | math | 2 | p251, p270 |  |
| minute | 1255 | orphan | 2 | p176×2 | p158 has plural 'minutes' (clue-10 named exclusion; not counted as exact) |
| mouche | 1276 | panda | 2 | p191×2 |  |
| nation | 1302 | pencil | 2 | p215, p246 |  |
| obstacle | 1353 | poverty | 2 | p179, p201 |  |
| opaque | 1380 | property | 2 | p196, p256 |  |
| ordonner | 1390 | pumpkin | 2 | p6, p10 |  |
| photon | 1476 | reveal | 2 | p174, p289 | end matter (p281–p298): p289:1 |
| prétexte | 1545 | scissors | 2 | p243, p249 |  |
| raconter | 1586 | shiver | 2 | p204×2 |  |
| salon | 1708 | step | 2 | p191×2 |  |
| solitude | 1784 | ten | 2 | p181×2 |  |
| survie | 1836 | tornado | 2 | p15, p276 |  |
| tenaille | 1867 | true | 2 | p229, p262 |  |
| tenir | 1870 | trust | 2 | p10, p212 |  |
| tortue | 1902 | unit | 2 | p189×2 |  |
| tragique | 1910 | upgrade | 2 | p226×2 |  |
| typique | 1941 | verb | 2 | p236, p251 |  |
| ultime | 1944 | very | 2 | p193, p226 |  |
| anéantir | 107 | ask | 1 | p254 |  |
| anonyme | 117 | attend | 1 | p264 |  |
| anxieux | 121 | audit | 1 | p238 |  |
| aspirer | 151 | barrel | 1 | p259 |  |
| associer | 155 | battle | 1 | p10 |  |
| avancer | 177 | bid | 1 | p193 |  |
| avide | 183 | bitter | 1 | p221 |  |
| avion | 184 | black | 1 | p179 |  |
| biologie | 238 | buffalo | 1 | p286 | exact form found only in end matter (p281+) |
| cadeau | 309 | charge | 1 | p176 |  |
| calmer | 317 | chest | 1 | p272 |  |
| causer | 347 | clip | 1 | p233 |  |
| chambre | 368 | combine | 1 | p203 |  |
| chien | 381 | convince | 1 | p233 |  |
| chimère | 384 | copper | 1 | p276 |  |
| cimenter | 395 | course | 1 | p186 |  |
| citoyen | 402 | cram | 1 | p198 |  |
| civil | 404 | crash | 1 | p203 |  |
| comédie | 434 | curtain | 1 | p193 |  |
| cosmique | 454 | december | 1 | p179 |  |
| crainte | 464 | delay | 1 | p226 |  |
| déclarer | 511 | divert | 1 | p226 |  |
| digital | 563 | edge | 1 | p249 |  |
| diriger | 570 | elbow | 1 | p209 |  |
| distance | 574 | element | 1 | p259 |  |
| domicile | 582 | emerge | 1 | p246 |  |
| écrivain | 623 | evidence | 1 | p279 |  |
| écureuil | 626 | evolve | 1 | p174 |  |
| éloge | 646 | expose | 1 | p179 |  |
| embellir | 650 | eye | 1 | p198 |  |
| empereur | 657 | faith | 1 | p226 |  |
| emporter | 659 | false | 1 | p7 |  |
| endosser | 667 | fashion | 1 | p201 |  |
| enfermer | 672 | fault | 1 | p218 |  |
| englober | 676 | federal | 1 | p221 |  |
| entier | 688 | field | 1 | p191 |  |
| entraver | 690 | file | 1 | p270 |  |
| enviable | 693 | final | 1 | p267 |  |
| épreuve | 709 | flat | 1 | p212 |  |
| essayer | 725 | fold | 1 | p171 |  |
| éteindre | 736 | fossil | 1 | p203 |  |
| éternel | 738 | found | 1 | p209 |  |
| évolutif | 756 | fury | 1 | p251 |  |
| exceller | 761 | gallery | 1 | p224 |  |
| exigence | 770 | gasp | 1 | p238 |  |
| fable | 782 | giant | 1 | p189 |  |
| faveur | 800 | glue | 1 | p229 |  |
| fédérer | 804 | good | 1 | p182 |  |
| février | 816 | grass | 1 | p296 | exact form found only in end matter (p281+) |
| figure | 821 | grief | 1 | p203 |  |
| filtrer | 828 | guess | 1 | p251 |  |
| folie | 848 | hazard | 1 | p266 |  |
| fortune | 855 | hello | 1 | p236 |  |
| friction | 874 | honey | 1 | p231 |  |
| fugitif | 882 | hotel | 1 | p176 |  |
| fuite | 883 | hour | 1 | p233 |  |
| géologie | 907 | image | 1 | p286 | exact form found only in end matter (p281+) |
| hommage | 984 | kit | 1 | p7 |  |
| imiter | 1014 | leaf | 1 | p218 |  |
| impérial | 1019 | leg | 1 | p226 |  |
| infliger | 1036 | lift | 1 | p254 |  |
| intime | 1056 | loop | 1 | p171 |  |
| inventer | 1061 | loyal | 1 | p186 |  |
| jardin | 1075 | main | 1 | p275 |  |
| lanceur | 1115 | mercy | 1 | p212 |  |
| lettre | 1129 | minimum | 1 | p176 |  |
| levier | 1130 | minor | 1 | p251 |  |
| lièvre | 1139 | mixture | 1 | p189 |  |
| marqueur | 1205 | notable | 1 | p251 |  |
| maximal | 1216 | obey | 1 | p201 |  |
| messager | 1236 | omit | 1 | p256 |  |
| miroiter | 1257 | other | 1 | p249 |  |
| mutation | 1290 | patrol | 1 | p293 | exact form found only in end matter (p281+) |
| navire | 1306 | permit | 1 | p283 | exact form found only in end matter (p281+) |
| niche | 1319 | pill | 1 | p226 |  |
| noble | 1323 | pipe | 1 | p226 | p291 has plural 'Nobles' (not counted as exact) |
| nommer | 1330 | plate | 1 | p249 |  |
| nuage | 1340 | polar | 1 | p179 |  |
| numéro | 1344 | pony | 1 | p286 | exact form found only in end matter (p281+) |
| obéir | 1348 | position | 1 | p233 |  |
| occasion | 1356 | practice | 1 | p229 |  |
| occuper | 1357 | praise | 1 | p275 |  |
| offrir | 1367 | print | 1 | p279 |  |
| oiseau | 1369 | prison | 1 | p174 |  |
| peintre | 1448 | reject | 1 | p249 |  |
| pelouse | 1452 | rely | 1 | p275 |  |
| pivoter | 1491 | ripple | 1 | p236 |  |
| plaisir | 1496 | road | 1 | p176 |  |
| plaque | 1498 | robot | 1 | p254 |  |
| polaire | 1515 | run | 1 | p289 | exact form found only in end matter (p281+) |
| posture | 1527 | salute | 1 | p201 |  |
| prélude | 1542 | scheme | 1 | p179 |  |
| prévoir | 1546 | scorpion | 1 | p256 |  |
| profond | 1554 | season | 1 | p171 |  |
| projeter | 1557 | secret | 1 | p264 |  |
| réagir | 1601 | siege | 1 | p276 |  |
| réformer | 1615 | six | 1 | p209 |  |
| refuge | 1617 | skate | 1 | p201 |  |
| relever | 1626 | sleep | 1 | p238 |  |
| remède | 1629 | slide | 1 | p207 |  |
| renoncer | 1637 | smart | 1 | p236 |  |
| reprise | 1642 | snake | 1 | p171 |  |
| respect | 1648 | social | 1 | p179 |  |
| retenir | 1652 | solar | 1 | p276 |  |
| risible | 1669 | spatial | 1 | p189 |  |
| rouge | 1684 | sponsor | 1 | p286 | exact form found only in end matter (p281+) |
| royaume | 1688 | spray | 1 | p203 |  |
| ruche | 1691 | spy | 1 | p224 |  |
| rustique | 1697 | staff | 1 | p289 | exact form found only in end matter (p281+) |
| sembler | 1744 | supreme | 1 | p15 |  |
| socle | 1779 | tattoo | 1 | p251 |  |
| soucieux | 1797 | they | 1 | p221 |  |
| strict | 1815 | tissue | 1 | p193 |  |
| sublime | 1819 | today | 1 | p171 |  |
| suffixe | 1825 | tomato | 1 | p215 |  |
| toboggan | 1890 | umbrella | 1 | p176 |  |
| tordre | 1897 | unfair | 1 | p272 |  |
| triomphe | 1923 | utility | 1 | p259 |  |
| vaincre | 1966 | volcano | 1 | p226 |  |
| vaste | 1978 | warm | 1 | p226 |  |
| véhicule | 1982 | waste | 1 | p264 |  |
| vocation | 2027 | wool | 1 | p226 |  |
| voile | 2029 | work | 1 | p266 |  |
| volume | 2035 | wrestle | 1 | p283 | exact form found only in end matter (p281+) |

#### Tight orphans (Section 5 = ch4 ∪ ch11 only): top 20 by frequency

| French | Rank | English | Count | Body pages | Other |
| --- | --- | --- | --- | --- | --- |
| femme | 806 | gorilla | 16 | p99×2, p102×2, p139, p221, p224×3, p229, p267×3, p272×2, p275 |  |
| bancaire | 201 | boil | 15 | p91×3, p92, p97, p162×2, p167×4, p215, p264, p279, p298 | end matter (p281–p298): p298:1 |
| infini | 1035 | life | 12 | p30, p64×5, p72×2, p149, p209×3 |  |
| méthode | 1240 | online | 10 | p53, p174, p186, p204×2, p207, p209, p212×2, p254 |  |
| exister | 772 | gather | 9 | p64×2, p92, p162, p186, p198, p204×2, p229 |  |
| pénurie | 1458 | renew | 9 | p139, p146, p221, p224×3, p241, p251×2 |  |
| remarque | 1628 | slice | 9 | p30, p48, p55, p57, p86, p139, p141, p186, p212 |  |
| croire | 476 | derive | 8 | p10, p64, p186×2, p220, p256, p276, p298 | end matter (p281–p298): p298:1 |
| facile | 785 | ginger | 8 | p12×2, p64, p81, p92, p198, p246, p286 | end matter (p281–p298): p286:1 |
| cerveau | 363 | coil | 7 | p59, p69, p72, p174, p218, p238×2 |  |
| opinion | 1382 | protect | 7 | p62, p102, p198, p201×3, p293 | p244 has plural 'Opinions' (clue-10 named exclusion; not counted as exact); end  |
| résoudre | 1647 | soccer | 7 | p102, p254×4, p259, p276 |  |
| sommeil | 1787 | tent | 7 | p57×2, p69, p241×4 |  |
| fameux | 789 | glad | 6 | p83, p182×2, p212, p218, p231 |  |
| meuble | 1242 | open | 6 | p48×4, p162×2 |  |
| protéger | 1562 | segment | 6 | p102, p160, p167, p193, p233, p249 |  |
| chercher | 379 | consider | 5 | p64, p92, p193, p262, p275 |  |
| famille | 790 | glance | 5 | p203, p224, p267×2, p270 |  |
| mélange | 1224 | ocean | 5 | p48, p64×4 |  |
| membre | 1226 | odor | 5 | p186, p215×2, p231, p241 |  |

(283 tight orphans in total.)

## Sources used

- `/workspace/noizat-hunt/book_bip39_558_locations_2026-11-19.tsv` and `.md`
- `/workspace/noizat-hunt/visual_audit_clue10_2026-11-20.md`
- `/workspace/noizat-hunt/wordlists/french.txt` and `/workspace/noizat-hunt/en.txt`
- `/workspace/noizat-hunt/everand/sommaire.txt` and `everand/REPORT.md` (chapter start pages)
- `/workspace/noizat-hunt/cover_bip39_filter_2026-11-22.md`, `images_text/cover.txt`, `images_text/backcover.txt`
- `/workspace/noizat-hunt/g26a_author_years_2026-11-21.md`, `bio_olympic.md`, `bio_olympic_2026-11-19.md`
- `/workspace/noizat-hunt/creuse_allier_2026-11-19.md`, `g26b_word17_name_2026-11-21.md`
- `/workspace/noizat-hunt/STATE_NOW.md`, `recon_wide_2026-11-23.md`, `pictures_completeness_2026-11-19.md`
- Chapter openings in `images_text/` and `chopen/`

Companion machine table: `/workspace/noizat-hunt/bip39_book_sections_2026-11-23.tsv` (columns: `section`, `word_fr`, `rank`, `word_en`, `page_or_note`). Section 2 includes official year-words that are **not** in the book, flagged `NOT_IN_BOOK`. Section 3 includes shortlist words that are not in the book, with that fact in the note. Section 5 lists the wide Partie I ∪ Partie II catalogue and flags chapter-4 / chapter-11 / opening words in the note.

## How to use this while Termux is running

Keep this file open as a map, not as a phrase to type out.

1. You need **14 + 2 + 1 + 2 + 2 = 21** French words, then the three fixed English words `open always win`.
2. **Preferred working set right now:** Section 1 classic-7 LOOSE 12 + cover `monnaie`/`pierre`; Section 2 `vision`/`vitesse`; Section 3 `accepter`; Section 4 two from `{amour, bonheur, économie, progrès, science}`; Section 5 `énergie`/`physique`. That whole frame has already been run in many packs, with 0 hits.
3. If you try a new idea, change **one bucket** at a time and pick the replacement from that section’s candidate list.
4. Pages are Everand pages. Exact French spelling only. Body lists are incomplete (140 of 299 pages).
5. If Termux hits, say only the template name or “hit”. Do not open or paste `FOUND_SECRET.txt`.
