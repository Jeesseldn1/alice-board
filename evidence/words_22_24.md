# Evidence: words 22–24 (English slogan)

Added 5 Dec 2026 ~18:45 SGT (Asia/Singapore). Audit only: no solver, no derivation, no phrase. `clues/SETTLED.md` wins. Part of [words_15_24_audit.md](words_15_24_audit.md).

**Current held 13–24 (SETTLED, 6 Dec 2026):** 13–14 = 30 ordered pairs; 15–16 = vision/vitesse both orders (2); 17 = {accepter, abdiquer, adopter} (3); 18–19 = full sommaire 7 → 42 ordered pairs; 20–21 = 24 within-chapter ordered pairs; 22–24 = open always win (1). Raw product **×181,440**; after standing no-repeat prune **×103,680**. Always/open swap still untested.

**Held value:** **open always win** (English BIP39 words, used as written). The always/open order swap has **never** been run (SETTLED).

## Exact clues

**Clue 6** (@e_ducat, 20 Sep 2024, https://x.com/e_ducat/status/1837012513575055390):

> Une traduction en anglais est en cours.

English gloss: “An English translation is in progress.” Soft on its own; later refined by clue 8.

**Clue 7** (@e_ducat, 26 Sep 2024, https://x.com/e_ducat/status/1839281849475973429):

> A la fin, les réseaux décentralisés s'imposent toujours.

English gloss: “In the end, decentralised networks always prevail.” Places the ending at the last words; French paraphrase of the slogan reading.

**Clue 8** (@e_ducat, 28 Nov 2024, https://x.com/e_ducat/status/1862081394848989485):

> Indice 8/14: tous les mots se trouvent sur la liste normalisée [bip-0039]. Les 21 premiers mots à trouver (dans le livre) sont en français et les 3 derniers en anglais. Remplacer ensuite chacun des 21 mots français par celui du même rang dans la liste english.txt

English gloss: all words are on the normalised BIP39 lists; the first 21 (found in the book) are French; the last 3 are English; then replace each of the 21 French words by the English word at the same rank. **Rank mapping applies only to the 21 French words.** The last three are already English and are used as written.

**Clue 14** (@e_ducat, 25 Dec 2024, https://x.com/e_ducat/status/1871842977611665462):

> les mots en 22e, 23e et 24e position forment un slogan utilisé en 2024 par une marque connue dans le monde entier, inspiré par un titre du groupe Tomorrow x Together.

English gloss: “the words in 22nd, 23rd and 24th position form a slogan used in 2024 by a brand known worldwide, inspired by a title of the group Tomorrow x Together.”

**Root post** (15 Aug 2024): « 24 mots (BIP39, no checksum) dont 21 sont cachés dans ce livre » — the three English words are the ones **not** among the 21 hidden in the book.

**Clue 9** (context only): temporary 24th checksum words `{alien, detect, flip, gas, organ, peasant, staff, trigger}`; the real 24th is **not** among them. Consistent with **win**.

## What the files say about English vs French

| Word | In English BIP39? | 1-based EN rank | In French BIP39? | In the 558 book list? |
|---|---|---|---|---|
| open | **yes** | 1242 | **no** | no (English slot) |
| always | **yes** | 61 | **no** | no |
| win | **yes** | 2011 | **no** | no |
| wins | **no** | — | — | — |

French near-equivalents: gagner and victoire are French BIP39; ouvrir / toujours are **not**. A French-language slogan cannot be built from the French list, which agrees with clue 8.

## How the held expansion is generated

- Identify Samsung Galaxy anthem **« Open Always Wins »** (Jul 2024, with TOMORROW X TOGETHER; Galaxy Unpacked Paris). Sources recorded in `research_22_23.md` (Samsung Global Newsroom 17 Jul 2024 and press mirrors).
- « wins » ∉ English BIP39 → singularise to **win**.
- Order = slogan order: open, always, win.
- Templates write `22: en:open`, `23: en:always`, `24: win` (English indexes). Factor ×1 in the current held frame (raw ×181,440 / no-repeat ×103,680). The always/open ×2 swap is still **untested**.

## Evidence for

- Clue 14 names positions 22–24 and points at a 2024 world-brand × TXT slogan; Samsung’s anthem matches.
- Clue 8 says the last three are English and are not rank-mapped.
- Clue 7 is a French paraphrase published before clue 14.
- Root post: only 21 words are in the book → 22–24 are outside by design.
- Clue 9’s “real 24th not among the eight” fits win.
- Hunters lock this ending almost universally (`research_22_23.md`, `locked_words_audit_2026-11-19.md`).

## Concrete weaknesses

- **« wins » → « win »** is a necessary list fix, not written by the author.
- Clue 14 says the slogan was « inspiré par un titre » of TXT; in public reports the song was named after Samsung’s slogan (direction reversed). Loose wording, not a second slogan.
- **always / open order swap never run** (SETTLED). No source uses that order; it only covers an author typo.
- Author’s 2015 hunt had transcription errors (precedent for author error in principle); no concrete evidence that error sits in 22–24.
- Absence of another fitting slogan is not proof none exists; the search in `research_22_23.md` was not an exhaustive TXT-title review (file marks that unverified).

## Real alternatives

| Reading | Fits clues? | Notes |
|---|---|---|
| open always win (held) | yes | strongest |
| always open win | slogan order broken | ×2 hedge only; never run |
| Rank-map the English words (meuble / agencer / …) | **contradicts clue 8** | do not use |
| French ending (gagner / victoire / …) | **contradicts clue 8** | do not use |
| Different 2024 brand × TXT slogan | none found that is 3 English BIP39 words | unverified exhaustive |

## Confidence

**Strong.** Strongest block in 15–24. Slot, language, and slogan identification all have direct clue support. Remaining soft points are the wins→win singular and the untested order swap.

## Single check that would most raise confidence

Run the cheap ×2 always/open swap once on a 1–21 template the user trusts (still needs user go). Separately: any primary Samsung / TXT citation beyond the Newsroom link already filed.

## Cross-refs

- `research_22_23.md` (working box); SETTLED “always/open swap has never been run”
- [../risks/CURRENT_RISKS.md](../risks/CURRENT_RISKS.md) R1
