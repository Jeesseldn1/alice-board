# Reverse Trinity scan (words that appear in two or more different pictures)

Written 19 Nov 2026, about 5:35 PM SGT (UTC+8); lemma / plural recount added about 5:40 PM SGT. Analysis only: no seed or address tests, no hunt.py, no fastsolve.

This is the inverse of the tight Trinity filter in `tight_trinity_2026-11-19.md`. The tight rule kept words that appear in exact list form **exactly once** across the pictures. This scan keeps only words that appear in **2 or more different pictures**. A word that is printed several times inside a single picture, and nowhere else, does **not** qualify.

Inventory, typography, and page set are the same as the by-eye tight report (`strict_trinity_2026-11-19.md`, Everand screenshots). Raw OCR (`trinity_full/occ.json`, `everand/figures/figures.json`) was used only as a cross-check. Word list: `wordlists/french.txt`, 2048 words, typography-tolerant exact list form (`Energie` / `ÉNERGIE` → `énergie`; `Echelle` → `échelle`). A different form is not the list word (`mondiale` ≠ `mondial`, `future` ≠ `futur`, English `Animals` ≠ `animaux`).

The corpus is **all 19 picture pages, including the front cover (p2)**: p2, p5, p17, p22, p24, p25, p37, p41, p50, p67, p74, p95, p116, p151, p154, p158, p165, p244, p291.

---

## 0. Rules

A word is a **reverse-Trinity word** if all of the following are true:

1. It appears in exact French BIP39 list form (typography-tolerant) in **at least two different pictures**.
2. It is not one of the **22 tight-Trinity survivors** (the `outil`-dropped global list from the tight report, including the cover pair). Those 22 each appear in only one picture anyway, so excluding them does not change the tally; they are named below so the exclusion is explicit.
3. Plural-only or feminine-only prints are **not** counted as exact-form pictures. They are listed separately in §5. The three clue-10 markers `million(s)`, `minutes`, `opinions` are **not dropped silently**: they are reported in §4 as forced markers, with whether they meet the two-picture test.

**Credit / caption variants** (the only treatment that can add or remove a word):

| Variant | What is treated as inside a picture | Effect on this scan |
|---|---|---|
| **S0 (main line)** | Chart credits (`Source :` / `Source:`) are inside the picture, as in the tight report’s main line. Standalone captions (p25 “au fur et à mesure”, p154 “2 millions de marks”) are **not** inside. | `source` has 4 pictures. `mesure` has 2. `million` has 1. |
| **S0′** | Same as S0, except the p17 credit is a caption (`occ.json` tagged only that one credit as `caption`; p95 and p158 were tagged `figure`). | `source` still has 3 pictures (p95, p116, p158) and still qualifies. |
| **S1** | All three citation credits are captions, not picture text. Only the p116 header `Source d'énergie` is inside. | `source` has 1 picture and **drops out**. The reverse-Trinity list falls from 4 words to **3**. |
| **Captions in** | S0 plus the two standalone captions. | `mesure` also appears in the p25 caption (3 pictures, still in the list). `million` appears as a plural on p151 and in the p154 caption (2 pictures, but never in exact singular form). |

The 22 tight-Trinity survivors, excluded by rule 2 (cover pair first, then page order):

`monnaie`, `pierre`, `échelle`, `libre`, `séquence`, `nombreux`, `ampleur`, `fossile`, `manuel`, `physique`, `indice`, `pluie`, `soleil`, `joindre`, `métier`, `automne`, `hiver`, `élève`, `silence`, `parole`, `recevoir`, `donner`.

(`outil` was already out of that 22 because p50 also prints `outils`. It appears on only one picture, so it is not a reverse-Trinity word either.)

---

## 1. Reverse-Trinity words (exact list form, main line S0)

True total, no cap: **4 words**.

Listed in order of first picture, with the number of pictures, the total exact-form prints, and the pages in page order.

| Word | Pictures | Total exact-form prints | Pages (prints on that page) |
|---|---:|---:|---|
| **énergie** | **4** | **13** | p2 (1, cover title `L'ÉNERGIE`), p17 (1, x-axis `Consommation d'énergie`), p37 (6: five labels `Energie` + brace `ÉNERGIE`), p116 (5: accented header `Source d'énergie` + four cells `Energie`) |
| **source** | **4** | **4** | p17 (1, credit `Source : The Shift Project`), p95 (1, credit `Source: FRED`), p116 (1, table header `Source d'énergie`), p158 (1, credit `Source: Statista.`) |
| **mesure** | **2** | **2** | p24 (1, callout « la même mesure de pression »), p95 (1, callout « La mesure « officielle » des variations de prix ») |
| **travail** | **2** | **3** | p116 (1, cell `Fossile + travail manuel`), p158 (2, subtitle + label « temps de travail … ») |

No other exact list-form word appears in two or more different pictures. That is the complete list under S0.

Under S1 (credits out), `source` is removed and the true total is **3**: `énergie`, `mesure`, `travail`. Under S0′ (only the p17 credit treated as a caption), the list stays at 4, with `source` on 3 pictures and 3 inside prints plus one caption. Under “captions in”, the list is still those 4 words; only the picture-counts for `mesure` (and the marker `million`) change.

---

## 2. True total

- **4** reverse-Trinity words under the main line (S0), all 19 pictures including the cover.
- **3** if the three `Source` credits are not picture words (S1).
- These are the true counts. Nothing was added or removed to hit a target.

---

## 3. Subset: classic 7 + front cover

The classic seven are p17, p37, p116, p151, p158, p165, p244. With the cover that is eight pages: **p2, p17, p37, p116, p151, p158, p165, p244**.

Applied to the global reverse-Trinity list (which pictures of each word fall inside this set):

| Word | Pictures inside classic 7 + cover | Still 2+ pictures inside this set? |
|---|---|---|
| **énergie** | p2, p17, p37, p116 (all 4 of its pictures) | Yes |
| **source** | p17, p116, p158 (3 of 4; p95 is a later-edition picture, outside this set) | Yes, under S0 / S0′. Under S1, only p116 remains, so `source` would not qualify inside this set either. |
| **travail** | p116, p158 (both of its pictures) | Yes |
| **mesure** | none (p24 and p95 are both later-edition, outside this set) | No |

So the reverse-Trinity subset on classic 7 + cover is **3 words** under S0: `énergie`, `source`, `travail`. Under S1 it is **2 words**: `énergie`, `travail`.

Applying the two-or-more-pictures rule from scratch on only these eight pages, rather than filtering the global list, gives the same result. No additional exact-form word becomes a cross-picture repeat once p24, p41, p50, p95 and p291 are left out. (`bilan`, `baguette` and `acheter` still sit on only one page each, even inside this set.)

---

## 4. Forced markers — `million(s)`, `minutes`, `opinions`

Clue 10 names these three as excluded “because they are used several times in the pictures or in the plural.” They are listed here in full, not dropped silently. None of them is an exact singular list-form reverse-Trinity word under the main line.

| Marker | Exact singular in pictures? | Plural / other prints | Pictures | Meets “2 different pictures”? |
|---|---|---|---|---|
| **million(s)** | No. The singular `million` is never printed in a picture. | p151: `millions` once, inside the ECB chart axis (« en millions d'euros »). p154: `millions` once, in the caption (« 2 millions de marks »), not inside the stamp; the stamp itself is German `Millionen`, which is not the French list word. | 1 inside (p151). 2 if the p154 caption is counted. | **Only if the p154 caption is treated as a picture**, and then only as a plural, never as exact `million`. Under S0: no. |
| **minutes** | No. | p158: `minutes` once, inside the baguette chart (« en minutes* »). | 1 (p158 only) | **No.** It is plural on a single picture. |
| **opinions** | No. | p244: `Opinions` once, in the identity web. | 1 (p244 only) | **No.** It is plural on a single picture. |

`minutes` and `opinions` therefore fail the reverse-Trinity test: they do not appear in two different pictures. The clue’s “or in the plural” is what takes them out of a solution, not a cross-picture repeat. `million(s)` is the only marker that can be read as a two-picture lemma, and only by counting the p154 caption and accepting a plural-only word.

---

## 5. Plural and inflected forms (separate, not in the main 4)

Exact list form is required for §1. These prints were seen in the pictures (or in a caption, noted as such) and are **not** reverse-Trinity exact-form words. Unless noted, each form is confined to a single picture.

| Form printed | List word | Page | Count | Notes |
|---|---|---|---|---|
| `mondiale` | mondial | p17 | 1 | Feminine, chart title `Echelle mondiale`. |
| `future` | futur | p116 | 2 | Feminine, two `Energie future` cells. |
| `outils` | outil | p50 | 2 | Plural, with singular `outil` also on this same page only. |
| `millions` | million | p151 | 1 | Plural, inside the chart. Forced marker; see §4. |
| `millions` | million | p154 | 1 | Plural, **caption** only. German `Millionen` on the stamp is not counted. |
| `minutes` | minute | p158 | 1 | Plural, inside the chart. Forced marker; see §4. |
| `Achats` | achat | p244 | 1 | Plural, identity web. |
| `Opinions` | opinion | p244 | 1 | Plural, identity web. Forced marker; see §4. |
| `passions` | passion | p244 | 1 | Plural, identity web. |
| `Nobles` | noble | p291 | 1 | Plural, YIN/YANG table. |
| `Animals` | — | p41 | 1 | English; not the French list word `animal` / `animaux`. |

No inexact form appears, as that same inexact form, on two different pictures except `millions` if the p154 caption is included. No exact-form word is hiding behind these inflections on a second picture: for example `outil` / `outils` are only on p50, and `achat` never appears in the singular in any picture.

---

## 6. Notable points

- **The list is short.** Across all 19 pictures, including the cover, only four exact list-form words (three, if credits are out) appear in more than one picture. The tight and reverse filters are almost complementary: the 22 tight survivors are the once-only words, and these 4 are the cross-picture repeats. The leftover is the once-only-but-disqualified group in §6’s next bullet, plus plurals.
- **Words in exactly 2 pictures:** `mesure` (p24, p95) and `travail` (p116, p158). `travail` is also double-printed inside p158. Both later-edition pages that carry `mesure` sit outside the classic 7 + cover.
- **Words in 4 pictures:** `énergie` and, under S0, `source`. No exact-form word appears in exactly 3 pictures under S0. (`source` would be 3 under S0′, if the p17 credit is set aside but the other two credits stay in.)
- **The cover contributes only `énergie`.** `monnaie` and `pierre` are printed once, on p2 only, and are tight-Trinity survivors, not reverse-Trinity words. `énergie` on the cover is the first of 13 prints and 4 pictures; it is the title word of the book, and it is the word the tight rule had to throw out of the picture slots.
- **`source` and its 4 prints.** This is the bilingual anomaly already described in `tight_12_sets_2026-11-19.md` §1. Three prints are citation credits (p17 French typography `Source : The Shift Project`; p95 English typography `Source: FRED`; p158 English typography `Source: Statista.`). The fourth is the clearly French table header `Source d'énergie` on p116. `source` is a French BIP39 word, and it is also the ordinary citation label in both French and English. It is a reverse-Trinity word only while at least two of those four prints are treated as picture text. If all three credits are captions, it becomes a once-only picture word (the p116 header) and would instead join the tight survivors.
- **Near misses — repeats that stay on one picture:** `bilan` (p151 ×2), `baguette` (p158 ×3), `acheter` (p158 ×2). The tight rule drops them for a within-picture double, but they fail reverse Trinity because every print is on a single chart. They are not in §1.
- **`énergie` is both a cross-picture repeat and a within-picture double** (6 times on p37, 5 on p116). It qualifies for reverse Trinity because of the four different pictures, not because of the crowding on any one page.

---

## 7. Lemma recount — plurals and simple inflections count as the root

Follow-up, same 19 pictures including p2. A **root** list word now qualifies if it appears, in exact singular **or** in a simple plural / feminine form that reduces to that root, in **2 or more different pictures**. Simple reductions used: `-s`, `-x`, `-aux` → `-al`/`-au`, and feminine `-e` / `-es` (so `outils` → `outil`, `millions` → `million`, `mondiale` → `mondial`, `future` → `futur`). Irregulars that do not follow those endings are not forced (`travaux` is not treated as `travail`; it does not appear in any picture anyway). English `Animals` on p41 is **not** counted as French `animal` / `animaux`.

Every printed token in the by-eye inventory, including the p291 table cells and the chart labels, was reduced against `wordlists/french.txt`. No extra root appeared from an overlooked label (`Actions`, `états`, `Probabilités`, `Décisions`, `Terres`, `Roturiers`, and the rest of the p291 cells are not list words, even after reduction).

### 7a. Tight survivors re-checked (including `outil` / `outils`)

The 22 tight-Trinity survivors, and `outil`, were checked again as lemmas (singular plus plural plus simple feminine) across all 19 pictures. **Each still appears on only one picture.** They stay excluded because they truly fail the two-picture test, not because of a leftover exact-form rule.

| Root | Pictures after counting inflections | Prints | Why it still fails reverse Trinity |
|---|---|---|---|
| monnaie, pierre | p2 only | 1 exact each | Cover only |
| échelle | p17 only | 1 exact (`Echelle`) | `mondiale` beside it is a different root |
| libre | p37 only | 1 exact | The heading « Énergie libre » is body text, not the figure |
| séquence | p41 only | 1 exact | English `Animals` is not `animal` |
| nombreux | p50 only | 1 exact | Already a list word in `-eux`; no second page |
| ampleur | p95 only | 1 exact | |
| fossile, manuel, physique | p116 only | 1 exact each | `fossile` in the p165 body is running text, not the tree. `physiques` on the back cover is back-cover text, not a picture |
| indice | p158 only | 1 exact inside; a second `indice` is in the p158 caption, same page | |
| pluie, soleil | p165 only | 1 exact each | |
| joindre, métier | p244 only | 1 exact each | |
| automne, hiver, élève, silence, parole, recevoir, donner | p291 only | 1 exact each | |
| **outil** | **p50 only** | **1 exact singular** (« Chaque outil peut être soit : ») **+ 2 plural** (`2 outils`, `5 outils`) | All three prints are on the same diagram. Counting the plurals does not open a second picture. `outil` is not a reverse-Trinity word. |

### 7b. Reverse-Trinity roots when plurals count — true totals

Under the main line (S0: credits inside, standalone captions out), counting plurals and simple feminines **adds no new root**. The true total is still **4 words**, the same four as in §1, and none of their cross-picture prints is a plural:

| Root | Pictures | Total prints (root) | Pages and forms | Any plural? |
|---|---:|---:|---|---|
| **énergie** | **4** | **13** | p2 (1 exact), p17 (1 exact), p37 (6 exact), p116 (5 exact) | No. No `énergies` in any picture. |
| **source** | **4** | **4** | p17 credit (1 exact), p95 credit (1 exact), p116 header (1 exact), p158 credit (1 exact) | No. No `sources` in any picture. |
| **mesure** | **2** | **2** | p24 (1 exact), p95 (1 exact) | No. The p25 caption `mesure` is exact too, and is outside S0. |
| **travail** | **2** | **3** | p116 (1 exact), p158 (2 exact) | No. No `travaux` in any picture. |

Credit / caption variants, now that plurals count:

| Variant | Reverse-Trinity roots | True total | What changes vs §1 |
|---|---|---:|---|
| **S0 (main line)** | `énergie`, `source`, `mesure`, `travail` | **4** | Nothing. Plurals do not add a second picture for any other root. |
| **S0′** (p17 credit as caption only) | same 4; `source` on 3 pictures | **4** | Same as §1. |
| **S1** (all three credits out) | `énergie`, `mesure`, `travail` | **3** | `source` drops, as before. |
| **Captions in** (S0 + p25 and p154 captions) | `énergie`, `source`, `mesure`, `travail`, **`million`** | **5** | This is the only variant in which counting plurals adds a word. `million` appears as **`millions` only**, on p151 (inside the ECB chart) and in the p154 caption. Never as exact singular `million`. `mesure` also picks up the p25 caption and goes to 3 pictures, all exact. |

### 7c. Classic 7 + front cover, with plurals counted

Same eight pages as §3: p2, p17, p37, p116, p151, p158, p165, p244.

- S0 / S0′: still **3 roots** — `énergie`, `source`, `travail`. `mesure` remains only on p24 and p95, outside this set. No tight survivor is revived. `outil` is on p50, also outside, and still only that one page.
- S1: still **2 roots** — `énergie`, `travail`.
- Captions in: `million` has p151 inside this set, but its second print is the p154 caption, and p154 is **not** in the classic 7. Inside this subset `million` still has only one picture, so it does **not** join the classic-7-plus-cover list.

### 7d. Every plural / feminine root, including those that stay on one picture

These are all the simple inflected forms found in the pictures. Roots already in the 4-word (or 5-word) reverse list are marked as such. The rest fail the two-picture test even after the lemma is used.

| Root | Form(s) printed | Page(s) | Pictures | In the reverse list? |
|---|---|---|---:|---|
| outil | `outil` ×1 exact + `outils` ×2 plural | p50 only | 1 | **No.** The re-check. |
| mondial | `mondiale` ×1 feminine | p17 only | 1 | No |
| futur | `future` ×2 feminine | p116 only | 1 | No |
| million | `millions` ×1 plural inside p151; `millions` ×1 plural in the p154 caption; stamp is German `Millionen` (not counted) | p151, and p154 if the caption counts | 1 (S0) or 2 (captions in) | **Only under captions in**, and only as a plural. Forced marker. |
| minute | `minutes` ×1 plural | p158 only | 1 | **No.** Forced marker. |
| opinion | `Opinions` ×1 plural | p244 only | 1 | **No.** Forced marker. |
| achat | `Achats` ×1 plural | p244 only | 1 | No |
| passion | `passions` ×1 plural | p244 only | 1 | No |
| noble | `Nobles` ×1 plural | p291 only | 1 | No |
| (rejected) animal | English `Animals` | p41 only | — | Not a French inflection. |

The three clue-10 markers after this recount: `minutes` and `opinions` still fail (plural, one picture each). `million` still fails under S0 (plural, one picture inside) and qualifies only if the p154 caption is counted.

---

## 8. Short verdict

- Exact-form scan (§1) and lemma scan (§7), all 19 pictures including the cover, main line S0: **the same 4 words** — `énergie` (4 pictures, 13 exact prints), `source` (4 pictures, 4 exact prints), `mesure` (2 pictures, 2 exact prints), `travail` (2 pictures, 3 exact prints). None of those cross-picture prints is a plural.
- Counting plurals **does not add a root under S0**. It adds **`million`** only if the p154 caption is treated as a picture (then 5 words, both of `million`’s prints being the plural `millions`).
- If the three `Source` credits are not picture words, `source` drops and the total is **3**.
- Classic 7 + cover: still **3** under S0 (`énergie`, `source`, `travail`) and **2** under S1 (`énergie`, `travail`). `mesure` and, even with its caption, `million` do not have two pictures inside that set.
- Re-check of `outil` / `outils`: all prints are on p50 only (1 singular + 2 plural). It is not a reverse-Trinity word. Every tight survivor likewise stays on a single picture after plurals are counted, so they remain excluded for a real reason.
- Forced markers: `minutes` and `opinions` are each a plural on one picture; `million(s)` is a plural on p151 and, in a caption only, on p154.
