# Trinity filter re-run on the FULL Everand ebook (19 Nov 2026, ~13:30 SGT)

Analysis only. No search was launched; print7p and hunt.py were not touched; no phrase is assembled anywhere (per-slot pools only).
Scripts and raw output: `trinity_full/` (`cont.py`, `count.py`, `report.py`, `occ.json`, `rows.json`, `continuity_139_joins.tsv`). Word list: `zero_repeat_words.tsv`.

## 0. Key correction: the 140 screenshots are (essentially) the whole ebook

Everand's "PAGE X OF 299" counter skips numbers: each screenshot is one two-column screen. I checked **all 139 joins** between consecutive captured screens (last words of screen N against first words of the next), automatically and then by eye for every join that was not an obvious mid-sentence run-on.

| Join type | Count | Verdict |
|---|---|---|
| Sentence clearly runs on (lowercase continuation, e.g. p30 "…une planète voire un" → p32 "univers complet"; p108 "…confiée à un" → p111 "tiers bien identifié"; p158 "…pour acheter" → p160 "une baguette.") | 66 | continuous |
| Next screen opens a new chapter / part / Conclusion / front or back-matter section | 33 | natural break |
| Paragraph break inside a chapter (read by eye; topic and argument carry straight on, e.g. p19→p22, p111→p113, p176→p179 "…l'essence du yin." → "[L]'aspiration … l'essence du yang") | 40 | continuous |
| **Real gap** | **0** | — |

Small defects found (not page gaps):
- **p7→p10:** the hyphenated fragment "diffi-" is missing ("où il devient ‖ cile de démêler"). Checked on both screenshots: Everand dropped the first half of a word split across screens. This is one half-word, not a missing page.
- **p299 was not captured.** p298 ends with endnote 31. Any later endnotes (URLs and references) would be on p299. This is back-matter only.
- The OCR occasionally loses a capital L ("l'aspiration"); counts fold case, so this has no effect.

**Verdict:** the body text, the sommaire, the bio and all figures are complete for the ebook edition. Every "minimum count / 159 missing pages" caveat in earlier files no longer applies to the ebook. The caveat that this is the revised ebook and not the May 2024 print still stands: the p95 chart runs to 2025.

Sanity check: the full text contains **558 distinct BIP39-FR words in exact list form**. Hunter Lamoly62304J (X, 20 May 2026) counted **557**, a match within one word.

Counting method:
- Body text is the OCR with words split across lines and across screens rejoined.
- On figure pages, the OCR of the figure itself was cut out and replaced by the eye-checked transcript (`figures.json`), so nothing is counted twice.
- Zones: figure (inside the image), caption (p17 source line, p25, p154, p244), front (sommaire and title, p2–p5), body, back (bio, bibliography, glossary and notes, p281+).
- Forms: exact singular, plural (-s, -x, -aux), feminine (-e, -es). Accents and case are ignored.

---

## 1. Picture words 1–14 (user's Trinity rules)

Rules applied:
- **R1:** drop any BIP39 word printed more than once across the images. The author's clue 10 reason: « utilisés plusieurs fois dans les images ».
- **R3:** drop any word that appears in the images only in the plural.
- **R4:** exact list form only.

Now that the figure inventory is complete, R1 is applied across **all 18 figures** of the book (17 interior figures plus the cover), not just our chosen 8.

### 1a. Every figure in page order: BIP39 words printed inside it

| Page | Figure | BIP39 words inside (form) | Kept / dropped and why |
|---|---|---|---|
| p2 | Front cover | énergie, monnaie, pierre | **énergie dropped** (R1: 13× across p2, p17, p37×6, p116×5). **monnaie kept, pierre kept** (1× each in images). |
| p17 | Scatter "Echelle mondiale" | échelle; mondiale; énergie | **échelle kept**. mondiale dropped (R4: feminine). énergie dropped (R1). Caption "Source" is outside the image, and source is dropped by R1 anyway. |
| p22 | Dot box | none | — |
| p24 | Dot box + 1-4-6-4-1 diagram | mesure | dropped (R1: also inside p95) |
| p25 | Bell curve | none inside (caption: mesure) | — |
| p37 | Energy-forms bar, « ÉNERGIE LIBRE » | énergie ×6, libre | **libre kept**; énergie dropped (R1) |
| p41 | Tree of life | séquence; "Animals" (English) | séquence: 1× in images → would survive *if* this figure is one of the 8 |
| p50 | Tools/states diagram | outils ×2, outil ×1, nombreux | outil and nombreux survive under the across-pictures-only reading; outil dies if within-picture repeats count |
| p67 | Clausius photo | none | — |
| p74 | Yin-yang symbol | none | — |
| p95 | Dévaluation chart | ampleur, mesure, source | ampleur 1× → would survive if chosen; mesure and source dropped (R1) |
| p116 | Money table | source, énergie ×5, fossile, travail, manuel, physique, future ×2 | **fossile, manuel, physique kept**. travail dropped (R1: also p158 ×2). source and énergie dropped (R1). future dropped (R4). |
| p151 | ECB balance-sheet chart | bilan ×2 (title + axis), millions | **bilan kept** (repeat is within one picture); million is a marker (plural) |
| p154 | Weimar stamp | none in French (stamp text is German "Millionen"; caption says "millions") | — |
| p158 | Baguette-index chart | indice, baguette ×3, travail ×2, acheter ×2, minutes, source | **indice, baguette, acheter kept** (repeats are within one picture). travail and source dropped (R1). minutes is a marker (plural). |
| p165 | Decision tree | pluie, soleil | **pluie, soleil kept** |
| p244 | Identity web | Achats, Opinions, passions (all plural), joindre, métier | **joindre, métier kept**. achat and passion dropped (R3: plural only). opinions is a marker (plural). |
| p291 | YIN/YANG table (glossary) | automne, hiver, élève, silence, parole, recevoir, donner; Nobles (plural) | 7 words at 1× each; would survive if this table is one of the 8 |

### 1b. Result

- **The 13 survivors are confirmed unchanged:** échelle, libre, fossile, manuel, physique, bilan, indice, baguette, acheter, pluie, soleil, joindre, métier.
  - This applies to our 7 interior pictures (p17, p37, p116, p151, p158, p165, p244). That is still **one word too many** for slots 1–12.
- **Cover pair is confirmed as monnaie + pierre.** énergie is removed by R1 once all images are counted (13 times).
- Stricter variant (repeats *within* one picture also count): bilan, baguette, acheter and outil also drop, and our set falls to 10 words. **No** choice of 7 interior pictures then gives exactly 12. So the strict variant is impossible, and R1 must mean *across pictures*.
- **New:** with the complete figure list, **35 different choices of 7 interior pictures give exactly 12 surviving words.** These choices draw in p41 (séquence), p50 (outil, nombreux), p95 (ampleur) and p291 (7 yin/yang words). So the Trinity rules alone do not prove that our 7 pictures are the right ones. Our set (13 words) needs one extra rule to drop a word; see §3, where ch4 gives exactly that.

### 1c. The three markers, exact full-book counts

| Marker | Inside images | Captions | Body | Back-matter | Total | Forms |
|---|---|---|---|---|---|---|
| million | 1 (p151 axis "millions") | 1 (p154 stamp caption "millions"; the stamp itself says "Millionen") | 10 (p39, 111, 116, 125, 143, 167×3, 226, 229) | 1 (p289) | **13** | 2 singular, 11 plural; **plural only in images** |
| minute | 1 (p158 "minutes") | 0 | 7 (p69, 88, 91×2, 160, 176×2) | 0 | **8** | 2 singular, 6 plural; plural only in images |
| opinion | 1 (p244 "Opinions") | 0 | 10 (p62, 102, 193, 198×4, 201×3) | 1 (p293) | **12** | 7 singular, 5 plural; plural only in images |

These match the earlier 140-page counts exactly, so they were never really minimums.
The author's reason "used several times in the images **or** in the plural" fits as follows:
- All three are plural in the images.
- Only million is "several times", and only if the p154 stamp or its caption counts as image text.
- That supports reading "in the images" as all of the book's figures, and it supports R1 being applied across figures.

---

## 2. Whole-book variant (body + images + captions)

The survivors in the whole book (all zones, all forms):

| Word | Images | Body + back (singular / plural) | Whole-book total | Once in whole book? |
|---|---|---|---|---|
| échelle | 1 | 17 / 0 | 18 | no |
| libre | 1 | 36 / 0 | 37 | no |
| fossile | 1 | 6 / 7 | 14 | no |
| manuel | 1 | 1 / 0 | 2 | no |
| physique | 1 | 35 / 12 (some feminine-adjective uses) | 48 | no |
| bilan | 2 | 11 / 0 | 13 | no |
| indice | 1 | 2 / 0 | 3 | no |
| baguette | 3 | 4 / 0 | 7 | no |
| acheter | 2 | 9 / 0 | 11 | no |
| pluie | 1 | 1 / 0 | 2 | no |
| soleil | 1 | 3 / 0 | 4 | no |
| **joindre** | 1 | 0 / 0 | **1** | **yes, the only one** |
| métier | 1 | 1 / 3 | 5 | no |
| monnaie (cover) | 1 | 238 / 29 | 268 | no |
| pierre (cover) | 1 | 3 / 0, all first names (Pierre Michon, Pierre-Marie Lledo, Pierre Noizat in the bio); never "stone" | 4 | no |

**Conclusion:** a whole-book "used only once" rule would leave 1 of the 14 picture words (joindre) and makes clue 10 unworkable. It also cannot explain why the author singled out million, minutes and opinions, since every survivor is also used several times in the body.
**The rule must be image-scoped. This changes none of our picks.**

### 2a. BIP39 words used EXACTLY ONCE in the whole book (user's extra request)

Definition: the word has exactly one occurrence in the entire ebook across body, images, captions, sommaire and back-matter, counting all its forms (singular, plural, feminine).

- **217 words** (216 after removing the vétusté false match): 168 printed in singular form (167 real), 41 only as a plural, 8 as feminine forms.
- By zone: 201 in body, 14 in back-matter, **2 inside images**.

The full table is in `zero_repeat_words.tsv`, in page order, with columns page, word, FR index (1-based), EN word, form, zone, printed token and flags.

Flags:
- **Inside an image:** **ampleur** (p95 chart, FR #100) and **joindre** (p244 identity web, FR #1083). joindre is one of our survivors.
- **Sommaire:** none. All 7 sommaire words are used many times.
- **ch4 opening:** none.
- **ch11 opening:** **papier** (p108, the Larousse definition « monnaie de papier »). It is the only occurrence of papier in the book.
- **Slot candidates:** joindre (picture word).
- **Correction:** the p88 entry "vétuste" (FR #1998, the 1998 Olympic-year word) is really the printed noun **vétusté**, accent on the final e. Accent folding matched it to the list word. The exact list word vétuste does **not** appear. The TSV row is kept but flagged here.
- Other accent-folding matches checked: remarqué→remarque ×5, mesuré→mesure ×3, limité, élevé→élève ×2, and a few more, each 1–5 occurrences. None touches a slot candidate. Unaccented capitals such as "Energie" in figures are real.

Singular once-only words in page order:
7 emporter, hommage · 10 associer · 15 sembler · 17 optique · 27 ajouter · 30 appareil · 37 hélium · 39 descente, isoler · 43 acier, tissu · 48 inscrire, valise, évaluer · 50 affecter, éléphant · 53 immuable · 55 binaire, refaire · 59 frère · 69 jeunesse · 72 dialogue, reculer, remonter · 74 géant, primitif · 78 accuser, octobre · 86 uranium · 88 maison, (vétusté: not the list word) · **95 ampleur (image)** · 99 ubuesque · 102 espoir · 104 circuler · 108 affiche, confier, exécuter, **papier** · 118 érosion · 120 usure · 128 sanction, voter · 133 nocif · 135 forcer · 136 fléau · 141 humble, élargir · 143 vapeur · 146 fourmi, soldat · 160 intuitif · 165 amateur, dicter · 167 recruter · 171 essayer, intime, reprise, sublime · 174 aimable, écureuil · 176 cadeau, fugitif, lettre, plaisir, toboggan · 179 nuage, prélude, traction, éloge · 182 fédérer · 186 cimenter, inventer · 189 risible · 193 avancer, comédie, strict · 198 embellir · 201 endosser, posture, refuge · 203 chambre, royaume, figure, éteindre · 207 remède · 209 diriger, réformer, éternel · 212 alerte, lanceur, épreuve · 215 suffixe · 218 enfermer, imiter · 221 avide, englober, soucieux · 224 exceller, ruche · 226 crainte, déclarer, empereur, impérial, niche, vaincre, vocation · 229 faveur, occasion · 231 friction · 233 aider, causer, chien, fuite, obéir · 236 fortune, pivoter, renoncer · 238 anxieux, relever · **244 joindre (image)** · 246 domicile · 249 digital, miroiter, nommer, peintre · 251 filtrer, socle, évolutif · 254 anéantir, infliger, plaque · 256 messager, prévoir · 259 aspirer, triomphe · 264 anonyme, projeter, véhicule · 266 folie, voile · 267 abdiquer, agréable, enviable · 270 entraver · 272 calmer, tordre · 275 jardin, occuper, pelouse · 276 chimère, retenir, réagir · 279 offrir, écrivain · 281 adresse · 283 académie, volume, navire · 286 rouge, biologie, géologie, numéro · 289 polaire, rustique · 293 mutation · 296 février.

Caveat: these are OCR-based counts. One misread can turn a twice-used word into a once-used one, or the reverse. Before using any single entry, check it by eye on its screenshot.

---

## 3. Whole-phrase variant: no word repeated across the 21 French slots, singular forms only

Candidate pools tested:
- **1–12:** our 13 survivors, drop one.
- **13–14:** énergie, monnaie, pierre (ordered pairs).
- **15–16:** utopie, vitrine, vaillant (1965), vedette, vague, vilain, vipère, verser, vernir, veston, vision, vitesse (ordered pairs).
- **17:** accepter, pierre, querelle, noisette, alchimie, agacer, amiral.
- **18–19:** the 7 sommaire words (ordered pairs).
- **20–21:** either the ch4 first two sentences (énergie, physique) or two words from the ch11 first sentence (monnaie, pièce, métal, mesure, épargne, argent, cuivre, légal, papier, in order of appearance).

### 3a. Which candidates clash

- **énergie:** cover / sommaire / ch4 opening.
- **monnaie:** cover / sommaire / ch11 opening.
- **pierre:** cover / slot 17.
- **physique:** picture p116 / ch4 opening.
- **mesure:** ch11 opening (already dropped from the pictures).
- **Year words clash with nothing.** No year word is a picture, cover, sommaire or opening word.

### 3b. How much the space shrinks

- **Overall:** from 112.0 M combinations to 51.4 M (×0.46).
- **Branch ch4 (20–21 = énergie, physique): from 22,932 to 240 combinations (×0.010), not counting the year pairs.** The no-repeat rule then forces four things:
  - **physique must be the one picture word dropped.** This resolves exactly the "13 words for 12 slots" excess.
  - **cover = monnaie + pierre** (either order).
  - **17 ≠ pierre**, so it must be accepter or another non-pierre option.
  - **18–19 come from {économie, progrès, amour, bonheur, science}**, since énergie and monnaie are already used.
- **Branch ch11:** from 825,552 to 388,960 (×0.47). It only removes options containing monnaie, plus mesure where it clashes. It forces nothing useful.

### 3c. Do the slot candidates appear in the book? (full ebook, exact counts)

| Candidate | Occurrences in the full ebook |
|---|---|
| utopie (1960) | **0** (only "dystopie" on p229) |
| vitrine (2024) | **0** |
| vaillant (1965), vedette (1980), vilain (2008), vipère (2012), verser (1994), vernir (1992), veston (1996) | **0** each |
| vague (1964) | plural only (2×) |
| **vision (2018, winter)** | **9** (8 singular) |
| **vitesse (2022, winter)** | **20** (18 singular) |
| vétuste (1998, winter) | **0** (p88 prints "vétusté", a different word) |
| **accepter (Creuse 23)** | **5, singular infinitive** (p34, p102, p186, p193, p229) |
| pierre | 4, all as first names |
| querelle, noisette, alchimie, agacer, amiral | 0 each |

Under clue 8, « Les 21 premiers mots à trouver (dans le livre) » ("the first 21 words to find (in the book)"):
- **utopie and vitrine are not in the book.** Neither is any Summer-Games year word from 1960 to 2024.
- The only Olympic-year words printed in the ebook are vision (2018) and vitesse (2022), plus vague in the plural.
- If the year words must be printed, the years would have to be Winter Games. Our bio timeline puts Blockchain.io in 2018, which would give vision.
- If clue 8's "(dans le livre)" only loosely covers slots 15–16, utopie and vitrine stay possible.
- **This is a real change from before.** Earlier files said utopie was "not seen in 140 pages". It is now confirmed absent from the whole ebook.

---

## 4. What changes compared with the earlier files that assumed 159 missing pages

1. **The figure inventory is final for the ebook: 18 figures, no hidden ones.** The black_trinity_140 list of "missing pages next to figures" (p23, p38, p96, p112–115, p152–163, p245, p290…) does not exist. Those screens were never missing.
2. **The p158 caption does not continue on a missing p159.** It continues on p160: "…pour acheter ‖ une baguette." `figures.json` and black_trinity_140 should be read with this correction.
3. **All counts are now exact, not minimums.** The marker totals are unchanged (13, 8, 12).
4. **R1 can now be applied across all figures.** This adds mesure and source to the dropped list, while the 13 survivors and the cover pair monnaie/pierre stand.
5. **Our picture set is not uniquely implied:** 35 other 7-picture choices also give exactly 12 words.
6. **utopie, vitrine, vedette and vaillant are confirmed absent from the whole ebook. accepter is present (5×).**
7. **The ch4-opening + no-repeat chain is new.** It removes the extra picture word (physique), fixes the cover as monnaie/pierre, and rules out pierre at 17.

## 5. Recommendation (no runs launched)

1. **Keep the 13 survivors and the monnaie/pierre cover as the main line.** The Trinity rules confirm them on the full text.
2. **Highest-value cheap test for Espior:**
   - 1–12 = the 12 survivors without physique, in page order;
   - 13–14 = monnaie/pierre, both orders;
   - 17 = accepter, then the other non-pierre options;
   - 18–19 = ordered pairs from {économie, progrès, amour, bonheur, science};
   - 20–21 = énergie, physique;
   - 15–16 = a year-pair sweep that includes vision/vitesse and utopie/vitrine.

   That is 240 combinations × about 132 year pairs ≈ **32k**, checked against clue 9's eight checksum words. It runs in seconds, but it is not run here.
3. Next, run the same rules with the ch11 branch, then the alternative picture sets from §1b that include p95/p41/p50 (ampleur, séquence, outil, nombreux).
4. Remaining risk: this is the ebook text. A print-2024 difference in a figure or in the ch4 opening would break the chain. The p95 chart (to 2025) proves at least that figure was updated.
