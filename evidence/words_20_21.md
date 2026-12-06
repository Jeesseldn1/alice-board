# Evidence: words 20–21 (chapter opening)

Added 5 Dec 2026 ~18:45 SGT (Asia/Singapore). Audit only: no solver, no derivation, no phrase. `clues/SETTLED.md` wins. Part of [words_15_24_audit.md](words_15_24_audit.md).

**Current held 13–24 (SETTLED, 6 Dec 2026):** 13–14 = 30 ordered pairs; 15–16 = vision/vitesse both orders (2); 17 = {accepter, abdiquer, adopter} (3); 18–19 = full sommaire 7 → 42 ordered pairs; 20–21 = 24 within-chapter ordered pairs; 22–24 = open always win (1). Raw product **×181,440**; after standing no-repeat prune **×103,680**. Always/open swap still untested.

> **Accepted 6 Dec 2026 (03:23 SGT, user):** held 20–21 is **24 ordered pairs**, every ordered pair of two different words from the first four BIP39 words of the ch4 opening (p34: énergie, physique, source, relatif) or of the ch11 opening (p108: monnaie, pièce, métal, mesure). No cross-chapter pairs (clue 13: « au début d'un chapitre »). Interim 13–24 frame that morning **×4032** (historical; current raw ×60,480 / no-repeat ×34,560 after 13–14 = 30). Replaces the 8-pair set of 03:04.
>
> | # | 20 | 21 | Source |
> |---|---|---|---|
> | 1 | énergie | physique | ch4 p34 |
> | 2 | énergie | source | ch4 p34 |
> | 3 | énergie | relatif | ch4 p34 |
> | 4 | physique | énergie | ch4 p34 |
> | 5 | physique | source | ch4 p34 |
> | 6 | physique | relatif | ch4 p34 |
> | 7 | source | énergie | ch4 p34 |
> | 8 | source | physique | ch4 p34 |
> | 9 | source | relatif | ch4 p34 |
> | 10 | relatif | énergie | ch4 p34 |
> | 11 | relatif | physique | ch4 p34 |
> | 12 | relatif | source | ch4 p34 |
> | 13 | monnaie | pièce | ch11 p108 |
> | 14 | monnaie | métal | ch11 p108 |
> | 15 | monnaie | mesure | ch11 p108 |
> | 16 | pièce | monnaie | ch11 p108 |
> | 17 | pièce | métal | ch11 p108 |
> | 18 | pièce | mesure | ch11 p108 |
> | 19 | métal | monnaie | ch11 p108 |
> | 20 | métal | pièce | ch11 p108 |
> | 21 | métal | mesure | ch11 p108 |
> | 22 | mesure | monnaie | ch11 p108 |
> | 23 | mesure | pièce | ch11 p108 |
> | 24 | mesure | métal | ch11 p108 |



**Print photos of p34/p108 (6 Dec 2026 12:07 SGT):** optional only. The 24-pair held set is locked from the Everand openings; a May 2024 print photo would only catch a print-vs-ebook wording difference in the chapter openings. Not required to keep the held set.
> **Accepted 6 Dec 2026 (03:04 SGT, user) (historical):** held 20–21 was briefly the 8 ordered pairs énergie/physique, physique/énergie, physique/source, source/physique, monnaie/pièce, pièce/monnaie, pièce/métal, métal/pièce. Interim frame ×1344. Text below describes the still-earlier single-pair hold.

**Earlier held value (historical, pre-6 Dec ×160 state — not current):** **énergie / physique** (both orders in the ×160 via `perm energie physique` → ×2). Locked to the opening of chapter 4 « Énergie ». Soft lock: circular with reserving physique out of the pictures (SETTLED).

## Exact clues

**Clue 5** (@e_ducat, 12 Sep 2024, https://x.com/e_ducat/status/1834167203626660292):

> 2 dans un chapitre qui traite d'un thème central du livre.

English gloss: “2 in a chapter that deals with a central theme of the book.”

**Clue 13** (@e_ducat, 25 Dec 2024, https://x.com/e_ducat/status/1871841552265543813):

> Les 20e et 21e mots apparaissent au début d’un chapitre qui traite d’un thème central du livre.

English gloss: “The 20th and 21st words appear at the beginning of a chapter that deals with a central theme of the book.” Narrows clue 5 with « au début »; names positions 20–21. No conflict, only a tighter reading.

## How the held expansion is generated

- Interpret « thème central » as chapter **4. Énergie** (book title theme) rather than chapter **11. Monnaie** (subtitle theme).
- Interpret « au début » as the first paragraph of that chapter.
- Take the first two **distinct** exact French BIP39 words in reading order.

Everand p34 (`everand/text/p034.txt`), opening after the heading « 4. Énergie »:

> Pourquoi écrire sur l'énergie ? C'est à la fois une abstraction et une réalité **physique** universelle …

First two distinct list words: **énergie** (rank 670), **physique** (rank 1478). Both are in the 558 list (énergie also in pictures; physique once inside p116).

Historical held ×160 included `perm energie physique` → 2 orders (not current; current = 24 pairs). Some older templates fixed the appearance order only.

## Evidence for

- Slot and « au début d'un chapitre … thème central » are explicit (clues 5 and 13).
- Chapter 4 is titled Énergie; the book title leads with énergie.
- Observation of the Everand opening is reproducible (p34).
- w2021 (3 Dec, user Termux) cleared other pairs over `{énergie, physique, source, travail, chaleur}` under the held 1–19 + 22–24 frame (1,600 phrases, gated 0). That clears those pairs **on the classic 1–12 prefix only**.

## Concrete weaknesses

- **« Au début » is vague:** first sentence, first paragraph, first page, or chapter title alone. Not defined.
- **Which chapter:** article « un », not « le ». Chapter 11 Monnaie is equally “a” central theme (subtitle of the book). First BIP39 words there (p108): **monnaie, pièce, métal, mesure, …** → main alternates monnaie/pièce and pièce/métal (hypothesis #49; tested inside Q1 with 0 hits on the Fork A 1–12 pool, not on every 1–12).
- **Circularity with the picture filter (SETTLED / ledger):** énergie fails a cross-picture repeat ban on its own (cover + p17 + p37×6 + p116×5). **physique** is printed **once** on p116 and would survive a pure Trinity filter; it is reserved out of 1–12 **because** it is held for 20–21. That reservation is what makes the classic loose-12 reach exactly 12 without physique. Bidirectional circularity is real.
- **Edition risk (optional check):** hunters report chapter-opening text changed between the May 2024 print and later ebooks (`clue_split_analysis.md`). Everand p34 / p108 may not match the launch print. A print photo would only catch that wording difference; **not required** now that the 24-pair set is locked (user 6 Dec 2026).
- Ch4 opening also contains **source** and **relatif** later in the first screen; a looser “first page” reading expands the pair set.

## Real alternatives (verified BIP39 + 558)

| Pair | Source | In BIP39? | In 558? | Notes |
|---|---|---|---|---|
| énergie / physique (held) | ch4 first two | yes | yes | circular with pictures |
| physique / source | ch4 early words | yes | yes | cleared under held 1–12 by w2021 (gated) |
| monnaie / pièce | ch11 first two | yes | yes | H49; Q1 0 on Fork A prefixes |
| pièce / métal | ch11 after dropping repeated monnaie | yes | yes | H49; Q1 0 on Fork A prefixes |
| mesure / … | ch11 “mesure des valeurs” | yes | yes | early in ch11; not a preferred lock |

Whole-chapter pools (clue 5 without « au début ») are much larger and were searched by other hunters without hits; not re-opened here.

## Confidence

**Medium.** The slot is explicit; the exact pair depends on chapter choice, how long « au début » is, and the physique reservation. Stronger than 18–19’s unknown pair only because the reading produces a unique ordered pair once those choices are fixed — and those choices are the soft part.

## Single check that would most raise confidence

~~Side-by-side May 2024 print vs Everand p34 / p108~~ — **optional only** (print-vs-ebook wording). Not required for the locked 24-pair set.

## Cross-refs

- Circularity: SETTLED held frame; `ledger_13_24_2026-11-20.md` §20–21; [../risks/CURRENT_RISKS.md](../risks/CURRENT_RISKS.md) R1
- H49: [../hypotheses/H49.md](../hypotheses/H49.md)
