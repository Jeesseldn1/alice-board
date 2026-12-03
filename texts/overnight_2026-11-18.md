# Overnight cross-check, 17–18 Nov 2026 (SGT)

Goal: make the most defensible structure we can before the 2024 PDF arrives, by (1) finishing the stamp/8-picture analysis, (2) logging every hunter reading we can find, (3) testing the gaps that earlier focus13 runs left open.  
Rules kept: no contact/posting/sign-ins/purchases/piracy; print8 left alone (nice -n 15 on our runs); production hunt.py untouched; **no full 24-word phrase written anywhere**.  
Focus engine: `focus13/` copies only. Overnight batch: **338 templates, 267,800 combinations, 0 hits** (22:53–23:09 SGT, 17 Nov 2026). Logged in `focus13/searches.log` with label prefix `overnight_`.

---

## 1. Stamp on Everand p154 (task 1)

**Page:** Everand p154 (screenshot `everand/pages/p154.jpg`). Crop saved as `/tmp/stamp_crop.jpg` during the run.

**Printed on the stamp (German):**
- Top: `Deutsches Reich`
- Large overprint: `2` + `Millionen`
- Bottom: `MARK`
- Base value visible under the surcharge: `5000` / 5 000

**French caption under the figure:**
> Timbre poste d'une valeur faciale de 5 000 marks modifiée en 2 millions de marks (république de Weimar)  
> *(Postage stamp with a face value of 5,000 marks altered to 2 million marks (Weimar Republic))*

**BIP39 French, exact form, inside the stamp:** **none.**  
`Millionen` / `MARK` / `Deutsches` / `Reich` are German. `mark` is not in the French list. The only French-list connection is reading `Millionen` as **million**, which clue 10 already excludes.

**BIP39 French in the caption:** `millions` → form **plural** of `million` (rank 1249). Excluded by R3 and by clue 10.

**Reading:** the stamp is a Trinity *marker* (the excluded word `million`), not a source of a solution word. Jomak (Aug 2025) already said « pour moi rien a trouver ici non plus ». Confidence: **high**.

---

## 2. Eight-picture hypothesis (task 2)

### Readings that fit both clue 1 and clue 10

| Reading | “8 images” | Words 1–12 | Words 13–14 | Fits “prises dans l’ordre” + author’s 13 Oct reply? |
|---|---|---|---|---|
| **R-A (ours, preferred)** | 7 interiors + cover | 12 from the 7 interiors in page order | Cover pair | Yes. Cover is a stated special case for 13–14 |
| R-B | 8 interiors (add stamp), cover separate | 12 from 8 interiors | Cover | Conflicts with “huit images” if cover also counts; stamp adds **0** survivors anyway |
| R-C | 8 interiors only, cover words among them | 14 from interiors | — | Conflicts with clue 10 (“13e et 14e … sur la couverture”) |
| R-D | Cover first, then interiors | — | — | Dropped by author’s 13 Oct reply |

**Preferred: R-A.** The 8 = (scatter, énergie libre, money table, ECB, baguette, decision tree, identity, **cover**). Yin-yang is wordless (kept as a non-counting image). Stamp is a marker-only figure, not one of the 8.

### Trinity filter on the 8-interior set (p17,37,116,151,154,158,165,244)

Rules: R1 = drop a word printed in more than one picture; R3 = plural-only out; exact BIP39 form only; text inside the picture only; forced markers `million/minute/opinion` out.

| Page | Exact BIP39 inside | After R1 |
|---|---|---|
| 17 scatter | échelle, énergie | échelle (énergie×3 across set) |
| 37 énergie libre | énergie, libre | libre |
| 116 money table | source, énergie, fossile, travail, manuel, physique | fossile, manuel, physique (source×2, travail×2, énergie×3) |
| 151 ECB | bilan | bilan |
| **154 stamp** | **∅** | **∅** |
| 158 baguette | indice, baguette, travail, acheter, source | indice, baguette, acheter |
| 165 decision tree | pluie, soleil | pluie, soleil |
| 244 identity | joindre, métier | joindre, métier |

**Survivors in page order (13 words):**  
`échelle, libre, fossile, manuel, physique, bilan, indice, baguette, acheter, pluie, soleil, joindre, métier`

**Count: 13 for 12 slots** — same as the 7-interior set. The stamp changes nothing. One word still has to be dropped (our drop-one templates).

**Cover exact printed BIP39:** `énergie, monnaie, pierre`.  
(`sphère` in `figures.json` is a false positive from the graphic description; it is **not** printed. Drop it.)  
Under R1 with the interiors, `énergie` is already out, so the natural cover pair for 13–14 is **monnaie / pierre** (perm or inorder). Alternatives still tested: énergie/monnaie, énergie/pierre.

Confidence: picture set **high**; which one of the 13 to drop **medium**; cover pair monnaie+pierre **medium-high**.

---

## 3. Hunter-ideas ledger (task 3)

Sources: `jvc_thread_translated.md`, `research_hunters_comments.md`, `research_x_article.md`, `recon_2026-11-17.md`, and public X posts already pulled. Status: **claimed**, not verified, unless noted.

### Words 1–12 (images)

| Hunter idea | Who | Notes |
|---|---|---|
| Visual rebus readings (soleil from a yellow circle, etc.) | Jomak early; later rejected by JVC Nov 2026 | Weak; clue 10’s excluded words are *printed* |
| Printed BIP39 only | gabrielbtc21, LockitBanit, pizza_bitcoiner, us | Shared |
| Image order forward | author reply 13 Oct 2024 | Shared / confirmed |
| Image order reverse | early hunters; us in focus13D | Tested, 0; author reply against it |
| Drop charts except baguette to force “8” | some JVC | Conflicts with million/minutes/opinions living on stamp/baguette/identity |
| Cover = last of the 8 | us + most hunters after clue 10 | Shared |
| Back cover for 13–14 | LockitBanit, JVC Sep 2026 | Tried, “rien de concluant”; back “pas vraiment une image” |
| “More than 14 words in images” | Cpt_Crypto_boy, building_bro | Shared pain; our Trinity is the answer to that pain |
| Recto+verso inventory | gabrielbtc21 | Shared thoroughness; no public word list |

### Words 13–14 (cover)

| Idea | Who | Notes |
|---|---|---|
| énergie + monnaie | most hunters | Shared |
| monnaie + pierre | us (R1 drops énergie); some hunters | Shared-ish |
| énergie + pierre | some | Tested overnight C |
| éclipse | one hunter | Invalid (not in FR list) |
| Back-cover pair | LockitBanit | Unverified, weak |

### Words 15–16 (Olympic years)

| Idea | Who | Notes |
|---|---|---|
| 1960 (birth) → **utopie** | Jomak, us, many | Shared; bio verified May 1960 |
| 1980 (X80) → vague / vedette? | many | Shared; vague is plural-only in book per one hunter |
| 2008 → vilain | Jomak | Whitepaper; Olympic? No (summer 2008 was Beijing — it *is* Olympic) |
| 2012 → vipère | Jomak | First book year; London Olympics |
| 2024 → **vitrine** | us, some | Shared |
| 2018 → vision, 2022 → vitesse | JVC Nov 2026 | No bio link; “because the words appear in the book” |
| canal / orange (employer names) | Jomak early | Immediately rejected by other hunters; not year-ranks |
| “utopie/vedette don’t appear as printed words” | JVC | Unverified; rank-from-year doesn’t require the word to appear |

### Word 17 (name / département)

| Idea | Who | Notes |
|---|---|---|
| **pierre** (prénom) | most hunters, print8 | Shared default |
| **accepter** (Creuse 23, surname origin) | us | **Unique / rare** |
| Noizat → noise → querelle → EN shell | Jomak | querelle is FR BIP39; querelleur is not |
| Noizat → **noisette** | (logical extension; not widely posted) | FR BIP39 1326; we tested overnight |
| Oise 60 → agacer / Val-d’Oise 95 → amiral | JVC | Weak; no birthplace evidence |
| Geneanet surname-frequency départements | JVC Aug 2025 | Brute-forced; no hit claimed |
| alchimie (Paris 75) | early STATE | Weak vs Creuse evidence |
| “département and name clues don’t line up” | pizza_bitcoiner, building_bro | Shared wall |

### Words 18–19 (sommaire)

| Idea | Who | Notes |
|---|---|---|
| Pool: énergie, monnaie, progrès, amour, bonheur, science (± économie) | almost everyone | Shared |
| “No sommaire BIP39 word appears only once in the book” | Qualzz_Sam | True but irrelevant to “in the sommaire” |

### Words 20–21 (chapter start)

| Idea | Who | Notes |
|---|---|---|
| Whole energy chapter / whole monnaie chapter | large GPU hunters | Shared haystack |
| First pages of every chapter | xFoudres, JVC | Shared |
| First two pages of each chapter | JVC Aug 2025 | Shared |
| **First sentence / epigraph only** | us (overnight) | **Unique angle** |
| Ch4 candidates: physique, angoisse, source, énergie, panneau, émotion | Jomak | Partial overlap |
| “au début” ambiguous (paragraph / page / half) | JVC | Shared confusion |

### Words 22–24

| Idea | Who | Notes |
|---|---|---|
| **open always win** | almost everyone (Samsung × TXT) | Shared; large searches with it locked have failed → failure is upstream |

### Where hunters likely walled
1. **Edition:** 2025 ebook / current Amazon print ≠ May 2024 images (River chart, tree of life, workshop, gas figures, Clausius). Mega-searches on the wrong picture text.
2. **Word 17:** treating *nom* as the first name (pierre) and never locking Creuse→accepter; or trying both without a tight 1–16.
3. **Words 1–12:** either visual rebuses, or keeping every printed word without a Trinity-style filter → combinatorial explosion.
4. **Words 20–21:** scanning whole chapters instead of “au début”.
5. **Author-error theory** as an exit (2015 precedent) — unverified for 2024.

### Our unique (or rare) ideas vs shared

| Unique / rare (ours) | Shared with the field |
|---|---|
| Trinity as two OR’d rules (`plusieurs fois` **ou** `au pluriel`) | Printed-words-only; forward image order; open always win |
| *nom* = surname → Creuse 23 → **accepter** | pierre as word 17 |
| French grammar: *prises* agrees with *images*; *un thème central* = indefinite | 1960 birth year; 2024 hunt year |
| First-sentence / epigraph reading of “au début” | Sommaire 6–7 word pool |
| Cover pair after R1 = monnaie+pierre (énergie already used in interiors) | énergie+monnaie as cover |
| Dropping the 7 “added in 2025” figures from first-print reasoning | “Need the 2024 print” |

Nothing has been drained for two years. The shared walls above are enough to explain that **without** needing an author error — especially the edition split.

---

## 4. Tests run overnight (task 4)

Base structure for all overnight templates (unless noted):  
1–12 = drop-one of the 13 Trinity survivors · 15–16 = utopie/vitrine · 18–19 = sommaire pick · 22–24 = open always win · path `m/84'/0'/0'/0/0`.

| Batch | What was new | Templates | Combos | Hits |
|---|---|---|---|---|
| **A** | 20–21 = ch4 **first sentence** (`énergie`, `physique`) inorder + perm; cover perm monnaie/pierre; 17 accepter | 26 | ~4.4k | **0** |
| **B** | 20–21 = ch5 first sentence (`mesure`, `énergie`) | 26 | ~4.4k | **0** |
| **C** | Cover alts: perm/inorder énergie·monnaie, énergie·pierre, pierre·monnaie, monnaie·énergie; 20–21 inorder énergie physique; 17 accepter | 65 | ~5.5k | **0** |
| **D** | Word 17 = pierre / noisette / querelle / alchimie; tight 20–21; cover monnaie/pierre | 52 | ~4.4k | **0** |
| **E** | 18–19 = adjacent inorder sommaire pairs (énergie→monnaie→progrès→amour→bonheur→science) | 65 | ~0.1k | **0** |
| **F** | 15–16 inorder utopie→vitrine and vitrine→utopie | 26 | ~2.2k | **0** |
| **G** | 20–21 = ch11 first-sentence pool (inorder/perm `monnaie pièce`; pick 10 words) | 39 | ~203k | **0** |
| **H** | 20–21 = ch6 first-sentence (`libérer`, `énergie`, `système`, `mesure`) | 39 | ~33k | **0** |
| **Total overnight** | | **338** | **267,800** | **0** |

Already done earlier (focus13, not re-run): drop-one × page/w300 pools; olympic widen vipère/vedette/veston/verser; reverse order; sommaire 7-pick. All 0.

**Stamp-inclusive pools:** not expanded — stamp contributes 0 exact BIP39 words, so stamp-inclusive ≡ current set.

**Chapter first-sentence inventory** (Everand text; BIP39 unique in the first 1–2 sentences):

| Ch | Opening gist | BIP39 |
|---|---|---|
| 4 Énergie | « Pourquoi écrire sur l'énergie ? C'est à la fois une abstraction et une réalité physique… » | énergie, physique |
| 5 Entropie | « L'entropie mesure le degré de dispersion de l'énergie… » | mesure, énergie |
| 6 Information | « L'information est une donnée qui permet de libérer… énergie… » | libérer, énergie, système, mesure |
| 9 Bitcoin | first coin-history sentence | monnaie, octobre, janvier |
| 10 Inflation | price-rise definition | niveau |
| 11 Monnaie | Larousse definition | monnaie, pièce, métal, mesure, épargne, argent, cuivre, légal, papier, dépenser |
| 12 Progrès | tech progress / third principle | progrès, énergie, central |
| 16 Utilité | dictionary definition | chose |
| 23 Science | dictionary definition | science |

Raw JSON: `focus13/chapter_openings.json`.

---

## 5. Best current solution structure (ranked confidence per slot)

Slots name words; **never** assembled as a full 24-word line.

| Slots | Best reading | Confidence | Alternatives |
|---|---|---|---|
| **1–12** | Page-order Trinity survivors, drop exactly one of the 13: échelle libre fossile manuel physique bilan indice baguette acheter pluie soleil joindre métier | Medium (set high; which drop medium) | Reverse order (already 0); include stamp (adds nothing) |
| **13–14** | perm **monnaie / pierre** (cover; énergie removed by R1) | Medium-high | perm énergie/monnaie; énergie/pierre; back cover (weak) |
| **15–16** | perm **utopie / vitrine** (1960 birth, 2024 hunt) | Medium-high | 1980/2012 (vague/vipère); 2008 vilain; winter years |
| **17** | **accepter** (Creuse 23 ← Noizat surname origin; *nom* = surname) | Medium (French *nom* supports it; no birthplace certificate) | pierre (shared default); noisette; querelle; alchimie(75) — overnight D all 0 with tight rest |
| **18–19** | pick 2 from {énergie, monnaie, progrès, amour, bonheur, science} (±économie) | Medium | Adjacent inorder pairs (overnight E = 0) |
| **20–21** | Still the softest slot. Best *theory*: first sentence of a central chapter (ch4 → énergie+physique is exactly two words). Overnight A/B/G/H all 0 on Everand text | Low–medium until 2024 PDF confirms the openings | Broader first-page pools (focus13 C = 0); other central chapters |
| **22–24** | **open always win** | High (clue 14) | — |

**Why this can still be right after 0 hits:** every overnight batch used the **Everand / revised** chapter text and picture OCR. The May 2024 openings of ch4/ch11 (and any chart labels) are exactly what we do not yet have. A single changed word in an opening, or a different drop among the 13, would miss.

---

## 6. Top 3 next moves when the 2024 PDF arrives

1. **Re-extract the 8 text images** (7 interiors + cover) from the May 2024 file; re-run Trinity; confirm the 13 survivors and the stamp still contributes only `million`.  
2. **Pull the true first sentences** of ch4 Énergie and ch11 Monnaie (and ch5/ch6/ch12); rebuild the 20–21 pools; re-run overnight A/G-style batches (seconds of compute).  
3. **Lock word 17 to accepter** for the first 2024-print pass (pierre already covered by print8); only widen 17 if that pass is cleanly exhausted.

Optional: ask Konsensus for the May 2024 file with the trim size (15.2×22.8 cm, ~350 g) named; an audiobook order number *might* count as proof of purchase (unverified).

---

## Appendix — process notes
- print8 parent PID 394117 left running; overnight used `nice -n 15`.  
- print7p PIDs left paused / untouched.  
- No `FOUND_SECRET` from overnight (only old encrypt_review e2e fixtures exist under that name).  
- Templates: `focus13/tO/`. Runner: `focus13/run_overnight.sh`. Output: `run_overnight.out`.
