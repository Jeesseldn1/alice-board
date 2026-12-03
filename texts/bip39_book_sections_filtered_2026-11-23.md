# BIP39 five-section lists, clue-10 filtered — 23 Nov 2026, Asia/Singapore (UTC+8)

Analysis only. No seed phrases, no address tests, no `FOUND_SECRET`.

## Slot map

The 21 French words sit in five buckets: **14** from picture pages (§1, slots 1–14) + **2** Olympic year-words (§2, 15–16) + **1** département / name word (§3, 17) + **2** sommaire words (§4, 18–19) + **2** from the Energy / Monnaie chapters (§5, 20–21). Words 22–24 stay `open always win` and are not in this file.

## What was filtered

Clue 10 (original): « Les mots million, minutes et opinions ne font pas partie de la solution car utilisés plusieurs fois dans les images ou au pluriel. » Either fault is enough.

The user asked to drop repeats with the same properties as those three words, and to drop plurals, across all five sections.

Two official readings for **§1 (pictures)**:

- **A1 — H1 classic:** drop plurals; drop a word that appears in more than one *picture* (cross-picture). A within-picture-only repeat (bilan ×2, baguette ×3, acheter ×2) is kept.
- **A2 — tight-on-images:** drop plurals; drop a word whose total exact print count *inside images* is greater than 1. This is the reading that matches « utilisés plusieurs fois dans les images » as a raw count, not only a cross-picture count.

Picture-print counts are the 20 Nov by-eye inventory in `visual_audit_clue10_2026-11-20.md`, not `figures.json`. Chart credits (`Source :` / `Source:`) are counted as inside, which is the main audit reading. The p25 line « au fur et à mesure » is treated as a caption, not inside. The back-cover blurb is running text, not inside a picture.

Plural drop for §1 (official A1/A2): a noun/adjective plural surface of the list word appears **inside a picture**. That is the property million / minutes / opinions actually show, and it is why `outil` (outils ×2 + outil ×1 on p50) is dropped. Feminine singulars (`mondiale`, `future`) are not plurals and were already out of the exact lists. `nombreux` is morphologically a masculine plural, but it *is* the official list word and is printed in exact form; prior audits kept it, and this pass keeps it too.

For **§2–§5**: drop plurals always (a plural surface in that section’s source). Then drop a word whose exact print count *inside that section’s source* is greater than 1. Sources: §2 and §3 = the captured book; §4 = the sommaire only; §5 = tight chapter scope, chapter 4 « Énergie » (p34–p44) ∪ chapter 11 « Monnaie » (p108–p135). A word already banned by a §1 image rule is flagged, not silently removed from its own section.

**Pushback, before the counts.** Clue 10 is a picture-word rule for slots 1–14. Applying “print count > 1” to running text in §§2–5 knocks out the preferred locks `vision` / `vitesse`, `accepter`, and `énergie` / `physique`, because a year-word, a name-word, or a chapter theme-word is supposed to show up more than once in a book. I still compute that reading because it was asked for; I would not treat those lock deaths as evidence the locks were wrong. A2 is also stronger than the author’s three examples support: none of million, minutes, or opinions is a within-picture repeat.

Body-text counts and §5 chapter counts are **lower bounds**: only 140 of 299 Everand pages were photographed, and several pages inside chapters 4 and 11 are missing.

## Counts at a glance

| Section | Raw (in-scope) | After plurals only | After plurals + repeats | Repeat rule |
| --- | ---: | ---: | ---: | --- |
| §1 all 166 (inside + same-page text) | 166 | 163 | A1 159 / A2 156 | A1 cross-picture; A2 image total > 1 |
| §1 inside pictures only (the official 1–14 pool) | 30 | 29 | **A1 25 / A2 22** | same |
| §1 same-page text / back-cover only | 136 | 134 | A1 134 / A2 134 | image-repeat rules do not touch body-only words |
| §2 Olympic year-words in the book | 10 | 7 | **4** | book print count > 1 |
| §3 département / name words in the book | 31 | 26 | **13** | book print count > 1 |
| §4 sommaire | 7 | 7 | **5** | sommaire print count > 1 |
| §5 tight (ch4 ∪ ch11, captured pages) | 170 | 132 | **73** | chapter-scope print count > 1 |

## Preferred locks

### Under A1 (H1 classic)

- **1–12 classic loose:** `échelle` **survives**; `libre` **survives**; `fossile` **survives**; `manuel` **survives**; `bilan` **survives**; `indice` **survives**; `baguette` **survives**; `acheter` **survives**; `pluie` **survives**; `soleil` **survives**; `joindre` **survives**; `métier` **survives**
- **13–14 front-cover hold:** `monnaie` **survives**; `pierre` **survives**. Each is printed once inside the cover image. Back-cover text is not an image, so the whole-wrap double-print of monnaie/pierre is not an A1/A2 kill.
- **13–14 back-cover alternative:** `passion` **DROPPED** (plural in a picture: passions (inside p244 right column (×1))); `science` **survives**; `théorie` **survives**; `économie` **survives**

### Under A2 (tight-on-images)

- **1–12 classic loose:** `échelle` **survives**; `libre` **survives**; `fossile` **survives**; `manuel` **survives**; `bilan` **DROPPED** (image total use 2 > 1 (p151×2)); `indice` **survives**; `baguette` **DROPPED** (image total use 3 > 1 (p158×3)); `acheter` **DROPPED** (image total use 2 > 1 (p158×2)); `pluie` **survives**; `soleil` **survives**; `joindre` **survives**; `métier` **survives**
- **13–14 front-cover hold:** `monnaie` **survives**; `pierre` **survives**
- **13–14 back-cover alternative:** `passion` **DROPPED** (plural in a picture: passions (inside p244 right column (×1))); `science` **survives**; `théorie` **survives**; `économie` **survives**

### §§2–5 (plurals + section-local repeats)

- **15–16 preferred:** `vision` **DROPPED** (plural `visions` on p111, and 8 exact book prints); `vitesse` **DROPPED** (plural `vitesses` on p72 and p74, and 18 exact book prints)
- **17 lock:** `accepter` **DROPPED** (section-local book count 5 > 1; no book plural found)
- **18–19 preferred pool:** `amour` **survives**; `bonheur` **survives**; `économie` **survives**; `progrès` **survives**; `science` **survives**
- **18–19 reserved TOC extras:** `énergie` **DROPPED** (sommaire count 3 > 1); `monnaie` **DROPPED** (sommaire count 3 > 1)
- **20–21 lock:** `énergie` **DROPPED** (152 exact prints on captured ch4∪ch11 pages); `physique` **DROPPED** (plural `physiques` in the chapter text, and 6 exact prints in the same scope)

**Locks that still stand, if you treat clue 10 as a picture rule only (A1) and do not export uniqueness to running text:** 1–12 classic twelve, monnaie/pierre, vision/vitesse, accepter, the five-word sommaire pool, énergie/physique. Passion is the one preferred-list casualty that is genuinely clue-10-like: `passions` is printed inside the p244 picture.

**Locks that fall if you also apply A2 to pictures:** bilan, baguette, acheter (within-picture repeats). The other nine of the classic twelve, and monnaie/pierre, still stand.

**Locks that fall if you export plurals and repeats to §§2–5 running text:** vision (plural `visions` on p111, plus 8 exact prints), vitesse (plural `vitesses` on p72 and p74, plus 18 exact prints), accepter (5 exact prints, no plural), énergie (152 exact prints in captured ch4 ∪ ch11), and physique (plural `physiques` plus 6 exact prints in that scope). The five-word sommaire pool still stands; énergie and monnaie drop out of the wider TOC pool because each is printed three times in the sommaire.

## Section 1 — slots 1–14

Raw unique exact list words on picture pages (inside + same-page text + back-cover blurb): **166**. Of those, **30** are inside a picture at least once.

After plurals only: **163** (inside 29, body-only 134).
After plurals + A1: **159** (inside **25**, body-only 134).
After plurals + A2: **156** (inside **22**, body-only 134).

The useful 1–14 numbers are the inside-picture counts. Same-page body text was included in the raw §1 file as a wider net; clue 10 itself points at words *inside the images*. Image-repeat rules do not remove a body-only word, so A1 and A2 leave the same body-only list as plurals-only.

### Plurals dropped from §1

| French | Rank | English | Notes |
| --- | ---: | --- | --- |
| achat | 29 | adjust | plural in a picture: Achats (inside p244 left column (×1)) |
| outil | 1404 | quarter | plural in a picture: outils (inside p50 box titles (×2), plus singular outil ×1 in the same picture) |
| passion | 1438 | recipe | plural in a picture: passions (inside p244 right column (×1)) |

Picture plurals whose exact lemma is *not* in the 166 (already absent from the exact §1 list):

| Lemma | Surface | In the 166? | Where |
| --- | --- | --- | --- |
| million | millions | no | inside p151 y-axis (×1); also French 'millions' in p154 caption, German 'Millionen' on the stamp |
| minute | minutes | no | inside p158 label « en minutes* » (×1) |
| opinion | opinions | no | inside p244 « Opinions » (×1) |
| achat | Achats | yes | inside p244 left column (×1) |
| passion | passions | yes | inside p244 right column (×1) |
| noble | Nobles | no | inside p291 table (×1) |
| outil | outils | yes | inside p50 box titles (×2), plus singular outil ×1 in the same picture |

Back-cover running-text plurals (not used to kill a word under official A1/A2, because they are not inside a picture): `physiques` → `physique` (back-cover blurb « liens physiques »); `exemples` → `exemple` (back-cover blurb); `méconnus` → `méconnu` (back-cover blurb); `sociaux` → `social` (back-cover blurb « comportements sociaux »).

### Cross-picture words (A1 kills these; A2 also does, because each has total image use > 1)

| French | Rank | English | Pictures | Exact image prints |
| --- | ---: | --- | --- | ---: |
| énergie | 670 | father | p2, p17, p37, p116 | 13 |
| mesure | 1237 | once | p24, p95 | 2 |
| source | 1802 | thrive | p17, p95, p116, p158 | 4 |
| travail | 1914 | upset | p116, p158 | 3 |

### Extra A2-only kills (within-picture repeats, one picture only)

| French | Rank | English | Image prints |
| --- | ---: | --- | --- |
| acheter | 30 | admit | p158×2 (total 2) |
| baguette | 194 | blouse | p158×3 (total 3) |
| bilan | 234 | brush | p151×2 (total 2) |

### Inside-picture survivors under A1 (H1 classic)

**25** words.

| French | Rank | English | Notes |
| --- | ---: | --- | --- |
| acheter | 30 | admit | inside: p158×2 (total 2) |
| ampleur | 100 | arrest | inside: p95×1 (total 1) |
| automne | 174 | between | inside: p291×1 (total 1) |
| baguette | 194 | blouse | inside: p158×3 (total 3) |
| bilan | 234 | brush | inside: p151×2 (total 2) |
| donner | 586 | empty | inside: p291×1 (total 1) |
| échelle | 612 | erase | inside: p17×1 (total 1) |
| élève | 643 | expect | inside: p291×1 (total 1) |
| fossile | 856 | helmet | inside: p116×1 (total 1) |
| hiver | 982 | kingdom | inside: p291×1 (total 1) |
| indice | 1030 | level | inside: p158×1 (total 1) |
| joindre | 1083 | mansion | inside: p244×1 (total 1) |
| libre | 1135 | miss | inside: p37×1 (total 1) |
| manuel | 1199 | noise | inside: p116×1 (total 1) |
| métier | 1241 | only | inside: p244×1 (total 1) |
| monnaie | 1265 | own | inside: p2×1 (total 1); OCR/section-text plural (not used for official A1/A2): monnaies |
| nombreux | 1329 | plastic | inside: p50×1 (total 1); OCR/section-text plural (not used for official A1/A2): nombreuses |
| parole | 1432 | real | inside: p291×1 (total 1) |
| physique | 1478 | reward | inside: p116×1 (total 1); OCR/section-text plural (not used for official A1/A2): physiques |
| pierre | 1482 | rice | inside: p2×1 (total 1) |
| pluie | 1506 | rotate | inside: p165×1 (total 1) |
| recevoir | 1604 | silent | inside: p291×1 (total 1) |
| séquence | 1751 | suspect | inside: p41×1 (total 1) |
| silence | 1768 | table | inside: p291×1 (total 1) |
| soleil | 1783 | tell | inside: p165×1 (total 1) |

### Inside-picture survivors under A2 (tight-on-images)

**22** words.

| French | Rank | English | Notes |
| --- | ---: | --- | --- |
| ampleur | 100 | arrest | inside: p95×1 (total 1) |
| automne | 174 | between | inside: p291×1 (total 1) |
| donner | 586 | empty | inside: p291×1 (total 1) |
| échelle | 612 | erase | inside: p17×1 (total 1) |
| élève | 643 | expect | inside: p291×1 (total 1) |
| fossile | 856 | helmet | inside: p116×1 (total 1) |
| hiver | 982 | kingdom | inside: p291×1 (total 1) |
| indice | 1030 | level | inside: p158×1 (total 1) |
| joindre | 1083 | mansion | inside: p244×1 (total 1) |
| libre | 1135 | miss | inside: p37×1 (total 1) |
| manuel | 1199 | noise | inside: p116×1 (total 1) |
| métier | 1241 | only | inside: p244×1 (total 1) |
| monnaie | 1265 | own | inside: p2×1 (total 1); OCR/section-text plural (not used for official A1/A2): monnaies |
| nombreux | 1329 | plastic | inside: p50×1 (total 1); OCR/section-text plural (not used for official A1/A2): nombreuses |
| parole | 1432 | real | inside: p291×1 (total 1) |
| physique | 1478 | reward | inside: p116×1 (total 1); OCR/section-text plural (not used for official A1/A2): physiques |
| pierre | 1482 | rice | inside: p2×1 (total 1) |
| pluie | 1506 | rotate | inside: p165×1 (total 1) |
| recevoir | 1604 | silent | inside: p291×1 (total 1) |
| séquence | 1751 | suspect | inside: p41×1 (total 1) |
| silence | 1768 | table | inside: p291×1 (total 1) |
| soleil | 1783 | tell | inside: p165×1 (total 1) |

### Same-page text / back-cover words still in after plurals (A1 and A2 leave this list unchanged)

**134** words.

| French | Rank | English | Notes |
| --- | ---: | --- | --- |
| acquérir | 34 | aerobic | same-page text / back-cover only |
| actif | 37 | afraid | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): actifs |
| adulte | 51 | alien | same-page text / back-cover only |
| affecter | 56 | alone | same-page text / back-cover only |
| ajuster | 73 | animal | same-page text / back-cover only |
| amateur | 89 | arch | same-page text / back-cover only |
| analyse | 102 | arrow | same-page text / back-cover only |
| angle | 108 | aspect | same-page text / back-cover only |
| animal | 111 | assist | same-page text / back-cover only |
| appuyer | 129 | avoid | same-page text / back-cover only |
| argent | 136 | axis | same-page text / back-cover only |
| article | 148 | bar | same-page text / back-cover only |
| aspect | 149 | barely | same-page text / back-cover only |
| assurer | 156 | beach | same-page text / back-cover only |
| atelier | 160 | become | same-page text / back-cover only |
| atome | 161 | beef | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): atomes |
| avenir | 179 | bind | same-page text / back-cover only |
| bénéfice | 221 | breeze | same-page text / back-cover only |
| bonheur | 261 | calm | same-page text / back-cover only |
| bourse | 272 | capable | same-page text / back-cover only |
| boutique | 274 | captain | same-page text / back-cover only |
| caisson | 313 | check | same-page text / back-cover only |
| capable | 329 | cinnamon | same-page text / back-cover only |
| capter | 333 | civil | same-page text / back-cover only |
| carbone | 336 | clarify | same-page text / back-cover only |
| central | 358 | coach | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): centrales, centraux |
| chaleur | 367 | column | same-page text / back-cover only |
| chapitre | 370 | comfort | same-page text / back-cover only |
| chose | 389 | correct | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): choses |
| classe | 408 | cream | same-page text / back-cover only |
| cycle | 494 | diet | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): cycles |
| décider | 510 | distance | same-page text / back-cover only |
| décrire | 513 | divorce | same-page text / back-cover only |
| désert | 544 | dumb | same-page text / back-cover only |
| désigner | 545 | dune | same-page text / back-cover only |
| dicter | 560 | echo | same-page text / back-cover only |
| diminuer | 567 | egg | same-page text / back-cover only |
| domaine | 581 | embrace | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): domaines |
| durable | 606 | entry | same-page text / back-cover only |
| école | 617 | escape | same-page text / back-cover only |

First 40 shown. The remaining 94 are in the appendix (s1-body).

## Section 2 — slots 15–16 (Olympic year-words)

In-scope raw list: the **10** official Olympic-year ranks whose French word is actually in the captured book. The other official year-words (and optional `vital` / 2021) are already out because every word 1–21 has to be printed in the book.

After plurals only: **7**. After plurals + book-print count > 1: **4**.

Dropped as plurals:

| French | Rank | English | Notes |
| --- | ---: | --- | --- |
| train | 1912 | upon | plural `trains` on p43 (also 3 exact book prints, so it would fail the repeat rule too) |
| vision | 2018 | wire | plural `visions` on p111 (« deux visions politiques opposées »); also 8 exact book prints |
| vitesse | 2022 | witness | plural `vitesses` on p72 and p74 (relativity / speed of light); also 18 exact book prints |

Dropped as section-local repeats (book count > 1):

| French | Rank | English | Notes |
| --- | ---: | --- | --- |
| union | 1948 | vibrant | section-local (book) count 5 > 1 |
| voisin | 2030 | world | section-local (book) count 3 > 1 |
| voyage | 2040 | year | section-local (book) count 3 > 1 |

Survivors:

| French | Rank | English | Notes |
| --- | ---: | --- | --- |
| traction | 1908 | unveil | book count 1 |
| uranium | 1952 | view | book count 1 |
| vétuste | 1998 | whale | book count 1 |
| voter | 2038 | wrong | book count 1 |

Preferred `vision` and `vitesse` fail twice: each has a genuine book plural (`visions` p111, `vitesses` p72 and p74), and each also repeats in exact form (8 and 18). They are listed under plurals above, so they do not reappear in the repeat table. The four survivors — `traction`, `uranium`, `vétuste`, `voter` — have no used author-bio tie in our packs. I would not swap the preferred pair for these four on the strength of a running-text uniqueness rule.

## Section 3 — slot 17 (département / name)

In-scope raw list: the **31** in-book words from the shortlist plus every captured word whose rank is a département number. Words such as `acteur`, `accabler` and `acclamer` are out because they are not in the book.

After plurals only: **26**. After plurals + book-print count > 1: **13**.

Dropped as plurals:

| French | Rank | English | Notes |
| --- | ---: | --- | --- |
| absurde | 16 | acid | plural in book: absurdes (+s) |
| achat | 29 | adjust | plural in book: achats (+s); also image-banned: plural in a picture: Achats (inside p244 left column (×1)) |
| actif | 37 | afraid | plural in book: actives (feminine plural -ives), actifs (+s) |
| adepte | 39 | age | plural in book: adeptes (+s) |
| affaire | 55 | almost | plural in book: affaires (+s) |

Dropped as section-local repeats (book count > 1):

| French | Rank | English | Notes |
| --- | ---: | --- | --- |
| abolir | 5 | above | section-local (book) count 2 > 1 |
| aboutir | 7 | absorb | section-local (book) count 3 > 1 |
| absence | 14 | accuse | section-local (book) count 19 > 1 |
| absolu | 15 | achieve | section-local (book) count 6 > 1 |
| accepter | 23 | actress | section-local (book) count 5 > 1 |
| acheter | 30 | admit | section-local (book) count 12 > 1; also image-banned: image total 2 > 1 |
| acquérir | 34 | aerobic | section-local (book) count 4 > 1 |
| admettre | 44 | air | section-local (book) count 2 > 1 |
| adopter | 46 | aisle | section-local (book) count 3 > 1 |
| adulte | 51 | alien | section-local (book) count 3 > 1 |
| aisance | 71 | angle | section-local (book) count 2 > 1 |
| ajuster | 73 | animal | section-local (book) count 4 > 1 |
| pierre | 1482 | rice | section-local (book) count 4 > 1 |

Survivors:

| French | Rank | English | Notes |
| --- | ---: | --- | --- |
| abdiquer | 3 | able | book count 1 |
| académie | 19 | across | book count 1 |
| accuser | 27 | addict | book count 1 |
| acier | 32 | advance | book count 1 |
| adresse | 49 | alcohol | book count 1 |
| affecter | 56 | alone | book count 1 |
| affiche | 57 | alpha | book count 1 |
| agréable | 65 | amount | book count 1 |
| aider | 67 | analyst | book count 1 |
| aimable | 70 | anger | book count 1 |
| ajouter | 72 | angry | book count 1 |
| alerte | 76 | annual | book count 1 |
| amateur | 89 | arch | book count 1 |

Preferred `accepter` is printed 5 times (including once at the opening of chapter 4) and is dropped by the section-local repeat rule. That is a mechanical result, not a reason to abandon Creuse 23: clue 11 ties word 17 to the author’s name, and a name-clue word can easily be reused.

## Section 4 — slots 18–19 (sommaire)

Raw: **7** exact BIP39 words in the table of contents, eye-read on p2–p3.

After plurals only: **7**. After plurals + sommaire-print count > 1: **5**.

No plural surface of these seven words appears in the sommaire. (`Libertés` is in a heading, but `liberté` is not one of the seven list words.)

Dropped as section-local repeats (sommaire count > 1):

| French | Rank | English | Notes |
| --- | ---: | --- | --- |
| énergie | 670 | father | section-local (sommaire) count 3 > 1; also image-banned: cross-picture (4 pictures); image total 13 > 1 |
| monnaie | 1265 | own | section-local (sommaire) count 3 > 1 |

Survivors (this is exactly the preferred 18–19 pool):

| French | Rank | English | Notes |
| --- | ---: | --- | --- |
| amour | 97 | army | sommaire count 1 |
| bonheur | 261 | calm | sommaire count 1 |
| économie | 618 | essay | sommaire count 1 |
| progrès | 1555 | seat | sommaire count 1 |
| science | 1728 | subject | sommaire count 1 |

## Section 5 — slots 20–21 (tight: ch4 ∪ ch11)

In-scope raw list: **170** unique exact words on the captured pages of chapter 4 (p34–p44) and chapter 11 (p108–p135). Captured: ch4 p34, p37, p39, p41, p43 (6 pages missing); ch11 p108, p111, p113, p116, p118, p120, p123, p125, p128, p130, p133, p135 (14 pages missing). All counts below are lower bounds.

After plurals only: **132**. After plurals + chapter-scope print count > 1: **73**.

Dropped as plurals (surface found in captured ch4 ∪ ch11 text):

| French | Rank | English | Notes |
| --- | ---: | --- | --- |
| achat | 29 | adjust | plural in ch4∪ch11 (captured pages): achats (+s) |
| aveugle | 181 | bird | plural in ch4∪ch11 (captured pages): aveugles (+s) |
| bénéfice | 221 | breeze | plural in ch4∪ch11 (captured pages): bénéfices (+s) |
| central | 358 | coach | plural in ch4∪ch11 (captured pages): centrales (feminine plural -ales), centraux (-al → -aux) |
| chose | 389 | correct | plural in ch4∪ch11 (captured pages): choses (+s) |
| économie | 618 | essay | plural in ch4∪ch11 (captured pages): économies (+s) |
| émotion | 655 | fade | plural in ch4∪ch11 (captured pages): émotions (+s) |
| espèce | 720 | fly | plural in ch4∪ch11 (captured pages): espèces (+s) |
| exemple | 766 | garden | plural in ch4∪ch11 (captured pages): exemples (+s) |
| filière | 824 | group | plural in ch4∪ch11 (captured pages): filières (+s) |
| fossile | 856 | helmet | plural in ch4∪ch11 (captured pages): fossiles (+s) |
| futur | 888 | humble | plural in ch4∪ch11 (captured pages): futurs (+s) |
| humain | 998 | lake | plural in ch4∪ch11 (captured pages): humains (+s) |
| jeton | 1080 | manage | plural in ch4∪ch11 (captured pages): jetons (+s) |
| liquide | 1150 | moral | plural in ch4∪ch11 (captured pages): liquides (+s) |
| machine | 1179 | nation | plural in ch4∪ch11 (captured pages): machines (+s) |
| mesure | 1237 | once | plural in ch4∪ch11 (captured pages): mesures (+s) |
| métal | 1238 | one | plural in ch4∪ch11 (captured pages): métaux (-al → -aux) |
| million | 1249 | orchard | plural in ch4∪ch11 (captured pages): millions (+s) |
| monnaie | 1265 | own | plural in ch4∪ch11 (captured pages): monnaies (+s) |
| nocif | 1324 | pistol | plural in ch4∪ch11 (captured pages): nocives (feminine plural -ives) |
| nouveau | 1336 | plunge | plural in ch4∪ch11 (captured pages): nouveaux (-eau + x) |
| objectif | 1349 | possible | plural in ch4∪ch11 (captured pages): objectifs (+s) |
| physique | 1478 | reward | plural in ch4∪ch11 (captured pages): physiques (+s) |
| propre | 1560 | seed | plural in ch4∪ch11 (captured pages): propres (+s) |
| public | 1568 | sentence | plural in ch4∪ch11 (captured pages): publics (+s) |
| question | 1581 | sheriff | plural in ch4∪ch11 (captured pages): questions (+s) |
| relatif | 1625 | slam | plural in ch4∪ch11 (captured pages): relatifs (+s) |
| réserve | 1645 | snow | plural in ch4∪ch11 (captured pages): réserves (+s) |
| risque | 1670 | spawn | plural in ch4∪ch11 (captured pages): risques (+s) |
| service | 1757 | swear | plural in ch4∪ch11 (captured pages): services (+s) |
| siècle | 1763 | sword | plural in ch4∪ch11 (captured pages): siècles (+s) |
| social | 1778 | taste | plural in ch4∪ch11 (captured pages): sociales (feminine plural -ales) |
| source | 1802 | thrive | plural in ch4∪ch11 (captured pages): sources (+s) |
| système | 1843 | town | plural in ch4∪ch11 (captured pages): systèmes (+s) |
| titre | 1888 | typical | plural in ch4∪ch11 (captured pages): titres (+s) |
| usage | 1955 | violin | plural in ch4∪ch11 (captured pages): usages (+s) |
| vision | 2018 | wire | plural in ch4∪ch11 (captured pages): visions (+s) |

Dropped as section-local repeats (count on captured ch4 ∪ ch11 pages > 1). Full list in the appendix if long:

| French | Rank | English | Notes |
| --- | ---: | --- | --- |
| acheter | 30 | admit | section-local (ch4∪ch11 captured) count 4 > 1; also image-banned: image total 2 > 1 |
| ajuster | 73 | animal | section-local (ch4∪ch11 captured) count 2 > 1 |
| argent | 136 | axis | section-local (ch4∪ch11 captured) count 5 > 1 |
| assurer | 156 | beach | section-local (ch4∪ch11 captured) count 4 > 1 |
| barrage | 210 | boss | section-local (ch4∪ch11 captured) count 2 > 1 |
| cadre | 310 | chase | section-local (ch4∪ch11 captured) count 3 > 1 |
| capter | 333 | civil | section-local (ch4∪ch11 captured) count 2 > 1 |
| carbone | 336 | clarify | section-local (ch4∪ch11 captured) count 2 > 1 |
| chaleur | 367 | column | section-local (ch4∪ch11 captured) count 7 > 1 |
| choisir | 388 | corn | section-local (ch4∪ch11 captured) count 2 > 1 |
| cycle | 494 | diet | section-local (ch4∪ch11 captured) count 2 > 1 |
| décider | 510 | distance | section-local (ch4∪ch11 captured) count 2 > 1 |
| dépenser | 536 | drill | section-local (ch4∪ch11 captured) count 2 > 1 |
| échelle | 612 | erase | section-local (ch4∪ch11 captured) count 3 > 1 |
| énergie | 670 | father | section-local (ch4∪ch11 captured) count 152 > 1; also image-banned: cross-picture (4 pictures); image total 13 > 1 |
| enjeu | 679 | feel | section-local (ch4∪ch11 captured) count 7 > 1 |
| épargne | 698 | fire | section-local (ch4∪ch11 captured) count 2 > 1 |
| esprit | 723 | fog | section-local (ch4∪ch11 captured) count 2 > 1 |
| étude | 749 | frown | section-local (ch4∪ch11 captured) count 3 > 1 |
| financer | 829 | guide | section-local (ch4∪ch11 captured) count 4 > 1 |
| général | 903 | ignore | section-local (ch4∪ch11 captured) count 2 > 1 |
| grand | 937 | insect | section-local (ch4∪ch11 captured) count 2 > 1 |
| groupe | 948 | island | section-local (ch4∪ch11 captured) count 3 > 1 |
| harmonie | 967 | juice | section-local (ch4∪ch11 captured) count 2 > 1 |
| histoire | 981 | kind | section-local (ch4∪ch11 captured) count 5 > 1 |
| ignorer | 1008 | law | section-local (ch4∪ch11 captured) count 3 > 1 |
| langage | 1116 | merge | section-local (ch4∪ch11 captured) count 2 > 1 |
| légal | 1125 | milk | section-local (ch4∪ch11 captured) count 2 > 1 |
| libérer | 1134 | misery | section-local (ch4∪ch11 captured) count 2 > 1 |
| libre | 1135 | miss | section-local (ch4∪ch11 captured) count 6 > 1 |
| limite | 1144 | moment | section-local (ch4∪ch11 captured) count 4 > 1 |
| magique | 1182 | neck | section-local (ch4∪ch11 captured) count 2 > 1 |
| matériel | 1210 | now | section-local (ch4∪ch11 captured) count 3 > 1 |
| matière | 1211 | nuclear | section-local (ch4∪ch11 captured) count 4 > 1 |
| miracle | 1256 | ostrich | section-local (ch4∪ch11 captured) count 2 > 1 |
| mondial | 1263 | oven | section-local (ch4∪ch11 captured) count 3 > 1 |
| motif | 1275 | palm | section-local (ch4∪ch11 captured) count 2 > 1 |
| nature | 1303 | people | section-local (ch4∪ch11 captured) count 3 > 1 |
| négocier | 1312 | physical | section-local (ch4∪ch11 captured) count 2 > 1 |
| niveau | 1322 | pioneer | section-local (ch4∪ch11 captured) count 5 > 1 |
| obtenir | 1354 | powder | section-local (ch4∪ch11 captured) count 2 > 1 |
| oxygène | 1409 | quote | section-local (ch4∪ch11 captured) count 2 > 1 |
| parler | 1431 | ready | section-local (ch4∪ch11 captured) count 3 > 1 |
| période | 1463 | replace | section-local (ch4∪ch11 captured) count 2 > 1 |
| phrase | 1477 | review | section-local (ch4∪ch11 captured) count 2 > 1 |
| pièce | 1481 | ribbon | section-local (ch4∪ch11 captured) count 3 > 1 |
| pouvoir | 1536 | say | section-local (ch4∪ch11 captured) count 10 > 1 |
| pratique | 1538 | scan | section-local (ch4∪ch11 captured) count 2 > 1 |
| problème | 1551 | scrub | section-local (ch4∪ch11 captured) count 2 > 1 |
| régalien | 1618 | sketch | section-local (ch4∪ch11 captured) count 2 > 1 |
| remplir | 1632 | slogan | section-local (ch4∪ch11 captured) count 2 > 1 |
| science | 1728 | subject | section-local (ch4∪ch11 captured) count 3 > 1 |
| stable | 1810 | timber | section-local (ch4∪ch11 captured) count 2 > 1 |
| tangible | 1853 | travel | section-local (ch4∪ch11 captured) count 2 > 1 |
| théorie | 1878 | turkey | section-local (ch4∪ch11 captured) count 2 > 1 |
| travail | 1914 | upset | section-local (ch4∪ch11 captured) count 16 > 1; also image-banned: cross-picture (2 pictures); image total 3 > 1 |
| unique | 1949 | vicious | section-local (ch4∪ch11 captured) count 4 > 1 |
| utile | 1959 | visit | section-local (ch4∪ch11 captured) count 6 > 1 |
| voisin | 2030 | world | section-local (ch4∪ch11 captured) count 2 > 1 |

Survivors (**73**):

| French | Rank | English | Notes |
| --- | ---: | --- | --- |
| absence | 14 | accuse | ch4∪ch11 captured count 1 |
| absolu | 15 | achieve | ch4∪ch11 captured count 1 |
| accepter | 23 | actress | ch4∪ch11 captured count 1 |
| acier | 32 | advance | ch4∪ch11 captured count 1 |
| acquérir | 34 | aerobic | ch4∪ch11 captured count 1 |
| affiche | 57 | alpha | ch4∪ch11 captured count 1 |
| angle | 108 | aspect | ch4∪ch11 captured count 1 |
| appuyer | 129 | avoid | ch4∪ch11 captured count 1 |
| article | 148 | bar | ch4∪ch11 captured count 1 |
| attaque | 164 | behave | ch4∪ch11 captured count 1 |
| baguette | 194 | blouse | ch4∪ch11 captured count 1; image-banned: image total 3 > 1 |
| cercle | 359 | coast | ch4∪ch11 captured count 1 |
| chapitre | 370 | comfort | ch4∪ch11 captured count 1 |
| charbon | 371 | comic | ch4∪ch11 captured count 1 |
| climat | 412 | cricket | ch4∪ch11 captured count 1 |
| confier | 439 | cycle | ch4∪ch11 captured count 1 |
| critère | 475 | deputy | ch4∪ch11 captured count 1 |
| crucial | 479 | design | ch4∪ch11 captured count 1 |
| cuivre | 486 | device | ch4∪ch11 captured count 1 |
| demander | 528 | draft | ch4∪ch11 captured count 1 |
| descente | 543 | duck | ch4∪ch11 captured count 1 |
| dioxyde | 568 | eight | ch4∪ch11 captured count 1 |
| école | 617 | escape | ch4∪ch11 captured count 1 |
| émission | 653 | face | ch4∪ch11 captured count 1 |
| envoyer | 694 | find | ch4∪ch11 captured count 1 |
| érosion | 715 | flock | ch4∪ch11 captured count 1 |
| essence | 726 | follow | ch4∪ch11 captured count 1 |
| éthique | 740 | fragile | ch4∪ch11 captured count 1 |
| éviter | 755 | furnace | ch4∪ch11 captured count 1 |
| exécuter | 765 | garbage | ch4∪ch11 captured count 1 |
| exercer | 767 | garlic | ch4∪ch11 captured count 1 |
| explorer | 775 | general | ch4∪ch11 captured count 1 |
| exprimer | 777 | genre | ch4∪ch11 captured count 1 |
| forcer | 852 | heavy | ch4∪ch11 captured count 1 |
| hélium | 970 | junior | ch4∪ch11 captured count 1 |
| impact | 1018 | left | ch4∪ch11 captured count 1 |
| imposer | 1021 | legend | ch4∪ch11 captured count 1 |
| isoler | 1068 | lyrics | ch4∪ch11 captured count 1 |
| jaune | 1077 | make | ch4∪ch11 captured count 1 |
| labourer | 1105 | meat | ch4∪ch11 captured count 1 |
| logique | 1157 | mountain | ch4∪ch11 captured count 1 |
| lumière | 1173 | myth | ch4∪ch11 captured count 1 |
| manuel | 1199 | noise | ch4∪ch11 captured count 1 |
| médecin | 1220 | observe | ch4∪ch11 captured count 1 |
| milieu | 1248 | orbit | ch4∪ch11 captured count 1 |
| montagne | 1268 | oyster | ch4∪ch11 captured count 1 |
| moteur | 1274 | palace | ch4∪ch11 captured count 1 |
| mystère | 1295 | peace | ch4∪ch11 captured count 1 |
| nombreux | 1329 | plastic | ch4∪ch11 captured count 1 |
| ouvrage | 1406 | quick | ch4∪ch11 captured count 1 |
| papier | 1424 | rapid | ch4∪ch11 captured count 1 |
| parvenir | 1437 | receive | ch4∪ch11 captured count 1 |
| payer | 1445 | region | ch4∪ch11 captured count 1 |
| perte | 1467 | resemble | ch4∪ch11 captured count 1 |
| peuple | 1472 | retire | ch4∪ch11 captured count 1 |
| poésie | 1509 | route | ch4∪ch11 captured count 1 |
| précieux | 1539 | scare | ch4∪ch11 captured count 1 |
| présence | 1544 | science | ch4∪ch11 captured count 1 |
| progrès | 1555 | seat | ch4∪ch11 captured count 1 |
| réflexe | 1614 | situate | ch4∪ch11 captured count 1 |
| rester | 1649 | sock | ch4∪ch11 captured count 1 |
| revanche | 1658 | song | ch4∪ch11 captured count 1 |
| richesse | 1662 | soul | ch4∪ch11 captured count 1 |
| sanction | 1711 | still | ch4∪ch11 captured count 1 |
| séquence | 1751 | suspect | ch4∪ch11 captured count 1 |
| sortir | 1794 | then | ch4∪ch11 captured count 1 |
| tissu | 1886 | two | ch4∪ch11 captured count 1 |
| trésor | 1917 | usage | ch4∪ch11 captured count 1 |
| univers | 1951 | video | ch4∪ch11 captured count 1 |
| usure | 1958 | visa | ch4∪ch11 captured count 1 |
| vidéo | 2005 | whisper | ch4∪ch11 captured count 1 |
| voter | 2038 | wrong | ch4∪ch11 captured count 1 |
| vouloir | 2039 | yard | ch4∪ch11 captured count 1 |

Preferred `énergie` and `physique` both repeat inside the tight chapter scope (`énergie` throughout chapter 4 and in the p116 table; `physique` on p34 and again in chapter 4 / chapter 11, including once inside the p116 picture). Under a chapter-wide uniqueness rule they die. Clue 13 points at the *start* of a central chapter, which is why the current lock is the first two BIP39 words on p34, not “the two words that appear only once in the chapter.”

## Notes that did not change official A1/A2

1. **Credits as captions (S1).** If the three `Source :` / `Source:` credits are taken out of the pictures, `source` is printed inside a picture only once (p116 header). It would then survive A1 and A2. This file keeps the main by-eye reading, so `source` is out under both A1 and A2 (four pictures, four prints).
2. **Whole-wrap couverture.** If the back-cover blurb is treated as part of the 8th image, `monnaie` and `pierre` are each printed twice (front + back) and would fall under A2, and `public` (×2, text only) would also be a repeat. The visual audit treats that blurb as running text, so official A1/A2 keep monnaie and pierre.
3. **OCR plurals on picture pages or the back cover** that are *not* inside a picture, and so did not officially drop a §1 word:

    - `actif` (#37 → `afraid`), in §1 raw list: actifs (+s)
    - `atome` (#161 → `beef`), in §1 raw list: atomes (+s)
    - `central` (#358 → `coach`), in §1 raw list: centrales (feminine plural -ales), centraux (-al → -aux)
    - `chose` (#389 → `correct`), in §1 raw list: choses (+s)
    - `cycle` (#494 → `diet`), in §1 raw list: cycles (+s)
    - `domaine` (#581 → `embrace`), in §1 raw list: domaines (+s)
    - `émission` (#653 → `face`), in §1 raw list: émissions (+s)
    - `énergie` (#670 → `father`), in §1 raw list: énergies (+s)
    - `espèce` (#720 → `fly`), in §1 raw list: espèces (+s)
    - `exemple` (#766 → `garden`), in §1 raw list: exemples (+s)
    - `futur` (#888 → `humble`), in §1 raw list: futurs (+s)
    - `grand` (#937 → `insect`), in §1 raw list: grands (+s)
    - `groupe` (#948 → `island`), in §1 raw list: groupes (+s)
    - `horizon` (#990 → `knife`), in §1 raw list: horizons (+s)
    - `humain` (#998 → `lake`), in §1 raw list: humains (+s)
    - `méconnu` (#1218 → `oblige`), lemma not in the 166: méconnus (+s)
    - `monnaie` (#1265 → `own`), in §1 raw list: monnaies (+s)
    - `nombreux` (#1329 → `plastic`), in §1 raw list: nombreuses (feminine plural -euses)
    - `physique` (#1478 → `reward`), in §1 raw list: physiques (+s)
    - `propre` (#1560 → `seed`), in §1 raw list: propres (+s)
    - `richesse` (#1662 → `soul`), in §1 raw list: richesses (+s)
    - `service` (#1757 → `swear`), in §1 raw list: services (+s)
    - `siècle` (#1763 → `sword`), in §1 raw list: siècles (+s)
    - `simple` (#1770 → `tag`), in §1 raw list: simples (+s)
    - `social` (#1778 → `taste`), lemma not in the 166: sociaux (-al → -aux)
    - `symbole` (#1839 → `total`), in §1 raw list: symboles (+s)
    - `système` (#1843 → `town`), in §1 raw list: systèmes (+s)
    - `vitesse` (#2022 → `witness`), in §1 raw list: vitesses (+s)

## Appendix — full lists longer than 80 words

### Same-page text / back-cover words still in after plurals (A1 and A2 leave this list unchanged) (`s1-body`)

| French | Rank | English | Notes |
| --- | ---: | --- | --- |
| acquérir | 34 | aerobic | same-page text / back-cover only |
| actif | 37 | afraid | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): actifs |
| adulte | 51 | alien | same-page text / back-cover only |
| affecter | 56 | alone | same-page text / back-cover only |
| ajuster | 73 | animal | same-page text / back-cover only |
| amateur | 89 | arch | same-page text / back-cover only |
| analyse | 102 | arrow | same-page text / back-cover only |
| angle | 108 | aspect | same-page text / back-cover only |
| animal | 111 | assist | same-page text / back-cover only |
| appuyer | 129 | avoid | same-page text / back-cover only |
| argent | 136 | axis | same-page text / back-cover only |
| article | 148 | bar | same-page text / back-cover only |
| aspect | 149 | barely | same-page text / back-cover only |
| assurer | 156 | beach | same-page text / back-cover only |
| atelier | 160 | become | same-page text / back-cover only |
| atome | 161 | beef | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): atomes |
| avenir | 179 | bind | same-page text / back-cover only |
| bénéfice | 221 | breeze | same-page text / back-cover only |
| bonheur | 261 | calm | same-page text / back-cover only |
| bourse | 272 | capable | same-page text / back-cover only |
| boutique | 274 | captain | same-page text / back-cover only |
| caisson | 313 | check | same-page text / back-cover only |
| capable | 329 | cinnamon | same-page text / back-cover only |
| capter | 333 | civil | same-page text / back-cover only |
| carbone | 336 | clarify | same-page text / back-cover only |
| central | 358 | coach | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): centrales, centraux |
| chaleur | 367 | column | same-page text / back-cover only |
| chapitre | 370 | comfort | same-page text / back-cover only |
| chose | 389 | correct | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): choses |
| classe | 408 | cream | same-page text / back-cover only |
| cycle | 494 | diet | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): cycles |
| décider | 510 | distance | same-page text / back-cover only |
| décrire | 513 | divorce | same-page text / back-cover only |
| désert | 544 | dumb | same-page text / back-cover only |
| désigner | 545 | dune | same-page text / back-cover only |
| dicter | 560 | echo | same-page text / back-cover only |
| diminuer | 567 | egg | same-page text / back-cover only |
| domaine | 581 | embrace | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): domaines |
| durable | 606 | entry | same-page text / back-cover only |
| école | 617 | escape | same-page text / back-cover only |
| économie | 618 | essay | same-page text / back-cover only |
| éléphant | 642 | expand | same-page text / back-cover only |
| émission | 653 | face | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): émissions |
| enfance | 671 | fatigue | same-page text / back-cover only |
| enseigne | 685 | few | same-page text / back-cover only |
| équipe | 713 | flip | same-page text / back-cover only |
| espèce | 720 | fly | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): espèces |
| esprit | 723 | fog | same-page text / back-cover only |
| essence | 726 | follow | same-page text / back-cover only |
| étanche | 734 | forum | same-page text / back-cover only |
| évidence | 754 | funny | same-page text / back-cover only |
| exact | 758 | gadget | same-page text / back-cover only |
| exemple | 766 | garden | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): exemples |
| explorer | 775 | general | same-page text / back-cover only |
| flèche | 840 | happy | same-page text / back-cover only |
| froid | 877 | horn | same-page text / back-cover only |
| futur | 888 | humble | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): futurs |
| géant | 899 | icon | same-page text / back-cover only |
| général | 903 | ignore | same-page text / back-cover only |
| grand | 937 | insect | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): grands |
| groupe | 948 | island | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): groupes |
| hasard | 969 | jungle | same-page text / back-cover only |
| hélium | 970 | junior | same-page text / back-cover only |
| horizon | 990 | knife | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): horizons |
| humain | 998 | lake | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): humains |
| image | 1012 | lazy | same-page text / back-cover only |
| laisser | 1110 | melt | same-page text / back-cover only |
| langage | 1116 | merge | same-page text / back-cover only |
| limite | 1144 | moment | same-page text / back-cover only |
| logique | 1157 | mountain | same-page text / back-cover only |
| lointain | 1158 | mouse | same-page text / back-cover only |
| lumière | 1173 | myth | same-page text / back-cover only |
| magasin | 1180 | nature | same-page text / back-cover only |
| magique | 1182 | neck | same-page text / back-cover only |
| maintien | 1185 | neglect | same-page text / back-cover only |
| matière | 1211 | nuclear | same-page text / back-cover only |
| médecin | 1220 | observe | same-page text / back-cover only |
| meilleur | 1223 | occur | same-page text / back-cover only |
| mémoire | 1227 | off | same-page text / back-cover only |
| milieu | 1248 | orbit | same-page text / back-cover only |
| miracle | 1256 | ostrich | same-page text / back-cover only |
| montagne | 1268 | oyster | same-page text / back-cover only |
| motif | 1275 | palm | same-page text / back-cover only |
| mutuel | 1292 | pause | same-page text / back-cover only |
| mystère | 1295 | peace | same-page text / back-cover only |
| nature | 1303 | people | same-page text / back-cover only |
| niveau | 1322 | pioneer | same-page text / back-cover only |
| nouveau | 1336 | plunge | same-page text / back-cover only |
| observer | 1352 | pottery | same-page text / back-cover only |
| océan | 1358 | predict | same-page text / back-cover only |
| opérer | 1381 | prosper | same-page text / back-cover only |
| optique | 1386 | pudding | same-page text / back-cover only |
| ouvrage | 1406 | quick | same-page text / back-cover only |
| parler | 1431 | ready | same-page text / back-cover only |
| payer | 1445 | region | same-page text / back-cover only |
| petit | 1470 | response | same-page text / back-cover only |
| posséder | 1526 | salt | same-page text / back-cover only |
| pratique | 1538 | scan | same-page text / back-cover only |
| prédire | 1540 | scatter | same-page text / back-cover only |
| prénom | 1543 | school | same-page text / back-cover only |
| primitif | 1547 | scout | same-page text / back-cover only |
| progrès | 1555 | seat | same-page text / back-cover only |
| propre | 1560 | seed | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): propres |
| public | 1568 | sentence | same-page text / back-cover only |
| puiser | 1570 | service | same-page text / back-cover only |
| réaliser | 1602 | sight | same-page text / back-cover only |
| rentrer | 1638 | smile | same-page text / back-cover only |
| réserve | 1645 | snow | same-page text / back-cover only |
| rester | 1649 | sock | same-page text / back-cover only |
| richesse | 1662 | soul | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): richesses |
| risque | 1670 | spawn | same-page text / back-cover only |
| rivière | 1673 | speed | same-page text / back-cover only |
| science | 1728 | subject | same-page text / back-cover only |
| semaine | 1743 | supply | same-page text / back-cover only |
| service | 1757 | swear | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): services |
| siècle | 1763 | sword | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): siècles |
| simple | 1770 | tag | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): simples |
| situer | 1776 | target | same-page text / back-cover only |
| stable | 1810 | timber | same-page text / back-cover only |
| succès | 1823 | toilet | same-page text / back-cover only |
| symbole | 1839 | total | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): symboles |
| système | 1843 | town | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): systèmes |
| tangible | 1853 | travel | same-page text / back-cover only |
| temporel | 1866 | truck | same-page text / back-cover only |
| théorie | 1878 | turkey | same-page text / back-cover only |
| trésor | 1917 | usage | same-page text / back-cover only |
| unique | 1949 | vicious | same-page text / back-cover only |
| univers | 1951 | video | same-page text / back-cover only |
| usage | 1955 | violin | same-page text / back-cover only |
| utile | 1959 | visit | same-page text / back-cover only |
| vertu | 1995 | welcome | same-page text / back-cover only |
| vision | 2018 | wire | same-page text / back-cover only |
| vitesse | 2022 | witness | same-page text / back-cover only; OCR/section-text plural (not used for official A1/A2): vitesses |
| voyage | 2040 | year | same-page text / back-cover only |

## Sources

- Candidate lists: `bip39_book_sections_2026-11-23.md` / `.tsv`
- Picture prints and picture plurals: `visual_audit_clue10_2026-11-20.md` (by eye, 20 Nov 2026)
- Exact book counts: `book_bip39_558_locations_2026-11-19.tsv`
- Official French/English BIP39 lists: `audit/conv/fr_official.txt`, `en.txt`
- Section-source plural scan: Everand page text under `everand/text/` plus `backcover.txt`, using the same noun/adjective plural morphology as `inflected_scan.py` (no verb conjugations, no feminine singulars)
- Filter definitions: `STATE_NOW.md`, `tight_12_sets_2026-11-19.md`, `trinity_filter_run.md`

Companion table: `bip39_book_sections_filtered_2026-11-23.tsv`.

