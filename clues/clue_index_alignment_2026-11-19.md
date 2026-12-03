# Clue-index alignment: do batches 1 and 2 share the same slots?

Written 19 Nov 2026, ~11:55 PM SGT (Asia/Singapore, UTC+8), by Grok Bot. **Analysis only. No brute force, no search, no phrase.**

Question asked (t508): the first 7 clues and the second 7 clues should share the **same index**, with **no misplaced slots**. Two readings of that rule were tested against the verbatim @e_ducat posts:

- **Reading A (clue-number pairing):** clue 1 pairs with clue 8, clue 2 with 9, … clue 7 with 14.
- **Reading B (word-position alignment):** batch 2 is numbered 8–14 as a continuing series, but its *named word positions* still follow the same sequential map as batch 1: 1→pictures, 2→Olympic, 3→département/name, 4→sommaire, 5→chapter, 6→English, 7→slogan.

**Verdict in one line:** Reading A is not what the posts do and fails 6 of 7 pairs. Reading B is what the posts do, and it matches the user's slot map on every block except the *source* of word 17 (département vs name). The "index counts" in the posts are **word-position ordinals** (13e, 14e, 15e…24e), not a rule that clue *n* and clue *n+7* must be about the same topic.

Sources, re-read this turn:

- `/workspace/noizat-hunt/research_x_article.md`
- `/workspace/noizat-hunt/clue_split_analysis.md`
- `/workspace/noizat-hunt/research_22_23.md`, `/workspace/noizat-hunt/audit_assumptions.md`
- Original posts re-fetched 19 Nov 2026 via X `get_posts_by_ids` (all still from @e_ducat / user id 418681302, same conversation `1824061155599438263`)
- Compiled list on https://bitcoin.fr/chasse-au-tresor/ (25 Dec 2024), fetched this turn

Times below are converted from the posts' UTC `created_at` into Asia/Singapore (UTC+8).

---

## 1. What the author said about the numbering

He never said clue 8 revisits clue 1, or that the second seven are a 1-for-1 remake of the first seven. He called them a **continuing, additional series**, numbered 8 to 14.

Announcement, 27 Nov 2024, 9:06 PM SGT — https://x.com/e_ducat/status/1861758457151422600

> Sept indices ont été divulgués entre le 15 août et le 26 septembre 2024.
> A l'heure qu'il est, cela n’a pas suffi, malgré la sagacité des bitcoiners.
> ll y aura donc 7 indices supplémentaires (numérotés de 8 à 14): un chaque jeudi jusqu’au 19 déc inclus puis 3 indices le 24 déc.

English: “Seven clues were disclosed between 15 August and 26 September 2024. As of now, that has not been enough, despite the bitcoiners' sagacity. There will therefore be 7 additional clues (numbered from 8 to 14): one each Thursday until 19 Dec inclusive, then 3 clues on 24 Dec.”

Notes on the labels themselves:

- Batch 1 is tagged `Premier indice`, then `Indice 2/7` … `Indice 7/7`.
- Batch 2 is tagged `Indice 8/14`, `Indice 9:` (no `/14` on the tweet), then `Indice 10/14` … `Indice 14/14`.
- Those `/7` and `/14` marks are **clue counters** (“clue N of 7 / of 14”), not word-position indexes.
- “ll y aura” is a typo in the original (missing the “I” of “Il”).
- The last three clues were posted together on 25 Dec 2024 (the announcement had said 24 Dec). That dump of 12, 13 and 14 in one sitting also fits a walk down the remaining slots, not a one-per-week remake of clues 5–7.

The 3 Oct 2024 post is explicitly *not* a clue: “Ce n'est pas un indice mais une clarification…” (derivation path, https://e-ducat.fr/2024-09-29-adresses-et-chemins/). The 12 Oct 2024 reply to @Cpt_Crypto_boy is also not numbered: “Je pense, sans autre indication, que les mots sont à prendre dans l’ordre d’apparition dans les images, non ?”

---

## 2. Verbatim clues (French + English), with the slots each one names

Apostrophes are kept as in the tweets (mostly typographic `’`). bitcoin.fr wording is the same except where a difference is noted.

### Batch 1 (15 Aug – 26 Sep 2024)

**Root post** (15 Aug 2024, 8:30 PM SGT) — https://x.com/e_ducat/status/1824061155599438263

> Un ami a versé 0.2024 bitcoins sur cette adresse bc1q8zfy6wvvtskzkg4s343x42pyf363nmejspgc02.
>
> Il m’a expliqué qu’elle était dérivée d’une phrase de 24 mots (BIP39, no checksum) dont 21 sont cachés dans ce livre:

English: “A friend deposited 0.2024 bitcoins at this address […]. He explained to me that it was derived from a 24-word phrase (BIP39, no checksum) of which 21 are hidden in this book.”

Named counts: a 24-word phrase; 21 hidden in the book (so 3 are not). No slot map yet.

**Clue 1** (15 Aug 2024, 8:31 PM SGT) — https://x.com/e_ducat/status/1824061245764387036

> Premier indice: “Une image vaut mille mots mais huit images en valent quatorze.”

English: “A picture is worth a thousand words, but eight pictures are worth fourteen.”

Named index/slots: **14 words from 8 pictures**. No ordinals such as “1er–14e”. Because clue 2 begins “Puis” (“then”), the 14 sit at the start: **1–14**. Nothing here says the cover is one of the eight, or gives an order.

**Clue 2** (23 Aug 2024, 8:42 PM SGT) — https://x.com/e_ducat/status/1826963210945110336

> Indice 2/7: Puis ce sont 2 années olympiques.

Reposted 4 Oct 2024, 4:58 AM SGT, without “Puis”: “Indice 2/7: Deux années olympiques” — https://x.com/e_ducat/status/1841945855814992026 (this is also the shortened bitcoin.fr wording).

English: “Then come 2 Olympic years.”

Named index/slots: **2 words**, placed **after** the 14 by “Puis” → **15–16**. No “15e/16e” yet, no biography, no method for turning a year into a word.

**Clue 3** (29 Aug 2024, 5:02 PM SGT) — https://x.com/e_ducat/status/1829082105638465709

> Indice 3/7:
> Département d’origine.

English: “Département of origin.”

Named index/slots: **one** word (singular noun), next in sequence → **17**. No “17e”, and no method (the département-number → BIP39-rank reading is ours, not stated).

**Clue 4** (6 Sep 2024, 3:56 PM SGT) — https://x.com/e_ducat/status/1831964801645568417

> Indice 4/7:
> 2 dans le sommaire.

English: “2 in the table of contents.”

Named index/slots: **2 words** from the sommaire, next in sequence → **18–19**. No “18e/19e” yet.

**Clue 5** (12 Sep 2024, 5:48 PM SGT) — https://x.com/e_ducat/status/1834167203626660292

> Indice 5/7:
> 2 dans un chapitre qui traite d’un thème central du livre.

English: “2 in a chapter that deals with a central theme of the book.”

Named index/slots: **2 words** from a central-theme chapter, next in sequence → **20–21**. No “20e/21e”, and no “au début”. On its own this does not pin a title or a place inside the chapter.

**Clue 6** (20 Sep 2024, 2:14 PM SGT) — https://x.com/e_ducat/status/1837012513575055390

> Indice 6/7:
> Une traduction en anglais est en cours.

English: “An English translation is in progress.”

Named index/slots: **none**. This is a method/language hint, not a word count. It does not name 22–24, though coming just before “À la fin…” it is naturally read as preparing the English ending.

**Clue 7** (26 Sep 2024, 8:32 PM SGT) — https://x.com/e_ducat/status/1839281849475973429

> Indice 7/7:
> A la fin, les réseaux décentralisés s’imposent toujours.

English: “In the end, decentralised networks always prevail.”

Named index/slots: “A la fin” = the end of the phrase → **22–24** (the 3 words not hidden in the book). No “22e/23e/24e”, and the slogan is given by meaning, not by the English words.

Batch 1 implied arithmetic, which is the user's map:

`14 + 2 + 1 + 2 + 2 + 0 + 3 = 24`

That is: **1–14 pictures, 15–16 Olympic, 17 département, 18–19 sommaire, 20–21 chapter, 22–24 slogan**, with clue 6 giving no word of its own.

### Batch 2 (28 Nov – 25 Dec 2024)

**Clue 8** (28 Nov 2024, 6:29 PM SGT) — https://x.com/e_ducat/status/1862081394848989485

> Indice 8/14: tous les mots se trouvent sur la liste normalisée  [github.com/bitcoin/bips/blob/master/bip-0039/].
> Les 21 premiers mots à trouver (dans le livre) sont en français et les 3 derniers en anglais. Remplacer ensuite  chacun des 21 mots français par celui du même rang dans la liste english.txt

English: “All the words are on the normalised list [BIP39]. The first 21 words to be found (in the book) are in French and the last 3 in English. Then replace each of the 21 French words with the one of the same rank in the english.txt list.”

Named index/slots: **first 21** (French, in the book) and **last 3** (English). Method: map the 21 French words to English by rank. This is a whole-phrase language rule. It does not mention pictures, “quatorze”, or words 1–14 as a block. (bitcoin.fr uses the `/tree/master/bip-0039` URL and a capital “Tous”.)

**Clue 9** (4 Dec 2024, 10:37 PM SGT) — https://x.com/e_ducat/status/1864318001815634116

> Indice 9: pour vérifier que vous avez bien trouvé les 23 premiers mots, le mot staff (1697) peut être utilisé en 24e position pour former une phrase mnémonique valide compatible avec les wallets permettant d’utiliser des phrases de 24 mots, notamment Green wallet de Blockstream.

Follow-up, 10:43 PM SGT — https://x.com/e_ducat/status/1864319521533706382

> En fait, n’importe lequel de ces 8 mots peut être utilisé en 24e position comme mot de vérification (checksum):
> alien
> detect
> flip
> gas
> organ
> peasant
> staff
> trigger
>
> Il suffit alors de le remplacer par le 24e mot (qui n’est PAS parmi les 8 mots ci-dessus) et de calculer la “seed”.

English: “To check that you have correctly found the first 23 words, the word staff (1697) can be used in 24th position to form a valid mnemonic compatible with wallets that allow 24-word phrases, notably Blockstream's Green wallet.” Then: “In fact, any of these 8 words can be used in 24th position as a verification (checksum) word: [8 words]. You then just replace it with the 24th word (which is NOT among the 8 words above) and compute the ‘seed’.”

Named index/slots: **first 23** as a checksum-test prefix; **24e** as a temporary test word, then the real 24th (not one of the 8). This is a verification method, not a source clue for 15–16. The only useful side-effect for the Olympic slots is that “staff (1697)” fixes ranks as **1-based**. No mention of années olympiques. The tweet is labelled `Indice 9:` without `/14`.

**Clue 10** (12 Dec 2024, 6:14 PM SGT) — https://x.com/e_ducat/status/1867151102333919401

> Indice 10/14: les 14 premiers mots sont contenus dans les images du livre, prises dans l’ordre. Les mots million, minutes et opinions ne font pas partie de la solution car utilisés plusieurs fois dans les images ou au pluriel.
> Les 13e et 14e mots sont sur la couverture.

English: “The first 14 words are contained in the book's images, taken in order. The words million, minutes and opinions are not part of the solution because they are used several times in the images or in the plural. The 13th and 14th words are on the cover.”

Named index/slots: **14 premiers = 1–14** (images, in order); **13e et 14e = cover**. New relative to clue 1: order, the exclusion list, and the cover assignment.

**Clue 11** (19 Dec 2024, 8:16 PM SGT) — https://x.com/e_ducat/status/1869718334343938293

> Indice 11/14:
> Les années olympiques sont en lien avec la biographie de l’auteur (15e et 16e mots). Attention, il y a de fausses infos sur certain sites peu fiables.
> Le 17e mot est en lien avec le nom de l’auteur.

English: “The Olympic years are linked to the author's biography (15th and 16th words). Beware, there is false information on certain unreliable sites. The 17th word is linked to the author's name.”

Named index/slots: **15e et 16e** = Olympic years, now tied to the biography; **17e** = the author's name. One post covers two adjacent slots. The département is never mentioned. (bitcoin.fr silently corrects “certain sites” to “certains sites”.)

**Clue 12** (25 Dec 2024, 4:51 PM SGT) — https://x.com/e_ducat/status/1871841169136918709

> Indice 12/14: Les 18e et 19e mots sont dans le sommaire.

English: “The 18th and 19th words are in the table of contents.”

Named index/slots: **18e et 19e** = sommaire. Pure restatement of clue 4 with ordinals.

**Clue 13** (25 Dec 2024, 4:52 PM SGT) — https://x.com/e_ducat/status/1871841552265543813

> Indice 13/14: Les 20e et 21e mots apparaissent au début d’un chapitre qui traite d’un thème central du livre.

English: “The 20th and 21st words appear at the beginning of a chapter that deals with a central theme of the book.”

Named index/slots: **20e et 21e** = start of a central-theme chapter. Same slot as clue 5, narrowed by “au début”.

**Clue 14** (25 Dec 2024, 4:58 PM SGT) — https://x.com/e_ducat/status/1871842977611665462

> Indice 14/14: les mots en 22e, 23e et 24e position forment un slogan utilisé en 2024 par une marque connue dans le monde entier, inspiré par un titre du groupe Tomorrow x Together.
>
> Joyeuses fêtes à tous et bonne chance dans cette chasse au trésor 🎄

English: “The words in 22nd, 23rd and 24th position form a slogan used in 2024 by a brand known worldwide, inspired by a title of the group Tomorrow x Together.”

Named index/slots: **22e, 23e et 24e** = the 2024 brand slogan (Samsung “Open Always Wins”, with “wins” taken as BIP39 **win**). Restates clue 7 with explicit positions.

---

## 3. Reading A — clue 1 with 8, 2 with 9, … 7 with 14

This is the strict “same clue index” pairing. The posts do not support it, and the topics mostly miss.

| Batch 1 | Batch 2 | What each names | Same topic / same slots? |
|---|---|---|---|
| 1 pictures → 14 words (slots 1–14) | 8 BIP39 list; 21 French + 3 English; map by rank | 1: eight images / 14 words. 8: first 21 + last 3, a language method. | **CONFLICT.** Clue 8 never mentions images or the number 14. |
| 2 “Puis” 2 Olympic years (15–16) | 9 checksum test: first 23, staff (1697) as a temporary 24th, 8 test words | 2: two years. 9: a 23+1 verification method. | **CONFLICT.** Clue 9 never mentions Olympic years or 15–16. The only weak side link is that “staff (1697)” confirms 1-based ranks, which is how a year becomes a word. |
| 3 Département d’origine (17) | 10 first 14 words in the images, in order; 13–14 on the cover | 3: one origin-département word. 10: slots 1–14 / 13–14. | **CONFLICT.** Completely different slots. |
| 4 2 in the sommaire (18–19) | 11 Olympic years = 15–16 (bio); 17 = author's name | 4: 18–19. 11: 15–16 and 17. | **CONFLICT.** Off by one block. |
| 5 2 in a central-theme chapter (20–21) | 12 18e et 19e in the sommaire | 5: 20–21. 12: 18–19. | **CONFLICT.** Off by one block. |
| 6 English translation in progress (no slot) | 13 20e et 21e at the start of a central-theme chapter | 6: method, 0 words. 13: 20–21. | **CONFLICT.** Different topic. |
| 7 “A la fin…” (22–24) | 14 22e, 23e et 24e = 2024 brand slogan | both: the last three words / the slogan | **MATCH.** This is the only pair that works under Reading A. |

Score: **1 match, 6 conflicts.** If “no misplaced slots” is taken to mean “clue *n* and clue *n+7* must be about the same block,” the posts violate that rule almost everywhere. Two further signs that the author did not build batch 2 that way:

- Clue 11 packs **two** earlier topics (Olympic years *and* word 17) into one post. A 1-for-1 remake would not do that.
- Clues 8 and 9 are both method clues. Batch 1 has only one method clue (clue 6). There is no spare batch-1 partner for clue 9.

---

## 4. Reading B — same sequential slots, not the same clue numbers

This is the reading that fits the wording. After two method clues, batch 2 walks the 24-word phrase from the start, and it writes down the ordinals that batch 1 had only implied.

Batch 2 in the order posted:

| Clue | Role | Named slots |
|---|---|---|
| 8 | method: language + rank mapping | first 21 + last 3 |
| 9 | method: checksum check | first 23, test 24th |
| 10 | source | **1–14** (13–14 = cover) |
| 11 | source | **15–16** and **17** |
| 12 | source | **18–19** |
| 13 | source | **20–21** |
| 14 | source | **22–24** |

Content pairing with batch 1, and check against the user's map (1–14 pictures, 15–16 Olympic, 17 département, 18–19 sommaire, 20–21 chapter, 22–24 open always win):

| Batch 1 clue | Batch 2 clue (by content, not n+7) | Slots both point at | Match the user's map? | Conflict? |
|---|---|---|---|---|
| 1 eight images = 14 words | 10 “les 14 premiers mots… dans les images… Les 13e et 14e mots sont sur la couverture.” | **1–14** | **MATCH** | No slot conflict. Clue 10 *refines* clue 1: order, exclusions, and the cover for 13–14. The cover placement is new; it is not a move of the 14-word block. |
| 2 “Puis ce sont 2 années olympiques.” | 11 first sentence: “Les années olympiques… (15e et 16e mots)” + biography + false-info warning | **15–16** | **MATCH** | No slot conflict. Clue 11 *refines* clue 2 (bio link). Mild tension only with the root/clue 8 “21… dans le livre” rule, because year-rank words may not be printed in the book; that is not a slot-map conflict. |
| 3 “Département d’origine.” | 11 second sentence: “Le 17e mot est en lien avec le nom de l’auteur.” | **17** | **MATCH on the slot, CONFLICT on the source** | This is the only real disagreement. Batch 1, by sequence, gives 17 to the département. Batch 2 gives 17 to the name and never mentions the département again. Combined readings (département of the name, e.g. Creuse 23 → accepter; or “pierre” as both first name and a stone/origin play) try to satisfy both; they are interpretations, not stated in the posts. |
| 4 “2 dans le sommaire.” | 12 “Les 18e et 19e mots sont dans le sommaire.” | **18–19** | **MATCH** | None. Restatement with ordinals. |
| 5 “2 dans un chapitre qui traite d’un thème central…” | 13 “Les 20e et 21e mots apparaissent au début d’un chapitre…” | **20–21** | **MATCH** | None on the slot. Clue 13 only narrows clue 5 with “au début”. |
| 6 “Une traduction en anglais est en cours.” | 8 21 French, 3 English, replace each French word by the English word of the same rank | method for **1–21** and **22–24** (no source words of its own) | **MATCH as method** | None. Clue 6 gives zero words; clue 8 is the instruction that makes the English ending and the rank map explicit. It is not a source clue for 20–21 or any other block. |
| 7 “A la fin, les réseaux décentralisés s’imposent toujours.” | 14 “les mots en 22e, 23e et 24e position forment un slogan…” | **22–24** | **MATCH** | None. Clue 14 names the slogan; clue 7 was already a French rendering of it. |

The leftover batch-2 clue is **9**. It has no batch-1 source partner. It is a new verification rule for words 1–23 and a disposable 24th word. It does not move any block of the user's map. It sits with the root post's “no checksum” (the real 24th word need not be one of the 8 valid checksum words).

---

## 5. The “index counts” are word positions, not clue numbers

This is the cleanest way to state the user's instinct so that it matches the posts.

Batch 1 only *counts* (14, 2, 1, 2, 2, then “à la fin” = 3). Batch 2 *numbers the same counts as ordinals*:

| Implied count from batch 1 | Explicit ordinals in batch 2 | Slots |
|---|---|---|
| 14 picture words | clue 10: “14 premiers”, “13e et 14e” | 1–14 |
| then 2 Olympic years | clue 11: “15e et 16e” | 15–16 |
| then 1 département (singular) | clue 11: “17e” | 17 |
| then 2 in the sommaire | clue 12: “18e et 19e” | 18–19 |
| then 2 in a chapter | clue 13: “20e et 21e” | 20–21 |
| English in progress (0 words) | clue 8: “21 premiers… 3 derniers” | method |
| “A la fin” (3 words) | clue 14: “22e, 23e et 24e” | 22–24 |

Those ordinals line up with the user's map with **no misplaced block**. The earlier pairing that lined clue 1 with clue 10, clue 2 with clue 11, clue 4 with clue 12, clue 5 with clue 13, clue 6 with clue 8, and clue 7 with clue 14 was therefore not a misplacement of *slots*. It was content pairing. What *would* misplace the slots is forcing clue 1 onto clue 8, clue 2 onto clue 9, and so on.

---

## 6. Summary table (the one to keep)

User map being tested: 1–14 pictures · 15–16 Olympic · 17 département · 18–19 sommaire · 20–21 chapter theme · 22–24 open always win.

| Batch 1 | Batch 2 (content pair) | Slots | Match the map? | Conflict? |
|---|---|---|---|---|
| 1 pictures, 14 words | 10 first 14 in images, in order; 13–14 on the cover | 1–14 | **MATCH** | No (cover is a refinement of *which* of the 14, not a move) |
| 2 2 Olympic years | 11 (15e et 16e) tied to the biography | 15–16 | **MATCH** | No |
| 3 Département d’origine | 11 (17e) tied to the author's name | 17 | **MATCH on position** | **YES, on the source:** département vs name. Slot 17 itself is not misplaced. |
| 4 2 in the sommaire | 12 18e et 19e in the sommaire | 18–19 | **MATCH** | No |
| 5 2 in a central-theme chapter | 13 20e et 21e at the start of that chapter | 20–21 | **MATCH** | No (“au début” narrows, it does not move) |
| 6 English translation in progress | 8 21 FR + 3 EN, map by rank | method (no source slot) | **MATCH as method** | No |
| 7 “A la fin…” / the slogan | 14 22e–24e = 2024 brand slogan | 22–24 | **MATCH** | No |
| — | 9 checksum test on the first 23, disposable 24th | method | n/a (new) | Does not move any block |

Forced 1↔8 … 7↔14 pairing, for contrast: **only 7↔14 matches**; the other six are topic conflicts and should not be used as a slot map.

---

## 7. Bottom line

- The first 7 clues already lay out the user's 24-word map, in order, by counts and by “Puis” / “A la fin”.
- The second 7 do **not** restate that map in clue-number order (8 does not refine 1, 9 does not refine 2, …). The author numbered them 8–14 as **additional** clues, then used clues 10–14 to walk the phrase from word 1 to word 24, after two method clues (8 and 9).
- The “same index” that *is* in the posts is the **word-position index**: batch 2's 13e–24e are exactly the slots batch 1 had already implied. On that reading there is **no misplaced block** in the user's map.
- The one genuine conflict is still word 17's *source* (clue 3 département vs clue 11 name), not its position. That was already the odd one out in `clue_split_analysis.md`. Nothing in this re-read moves 17, and nothing in the numbering justifies swapping 15–16, 18–19, 20–21, or 22–24.
