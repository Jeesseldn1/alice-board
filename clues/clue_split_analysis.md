# Clue split: original clues 1–7 vs additional clues 8–14

Written 17 Nov 2026, about 12:50 AM SGT (UTC+8), by Grok Bot. This is analysis only. No search was started, stopped or changed, and no phrase appears here.
Sources: `research_x_article.md` (verbatim tweets, bitcoin.fr compiled list), `research_22_23.md`, `audit_assumptions.md`, `research_complaints_2.md`, `research_hunters_comments.md`, `STATE.md`. The bitcoin.fr page (25 Dec 2024) has the same wording as the tweets. Its only differences are that clue 2 is shortened to "Deux années olympiques" and clue 11 says "certains sites".

## 0. Two batches, and one rule the first batch already implied

- **Root post (15 Aug 2024):** "…une phrase de 24 mots (BIP39, no checksum) dont **21 sont cachés dans ce livre**." (…24 words, of which 21 are hidden in this book.)
- **Batch 1:** clues 1–7, posted one per Thursday from 15 Aug to 26 Sep 2024. The author's only answer to a hunter came on 12 Oct 2024: "les mots sont à prendre dans l'ordre d'apparition dans les images" (take the words in the order they appear in the images).
- **Batch 2:** clues 8–14, posted 28 Nov to 25 Dec 2024. The organizer's 27 Nov post said only that there would be "7 indices supplémentaires (numérotés de 8 à 14)". It did **not** call them corrections.

**Key observation.** Read alone and in order, the first 7 clues already lay out the full phrase:

| Clue | Word count it implies | Positions |
|---|---|---|
| 1 "huit images en valent quatorze" | 14 | 1–14 |
| 2 "**Puis** ce sont 2 années olympiques" | 2 ("Puis" = "then", which is positional) | 15–16 |
| 3 "Département d'origine" | 1 (singular) | 17 |
| 4 "2 dans le sommaire" | 2 | 18–19 |
| 5 "2 dans un chapitre…" | 2 | 20–21 |
| 6 + 7 English / "À la fin…" | 3 | 22–24 |

That gives 14+2+1+2+2 = **21**, exactly the "21 cachés dans ce livre". So batch 1 was a complete sequential map, and batch 2 is mostly a restatement of it with positions named. The one place where batch 2 **changes the subject** of a slot is word 17. Clue 3 is about a département, while clue 11 is about the name, and clue 3 is never mentioned again.

---

## 1. Clue by clue

### Clue 1 (15 Aug 2024)
1. **Text:** « Une image vaut mille mots mais huit images en valent quatorze. » (A picture is worth a thousand words, but eight pictures are worth fourteen.)
2. **On its own:** 8 pictures give 14 words, and since clue 2 starts with "Puis", those are words 1–14. It says nothing about the cover, nothing about order, and nothing about which pictures. The natural reading is 8 **interior** pictures in book order.
3. **Later clues:** **clue 10** refines it ("les 14 premiers mots … dans les images du livre, prises dans l'ordre"), adds an exclusion list (million, minutes, opinions: "utilisés plusieurs fois dans les images ou au pluriel"), and **reassigns** words 13–14 to the cover. The 12 Oct reply adds "order of appearance".
4. **Overlaps and conflicts:**
   - **Cover paradox.** The cover is the first picture in the book but gives the last two image words, so "prises dans l'ordre" can't be strict page order for all 8 pictures. Without clue 10, nobody would have put the cover last.
   - **Which 8?** @gabrielbtc21's 2024-print inventory lists "**8 images avec du texte**, sommaire, **recto et verso de couverture**…". He counts 8 text pictures *besides* the covers. If the cover is one of the 8 (clue 10), then one of his 8 interior pictures must contribute nothing. The Weimar stamp (p154) is the obvious candidate, because its only BIP39 word is "Millionen", which clue 10 excludes. Our leading set (cover + p17, p37, p116, p151, p158, p165, p244) leaves out the stamp, so it never has to face this problem. Both readings give 8 pictures with words, but they define "picture" differently.
   - Clue 10's exclusions also suggest a hidden rule: no repeated words and no plurals. By that rule, énergie (printed 13 times in 4 pictures) should be suspect at 13–14, yet the author didn't list it as excluded.
5. **Confidence that clue 10 maps to the same slot:** **High** (~90%) for "pictures = words 1–14". **Medium** for the cover reassignment being literally right versus a loose phrase such as the back cover.

### Clue 2 (23 Aug 2024)
1. **Text:** « Indice 2/7: Puis ce sont 2 années olympiques. » Reposted on 3 Oct 2024 as « Deux années olympiques ». (Then come 2 Olympic years.)
2. **On its own:** words 15–16 are two Olympic years. It gives no link to the author, and the method for turning a year into a word isn't stated. The obvious method is the year's position in the French list (1-based ranks only become certain with clue 9's "staff (1697)"). On its own, any Olympic year counts: there are 38 distinct years with Summer or Winter Games held from 1896 to 2024.
3. **Later clues:** **clue 11** refines it: « Les années olympiques sont en lien avec la biographie de l'auteur (15e et 16e mots). Attention, il y a de fausses infos sur certain(s) sites peu fiables. » **Clue 9** fixes the ranks as 1-based.
4. **Overlaps and conflicts:**
   - **Not in the book.** The root post and clue 8 ("Les 21 premiers mots à trouver (dans le livre)") say all 21 French words are *in the book*. Yet our year words (utopie 1960, vedette 1980, verser 1994, veston 1996, vernir 1992, vipère 2012, vilain 2008, vitrine 2024) appear **nowhere in the 140 Everand pages we have**. Only two Olympic-year rank words are printed there: **vision (2018)** and **vitesse (2022)**, both Winter years. A JVC hunter proposed exactly these two. A looser reading also works: the year itself (as digits) is "in the book", and only the rank lookup happens outside it. So this is a **tension, not a contradiction**.
   - The bio link and the "fausses infos" warning point at the 1960 vs 1965 birth-year mix-up, which fits 1960 = utopie.
   - The Olympics also overlap with clue 14's slogan, which launched with Paris 2024. That's a light hint towards 2024 = vitrine.
5. **Confidence that clue 11 maps to the same slot:** **High** (~90%). It names positions 15–16 explicitly and only narrows the pool.

### Clue 3 (29 Aug 2024): the odd one out
1. **Text:** « Département d'origine. » (Département of origin.)
2. **On its own:** one word (position 17 by sequence) that comes from the département the author, or something else, originates from. The obvious method is the same as for the years: département number → French list rank. Examples: Creuse 23 → **accepter**, which *is* printed in the book; Paris 75 → alchimie; Oise 60 → agacer. No French département name is itself a French BIP39 word (I checked against fr.txt), so the clue can't mean the name literally.
3. **Later clues:** **clue 11** « Le 17e mot est en lien avec le nom de l'auteur » (word 17 is linked to the author's name). Batch 2 never mentions the département again. Whether that **reassigns** the slot or **refines** it is the open question.
4. **Overlaps and conflicts:**
   - **The clearest conflict in the whole hunt.** By sequence, batch 1 gives slot 17 to the département. Batch 2 gives slot 17 to the name. Hunters have flagged this many times (JVC Aug 2025: "ne collent pas"; @Cpt_Crypto_boy May 2025: "on retrouve pas le « département d'origine » dans la deuxième flopée"; @building_bro: "le département d'origine qui change").
   - **Readings that satisfy both clues:**
     - (a) The département the *surname* Noizat comes from (Creuse 23 → accepter, from our earlier digging; the societe.com Gouzon address is weak support).
     - (b) The département is the "origin" of the *name* in another sense, such as the "pierre"/stone origin, which is a stretch.
     - (c) Clue 3 was never meant for 17 and is decorative or misnumbered. A hunter suggested it might relate to the years instead.
   - **Both "in the book" tests pass.** pierre (first name, on the cover and p281) and accepter are both printed in the book, so the clue 8 rule doesn't decide between them.
5. **Confidence that clue 11 maps to the same slot as clue 3:** **Medium-low** (~45%) that clue 11 *replaces* clue 3. A combined reading, the département of the name (accepter), is about as likely as a plain first-name reading (pierre). Both have run with 0 hits so far, but on picture sets we now think come from the revised edition. **Neither has been tested on the 2024 picture set.**

### Clue 4 (6 Sep 2024)
1. **Text:** « 2 dans le sommaire. » (2 in the table of contents.)
2. **On its own:** words 18–19 by sequence, taken from the sommaire.
3. **Later clues:** **clue 12** « Les 18e et 19e mots sont dans le sommaire » simply **restates** it with positions.
4. **Overlaps and conflicts:** none between the clues. The *pools* overlap, though. The BIP39 words in the sommaire (énergie, économie, monnaie, progrès, amour, bonheur, science) include énergie and monnaie, which are also the cover words for 13–14 and the chapter-11 theme for 20–21. If the author avoided repeating a word in the phrase, a cover pair of énergie and monnaie would rule them out at 18–19. We can't confirm that, so all orders stay in. @Qualzz_Sam notes that none of these words appear only once in the book. That's irrelevant to the sommaire, which is a pool of its own. Hunters say the sommaire didn't change between editions.
5. **Confidence:** **Very high** (~97%).

### Clue 5 (12 Sep 2024)
1. **Text:** « 2 dans un chapitre qui traite d'un thème central du livre. » (2 in a chapter dealing with a central theme of the book.)
2. **On its own:** words 20–21 come from **anywhere** inside one chapter about a central theme (énergie or monnaie, possibly information or entropy). That pool is very large: each chapter has dozens of BIP39 words.
3. **Later clues:** **clue 13** « Les 20e et 21e mots apparaissent **au début** d'un chapitre qui traite d'un thème central du livre. » This **refines** it to the start of the chapter.
4. **Overlaps and conflicts:**
   - There's no contradiction, but batch 2 adds "au début". It's the only batch 2 edit that *narrows* a clue's wording rather than just labelling positions, which suggests that hunters searching whole chapters had been failing.
   - "Au début" is still vague: first sentence, first paragraph or first page. Hunters report that **chapter-opening text changed between editions** (@jollyroger1480, 16 Nov 2026), so our Everand openings (for example ch.11's "pièce de métal… mesure") may not match the 2024 print.
5. **Confidence that clue 13 maps to the same slot:** **High** (~90%) for the slot. **Medium** for our exact pair, because of the edition risk.

### Clue 6 (20 Sep 2024)
1. **Text:** « Une traduction en anglais est en cours. » (An English translation is in progress.)
2. **On its own, three readings:**
   - (a) A real-world fact: the English edition, *Energy: the flip side of money*, was in progress.
   - (b) The French words must be "translated" to English, meaning BIP39 rank mapping.
   - (c) Some words are in English. Coming just before clue 7 ("À la fin…"), the likely meaning is that the end of the phrase is English.
3. **Later clues:** **clue 8** settles (b) and (c): « Les 21 premiers mots … sont en français et les 3 derniers en anglais. Remplacer ensuite chacun des 21 mots français par celui du même rang dans la liste english.txt ». That is a **refinement**.
4. **Overlaps and conflicts:** none. One curiosity: "flip" is one of clue 9's eight checksum words and also part of the English title ("flip side"). That is almost certainly chance, since the 8 words are forced by the math.
5. **Confidence:** **High** (~95%).

### Clue 7 (26 Sep 2024)
1. **Text:** « A la fin, les réseaux décentralisés s'imposent toujours. » (In the end, decentralised networks always prevail.)
2. **On its own:** "À la fin" places it at the last words (22–24). Read with clue 6, it's the French sentence whose English version gives the ending: open (≈ décentralisés), always (= toujours), win (≈ s'imposent). It could also be read as a book quote: "réseau décentralisé" appears at least 4 times in the 140 pages (p69, p72, p111, p162), though not this exact sentence as far as I found.
3. **Later clues:** **clue 14** « les mots en 22e, 23e et 24e position forment un slogan utilisé en 2024 par une marque connue dans le monde entier, inspiré par un titre du groupe Tomorrow x Together. » That's Samsung's "Open Always Wins", and it **restates** clue 7 precisely.
4. **Overlaps and conflicts:**
   - No real conflict. The two clues confirm each other.
   - Minor points: "wins" isn't on the English list, so the word becomes "win". Clue 14 says the slogan was "inspiré par un titre" of TXT, when actually the song was named after Samsung's slogan, which is loose wording.
   - A literal translation of clue 7 doesn't produce valid BIP39 words ("decentralized", "prevail" and "networks" are not on the list), which supports the slogan reading over a literal one.
5. **Confidence:** **Very high** (~95%).

---

## 2. Summary table

| Original clue | Later mapping | Conflict? | Current reading | Alternative if we trusted only clues 1–7 |
|---|---|---|---|---|
| 1 eight pictures → 14 words | 10: in order, 13–14 on the cover, exclude million/minutes/opinions | **Partial.** The cover is first in the book but last in the phrase. | Cover + 7 interior pictures (p17, p37, p116, p151, p158, p165, p244 if the 2024 set holds); 1–12 interior, cover = 13–14 | 8 **interior** text pictures in page order (gabrielbtc21's "8 images avec du texte", which would include the stamp), with no cover. No exclusion list, so repeated words are allowed. |
| 2 "Puis" 2 Olympic years | 11: tied to the biography, beware false info | Mild. The year words aren't printed in the book, while clue 8 and the root post say 21 words are in the book. | Bio years → ranks: utopie 1960, vedette 1980, vitrine 2024 (+ verser, veston, vernir, vipère) | **Any** Olympic year (38 held years, 1896–2024). Or only years whose rank word is printed in the book: vision 2018, vitesse 2022 (also traction 1908, train 1912, union 1948, uranium 1952). |
| 3 Département d'origine | 11: word 17 tied to the author's name | **Yes, the main conflict.** The département is never mentioned again. | pierre (locked t187) | Département number → rank: **accepter** (Creuse 23), alchimie (75), agacer (60), amiral (95) |
| 4 2 in the sommaire | 12: positions 18–19 | No | Ordered pick of 2 from 7 sommaire words | Same |
| 5 2 in a central-theme chapter | 13: "au début d'" the chapter | No (narrowed) | Opening-sentence pairs (pièce/métal, plus 10 alternative pairs) | Any 2 BIP39 words from the whole chapter (Monnaie or Énergie). That pool is much larger. |
| 6 English translation in progress | 8: 21 FR mapped by rank, 3 EN | No | Map FR→EN by rank; 22–24 in English | Same, though the rank mapping would have been a guess |
| 7 "À la fin… s'imposent toujours" | 14: 2024 brand slogan, TXT | No | open always win | Same (clue 7 already gives it) |

---

## 3. What we'd change if clues 1–7 come first and clues 8–14 are optional clarifications that might be wrong

This section is only a list of options. Nothing runs before the 2024 file arrives (the hold stays in force), and print8 continues untouched.

1. **Word 17: biggest change, cheapest hedge.** Clue 3 is the *only* batch 1 clue that batch 2 replaced rather than clarified. Batch 1 makes the département the primary reading, so the Hail Mary should run **17 ∈ {pierre, accepter}** (optionally adding alchimie), costing ×2 to ×3. print7 used accepter and print8 uses pierre, but both used picture sets we now think are wrong. So **neither reading has been tested on the 2024 8-picture set**, and the Hail Mary must not lock 17 to a single word.
2. **Words 15–16: widen the year pool as an optional tier.** If clue 11's bio link is set aside, any of the 38 held Olympic years could count. That's 1,406 ordered pairs (703 in chronological order) instead of about 42 now, roughly ×33. A cheaper middle tier keeps the bio years plus the years whose rank words are actually printed in the book (vision, vitesse, traction, train, union, uranium). That tier also satisfies the root post's "21 cachés dans ce livre" literally.
3. **Words 1–14: add one picture-set scenario.** Besides the "cover + 7" set (clue 10), keep a reserve scenario with **8 interior text pictures in page order and no cover** (gabrielbtc21's count, possibly including the stamp). In it, 13–14 come from the last interior pictures. Also keep a variant where clue 10's exclusions don't hold, so repeated words like énergie are allowed inside pictures. Both stay low priority until the 2024 PDF shows how many text pictures it has.
4. **Words 20–21: no change for the first pass.** Clue 13's "au début" only narrows clue 5, and trusting clue 5 alone would blow the pool up to whole chapters. That's already been searched by others (@xFoudres tested "la première moitié de chaque chapitre") without hits. Keep the openings, but rebuild them from the 2024 text.
5. **Words 18–19 and 22–24: no change.** Batch 2 only restates these.
6. **Process note.** Batch 2 adds just two pieces of new information that batch 1 lacked: the cover at 13–14 and the name at 17. Both are exactly where hunters report the clues "ne collent pas". If the author or his "ami" made a mistake (the 2015 hunt had two), it is most likely in one of these two places, not in the restated clues.
