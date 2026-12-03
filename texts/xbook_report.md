# "xbook" PDF (from @noname_x0): edition check, pictures, Trinity, Espior

Written 19 Nov 2026, about 03:40 SGT (UTC+8), by Grok Bot (executor). No seed phrase or full template appears anywhere in this file.

**File:** `attachments/248e76…b574b15.pdf`, linked as `xbook/xbook_demo.pdf`.
- 76 A4-landscape sheets, jsPDF 2.5.2, created 7 Nov 2026 11:28 UTC (19:28 SGT).
- Each sheet is a single 1463×720 JPEG at 125 ppi with no text layer.
- The diagonal "DEMO VERSION" text is a PDF overlay, not part of the JPEGs. I OCR'd the raw JPEGs (`raw/im-NNN.jpg`, 2.5× upscale, tesseract fra; output in `ocr/`), so the watermark added no OCR noise.

## 1. Edition verdict: (a) the same Everand ebook, and only a sample of it. NOT the May 2024 print.

Evidence (all SEEN, so you can check each one):
1. **No ISBN, copyright, publisher or printer page.** I grepped all 76 OCR pages for isbn, 978, ©, édition, imprim, dépôt and Gallego. The only hits are the cover's "KONSENSUS NETWORK", the Avant-propos thanks to "mon éditeur Edouard Gallego" (S2), and "©" markers in the endnotes. Everand p5, the ISBN page, is not in this file.
2. **Each sheet matches one Everand page, word for word.** See `sheet_to_everand.tsv` for shared 4-word sequences. Examples: S11 = Everand p34 (418 of 421), S16 = p59 (449 of 456), S27 = p108 (407 of 410).
   - The sheets cover these Everand pages: 2, 6, 7, 12, 17, 19, 24, 27, 32, 34, 39, 45, 50, 55/57, 59, 64, 69, 74, 78, 83, 88, 92, 97, 102, 108, 113, 118, 125, 130, 136, 141, 143, 146, 151, 156, 158, 162(+165), 169, 171, 176, 181, 182, 186, 191, 193, 198, 204, 209, 215, 220, 221, 226, 231, 233, 238, 244, 249, 254, 259, 264, 267, 272, 276, 281, 283, 286, 291, 296/298, plus the last notes screen.
   - Every one of those pages is already in our 140 Everand screenshots, except the final notes screen (S74–S76, notes 33–37, probably Everand p299).
   - A scan for runs of 6+ consecutive 4-grams missing from our Everand text found **no new body text**. The only misses are figure labels, the notes pages and OCR noise.
3. **The page breaks show it is a sample.** About 20 of the 30 chapters appear only as their first screen, and text stops mid-sentence between sheets (S12 "…d'isoler parfaitement un système de tout échange" → S13 "5. Entropie").
   - S15 joins the end of Everand p55 ("…théorèmes mathématiques qui les fondent.") straight to the start of p57 ("Dans son ouvrage Pourquoi croit-on ?…"). p56, which we also lack, is skipped.
   - Coverage is about 25% of the book.
4. **The layout is the Everand reader:** same fonts, the folded-corner glyph top right, and the same two-column layout with slightly different line breaks. The last screens (S74–S76) show the reader's end-of-book confetti animation.
5. **It contains the same post-2024 additions as Everand:** the "domino" 1-4-6-4-1 diagram (S8 = p24) and the tools diagram (S14 = p50). The ECB chart ends at 2023 and the baguette chart at 2021, the same as Everand.
6. **Chapter openings and the sommaire are identical to Everand** (section 3).

**Confidence:** high that this is the same digital (Everand/ebook) text. High that it is not the 2024 print, because there is no print page furniture, no print page numbers, and the post-2024 diagrams are present. It is a lower-coverage copy of material we already had, not a new source. Most likely a "demo"-mode export from a reader-capture tool, which would explain both the watermark and the sampling.

## 2. Pictures in this file vs Everand

| Sheet | Everand page | Picture | Exact text inside (SEEN on `raw/`) | Exact French BIP39 words (rank) |
|---|---|---|---|---|
| S1 | p2 | Front cover | L'ÉNERGIE, FACE CACHÉE DE LA MONNAIE / PIERRE NOIZAT / ★ KONSENSUS NETWORK | énergie 670, monnaie 1265, pierre 1482 |
| S6 | p17 | Scatter chart "Echelle mondiale" | Echelle mondiale; PIB constant par habitant, en milliards de dollars; Consommation d'énergie; y = 7,0901x - 16049; R² = 0,98985; caption "Source : The Shift Project" | échelle 612, énergie 670 (caption: source) |
| S8 | p24 (2nd figure only) | Domino 1-4-6-4-1 with callout | Toutes les combinaisons dans la même colonne conduisent à la même mesure de pression. / 1 4 6 4 1 | mesure 1237 |
| S14 | p50 | Tools diagram | 2 outils = 4 états possibles; Marteau; Scie; États : Tous deux stockés / Marteau sorti, scie rangée / Marteau rangé, scie sortie / Les deux sortent; Complexité croissante; 5 outils = 32 états possibles; M S D P W; Nombre d'états = 2^5 = 32; (Trop nombreux pour être énumérés !); Chaque outil peut être soit : Stocké ou sorti de l'établi | nombreux 1329, outil 1404 |
| S36 | p151 | Chart "Évolution du bilan de la BCE", 2006–2023 | Évolution du bilan de la BCE; Bilan, en millions d'euros; 2006 … 2023 | bilan 234 (millions = marker) |
| S38 | p158 | Chart "indice baguette", 1970–2021 | L'« indice baguette » au fil des années; Évolution du prix d'une baguette de 250 grammes en France et temps de travail nécessaire pour en acheter une; Prix en euros; Temps de travail pour acheter une baguette, en minutes*; *Basé sur le smic horaire brut au premier semestre des années indiquées.; Source: Statista. | indice 1030, baguette 194, travail 1914, acheter 30, source 1802 (minutes = marker) |
| S39 | p165 | Decision tree | Evènement / Probabilités / Réalisation / Décisions / Conséquences; Temps; 0,6 Pluie; 0,4 Soleil; parapluie – protégé; non – mouillé; parapluie – encombré; non – non | pluie 1506, soleil 1783 |
| S61 | p244 | Identity web + caption "Qu'est-ce qui définit notre identité ?" | Réputation/Ce que l'on dit sur moi; Expression/Ce que je dis; Audience; Certificats/Qui peut certifier de mon identité; Publications/Ce que je partage; Achats/Ce que j'achète; Opinions/Ce que j'aime; Connaissances/Ce que je sais; Hobbies/Mes passions; Coordonnées/Comment et où me joindre; Avatars/Mon apparence; Profession/Quel est mon métier et où je travaille | joindre 1083, métier 1241 (Opinions = marker; Achats and passions are plural only) |
| S72 | p291 (part) | YIN/YANG table, **typeset** in the body font with grid lines, not a picture (Everand p291 is typeset too) | Only the rows Féminin/Masculin … Recevoir/Donner. The header and the rows Terres … Inférieur (including Automne and Hiver) fall on an earlier screen that is not in the file. | élève 643, silence 1768, parole 1432, recevoir 1604, donner 586 (Nobles is plural only) |

- **Pictures in this file that are not in Everand: none.** Every picture's text is identical to our Everand transcripts.
- **Everand pictures missing from this file**, all because those pages aren't in the sample: p22 dot box, p24 first dot box, p25 bell curve, **p37 "ÉNERGIE LIBRE" bar (libre)**, p41 tree of life, p67 Clausius photo, **p74 yin-yang symbol**, p95 RIVER chart (2025), **p116 four-asset table (fossile, manuel, physique, travail, source)**, **p154 Weimar stamp**.
  - S19 = p74, but the sheet ends at "…des stocks d'énergie polarisés." The yin-yang symbol comes next, on an uncaptured screen.
  - S37 = p156, so the stamp on p154 falls outside the sample.
- **New observation (small, medium confidence):** S39 runs straight from the lead-in "L'utilité est toujours relative. Comme l'utilité du parapluie, elle peut prendre des valeurs négatives en fonction du contexte." to the decision tree, with nothing in between. In our Everand set, that lead-in ends p162 and the tree begins p165, so p163–164 seemed to hide something. This sheet suggests no other figure sits between them. That supports "print P109 image = the decision tree", not a separate bell curve.

## 3. Sommaire and chapter openings

- **Sommaire as printed (S1):** L'ÉNERGIE, FACE CACHÉE DE LA MONNAIE; Avant-propos; Introduction; Partie I : Qu'est-ce que l'énergie ? 1. Principe de conservation, 2. Deuxième principe, 3. Troisième principe, 4. Énergie, 5. Entropie, 6. Information, 7. Temps, 8. Principes; Partie II : Économie et monnaie 9. Bitcoin, 10. Inflation, 11. Monnaie.
  - It stops at 11, exactly where Everand p2 stops. The rest (p3: 12–30, Conclusion …) is not in this file. Where it overlaps, it is identical to Everand.
  - The chapter headings in the body (S11 "4. Énergie" … S66 "30. Patriarcat", plus Conclusion, À propos de l'auteur, Bibliographie, Glossaire & notes) match the Everand list of 30 chapters exactly.
- **Ch4 Énergie, first sentence (S11, SEEN):** « Pourquoi écrire sur l'énergie ? C'est à la fois une abstraction et une réalité physique universelle aux effets bien concrets. » This is identical to `chopen/c04.txt` (Everand p34). The rest of the first paragraph is identical too.
- **Ch11 Monnaie, first sentence (S27, SEEN):** « Selon la définition du dictionnaire Larousse, la monnaie est une pièce de métal frappée par l'autorité souveraine pour servir à la mesure des valeurs, aux échanges, à l'épargne (monnaie d'or, d'argent, de cuivre) ou tout instrument légal ayant les mêmes fonctions (monnaie de papier, monnaie de compte). » This is identical to `ch11_open.txt` (Everand p108), and so is the second paragraph.
- **Differences from Everand: none.** The caveat remains: both texts are the revised ebook, not the 2024 print.

## 4. Trinity filter on this file's pictures

The script is `espior/trinity.py` on `espior/work/xbook/figures.json`, built by hand from the transcripts above.
- **Agreed exclusions** (the same `--exclude-pages 22,24,25,41,50,67,95,291` that Espior uses for the Everand stand-in): 5 interior pictures plus the cover, **11 survivors**: échelle | bilan | indice, baguette, travail, acheter, source | pluie, soleil | joindre, métier. The cover gives monnaie, pierre. R1 drops énergie. Saved as `work/xbook/trinity_agreed_excl.json`.
- **No exclusions:** 7 pictures plus the cover, 14 survivors (adds mesure, nombreux, outil).
- **Compared with our 13:**
  - libre, fossile, manuel and physique are missing because p37 and p116 aren't in the sample.
  - travail and source only "survive" because their second picture (p116) is missing.
  - So the different survivor set is a **coverage artefact, not a content difference**. The words inside each shared picture are identical. The 13-survivor result from Everand still stands.

## 5. What I ran

- **The full Espior pipeline on the PDF itself, `--tiny`** (`xbook/espior_tiny_run.out`). It is **not valid** for an image-only PDF: automatic ingest treats every sheet as a "picture", which gives 61 pictures, 207 survivors, 0 templates, 0 combinations and no search.
  - The work folder was renamed to `espior/work/xbook_autoingest_INVALID`.
  - Lesson for Espior: an image-only PDF needs the figure list set by hand, as done in section 4.
- **No content differs from Everand**, so as the brief says I ran only the tiny sanity set: `./run_espior.sh --everand --tiny` (`xbook/espior_everand_tiny_rerun.out`). Trinity reproduced 7 pictures plus the cover and 13 survivors. **4 templates, 646,464 combinations, 0 hits.** Logged in `espior/searches.log`, 19 Nov 2026 03:33–03:34 SGT. Because those templates are identical to the 17 Nov dry run, this was an engine sanity check, not new coverage.
- The tiny build had overwritten `work/everand/templates` with only the 4 tiny files. I regenerated the full set (106 templates plus the manifest) with `build_templates.py`, without searching.
- Nothing else ran. print7p was not touched, production hunt.py was not touched, no secret file exists, and nobody was contacted.

## 6. What this means

- This file does not give us the 2024 print. It is a partial copy of the Everand ebook we already had. Espior's real launch still needs a full first-print scan or PDF; for an image-only scan, the picture list will need setting by hand.
- The only small gain is that p163–164 seem to hold no extra figure before the decision tree, plus the text of notes 33–37 (not relevant to the BIP39 words).
