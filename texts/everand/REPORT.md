# Everand screenshots: inventory and extraction (Phase 1)

Book: *L'énergie, face cachée de la monnaie*, Pierre Noizat, Konsensus Network, as shown on Everand.
Screens checked: 140 phone screenshots in `raw/`. Pages are numbered by Everand ("PAGE X OF 299"), **not** by the printed book.
Each Everand page is one two-column screen. Where two captured pages are next to each other, the text runs straight on (checked at p24→p25→p26), so every gap below is text we really don't have.

How to read this report: **SEEN** means you can check it on the screenshot named. **INFERRED** means my reasoning, with a confidence level.

---

## 1. What we have

- **140 screenshots = 140 different Everand pages.** There are no duplicates.
- Page numbers: 134 were read by OCR. I checked each one against the "% read" figure on the same bar, and all of them agreed. The other 6 I read by eye:
  - `Screenshot_…17-10-20-304` = p16, `…17-13-06-682` = p59, `…17-14-00-261` = p73, `…17-14-22-078` = p77, `…17-19-18-259` = p170. The bar is visible but OCR missed it.
  - `Screenshot_…17-04-39-084` = **p2 (INFERRED, high confidence).** It is the cover plus the first half of the sommaire, scrolled so the page bar is cut off. The p3 screenshot carries on the sommaire exactly where this one stops ("Partie III" → "17. Amour").
- **Blurry or unreadable: none.** All text is sharp. Average OCR confidence is about 95%. The lowest pages (83–86%) are the cover, the sommaire and chart pages, where OCR is always weaker. I read those by eye instead.
- Mostly blank pages (this is normal, not a defect): p16, p73, p77, p170 and p214 are chapter or part ends with one line or only a header.
- The page-to-file list is in `pagemap.tsv`, the images are in `pages/pNNN.jpg`, and the text is in `text/pNNN.txt`. On figure pages, the end of the text file has a section checked by eye.

Captured pages: 2 3 5 6 7 [phone-redacted] [phone-redacted] [phone-redacted] [phone-redacted] [phone-redacted] [phone-redacted] [phone-redacted] [phone-redacted] 92 95 97 99 102 104 107 108 111 113 116 118 120 123 125 128 130 133 135 136 139 141 143 146 149 151 154 156 158 160 162 165 167 169 170 171 174 176 179 181 182 185 186 189 191 193 196 198 201 203 204 207 209 212 214 215 218 220 221 224 225 226 229 231 233 236 238 241 243 244 246 249 251 254 256 258 259 262 264 266 267 270 272 275 276 279 280 281 283 286 289 291 293 296 298

## 2. What is missing (159 pages)

1, 4, 8-9, 11, 13-14, 20-21, 23, 28-29, 31, 33, 35-36, 38, 40, 42, 44, 46-47, 49, 51-52, 54, 56, 58, 60-61, 63, 65-66, 68, 70-71, 75-76, 79-80, 82, 84-85, 87, 89-90, 93-94, 96, 98, 100-101, 103, 105-106, 109-110, 112, 114-115, 117, 119, 121-122, 124, 126-127, 129, 131-132, 134, 137-138, 140, 142, 144-145, 147-148, 150, 152-153, 155, 157, 159, 161, 163-164, 166, 168, 172-173, 175, 177-178, 180, 183-184, 187-188, 190, 192, 194-195, 197, 199-200, 202, 205-206, 208, 210-211, 213, 216-217, 219, 222-223, 227-228, 230, 232, 234-235, 237, 239-240, 242, 245, 247-248, 250, 252-253, 255, 257, 260-261, 263, 265, 268-269, 271, 273-274, 277-278, 282, 284-285, 287-288, 290, 292, 294-295, 297, 299

Good news (SEEN): **the first page of all 30 chapters was captured**, as were Avant-propos (p6), Introduction (p7), Conclusion (p276), À propos de l'auteur (p281), Bibliographie (p283) and Glossaire & notes (p286). Chapter starts: 1 p17, 2 p19, 3 p27, 4 p34, 5 p45, 6 p59, 7 p64, 8 p74, 9 p78, 10 p92, 11 Monnaie p108, 12 p136, 13 p143, 14 p146, 15 p151, 16 p158, 17 p171, 18 p176, 19 p182, 20 p186, 21 p191, 22 p193, 23 p204, 24 p215, 25 p221, 26 p226, 27 p233, 28 p244, 29 p259, 30 p267.

## 3. Sommaire (SEEN, p2 + p3)

The full list is in `sommaire.txt`. Avant-propos, Introduction; **Partie I : Qu'est-ce que l'énergie ?** 1 Principe de conservation, 2 Deuxième principe, 3 Troisième principe, 4 Énergie, 5 Entropie, 6 Information, 7 Temps, 8 Principes; **Partie II : Économie et monnaie** 9 Bitcoin, 10 Inflation, 11 Monnaie, 12 Progrès, 13 Promesse, 14 Rareté, 15 Spéculation, 16 Utilité; **Partie III : Religion et croyances** 17 Amour, 18 Bonheur, 19 Confiance, 20 Croyance, 21 Intangible, 22 Religion, 23 Science; **Partie IV : Société et libertés** 24 Complot, 25 Égalité, 26 Empire, 27 Humanité, 28 Identité, 29 Liberté, 30 Patriarcat; Conclusion, À propos de l'auteur, Bibliographie, Glossaire & notes.
This matches our existing sommaire word pool: énergie, monnaie, progrès, amour, bonheur, science.

Copyright page (SEEN, p5): "ISBN 978-9916-723-85-2Hardcover / 978-9916-723-86-9Paperback", "Edition : Edouard Gallego", "Konsensus Network".

## 4. Every figure in the 140 pages

I found them in two ways: an automatic scan for pictures and colour on every page, then a look by eye at all 140 pages on contact sheets. **18 figures were found (plus a tiny star logo on p5).** Every one of them was already in our earlier set (`images_text/`), and the Everand page numbers are the same. **No figure was new to us.** Full transcripts are in `figures/figures.json` and at the end of each `text/pNNN.txt`.

| Everand page | What it is | BIP39 words printed INSIDE it (SEEN) |
|---|---|---|
| p2 | Front cover | énergie, monnaie, pierre (the title is "L'ÉNERGIE, FACE CACHÉE DE LA MONNAIE", plus "PIERRE NOIZAT"). **No "libre" on the cover.** |
| p17 | Chart "Echelle mondiale" (GDP vs energy); "Source : The Shift Project" | échelle, mondiale→mondial, énergie (source in the attribution) |
| p22 | Box with 10 dots | none (no text) |
| p24 | Dot box, plus the "domino" 1-4-6-4-1 diagram with a callout | mesure ("…conduisent à la même **mesure** de pression") |
| p25 | Red bell curve "Probabilité" | none inside; the caption has "mesure" ("au fur et à **mesure**") |
| p37 | Grey bar "Energie thermique / cinétique / potentielle / électrique / chimique" over "**ÉNERGIE LIBRE**" | énergie, **libre** |
| p41 | Tree of life (Bactéries / Archaea / Eucarya) | séquence (in the legend); "Animals" is English |
| p50 | Tools diagram: "2 outils = 4 états possibles" → "5 outils = 32 états possibles", "(Trop **nombreux** pour être énumérés !)" | outil(s), **nombreux** |
| p67 | Photo of Rudolf Clausius | none |
| p74 | Yin-yang symbol (black and white) | none |
| p95 | Chart "Dévaluation monétaire contre inflation « officielle »", **2000→2025**, RIVER, Source: FRED | ampleur, mesure ("La **mesure** « officielle »"), source |
| p116 | Table: Bitcoin / Or / Actions / Euro × Source d'énergie / Temporalité / Preuve | source, énergie, fossile, **travail**, manuel, physique, future→futur |
| p151 | Chart "Évolution du **bilan** de la BCE", axis "Bilan, en **millions** d'euros", **2006→2023** | **bilan**, millions→million (excluded word) |
| p154 | Weimar stamp "Deutsches Reich 2 Millionen MARK"; caption "Timbre poste … modifiée en 2 millions de marks (république de Weimar)" | inside: none (German); caption: millions (excluded) |
| p158 | Chart "L'« **indice baguette** » au fil des années", **1970→2021**, Source: Statista | **indice, baguette, travail, acheter**, minutes (excluded), source |
| p165 | Decision tree: Evènement / Probabilités / Réalisation / Décisions / Conséquences; Temps → Pluie 0,6 / Soleil 0,4; parapluie, protégé, mouillé, encombré | pluie, soleil |
| p244 | Identity web: Réputation, Expression, Audience, Certificats, Publications, **Achats** (Ce que j'achète), Opinions, Connaissances, Hobbies (Mes passions), Coordonnées (Comment et où me **joindre**), Avatars, Profession (Quel est mon **métier** et où je travaille); caption "Qu'est-ce qui définit notre identité ?" | **achat, joindre, métier**, passion, opinions (excluded) |
| p291 | Table YIN / YANG: Terres/Ciel, **Automne**/Printemps, **Hiver**/Été, Nuit/Jour, Stock/Flux, Ministre/Souverain, Inférieur/Supérieur, Féminin/Masculin, Fils/Père, Cadet/Aîné, Roturiers/Nobles, Misère/Réussite, Deuil/Mariage et naissance, Pair/Impair, Occupé/Occupant, **Élève**/Maître, **Silence**/**Parole**, **Recevoir**/**Donner** | **automne, hiver, élève, silence, parole, recevoir, donner**, nobles→noble |

The sentence just before and just after each figure is in `figures/figures.json`. Three figures have their lead-in sentence on a missing page: p24 (on p23), p116 (on p115) and p165 (on p164). The p158 caption breaks off ("…le temps de travail nécessaire pour acheter") and carries on to missing p159.

### Where each of our current words comes from

| Word(s) | Source on Everand | SEEN or INFERRED |
|---|---|---|
| énergie | cover p2 (title); also inside p37, p17, p116 | SEEN |
| libre | **only inside p37** ("ÉNERGIE LIBRE"), **not on the cover** | SEEN. Our label "cover: libre/énergie" only holds if "libre" means the p37 image. |
| noirceur, blanchir | no figure prints these words. They have to be a picture reading of the black-and-white yin-yang (p74). The nearby text says "Le yin, représenté en noir … (laissant apparaître le fond blanc)" (p289, glossary) | INFERRED: medium-low confidence. Neither word is printed anywhere in the 140 pages. |
| silence, parole, donner, recevoir, automne, hiver, élève | YIN/YANG table, p291 | SEEN |
| bilan | ECB chart title and axis, p151 | SEEN |
| baguette, travail, indice, acheter | baguette chart, p158 (travail is also in the p116 table) | SEEN |
| cloche, hasard, chance | **not printed in any figure.** "cloche" can only be a reading of the bell-curve shape (p25). The word "chances" is in the p25 body text ("6 fois plus de chances"), not in the figure. "hasard" is only in body text (p64, p154, p156, p236). | INFERRED: medium confidence for cloche = p25 shape; low for hasard/chance as image words. |
| mesure | inside p24 (callout), p95 (label), and the p25 caption | SEEN (which one we use is still open) |
| nombreux | inside p50 tools diagram | SEEN |
| achat, métier, joindre | identity web, p244 | SEEN |

## 5. Surprises and edition warnings

1. **The Everand copy has a chart that runs to 2025** (SEEN, p95: x-axis "2000 2005 2010 2015 2020 2025"). Yet its copyright page (p5) shows the same 2024 ISBNs. So **"same ISBN" does not mean "same content as the 2024 print"**. The ebook was updated after 2024 without a new ISBN. The words "2025" and "mars 2025" appear nowhere else in the 140 pages. INFERRED (high confidence): Everand = the updated digital text, not the 2024 print. This matches the hunters' reports that this chart is not in the 2024 print.
2. **The tools diagram (p50) and the "domino" diagrams (p22, p24) are also in this copy.** One hunter (blog comment, see `research_hunters_comments.md`) says recent editions added domino diagrams to "Deuxième principe". The Amazon Kindle sample (`../sample/`, which covers Everand p1–34) shows the same particle diagrams, so it is the same updated ebook text. INFERRED (medium): p22/p24, and possibly p50, may be later additions too. We can't confirm them as 2024-print images from Everand alone.
3. **Charts that end before 2025** (the "p61-style" check): p151 ECB balance sheet ends at **2023**, and p158 baguette chart ends at **2021**. Both would fit a 2024 print. p17 shows no years. SEEN.
4. **The YIN/YANG opposites table is in the back matter**, not mid-book (SEEN: p286 starts "Glossaire & notes", p289 has "Notes sur le taoïsme", and p291 shows "8 pages (3 min) left in this book"). Our STATE note puts this table at **print page 72**. In a ~200-page print, the glossary would come near the end, not at p72. INFERRED (medium): either the "P72" label is wrong, or the 2024 print put this table somewhere else. Worth checking against a real 2024 print photo.
5. **No bell curve near print p109.** Our STATE note lists a "P109 bell curve". The only bell curve in Everand is p25 (Partie I). Using the known matches (print 99 = Everand 151, print 101 = 154, print 105 = 158, print 174 = 244), print 109 should fall around **Everand p162–164**. p162 has no figure, and p163–164 are missing. p165 (a decision tree, not a bell curve) begins at the top of its page, so its lead-in is on p164. INFERRED (medium): either there is a figure on p163/164, or the "P109 bell curve" is really this decision tree or a mislabel.
6. The 1960 author birth-year correction: "1960" appears only in unrelated contexts (p27 Prigogine, p99 population, p118 new franc). Nothing in the 140 pages mentions Olympic years.

## 6. Black Trinity Test data (captured pages only)

The full table, with every occurrence, the words on either side, BIP39 status and context, is in `trinity_occurrences.tsv`. Counts come from OCR and include figures, plus one figure label that OCR missed (noted below).

**million / millions: 13** (million ×2, millions ×11) on 11 pages: p39 ("un million"), p111, p116 ("21 millions d'unités"), p125 ("200 millions"), p143 ("39,3 millions de foyers"), p151 (**inside the chart**: "Bilan, en millions d'euros"; read by eye, OCR missed it), p154 (**figure caption**: "en 2 millions de marks"; the stamp itself says German "Millionen"), p167 ×3, p226, p229, p289.

**minute / minutes: 8** (minute ×2, minutes ×6) on 6 pages: p69 ("périodes de 10 minutes"), p88 ("en 30 minutes"), p91 ×2 ("dix minutes"), p158 (**inside the chart**: "Temps de travail pour acheter une baguette, en minutes*"), p160 ("travail exprimé en minutes"), p176 ×2 ("la minute présente").

**opinion / opinions: 12** (opinion ×7, opinions ×5) on 7 pages: p62 ("liberté d'opinion"), p102, p193, p198 ×4, p201 ×3, p244 (**inside the figure**: "Opinions / Ce que j'aime"), p293 ("l'opinion publique").

BIP39 words right next to these: **almost none.** The words on either side are mostly "de / des / en / d' / la" or numbers. The only list words within 3 words are: p160 travail (1914 upset) … "en minutes"; p167 libérer (1134 misery) … "2,2 millions"; p193 groupe (948 island) … "ses opinions"; p201 "opinion Rappelons par exemple" (exemple 766 garden); p69 "périodes" (plural of période, 1463 replace); p293 "opinion publique" (feminine of public, 1568 sentence).

**Inside images: exactly one of each.** million in p151, minutes in p158, Opinions in p244. These are the three figures that also hold our words bilan / baguette-travail-indice-acheter / achat-métier-joindre. SEEN.

**énergie / énergies / energie: about 640** in the OCR text, on 101 of 140 pages. That is too many to list here; all are in the TSV. Inside figures (SEEN): cover p2 ×1, p17 ×1, p37 ×6 (five labels + "ÉNERGIE LIBRE"), p116 ×5. The most common list-word neighbour is **"énergie libre" (about 20 times**: p12, p18, p30, p37, p39, p48, p55, p167, p286, p289), then "énergie fossile" (about 9: p12, p81, p83, p99, p139, p165, p254).

## 7. What to capture next (priority order)

INFERRED, from page gaps next to known figures and from the print-page matches above:

1. **p163, p164** (and p159, p161): the gap where print "P109" should fall. p164 has the lead-in to the p165 decision tree, and p159 finishes the baguette caption.
2. **p112, p114, p115**: print p72 should fall around Everand ~114 if pages are spread evenly. p115 holds the lead-in to the p116 table.
3. **p290, p292**: "Notes sur le taoïsme", between the yin/yang description (p289) and the YIN/YANG table (p291), and just after it.
4. **p23**: lead-in to the p24 domino diagram, in "Deuxième principe", where hunters say diagrams were added.
5. **p38, p40**: right after the "Énergie libre" bar, and the photosynthesis section ("Exemple de conversion d'énergie : la photosynthèse", p39).
6. **p152, p153, p155, p157**: between the ECB chart and the stamp, in Spéculation.
7. **p96, p245**: right after the dévaluation chart and the identity web.
8. Then everything else in the missing list, so the Trinity counts are complete. Also capture p1 and p4 (front matter) and p299 (the last page).

Tip for capturing: one screenshot per page with the "PAGE X OF 299" bar showing, and with the same window size and font, worked perfectly this time.

## Files
- `pages/pNNN.jpg`: screenshot for each Everand page; `pagemap.tsv`: which raw file each page came from
- `text/pNNN.txt`: OCR text by column; figure pages end with a section checked by eye
- `figures/figures.json` (+ `figures.py`): every figure, the text inside it, its caption, the sentences before and after, and the BIP39 words in it
- `trinity_occurrences.tsv`: every million/minute/opinion/énergie occurrence with neighbours
- `sommaire.txt`: the table of contents
