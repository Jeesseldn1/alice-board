# Evidence: words 18–19 (sommaire)

Added 5 Dec 2026 ~18:45 SGT (Asia/Singapore). Audit only: no solver, no derivation, no phrase. `clues/SETTLED.md` wins. Part of [words_15_24_audit.md](words_15_24_audit.md).

**Current held 13–24 (SETTLED, 6 Dec 2026):** 13–14 = 30 ordered pairs; 15–16 = vision/vitesse both orders (2); 17 = {accepter, abdiquer, adopter} (3); 18–19 = full sommaire 7 → 42 ordered pairs; 20–21 = 24 within-chapter ordered pairs; 22–24 = open always win (1). Raw product **×181,440**; after standing no-repeat prune **×103,680**. Always/open swap still untested.

> **User decision 6 Dec 2026 (02:39 SGT):** 18–19 pool raised to the full sommaire 7 (amour, bonheur, économie, progrès, science, énergie, monnaie) → **42** ordered pairs (current). Interim frame that day was ×336 (historical).

**Earlier held candidate set (historical, pre-6 Dec ×160 state — not current):** any ordered pair from `{amour, bonheur, économie, progrès, science}` → **20** orientations. That was the « sommaire 5 » piece of the held ×160 expansion (`pick amour bonheur economie progres science` = P(5,2) = 20).

## Exact clues

**Clue 4** (@e_ducat, 6 Sep 2024, https://x.com/e_ducat/status/1831964801645568417):

> 2 dans le sommaire.

English gloss: “2 in the table of contents.”

**Clue 12** (@e_ducat, 25 Dec 2024, https://x.com/e_ducat/status/1871841169136918709):

> Les 18e et 19e mots sont dans le sommaire.

English gloss: “The 18th and 19th words are in the table of contents.” Restates clue 4 with positions named. No conflict between the two clues.

## How the held expansion is generated

- Full inventory of exact French BIP39 words that appear as **chapter / part titles in the sommaire** (Everand p2–p3; also `images_text/sommaire.txt`): **énergie, économie, monnaie, progrès, amour, bonheur, science** (7 words). Re-checked 5 Dec 2026 against `french.txt` and `book_bip39_exact_558.tsv`. Other TOC titles (bitcoin, inflation, entropie, information, religion, confiance, …) are **not** French BIP39 words.
- Team trim to 5 (interpretive; **historical ×160 only**, superseded 6 Dec): drop énergie and monnaie → leftover **5** → `pick` 2 of 5 = **20** ordered pairs. Current held keeps all 7 → **42**.
- Order inside the sommaire is **not** required by the clue; the held frame tries every orientation.
- Ranks (1-based French): amour 97, bonheur 261, économie 618, progrès 1555, science 1728. All **yes** in the 558 list (body text; none of these five is a picture word).

## Evidence for

- Slot location is explicit twice (clue 4 then clue 12).
- The 7-word inventory is exhaustive for chapter-title BIP39 words in the Everand sommaire (p2: Partie I–II titles; p3: 17 Amour … 23 Science, plus earlier économie / monnaie / progrès / énergie).
- Hunters report the sommaire did not change between editions (`locked_words_audit_2026-11-19.md`). User 6 Dec 2026: same as first print (ruling; no print photo).
- Q1-wide templates already used the full 7 (`pick energie economie monnaie progres amour bonheur science` = 42 pairs). The historical held ×160 used the trimmed 5; **current held 18–19 is the full 42**.

## Concrete weaknesses

- **Which pair is unknown.** The clue only says « 2 dans le sommaire ». Confidence in the pool is high; confidence in any single pair is low.
- **No-repeat trim to 5 is a team choice**, not in the clue. If 13–14 or 20–21 are not énergie/monnaie, the pool should stay at 7 (42 pairs). If the author allows the same French word twice in the phrase, énergie and monnaie stay.
- **Part / section titles vs chapter titles.** « Partie I : Qu'est-ce que l'énergie ? » and « Partie II : Économie et monnaie » put énergie / économie / monnaie in the sommaire; counting only numbered chapter titles would still leave those three plus progrès, amour, bonheur, science.
- **2024-print sommaire:** **closed by user ruling 6 Dec 2026 12:07 SGT** (« our sommaire is the same as the first print »). No May 2024 print sommaire photo is on file (only Everand p002–p003 and Kindle/Amazon `sample_pages/p002.jpg`). Not confirmed by a print photo.

## Real alternatives (verified BIP39 + 558)

| Set | Size | In French BIP39? | In 558? | Notes |
|---|---|---|---|---|
| Held 5: amour, bonheur, économie, progrès, science | 20 ordered pairs | yes | yes | current held |
| Full 7: held 5 + énergie + monnaie | 42 ordered pairs | yes | yes | Q1-wide; restores words dropped only by no-repeat |
| Fixed sommaire reading order (two consecutive BIP39 titles) | small | yes | yes | author silent on order; not used in held |
| Same word twice (e.g. amour amour) | +7 | yes | yes | usually out; clue never bans it |

Do **not** invent non-BIP39 TOC titles as candidates.

## Confidence

**Medium** for the 5-or-7 pool; **weak** for any one pair. The slot is explicit; the pair is not. The trim to 5 is the main soft step.

## Single check that would most raise confidence

~~A photo of the May 2024 print sommaire~~ — **no longer required.** Closed by user ruling 6 Dec 2026 (no print photo on file; user states the sommaire matches the first print).

## Cross-refs

- Expansion math: [words_15_24_audit.md](words_15_24_audit.md)
- Risks: [../risks/CURRENT_RISKS.md](../risks/CURRENT_RISKS.md) R1 (18–19 = largest combinatorial piece inside 15–21)
- Prior ledger: `ledger_13_24_2026-11-20.md` §18–19 (working box)
