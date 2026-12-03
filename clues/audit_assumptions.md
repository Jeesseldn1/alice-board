# Assumption audit: every word position, with evidence (for human review)

Written 16 Nov 2026, ~21:30 SGT (UTC+8), by Grok Bot. Analysis only. No search was started, stopped or changed. No phrase is printed here.

Target: bc1q8zfy6wvvtskzkg4s343x42pyf363nmejspgc02, path m/84'/0'/0'/0/0.
Book: *L'énergie, face cachée de la monnaie*, Pierre Noizat (Konsensus Network).

## How to read this

- **Page numbers are Everand page numbers** ("PAGE X OF 299"), not printed-book pages. We have **140 of the 299 pages**; the other 159 are missing (list in `everand/REPORT.md` §2).
- "Print P72" and similar labels come from a hunter's page list for a 2025 printing (Jomak, jeuxvideo.com, 27 Aug 2025, in `research_hunters_comments.md` A1). They are **not** our own reading.
- Evidence tags:
  - **SEEN (re-checked today)**: I opened the screenshot again for this audit and read the text by eye.
  - **SEEN (earlier)**: read by eye in an earlier session (`everand/figures/figures.json`, `everand/text/pNNN.txt`). I did not re-open it today.
  - **NOT VERIFIED**: not on any page we have.
- BIP39 ranks are 1-based French ranks from the official list, compared after NFC normalization. The English word is the word at the same rank.
- Each item ends with a blank **Your opinion:** line for you to fill in.

### The official clues quoted below (exact wording, re-fetched today from @e_ducat)

- **Clue 1** (15 Aug 2024): "Une image vaut mille mots mais huit images en valent quatorze." (A picture is worth a thousand words, but eight pictures are worth fourteen.)
- **Clue 10** (12 Dec 2024): "les 14 premiers mots sont contenus dans les images du livre, prises dans l'ordre. Les mots million, minutes et opinions ne font pas partie de la solution car utilisés plusieurs fois dans les images ou au pluriel. Les 13e et 14e mots sont sur la couverture." (The first 14 words are in the book's images, taken in order. The words million, minutes and opinions are not part of the solution because they are used several times in the images, or in the plural. Words 13 and 14 are on the cover.)
- **Clue 11**: "Les années olympiques sont en lien avec la biographie de l'auteur (15e et 16e mots). Attention, il y a de fausses infos sur certain sites peu fiables. Le 17e mot est en lien avec le nom de l'auteur." (The Olympic years are linked to the author's biography (words 15 and 16); beware of false information on some unreliable sites. Word 17 is linked to the author's name.)
- **Clue 12**: "Les 18e et 19e mots sont dans le sommaire." (Words 18 and 19 are in the table of contents.)
- **Clue 13**: "Les 20e et 21e mots apparaissent au début d'un chapitre qui traite d'un thème central du livre." (Words 20 and 21 appear at the start of a chapter on a central theme of the book.)
- **Clue 14**: words 22–24 are a 2024 slogan of a world brand inspired by a TXT title, read as "open always win".
- **Author reply** (12 Oct 2024, to @Cpt_Crypto_boy): "Je pense, sans autre indication, que les mots sont à prendre dans l'ordre d'apparition dans les images, non ?" (I think, with no other indication, the words are to be taken in the order they appear in the images, no?)

---

## Part 1: Global assumptions

### G1. Edition: the Everand copy matches the images the author used
- **Clue:** clue 10 says "les images du livre". The hunt was launched on 15 Aug 2024, so the reference is the May 2024 book. The ebook came out in Sept 2024.
- **Page / text:** p5 copyright page shows "978-9916-723-85-2Hardcover / 978-9916-723-86-9Paperback" (SEEN, earlier). p95 chart x-axis runs "2000 2005 2010 2015 2020 2025" (SEEN, earlier).
- **My reading:** Everand is the **updated ebook** (it has a chart that runs to 2025). It is not the May 2024 print. Some images may differ from the 2024 print. Hunters report that the p22/p24 "domino" diagrams and the p95 River chart are later additions.
- **Evidence for the Everand images:**
  - The three excluded words still fit clue 10 exactly here: "millions" in two images (p151, p154), "minutes" in p158, "Opinions" in p244, all in the plural. So at least those three images very likely match the 2024 print.
  - p151 ends at 2023 and p158 ends at 2021, which fits a 2024 book.
- **Confidence:**
  - **Medium** that p151, p154, p158 and p244 match the 2024 print.
  - **Low–medium** for the rest, especially p22, p24, p50 and p95, which may be newer additions.
- **Alternatives:** the 2024 print, or Konsensus's 2024 PDF (they offer it with proof of purchase). A JVC hunter (12 Nov 2026) reports that a paperback bought this month matches the current ebook, not the 2024 print.
- **Your opinion:**

### G2. Clue 1 means "cover + 7 interior images; the 7 interior images give words 1–12"
- **Clue:** clues 1 and 10.
- **Page / text:** cover p2 (SEEN, re-checked today).
- **My reading:** 8 images give 14 words. The cover gives words 13–14, so the other 7 images give 12 words, about 1–2 words each.
- **Confidence:** **High** for the arithmetic. **Medium** that every interior image gives at least one word: the templates force 1–6 words per image and exactly 1 for bilan.
- **Alternatives:**
  - The "couverture" could include the back cover. "prises dans l'ordre" then makes the cover the last image, which is a JVC hunter idea.
  - The Everand book has 17 interior figures plus the cover, so the author picked 7 of them. Which 7 is the biggest open question (G3).
- **Your opinion:**

### G3. WHICH 7 interior images (current template set) — **downgrade suggested**
Every print8 template uses this set, in this order:

| Group | Image used | Everand page | Source of the attribution |
|---|---|---|---|
| 1 | "ÉNERGIE LIBRE" bar | p37 | SEEN |
| 2 | yin-yang symbol (no text; read as noirceur/blanchir) | p74 | INFERRED |
| 3 | YIN/YANG opposites table | p291 | SEEN; but the "print P72" label in STATE.md looks wrong (see below) |
| 4 | ECB balance-sheet chart | p151 | SEEN |
| 5 | baguette-index chart | p158 | SEEN |
| 6 | "bell curve at print P109" (cloche/hasard/chance) plus mesure/nombreux | p25 / p24 / p95 / p50 | mixed and largely INFERRED |
| 7 | identity web | p244 | SEEN |

**Problems found in this audit:**
1. **The "P72 table" is probably the p116 money table, not the YIN/YANG table.**
   - The p291 YIN/YANG table sits in the back matter ("Notes sur le taoïsme", Glossaire & notes). p291 shows "8 pages (3 min) left in this book" (SEEN, earlier).
   - Hunter page matches (print 99 = Everand 151, 101 = 154, 105 = 158, 174 = 244) put print p72 near Everand ~110–116. The only figure there is the **p116 table** (Bitcoin / Or / Actions / Euro).
   - Jomak's own word list confirms this. It uses "fossile, travail/physique, manuel", which are p116 words, after "libre".
   - So STATE.md line 10 ("P72 table of opposites (silence/parole, automne/printemps, donner/recevoir)") appears to mix up two different tables. I cannot tell where that wording came from (not verified).
2. **"Print P109 stats" is most likely the p165 decision tree (Pluie / Soleil), not a bell curve.**
   - Print 109 should fall near Everand ~162–165. The only bell curve in the 140 pages is p25, in Partie I, long before p151.
   - Jomak uses "pluie / soleil" for those slots.
3. **Book order is broken in the templates.**
   - Clue 10 says "prises dans l'ordre". In Everand page order, the template groups run p37 → p74 → **p291** → p151 → p158 → **p25/p24/p50/p95** → p244.
   - Group 3 (p291) should come **last**.
   - Group 6's sources (p24, p25, p50, p95) all come **before** p151, not after p158.
   - In the Everand edition, the current order matches book order only if the hunter "print page" labels refer to different images than the ones we matched.
- **Alternative set** (Jomak-style, 7 interior images, all in Everand book order):
  - p17 "Echelle mondiale" chart (échelle, mondiale, énergie, Source)
  - p37 energy bar (libre, énergie)
  - p116 money table (source, énergie, fossile, travail, manuel, physique, future)
  - p151 ECB chart (bilan)
  - p158 baguette chart (indice, baguette, travail, acheter, source)
  - p165 decision tree (pluie, soleil)
  - p244 identity web (joindre, métier, plus the plural achats and passions)
  - This set uses only pictures that print BIP39 words. Jomak counts 11 pictures (cover, star logo, two tables, énergie libre, yin-yang, BCE, stamp, baguette, stats, identity). If you drop the star logo and the two pictures he says carry no words (yin-yang, stamp), **exactly 8 are left with the cover**. That arithmetic is striking. But Jomak and others say they have searched this family without a hit, using the ebook text.
- **Confidence in the current set:** **Low–medium.** Groups 1, 4, 5 and 7 are well supported (they print the words). Groups 2, 3 and 6 are the weak ones.
- **Your opinion:**

### G4. Image order = book order ("prises dans l'ordre")
- **Clue:** clue 10.
- **My reading:** words 1–12 follow the images' page order.
- **Confidence:** **High** that the order matters. **Low** that our current group order is right (see G3, point 3).
- **Alternatives:** use the Everand order of whatever 7 images you settle on. The cover comes last (13–14) even though it is page 1.
- **Your opinion:**

### G5. Word order inside an image
- **Clue:** the author reply "dans l'ordre d'apparition dans les images" (in the order they appear in the images).
- **My reading:**
  - The templates use `pick`, which tries every order inside a group. That covers "order of appearance" as a special case. It costs extra combinations but never misses the right order.
  - Single-slot alternatives (for example `1: libre energie`) choose one word.
- **Confidence:** **High** that our templates cover it. **Medium** about what the author means by "order of appearance": top-to-bottom, left-to-right, or row-by-row in a table.
- **Alternatives:** use strict reading order (`inorder`) to shrink the search about 2–20× per group, once the image set is fixed.
- **Your opinion:**

### G6. How the 12 words split across the 7 images
- **Clue:** clue 1, plus the hunter comment "12 emplacements 16 mots de mémoire" (12 slots, 16 words from memory; @building_bro).
- **My reading:** templates try 120 layouts in which each image gets at least one slot.
  - Group 1: 1–2 slots
  - Group 2: 1–2 slots
  - Group 3: 1–6 slots
  - Group 4 (bilan): exactly 1 slot
  - Group 5: 1–4 slots
  - Group 6: 1–5 slots
  - Group 7: 1–3 slots, or 1–4 in the n_ tests
- **Confidence:** **Medium.** The layouts are complete for the chosen words, but they only matter if the image set (G3) is right.
- **Your opinion:**

### G7. Accents, case, plural and elision
- **Clue:** clue 8 (all words are on the official list).
- **My reading:**
  - Matching is accent-blind, so énergie = energie and élève = eleve. The official french.txt is NFD-encoded, so NFC normalization or accent folding is needed (hunt.py does this).
  - Plural or feminine forms printed in an image (Achats, passions, Nobles, mondiale, future) are mapped to the list word (achat, passion, noble, mondial, futur).
- **Confidence:** **High** for the accent handling. **Medium-low** that plural forms are allowed at all. Clue 10 excludes words "au pluriel", which argues **against** using Achats, passions or Nobles (see `black_trinity_140.md`).
- **Your opinion:**

### G8. French → English by rank; 22–24 used as written
- **Clue:** clues 8, 9 and 14.
- **My reading:** the 21 French words are mapped by rank. open, always and win stay as they are. The checksum filter uses the first 23 words (`research_22_23.md`).
- **Confidence:** **High.**
- **Your opinion:**

---

## Part 2: Position by position

### Words 1–2 (group 1): libre, énergie — energy bar
- **Clue:** clue 10 (images, in order), image 1.
- **Page / text:** p37, **SEEN (re-checked today)**. The grey bar is labelled "Energie thermique | Energie cinétique | Energie potentielle | Energie électrique | Energie chimique". Under a brace it says "**ÉNERGIE LIBRE**". The section heading above, in the body text, is "Énergie libre".
- **My reading:** "libre" (#1135 → miss) is printed once, singular. "énergie" is printed 6 times in this image alone.
- **Confidence:**
  - libre: **high** that it's in the image; **medium** that this image is image 1.
  - énergie at word 1: **low**. It is used many times in the images, which is the same reason million was excluded (see `black_trinity_140.md`).
- **Alternatives:**
  - If p17 "Echelle mondiale" comes first, then **échelle** (#612 → erase) is word 1. Jomak has échelle at 1 and libre at 2.
  - The grey-bar sub-labels are not BIP39 words: thermique, cinétique, potentielle, électrique and chimique are all off the list.
- **Your opinion:**

### Words 2–3 (group 2): noirceur, blanchir — **WEAK SPOT**
- **Clue:** clue 10; treated as a rebus of the black-and-white yin-yang.
- **Page / text:** p74 yin-yang symbol, **no text inside** (SEEN, earlier). Nearest supporting text is in the body, not the image: p289, "Le yin, représenté en noir, évoque entre autres, le principe féminin, la lune, l'obscurité, la terre, la fraîcheur, l'automne…" and "Le yang quant à lui (laissant apparaître le fond blanc)" (SEEN in OCR).
- **My reading:** noirceur (#1326 → pizza) and blanchir (#248 → bus) are **printed nowhere in the 140 pages**, in either the images or the text. noir and blanc are not BIP39 words, so a hunter would have to turn the picture into a word.
- **Confidence:** **Low.**
  - Jomak, who owns the print, says the yin-yang has "no words".
  - Every other word in our templates is a printed word, so this would be the only picture-reading rebus.
  - The cover graphic is also half light, half dark (SEEN today), so the same reading would fit the cover as well.
- **Alternatives:**
  - Drop this group entirely and use a picture that prints words, such as p17 (échelle) or p116 (fossile, manuel, physique).
  - "huit images en valent quatorze" may simply mean 14 printed words.
- **Your opinion:**

### Group 3 (1–6 slots): silence, parole, donner, recevoir, automne, hiver, élève (+ noble in n_ tests) — YIN/YANG table
- **Clue:** clue 10, as "print P72 table of opposites".
- **Page / text:** p291, **SEEN (re-checked today)**. The table has YIN | YANG rows:
  - Terres | Ciel
  - Automne | Printemps
  - Hiver | Été
  - Nuit | Jour
  - Stock | Flux
  - Ministre | Souverain
  - Inférieur | Supérieur
  - Féminin | Masculin
  - Fils | Père
  - Cadet | Aîné
  - Roturiers | Nobles
  - Misère | Réussite
  - Deuil | Mariage et naissance
  - Pair | Impair
  - Occupé | Occupant
  - Élève | Maître
  - Silence | Parole
  - Recevoir | Donner
- **BIP39 words printed in the table:**
  - automne #174, hiver #982, élève #643, silence #1768, parole #1432, recevoir #1604, donner #586
  - "Nobles" (plural → noble #1323)
  - "Occupé/Occupant" (verb forms → occuper #1357, not in the templates)
- **My reading:** every one of these words is really printed, and each appears once. But the table is **in the back matter**, 8 pages from the end of the book. So it can't be "print P72", and in book order it would be the **last** interior image, not the third.
- **Confidence:** **Low** that this table is one of the 8 images at this position.
  - It may also be a typeset table rather than a picture. I can't tell from the screenshot; the Kindle or PDF file would show it.
- **Alternatives:**
  - The p116 money table (print ~P72). It prints: "Source d'énergie | Temporalité | Preuve || Bitcoin | Surplus de production | Energie passée | Mathématique || Or | Fossile + travail manuel | Energie passée | Physique || Actions | Entreprise | Energie future | Juridique || Euro | Emprunteur | Energie future | Juridique" (SEEN, re-checked today).
  - Its BIP39 words: source #1802, énergie #670, **fossile #856, travail #1914, manuel #1199, physique #1478**, future → futur #888.
  - fossile, manuel and physique are **not in any template's words 1–12**.
- **Your opinion:**

### Word in group 4 (exactly 1 slot): bilan — ECB chart
- **Clue:** clue 10, image 4.
- **Page / text:** p151, **SEEN (re-checked today, zoomed)**. Title "Évolution du bilan de la BCE"; vertical axis "Bilan, en millions d'euros"; years 2006–2023.
- **My reading:**
  - bilan (#234 → brush) is the only BIP39 word in the chart apart from the excluded "millions".
  - **bilan is printed twice in this one image** (title and axis).
- **Confidence:** **High** that bilan is the only candidate from this image. **Medium** that the image is used at all.
  - If "used several times" also counts repeats inside one image, bilan fails the clue 10 test, and the image would give nothing.
- **Alternatives:** none in this image.
- **Your opinion:**

### Group 5 (1–4 slots): baguette, travail, indice, acheter — baguette chart
- **Clue:** clue 10. This image is surely one of the 8, because "minutes", an excluded word, is printed in it.
- **Page / text:** p158, **SEEN (re-checked today)**:
  - Title: "L'« indice baguette » au fil des années"
  - Subtitle: "Évolution du prix d'une baguette de 250 grammes en France et temps de travail nécessaire pour en acheter une"
  - Labels: "Prix en euros"; "Temps de travail pour acheter une baguette, en minutes*"
  - Footnote: "*Basé sur le smic horaire brut au premier semestre des années indiquées. Source: Statista."
- **My reading — how many times each word is printed inside the chart:**
  - **indice: 1**
  - baguette: 3
  - travail: 2 (also printed in the p116 table)
  - acheter: 2
  - **source: 1** (in this chart; it is also printed in p17, p95 and p116)
- **Confidence:**
  - **High** that the words are present.
  - **Medium-low** for baguette, travail and acheter if repeats count against a word under clue 10. On that strict reading, only indice (and maybe source) survive.
- **Alternatives:** **source** (#1802 → thrive) is not in any template.
- **Your opinion:**

### Group 6 (1–5 slots): cloche, hasard, chance, mesure, nombreux — **WEAKEST SPOT**
- **Clue:** clue 10, for the image the hunters list as "stats p.109".
- **Page / text:**
  - **cloche** (#414 → crisp): printed nowhere in the 140 pages. It would be a shape-reading of the p25 bell curve. Inside that figure it says only "Probabilité | 200 400 600 800 1000 | Nombre de particules" (SEEN, earlier).
  - **hasard** (#969 → jungle): body text only, no figure. For example, p154 "Le hasard n'ayant pas de mémoire…" and p64 "le hasard a devant lui un temps infini".
  - **chance** (#369 → come): body text only, plural. p25 has "nous avons 6 fois plus de chances de trouver 2 molécules".
  - **mesure** (#1237 → once): printed inside **two** figures, which already fails clue 10's "used several times":
    - p24 callout: "conduisent à la même mesure de pression"
    - p95: "La mesure « officielle » des variations de prix"
    - also in the p25 caption ("au fur et à mesure")
  - **nombreux** (#1329 → plastic): p50 tools diagram, "(Trop nombreux pour être énumérés !)", printed once (SEEN, earlier). But p50 is in Partie I, far earlier than p151.
- **My reading:** this group mixes words from 4 different figures. Three of its words are printed in no figure at all, and the "bell curve at P109" doesn't exist where it should.
  - The figure at that spot is the **p165 decision tree**: "Evènement | Probabilités | Réalisation | Décisions | Conséquences | Temps → 0,6 Pluie (parapluie – protégé / non – mouillé) | 0,4 Soleil (parapluie – encombré / non – non)" (SEEN, re-checked today).
- **Confidence:**
  - cloche, hasard, chance: **low**
  - mesure: **low** (fails clue 10)
  - nombreux: **medium** that it is printed, **low** at this position
- **Alternatives (NEW, not in any template):**
  - **pluie** (#1506 → rotate) and **soleil** (#1783 → tell): each printed once, singular, on p165
  - Verb forms on p165 (weaker): protégé → protéger (#1562), Réalisation → réaliser (#1602; réaliser is used only at 20–21 in print8p)
- **Your opinion:**

### Group 7 (1–3 slots, ends at word 12): achat, métier, joindre (+ passion in n_ tests) — identity web
- **Clue:** clue 10. This image is surely one of the 8, because "Opinions", an excluded word, is printed in it.
- **Page / text:** p244, **SEEN (re-checked today)**. The nodes:
  - Réputation / Ce que l'on dit sur moi
  - Expression / Ce que je dis
  - Audience
  - Certificats / Qui peut certifier de mon identité
  - Publications / Ce que je partage
  - **Achats / Ce que j'achète**
  - **Opinions** / Ce que j'aime
  - Connaissances / Ce que je sais
  - Hobbies / Mes **passions**
  - Coordonnées / Comment et où me **joindre**
  - Avatars / Mon apparence
  - Profession / Quel est mon **métier** et où je travaille
  - Caption: "Qu'est-ce qui définit notre identité ?"
- **My reading:**
  - **joindre (#1083) and métier (#1241) are each printed once, singular.** They are strong.
  - achat comes only from "**Achats**" (plural), and passion only from "passions" (plural). Clue 10 excludes "opinions" from **this same image** because it is plural, so applying the rule consistently puts achat and passion at risk.
  - Verb forms here: achète → acheter, partage → partager (#1435, new).
- **Confidence:**
  - joindre, métier: **high** (if this image is used, which is likely)
  - achat: **low–medium**
  - passion: **low**
- **Alternatives:** acheter (from "j'achète"), partager (new).
- **Your opinion:**

### Words 13–14: énergie and monnaie (perm); hedge: monnaie and pierre — cover
- **Clue:** clue 10: "Les 13e et 14e mots sont sur la couverture."
- **Page / text:** p2 cover, **SEEN (re-checked today)**: "L'ÉNERGIE, FACE CACHÉE DE LA MONNAIE" and "PIERRE NOIZAT", with the KONSENSUS NETWORK star. No "libre" on the cover.
- **My reading:** the only BIP39 words on the cover are énergie (#670 → father), monnaie (#1265 → own) and pierre (#1482 → rice).
  - Taking them in the order printed gives **énergie, monnaie**. print8v tries both orders.
- **Confidence:** **Medium-high** for énergie + monnaie.
  - **But** énergie is printed 13 times across 4 images (cover, p17, p37, p116). That is exactly the "used several times in the images" reason given for excluding million.
  - On that reading, the cover pair would be **monnaie + pierre** (the print8s a_ tests). That pair then puts pierre at 13/14 **and** at 17.
  - The author did not list énergie as excluded. That points the other way: énergie is in the solution, or the author's list isn't complete. See `black_trinity_140.md` §4.
- **Alternatives:**
  - Back cover (4e de couverture): the text in `backcover.txt` comes from a web listing, not a page we captured. It is **not verified** as an image.
  - "sphère" is **not printed** anywhere; it is only my description of the graphic.
- **Your opinion:**

### Words 15–16: Olympic years from the biography
- **Clue:** clue 11 ("en lien avec la biographie de l'auteur").
- **Page / text:** nothing about Olympic years in the 140 pages. "1960" appears only in unrelated text (p27, p99, p118). **Not verified in the book.** p281 "À propos de l'auteur" was captured.
- **My reading:** year = 1-based rank. Pool:
  - utopie = 1960 (birth, May 1960; Rome Olympics)
  - vedette = 1980 (enters Polytechnique; Moscow Olympics)
  - verser = 1994 and veston = 1996 (RTL/TPS years in a dallax.blog profile)
  - vitrine = 2024 (book and hunt year)
  - b_ tests add vernir = 1992 and vipère = 2012
- **Confidence:** **Medium** for the rank-from-year method. **Medium-low** for the exact pool: 1994/1996 are weakly tied, and 2008 = vilain is not in the pool.
- **Alternatives:**
  - vilain (2008)
  - vision (2018) and vitesse (2022), from a JVC hunter
  - 0-based ranks (rejected because clue 9 uses 1-based: staff = 1697)
- **Your opinion:**

### Word 17: pierre (LOCKED by you, t187)
- **Clue:** clue 11 ("Le 17e mot est en lien avec le nom de l'auteur").
- **Page / text:** cover p2 "PIERRE NOIZAT" (SEEN today). p281 "Essayiste, conférencier et ingénieur, Pierre Noizat se consacre depuis…" (OCR).
  - In the 140 pages, "pierre" appears only as a first name (p220 "titre de Pierre…", p251 "Pierre-Marie Lledo"), never as the noun "stone".
- **My reading:** pierre = #1482 → rice. "noizat" is not on either list.
- **Confidence:** **Medium-high.** Clue 3 ("Département d'origine") is still unexplained: the old reading was Creuse 23 → accepter.
- **Alternatives:**
  - accepter (23, paused print7p)
  - querelle (Noizat → "noise", from a hunter)
  - agacer / amiral (Oise 60, Val-d'Oise 95)
  - all weak
- **Your opinion:**

### Words 18–19: from the sommaire
- **Clue:** clue 12.
- **Page / text:** p2 and p3, **SEEN**. The full list is in `everand/sommaire.txt`. BIP39 words in it:
  - Énergie ("Qu'est-ce que l'énergie ?", "4. Énergie")
  - Économie (in "Partie II : Économie et monnaie")
  - Monnaie ("11. Monnaie")
  - Progrès ("12. Progrès")
  - Amour ("17. Amour")
  - Bonheur ("18. Bonheur")
  - Science ("23. Science")
- **My reading:** a pick of 2 from these 7 (all ordered pairs). I re-checked today with a script that the sommaire contains no other BIP39 word.
- **Confidence:** **High** that the pool is complete. The order is open, and every order is covered.
- **Alternatives:** none left.
- **Your opinion:**

### Words 20–21: start of a chapter on a central theme
- **Clue:** clue 13.
- **Page / text:** p108, chapter 11 "Monnaie", SEEN in OCR: "Selon la définition du dictionnaire Larousse, la monnaie est une **pièce** de **métal** frappée par l'autorité souveraine pour servir à la **mesure** des valeurs…"
- **My reading:** **pièce, métal** (#1481 → ribbon, #1238 → one), in order. This is the main reading (print8v/8n/8s a_, b_).
  - The c_ tests use monnaie, pièce.
  - print8p tests 10 other pairs from other chapter openings:
    - progrès énergie; nombreux pénurie (ch14); monnaie système; monnaie octobre (ch9)
    - mesure énergie; libérer énergie (ch6); énergie système (ch2); énergie physique (ch4)
    - énergie infini (ch7); acheter réaliser (ch15)
- **Confidence:** **Medium.** "Thème central" fits Monnaie or Énergie. All 30 chapter first pages were captured.
- **Alternatives:**
  - "monnaie pièce"
  - "pièce mesure"
  - chapter 4 Énergie opening "Pourquoi écrire sur l'énergie ? … réalité physique universelle" (énergie, physique)
- **Your opinion:**

### Words 22–24: open, always, win
- **Clue:** clue 14, plus clue 7.
- **Page / text:** not in the book; it's the Samsung/TXT 2024 slogan "Open Always Wins" (`research_22_23.md`).
- **My reading:** open #1242, always #61, win #2011, used as written. Word 24 is not covered by the checksum test.
- **Confidence:** **High (~95%).**
- **Alternatives:** "always open" (~1%).
- **Your opinion:**

---

## Part 3: The weakest spots, ranked

| Rank | Spot | Why it's weak | What would settle it |
|---|---|---|---|
| 1 | **cloche, hasard, chance** (group 6) | Not printed in any figure; "P109 bell curve" doesn't exist where it should; the likely P109 image (p165) prints pluie/soleil instead | Missing p163–164; a 2024 print photo of print p109 |
| 2 | **noirceur, blanchir** (group 2) | Printed nowhere; picture-reading rebus; Jomak says the yin-yang has no words | 2024 print check of print p42 |
| 3 | **Group 3 = YIN/YANG table at position 3** | It's 8 pages from the end of the book; "P72 table" fits the p116 money table instead (fossile, manuel, physique not in templates) | Missing p112, p114, p115; print p72 photo |
| 4 | **mesure** (group 6) | Printed in 2 figures, so it fails clue 10's own "plusieurs fois" rule; its figures are early in the book | — |
| 5 | **achat, passion** | Only in plural form ("Achats", "passions") in the same figure where "Opinions" was excluded for being plural | 2024 print of the identity web |
| 6 | **énergie at word 1** | Printed 13× in 4 images (fails the million test) | — |
| 7 | **baguette, travail, acheter** | Repeated inside p158 (3×/2×/2×), travail also in p116 | Depends on whether in-image repeats count |
| 8 | **Group order** | Templates' order isn't the Everand page order (p291 is last; p24/p25/p50/p95 are before p151) | Fix once the image set is chosen |

**What looks solid:**
- libre (p37)
- bilan (p151, with the repeat caveat)
- indice (p158)
- joindre, métier (p244)
- the sommaire pool
- pièce métal (p108)
- open always win

## User theory (2026-11-16): pictures with "Source:" are not clue pictures
- Sourced pictures: p17 (Source : The Shift Project), p95 (Source: FRED, RIVER watermark = River, a US Bitcoin company), p158 (Source: Statista). Unsourced but not the author's own work: p67 Clausius photo, p154 Weimar stamp, probably p41 tree of life.
- My reading: low confidence. p158 carries "minutes", one of the three words the author explicitly excluded, which suggests he counted p158 as a clue picture. If this theory held, baguette, travail, indice and acheter would drop out.
- What would change it: a credits list or figure numbering in the Kindle/PDF that covers only the author's own drawings.
- Your opinion:

## User idea (2026-11-16): read the pictures backward
- Since the cover (page 1) gives words 13-14, maybe the order runs backward: cover = 13, 14; the first inside picture = 12, 11; and so on.
- My reading: low confidence. "les 14 premiers mots ... prises dans l'ordre" and the author's reply "dans l'ordre d'apparition dans les images" both read as forward order.
- Cost: about the same size as the forward run, so it's a cheap hedge once the 8 pictures are fixed.
- Your opinion:
