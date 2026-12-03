# Black Trinity Test on the 140 Everand pages

Written 16 Nov 2026, ~21:40 SGT (UTC+8), by Grok Bot. Analysis only; no search was run.
Script: `analysis/trinity140.py`. Raw output: `analysis/trinity140.json`. The older full table is `everand/trinity_occurrences.tsv`.

> **Partial data warning.** We have **140 of 299 Everand pages**; **159 are missing**. Every count below is a minimum.
> - Missing pages that sit right next to figures: p23, p38, p40, p96, p112, p114, p115, p152, p153, p155, p157, p159, p161, p163, p164, p245, p290 and p292.
> - Everand is the updated ebook (it has a chart running to 2025), not the May 2024 print.

## 1. Definition used

The user's Black Trinity Test:
- **million, minutes and opinions** are markers. Clue 10 says they are excluded "car utilisés plusieurs fois dans les images ou au pluriel" (because they are used several times in the images, or in the plural).
- For each marker:
  - count singular and plural forms, ignoring accents and case;
  - split the count into **inside images or figure captions** and **body text**;
  - record the page and position;
  - list the BIP39 words next to it.
- Then apply the **same exclusion reason** to our other candidates.

Counting method:
- **Body text** = OCR of the page with words split across lines rejoined. Figure text that OCR picked up on p154, p158 and p244 is **counted as figure text, not body**, so nothing is counted twice.
- **Figure text** = the transcripts checked by eye. I re-opened p151 (zoomed), p158, p244, p116, p165, p37, p291 and p2 today.

## 2. Counts

| Marker | Inside images | Figure captions | Body text | Total | Forms |
|---|---|---|---|---|---|
| **million** | 1: p151 axis "Bilan, en **millions** d'euros" | 1: p154 stamp caption "modifiée en 2 **millions** de marks" | 11 on 9 pages | **13** | in figures: plural only (2×); body: 2 singular, 9 plural |
| **minute(s)** | 1: p158 "Temps de travail pour acheter une baguette, en **minutes***" | 0 | 7 on 5 pages | **8** | figure: plural; body: 5 plural, 2 singular |
| **opinion(s)** | 1: p244 node "**Opinions** / Ce que j'aime" | 0 | 11 on 6 pages | **12** | figure: plural; body: 7 singular, 4 plural |

**Key result.** Each marker appears **in the plural** inside a figure, and "million" appears in **two different figures** (p151 chart, p154 stamp caption). The stamp itself says German "Millionen". So the Everand figures match both halves of the author's reason: "plusieurs fois" fits million, and "au pluriel" fits all three. This is good evidence that **p151, p154, p158 and p244 are the same in the edition the author used**.

### 2a. Every occurrence with its position and nearby BIP39 words

**Inside images (the ones that matter for clue 10):**

| Page | Where in the image | Exact text (SEEN) | BIP39 words in the same label/line | Other BIP39 words in the same image |
|---|---|---|---|---|
| p151 | vertical y-axis label, left of the ECB chart | "Bilan, en millions d'euros" | **bilan** (#234), 2 words left | bilan again in the title "Évolution du bilan de la BCE" |
| p154 | caption under the Weimar stamp | "Timbre poste d'une valeur faciale de 5 000 marks modifiée en 2 millions de marks (république de Weimar)" | none (timbre, poste, valeur and république are not on the list) | none; the stamp text is German: "Deutsches Reich 2 Millionen MARK" |
| p158 | grey-line label, right side of the chart, 4th line of "Temps de travail / pour acheter / une baguette, / en minutes*" | as quoted | **travail** (#1914), **acheter** (#30), **baguette** (#194), all in the same label | indice (#1030, title); baguette ×3, travail ×2 and acheter ×2 in total; **source** (#1802, "Source: Statista.") |
| p244 | top-right node of the identity web | "Opinions / Ce que j'aime" | none in that node (aime → aimer is not on the list) | joindre (#1083), métier (#1241), plural Achats → achat (#29), plural passions → passion (#1438); verb forms j'achète → acheter, partage → partager (#1435) |

**Body text (less relevant, because clue 10 is about images):**

| Marker | Page: context (OCR) | BIP39 within ±5 words |
|---|---|---|
| million | p39 "par ses multiples … un **million** giga" | multiple (#1282) |
| million | p111 "avec des millions d'euros" | — |
| million | p116 "un maximum définitif de 21 millions d'unités" | — |
| million | p125 "contre … millions pour le réseau Bitcoin" | — |
| million | p143 "39,3 millions de foyers fiscaux" | — |
| million | p167 ×3: "de libérer En … millions d'emplois", "… million d'enseignants", "… millions d'emplois" | libérer (#1134) |
| million | p226 "estimée à … millions d'habitants" | estime (#729), as a verb form |
| million | p229 "besoin de … millions de salariés" | — |
| million | p289 "traiter des millions de transactions" | — |
| minute | p69 "par périodes de 10 minutes" | période (#1463) |
| minute | p88 "en 30 minutes pour permettre au public" | public (#1568) |
| minute | p91 ×2: "dix minutes en moyenne", "de dix minutes pour Bitcoin" | — |
| minute | p160 "le temps de travail exprimé en minutes" | travail (#1914) |
| minute | p176 ×2: "la minute présente" | — |
| opinion | p62 "La liberté d'opinion est une farce" | — |
| opinion | p102 "mobiliser l'opinion" | — |
| opinion | p193 "la pensée de groupe Fonder ses opinions" | groupe (#948) |
| opinion | p198 ×4: "rang d'opinion", "aux opinions formées", "ancien qui produit des opinions", "ces opinions" | ancien (#106) |
| opinion | p201 ×3: "n'importe quelle opinion", "qu'une opinion", "une autre opinion Rappelons par exemple" | exemple (#766) |
| opinion | p293 "celle de l'opinion publique" | pouvoir (#1536); "publique" → public (#1568) |

## 3. Candidate pools from the markers (the three trinity words removed)

- **Pool A: words in the same label as a marker** (strongest link): bilan; travail, acheter, baguette.
- **Pool B: other words printed in the same three images** (p151, p158, p244): indice, **source**, joindre, métier, achat (plural only), passion (plural only), plus the verb forms acheter (j'achète) and **partager**.
- **Pool C: body-text neighbours** (weak, because they aren't in images): multiple, libérer, estime, période, public, travail, groupe, ancien, exemple, pouvoir.

## 4. Applying the same exclusion reason to other words

Rule taken from clue 10: a word is **not** in the solution if it is used **several times in the images** or **in the plural**.
- The million case (p151 + p154) shows that "several times" counts **across different images**.
- Whether repeats **inside one image** also count is unknown. I show both readings.

Counts below are for all 18 figures in the 140 pages, cover included (captions noted separately).

| Word (#rank) | Times printed in images (pages) | Plural/inflected form only? | Across-images test | Strict test (in-image repeats also count) | In templates? |
|---|---|---|---|---|---|
| **énergie** (670) | **13** (cover 1, p17 1, p37 6, p116 5) | no | **FAILS** | FAILS | yes: word 1 alternative; 13–14 |
| **monnaie** (1265) | 1 (cover) | no | passes | passes | yes: 13–14 |
| **pierre** (1482) | 1 (cover, as the author's first name) | no | passes | passes | yes: 17; a_ 13–14 |
| libre (1135) | 1 (p37) | no | passes | passes | yes |
| bilan (234) | 2, both in p151 | no | passes | **fails** | yes |
| baguette (194) | 3, all in p158 | no | passes | **fails** | yes |
| acheter (30) | 2 in p158 (+ "j'achète" in p244) | no | passes, or fails if the verb form counts | **fails** | yes |
| travail (1914) | 3 (p116 1, p158 2) | no | **FAILS** if p116 counts as an image | fails | yes |
| indice (1030) | 1 (p158) | no | passes | passes | yes |
| **source** (1802) | 3 inside (p95, p116, p158) + p17 caption | no | FAILS across all images; passes if only p158 counts | — | **no** |
| mesure (1237) | 2 (p24, p95) + p25 caption | no | **FAILS** | fails | yes (group 6) |
| nombreux (1329) | 1 (p50) | no | passes | passes | yes |
| achat (29) | 1 (p244) | **only "Achats" (plural)** | **FAILS (plural)** | fails | yes |
| passion (1438) | 1 (p244) | **only "passions"** | **FAILS (plural)** | fails | n_ tests only |
| joindre (1083) | 1 (p244) | no | passes | passes | yes |
| métier (1241) | 1 (p244) | no | passes | passes | yes |
| automne, hiver, élève, silence, parole, recevoir, donner | 1 each (p291) | no | pass | pass | yes |
| noble (1323) | 1 (p291) | **only "Nobles"** | **FAILS (plural)** | fails | n_ tests only |
| échelle (612) | 1 (p17) | no | passes | passes | **no** |
| mondial (1263) | 1 (p17) | only "mondiale" (feminine) | doubtful | doubtful | **no** |
| fossile (856), manuel (1199), physique (1478) | 1 each (p116) | no | pass | pass | **no** (physique only at 20–21 in print8p) |
| futur (888) | 2 (p116, "future" ×2) | feminine form | fails | fails | no |
| pluie (1506), soleil (1783) | 1 each (p165) | no | pass | pass | **no** |
| outil (1404) | 3 (p50) | "outils" plural ×2 | fails | fails | no |
| ampleur (100) | 1 (p95) | no | passes | passes | **no** |
| séquence (1751) | 1 (p41 legend, tiny) | no | passes | passes | **no** |
| noirceur, blanchir, cloche, hasard, chance | **0** in any figure | — | n/a: not image words | n/a | yes, **weakest** |

### What the test says about énergie, monnaie and pierre

- **monnaie and pierre** pass easily. Each is printed **once** in all the images (only on the cover), and singular.
  - "pierre" never appears as the common noun "stone" in the 140 pages; only as a first name (p220, p251, p281).
- **énergie fails the same test that removed million.** It is printed 13 times across 4 images.
- Two ways to read that:
  1. **The author's list is not complete.** Plural "Achats" and "passions" sit in the **same** p244 figure as "Opinions" and were not listed either. So the list probably names only the words a hunter would most likely pick wrongly. Under this reading, leaving énergie off the list says nothing, and **énergie + monnaie** stays the main 13–14 pair.
  2. **The rule is meant generally.** Then énergie is out everywhere in the images. The cover pair becomes **monnaie + pierre**, which print8s a_ already tests with 17 = pierre. Word 1 can't be énergie either, so it would be libre.
- My view: reading 1 is more likely (about 65/35). Clue 10 lists exactly three words, and the p244 case shows the list isn't a complete sweep. But reading 2 is a real hedge, and it is cheap because it's already in print8s a_.

## 5. Compared with the print8 templates: NEW candidate words

Template words for 1–12 today:
- libre, énergie
- noirceur, blanchir
- silence, parole, donner, recevoir, automne, hiver, élève (+noble)
- bilan
- baguette, travail, indice, acheter
- cloche, hasard, chance, mesure, nombreux
- achat, métier, joindre (+passion)

Words that **pass the trinity test** (printed once, singular, inside a figure) but are **not used at words 1–12 in any template**:

| New word | Rank → English | Page and exact text | Why it matters |
|---|---|---|---|
| **pluie** | 1506 → rotate | p165 decision tree, "0,6 Pluie" | Likely the "print P109 stats" image (Jomak); would replace cloche/hasard/chance |
| **soleil** | 1783 → tell | p165, "0,4 Soleil" | same |
| **fossile** | 856 → helmet | p116 table, "Fossile + travail manuel" | Likely the "print P72 table" (Jomak); would replace the YIN/YANG group |
| **manuel** | 1199 → noise | p116, "Fossile + travail manuel" | same |
| **physique** | 1478 → reward | p116, "Physique" (Or / Preuve column) | same (now only used at 20–21) |
| **échelle** | 612 → erase | p17 chart title, "Echelle mondiale" | Possible first image (Jomak's word 1); fills group 2's slot if the yin-yang is dropped |
| **source** | 1802 → thrive | p158 inside the chart, "Source: Statista." | In a definitely-counted image. Fails if p95/p116/p17 also count as images |
| ampleur | 100 → arrest | p95 River chart, "L'ampleur réelle de la dévaluation du dollar" | p95 may be a post-2024 addition (it runs to 2025), so weak |
| séquence | 1751 → suspect | p41 tree legend, "Changement de séquence" (tiny) | weak |

Verb forms (weaker; the author's examples are all nouns or plain words):
- partager #1435, from p244 "Ce que je partage"
- protéger #1562, from p165 "protégé"
- réaliser #1602, from p165 "Réalisation" (a noun derived from the verb)
- occuper #1357, from p291 "Occupé / Occupant"
- énumérer #691 and sortir #1794, from p50

Body-text neighbours of the markers (Pool C: multiple, libérer, estime, période, public, groupe, ancien, exemple, pouvoir) are **not** recommended. Clue 10 is about images.

## 6. Bottom line

1. The three markers sit in p151/p154, p158 and p244, and each is plural there. This strongly supports **ECB/stamp, baguette and identity web** being among the 8 images. This was already assumed.
2. Applying the author's own reason consistently **downgrades**:
   - énergie at word 1, and at 13–14 under the strict reading
   - mesure (2 figures)
   - achat and passion (plural only, in the same figure as "Opinions")
   - travail (2 images, if the p116 table counts)
   - baguette, acheter and bilan, but only if repeats inside one image count
3. It **does not touch** monnaie, pierre, libre, indice, joindre, métier or the YIN/YANG words.
4. The best **new** words are **pluie and soleil** (p165) and **fossile, manuel and physique** (p116). These would come from the images that hunter page numbers point to (print p109 and p72), instead of the bell-curve and yin-yang readings, which have no printed words. Also **échelle** (p17) and **source** (p158).
5. To fill the gaps:
   - Everand p163 and p164 (lead-in to the p165 tree; possible print-p109 figure)
   - Everand p112, p114 and p115 (lead-in to the p116 table)
   - Everand p159 (end of the baguette caption)
   - the 2024 print or PDF versions of p37, p74, p116, p165 and p244

## 7. What I could not verify

- The 159 missing pages: their figures and marker counts are unknown.
- Whether the 2024 print has the same text inside these figures. In particular: whether "Achats" is plural there, whether the ECB axis says "millions", and whether the p95, p22/p24 and p50 figures exist at all.
- Whether p116 and p291 are pictures or typeset tables in the ebook file. The screenshots can't tell; the Kindle or PDF file would.
- Where STATE.md's "P72 table of opposites" wording came from. It doesn't match what the hunter's page numbers point to.
