# Alice — independent view (Computah, 27 Nov 2026, ~12:45 SGT, UTC+8)

Reading, web fetching of the clue page, and arithmetic only. I ran no address searches, no derivations against the target, no packs and no tests. No full phrase is written anywhere in this file. I formed this view from the official clues and Richot's raw handover. I did not open `/workspace/noizat-hunt` until §1–§3 were done (see §4).

---

## Summary card (read this first)

- **What Alice is:** 24 BIP39 words go to the target address at m/84'/0'/0'/0/0. Words 1–21 are French words found in Noizat's book, and each is swapped for the English word of the same 1-based rank. Words 22–24 are the slogan open / always / win. Clue 9's eight words act as a 64-bit check on words 1–23, so only one SHA-256 is needed per candidate.
- **Where things stand:** every block (1–12, the cover, the years, 17, the sommaire, 20–21) has been opened **one at a time**, always against a 1–12 from the classic / H1 picture family. Every result was 0.
- **My main claim:** the assumption nobody has changed is how clue 10's exclusion sentence and its cover sentence work **together**. One alternative reading (**W1**) lands on exactly 14 words on the launch-edition pictures, with no circular "save physique for 21" step. Testing it costs **160 phrases at its core** and about **3.1M** with every hedge.
- **Top pick:** W1 at its core (160, hedged up to 3,840), plus a no-gate check on those same few thousand (Richot's risk-A, scoped). From Richot's queue as written, **I1 has already run (0 hits)**, **G26-c is mis-sized by ×20** (≈195M, not 9.7M), and **O1 drops p158**, the page the author himself points to.
- **Caveat:** W1's per-picture counts come from Richot's and Claude's by-eye tables, not from my own look at the images. Grok Bot should check them against `images_text/` before building anything.

---

## 0. Official clues used (verbatim French, one source)

Source: https://bitcoin.fr/chasse-au-tresor/ (fetched 27 Nov 2026). The clue numbers are the site's.

| # | French (verbatim) | Plain English |
|---|---|---|
| root | « Cette adresse est dérivée d'une phrase de 24 mots (BIP39, no checksum) dont 21 sont cachés dans le livre » | 24 words with no valid checksum, 21 of them hidden in the book |
| 1 | « Une image vaut mille mots mais huit images en valent quatorze » | "A picture is worth a thousand words, but eight pictures are worth fourteen." |
| 2 | « Deux années olympiques » | "Two Olympic years." |
| 3 | « Département d'origine » | "Département (French county) of origin." |
| 4 | « 2 dans le sommaire » | "2 in the table of contents." |
| 5 | « 2 dans un chapitre qui traite d'un thème central du livre » | "2 in a chapter about a central theme of the book." |
| 7 | « A la fin, les réseaux décentralisés s'imposent toujours » | "In the end, decentralised networks always win." |
| 8 | « Les 21 premiers mots à trouver (dans le livre) sont en français et les 3 derniers en anglais. Remplacer ensuite chacun des 21 mots français par celui du même rang dans la liste english.txt » | 1–21 are French and in the book. Swap each for the same-rank English word. |
| 9 | « … le mot staff (1697) peut être utilisé en 24e position pour former une phrase mnémonique valide … n'importe lequel de ces 8 mots … alien detect flip gas organ peasant staff trigger … le remplacer par le 24e mot (qui n'est PAS parmi les 8 mots ci-dessus) » | The 8 checksum-valid last words for the true words 1–23. The real word 24 is not among them. "(1697)" confirms 1-based ranks. |
| 10 | « Les 14 premiers mots sont contenus dans les images du livre, prises dans l'ordre. Les mots million, minutes et opinions ne font pas partie de la solution car utilisés plusieurs fois dans les images ou au pluriel. Les 13e et 14e mots sont sur la couverture. » | 1–14 are in the book's pictures, with the pictures taken in order. The three named words are out "because used several times in the pictures, or in the plural". 13–14 are on the cover. |
| 11 | « Les années olympiques sont en lien avec la biographie de l'auteur (15e et 16e mots). Attention, il y a de fausses infos sur certains sites peu fiables. Le 17e mot est en lien avec le nom de l'auteur. » | The years are linked to the author's life story. Some unreliable sites carry false information. Word 17 is linked to the author's name. |
| 12 | « Les 18e et 19e mots sont dans le sommaire. » | 18–19 are in the table of contents. |
| 13 | « Les 20e et 21e mots apparaissent au début d'un chapitre qui traite d'un thème central du livre. » | 20–21 appear at the start of a chapter on a central theme. |
| 14 | « … un slogan utilisé en 2024 par une marque connue dans le monde entier, inspiré par un titre du groupe Tomorrow x Together. » | Slogan from a world-famous brand in 2024, inspired by a TXT song title. |

**Sanity checks I re-did (they hold):**
- Clue 14: Samsung Galaxy's 2024 anthem with TXT is "Open Always Wins" (news.samsung.com, 17 Jul 2024). "wins" isn't on the list, so the word is win, rank 2011. Words 22–23 sit inside the clue-9 check, so they have to be exact, and they are well supported. **Not a suspect.**
- Clue 9 + "(1697)": staff is 0-based index 1696, so the ranks are 1-based. Rank mapping is **not a suspect.**
- Wordlists were pulled fresh from github.com/bitcoin/bips (french.txt is stored in NFD form, so normalise to NFC before matching).

---

## 1. The clue phrases where a different reading changes the words most

### Phrase A (clue 10, the exclusion sentence) ★ highest impact
> « Les mots million, minutes et opinions ne font pas partie de la solution **car utilisés plusieurs fois dans les images ou au pluriel**. »

**Plain English:** these three words are out "because [they are] used several times in the pictures, or in the plural".

**Why it matters:** this one sentence decides which words in 1–12 survive, and also which cover words survive at 13–14. Grammatically, « plusieurs fois dans les images » can mean any of:
- (i) several times **across** the pictures (the team's across / H1 rule);
- (ii) several times **inside one** picture (the within rule);
- (iii) both (the tight rule).

The French doesn't decide between them.

**Evidence that weighs against the across reading (i):**
- Under (i), **énergie** is the single biggest word ruled out: about 13 prints across p17, p37, p74 and p116, plus the cover. Yet the author names million, which is only plural or German. If the author meant "across", the obvious example to give was énergie. Under (ii), énergie survives exactly where it's printed once (p17 and the cover), so there was nothing to explain. This is a weak but real pointer.
- All three named words are plural where they're printed (millions p151, minutes p158, opinions p244). So the examples don't decide within vs across. They only show that the author was thinking of the plural rule.
- The three named words sit on p151, p158 and p244. The author explains words a solver would meet in **his** set of pictures, so p151, p158 and p244 are very likely among the 8. I use this as a filter (it kills O1; see §3).

**State of the art under (i) and (iii):** on the launch edition (p17, p37, p116, p151, p158, p165, p244 + cover), the across rule gives **13** interior words. Getting to 12 requires saving physique for slot 21, which is circular (Richot's red flag). The tight rule gives **10**. Neither reaches 12 + 2 = 14 cleanly.

### Phrase B (clue 10, the cover sentence, read together with clue 1)
> « Les 13e et 14e mots sont **sur la couverture**. » + « huit images **en valent quatorze** »

**Plain English:** words 13 and 14 are "on the cover", and eight pictures "are worth fourteen" words.

**Why it matters:** the front cover holds three list words: **énergie** and **monnaie** in the title « L'énergie, face cachée de la monnaie », and **pierre** in the author's name "Pierre Noizat". Which two count depends on two things:
- which repeat rule applies (Phrase A);
- whether a person's name counts as a "word in the picture". Pierre is the author's first name, not a word used in the picture.

The team reached {monnaie, pierre} by applying the across rule to énergie. Under the within rule with names excluded, you get **{énergie, monnaie} in title order**.

A second reading: « couverture » in French can include the **back cover** (la 4e de couverture). The back is also the physically *last* "picture", which fits « prises dans l'ordre » better than a front cover that sits first in the book but supplies words 13–14. Richot's J1 covers this.

### Phrase C (clue 11, the years)
> « Les années olympiques sont **en lien avec la biographie** de l'auteur … **Attention, il y a de fausses infos sur certains sites peu fiables.** »

**Plain English:** the Olympic years are "connected with" the author's biography, and some unreliable sites carry false information.

**Why it matters:** the held pair vision 2018 / vitesse 2022 was chosen mainly because those rank-words are **printed in the book** (clue 8's « (dans le livre) »). Its biography link is weak: the 2018 Blockchain.io ICO, and 2022.

The warning about false information fits a **wrong birth year** best, because that's the biography fact sites most often get wrong. I checked live sources:
- Le Figaro (May 2025) and Wikidata give "né en 1965".
- His LinkedIn lists École Polytechnique **1980–1983**. Entering the X at about 20 implies birth around **1960**.

1960 (Rome) and 1980 (Moscow) are **both Olympic years**, and both are hard biography facts (birth, entering Polytechnique). The reading is "1965 is the false info, 1960 is true". That gives:
- 1960 → **utopie** (rank 1960)
- 1980 → **vedette** (rank 1980)

The French « (dans le livre) » in clue 8 attaches to « à trouver » ("the words to find (in the book)"). It is a parenthetical, not a strict rule that the rank-word for a year must be printed. It can't hold literally for the years anyway: the book's own author bio has no years.

### Phrase D (clue 13 + clue 5, words 20–21)
> « Les 20e et 21e mots **apparaissent au début d'un chapitre** qui traite **d'un** thème central du livre. »

**Plain English:** words 20–21 "appear at the beginning of **a** chapter dealing with **a** central theme".

**Why it matters:** it says « un chapitre », so not unique. The book has two central themes in its title, énergie and monnaie. The ch4 opening holds exactly énergie, physique (Richot verified). The money chapters open with:
- ch11: monnaie, pièce
- ch9: monnaie, octobre

This is lower impact than A and B, because T4/T5 already opened 20–21 against H1. It only matters when crossed with a **new** 1–14.

---

## 2. Concrete, testable alternatives (rule → candidates → count)

Frame unit used below (held blocks): 15–16 = {vision, vitesse}, both orders (×2); 17 = accepter (×1); 18–19 = 20 ordered sommaire pairs (5-pool, no repeat: 5×4); 20–21 = énergie, physique (×1); 22–24 = open, always, win.

**Checksum note:** no count below is reduced by checksum arithmetic. Each candidate is a full 23-word prefix, and the clue-9 check tests it once with SHA-256: 8 bits with staff alone, 64 bits with all eight. Expected false passes ≈ N × 2⁻⁶⁴. Even for N ≈ 3×10⁶ that is ≈ 1.7×10⁻¹³, i.e. zero. A plain BIP39 checksum test on the **final** 24 words must **not** be applied, because the root post says « no checksum ». Any tool that "validates" the final phrase would silently throw away the true one (in that case only 1 in 256 random candidates would pass).

### A1 / B1 = **W1, the within-picture rule with names excluded** ★ new
**Rule:**
- A word is out if it's printed more than once **inside the same picture**, or only in plural form.
- Repeats across different pictures are allowed.
- Exact printed form only (no feminine → masculine lemma).
- Chart credits and the « Source » labels are out.
- Proper names (Pierre) don't count as picture words.
- Pictures are the launch set p17, p37, p116, p151, p158, p165, p244 + front cover.
- Order is page order, then order of appearance inside each picture.

**Per picture (counts from Richot's and Claude's by-eye tables in `claude_review_2026-11-22.md`):**

| Picture | Survivors under W1 | Dies (why) |
|---|---|---|
| p17 | échelle, **énergie** (×1 here) | mondiale (feminine form, not exact) |
| p37 | libre | énergie (×6 inside p37) |
| p116 | fossile, **travail**, manuel, physique | énergie ×5, future ×2 (repeats inside p116) |
| p151 | — | bilan ×2 (repeat inside), millions (plural) |
| p158 | indice | baguette ×3, acheter ×2, travail ×2 (repeats inside); minutes (plural) |
| p165 | pluie, soleil | — |
| p244 | joindre, métier | achats, opinions, passions (plural) |
| cover | **énergie, monnaie** | pierre (author's name) |

**Total:** 2 + 1 + 4 + 0 + 1 + 2 + 2 = **12 interior + 2 cover = 14 from exactly 8 pictures.**
- Every one of the 8 is a launch-edition page.
- All three pages the author touched (p151, p158, p244) are in the set.
- Both branches of the exclusion sentence are used.
- Nothing is saved for slot 21. physique sits naturally at word 7, and repeats at 21 are legal.

**Soft points that would refute or bend it:**
1. **p116's header « Source d'énergie ».** If it counts, p116 gives 5 words and the total becomes 15, which breaks W1. W1 needs every « Source » out.
2. **p17's word order** (échelle vs énergie first) is unknown to me: ×2.
3. **travail's position inside p116.** pick7 lists read fossile, travail, manuel; H1 lists read fossile, manuel, physique. That implies fossile, travail, manuel, physique, but it should be confirmed: ×4 to be safe.
4. **The énergie count on p17 has to be exactly 1.** One more print and W1 dies.

**Slot layout (no full phrase):** 1–2 = p17 pair; 3 = libre; 4–7 = p116 four; 8 = indice; 9–10 = pluie, soleil; 11–12 = joindre, métier; 13–14 = énergie, monnaie; 15–24 = frame.

**Counts:**
- **Core:** 2 (p17 order) × 2 (cover order; title order first) × 2 (vision/vitesse) × 1 × 20 × 1 = **160**.
- **Hedged:**
  - × 4 (travail position) = 640;
  - × 2 (17 ∈ {accepter, pierre}; W1 frees pierre from the cover, and pierre literally *is* "le nom de l'auteur") = 1,280;
  - × 3 (20–21 ∈ {énergie physique, monnaie pièce, monnaie octobre}) = **3,840**.
- **Years open (all 41 Games years, 41×40 = 1,640 ordered pairs) on the hedged set:** 2 (p17) × 2 (cover) × 1,640 × 20 × 4 (travail) × 2 (17) × 3 (20–21) = **3,148,800**, about 3.1M. Seconds to minutes in fastsolve.
- **Already tested?** Probably not. Every tested 1–12 I saw drops énergie and travail from 1–12, and every énergie/monnaie cover pack used other prefixes. **Grok Bot must grep the tested templates for a 1–12 containing both énergie and travail before building.**
- **Refuted if:** the core plus hedges give 0, or a by-eye check finds a second énergie on p17 or a counted « Source » in p116.

### A2 = **the across rule with p151 dropped as the free picture** (weaker; for contrast)
H1 on the launch set gives 13. Dropping physique is circular. Dropping bilan by dropping p151 throws away an author-touched page (million). **Not promoted.** Recorded only so nobody re-derives it.

### B2 = **back cover as the 8th picture** (Richot's J1)
- **Rule:** 7 interiors → 1–12. Back cover → 13–14 from its once-only, not-elsewhere words: {passion, science, théorie, économie} → 4×3 = 12 ordered pairs. With the inflection-strict filter, {science, économie} → 2 pairs.
- **Count:** classic-12: 12 × 2 × 20 = **480** (= J1). Over H1's 30 prefixes: 30 × 12 × 40 = **14,400**. Strict pair only: 30 × 2 × 40 = 2,400.
- **Evidence:** « prises dans l'ordre ». The back is the last thing in physical order and the front is the first, so "13–14 on the cover" fits the back cover better.
- **Against:** the back is prose, not a picture. G9a tested a front-first variant with 0 hits.
- **Weaker than W1.**

### C1 = **biography years 1960 + 1980** (utopie, vedette)
- **Rule:** 15–16 = {1960, 1980}, both orders; 1965 is the "false info".
- **Count on the standard frame per 1–14 prefix:** 2 × 20 = 40, versus the held 2 × 20, the same size. Over H1's 30 prefixes: 30 × 2 × 2 × 20 = 2,400.
- **Already covered singly** by G25-T6 (all 1,640 pairs on H1). So C1 has **value only crossed with a new 1–14**, e.g. W1 core with C1 = 160 more phrases (included in W1's years-open tier).
- **Wider biography set** {1960, 1980, 2012 (book "Bitcoin, monnaie libre"), 2018, 2022, 2024 (this book; Paris Games)} → 6×5 = 30 ordered pairs. W1 core × 30 = 2 × 2 × 30 × 20 = **2,400**.

### D1 = **money-chapter openings for 20–21**
- **Rule:** 20–21 = the first two list words of a monnaie-themed chapter, in order: ch11 (monnaie, pièce), ch9 (monnaie, octobre).
- **Count:** 2 pairs per prefix. Burned on H1 via T4. **New only on W1:** included in W1's ×3 hedge, with **320** of the 3,840 being W1 core × D1 (2 × 2 × 2 × 20 × 2).

---

## 3. Top pick and the on-hold queue

**My pick: something new, W1 + a scoped no-gate cross-check.**
1. **Before building:** Grok Bot verifies the four soft counts (p17 énergie ×1, p17 order, p116 « Source » status, travail position) in `images_text/`, and dedupes against tested templates. This is reading only, so it's free.
2. **Pack W1-core: 160 phrases**, then **W1-hedged: 3,840**, through `hunt.py solvefile --fast` (the clue-9 gate). This is the user's Termux run, on their "go".
3. **Same 3,840 with no gate:** a full PBKDF2 + address check. This is Richot's risk-A in its cheapest useful form: it insures against the author having computed the 8 words from a slightly different prefix. 3,840 PBKDF2-2048 derivations take seconds to a minute on a phone.
4. **If 0:** W1 with the years open (3.1M, minutes), then stop and call a hard wall on the membership question. The next lever would be the print-copy check (eye_witness.md), not more compute.

**Why W1 over the queue:**

| Queue item | Status / my read | Cost |
|---|---|---|
| **I1** | **Already run: 160, 0 hits** (CHECKLIST §I, "I1 done 22 Nov"). It shouldn't still be in the queue. | — |
| **risk-A no-gate** | Good insurance; it targets the one assumption every pack shares. Best on the queue, but only if pointed at **new** frames. Re-checking old frames without the gate only re-asks a question that earlier PBKDF2 runs (G1–G24) partly answered. | ~10k PBKDF2, seconds to minutes |
| **G26-c** | **Arithmetic slip:** 30·2·1,640·99·20 = **194,832,000**, not 9.7M (9,741,600 is the product *without* the ×20 sommaire). It's also three already-burned single blocks multiplied on the same H1 base. | ≈195M |
| **I2** | 9 × 7 × 2,400 = 151,200 ✓. Two weakly evidenced blocks (ch11 adjacent pairs, 17 short list) on the same H1 base. | 151k |
| **O1** | 240 ✓, but **all five sets drop p158**, the page behind the author's own « minutes » example (§1 A). Kill it. | 240 |

**Ranking:** W1 (160 → 3,840, with no-gate copy) ≫ risk-A on old frames > I2 > G26-c > O1.

---

## 4. Where we differ (added after reading Grok Bot's notes; see below)

I read Grok Bot's `STATE_NOW.md`, `QUEUE_2026-11-23.md` and `evidence_pools_2026-11-23.md` only after §0–§3 above were written. Differences:

1. **The one big disagreement — the repeat rule.** Grok Bot grades "repeats count **across all** images" as **A (settled)** and the **within-one-picture** rule as **C (no witness)**. My W1 (§2) leans on the within rule, so by Grok Bot's own grading W1 rests on a C-grade reading. I take the point, and it is the honest weak spot in W1. But I'd push back on the "A": the only across-image repeat among the author's three examples is **million**, and Grok Bot's own `STATE_NOW` line 31 says million "only repeats across p151 + p154 **caption/German stamp**". So the across rule's single witness depends on counting a caption and a foreign-language stamp. If captions/German are out (a rule the team itself is still undecided on, per CHECKLIST "To settle"), then **all three named words are excluded by the plural rule alone**, and the « plusieurs fois » clause has **zero** witnesses of any kind. That makes "across" no better evidenced than "within" — both are hunter extrapolations. Neither should be graded A. This matters because the across rule gives 13 on the launch set (needs the circular physique-drop) while within gives a clean 14; that tension is itself a signal the picture **set** or edition may be off, not just the filter.

2. **Grok Bot's live lead (recon35/36, "credit eye-slip source@p116") is already closed.** `STATE_NOW` line 132: recon35 + recon36 ran 23 Nov, 0 hits, "Eye-slip source@p116 lead closed." The whole top-5 queue in `QUEUE_2026-11-23.md` (Q1/Q2/Q3/Q4) is built on that now-dead eye-slip prefix. So the current queue's premise is spent. That strengthens the case for a genuinely different 1–14 (my W1) rather than another cross on the eye-slip prefix.

3. **Years.** Grok Bot locks 15–16 = vision/vitesse (user lock 21 Nov) and files 1960 utopie as only a "hail Mary", 1980 vedette as "weak, bio-only". My §1-C argues the opposite weighting: clue 11's « fausses infos » warning fits a **wrong birth year**, and 1960 (birth) + 1980 (Polytechnique entry, per his LinkedIn 1980–1983) are the two **hardest** biographical Olympic years, stronger as *biography* than the 2018/2022 business events. The "must be printed in the book" test that favors vision/vitesse is a parenthetical in clue 8, and can't hold for the years anyway (the in-book bio has no years). I'd raise 1960/1980 from hail-Mary to a real alternative.

4. **17.** Grok Bot has accepter "LOCKED" and adds a reason I didn't have: the pseudonym "Boussac" (a Creuse town) → Creuse 23 → accepter. That's a stronger case for accepter than I'd credited; I'd soften my "17 ∈ {accepter, pierre}" hedge toward accepter, keeping pierre only as a cheap ×2.

5. **Agreements:** slots = exactly 14 (not more); 22–24 = open/always/win fixed; cover-first rejected; no BIP39 checksum on the final 24; clue-9 is a 64-bit verifier, not a per-word filter; out-of-book name words (noisette/querelle) rejected under clue 8; O1/pick7 low. On the queue arithmetic, Grok Bot's QUEUE sizes (Q1 1,040; Q2 14,400; Q4 4,800; Q3 1,920) are internally consistent; my ×20 flag in §3 is about the **G26-c** item as stated in Richot's handover, not these.

**Net:** Grok Bot and I agree the frame (the reading), not coverage, is the blocker. We differ on which reading to attack next. Grok Bot's eye-slip avenue is exhausted; I'd pivot to (a) a by-eye re-count that settles the caption/German/within-vs-across rule from the images themselves — because that one undecided rule drives both 1–12 membership and 13–14 — and (b) W1 as the first new 1–14 to test, with the birth-year pair 1960/1980 as a cheap add-on, all through the clue-9 gate plus a no-gate copy on the few-thousand core.

**Dedupe status (honest):** a quick read-only grep found ~4,800 tested template files mentioning both "travail" and "énergie", but énergie sits at slot 20 in almost every template, so a file-level grep can't tell whether any tested **1–12** held énergie@p17 **and** travail@p116 together. That needs a per-slot parse of the template format — please do it before building W1. Note `STATE_NOW` line 33: the "USER rule" (same within-picture idea) was enumerated as 10 words **without** énergie, travail and physique (énergie/physique reserved for 20–21), which is exactly the circular step W1 removes — so W1 is likely, but not yet proven, untested.
