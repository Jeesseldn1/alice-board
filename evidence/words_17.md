# Evidence: word 17 (linked to the author's name)

Added 5 Dec 2026 SGT. `clues/SETTLED.md` still wins. Held set (6 Dec 2026 12:07 SGT, t1007u): **{accepter, abdiquer, adopter}** (×3). Lead/default: **accepter**. **Current held 13–24 (SETTLED, 6 Dec 2026):** 13–14 = 30 ordered pairs; 15–16 = vision/vitesse both orders (2); 17 = {accepter, abdiquer, adopter} (3); 18–19 = full sommaire 7 → 42 ordered pairs; 20–21 = 24 within-chapter ordered pairs; 22–24 = open always win (1). Raw product **×181,440**; after standing no-repeat prune **×103,680**. Always/open swap still untested.

Former single lock was accepter only.

- Clue 3: « Département d'origine. »
- Clue 11: « Le 17e mot est en lien avec le nom de l'auteur. »

## Primary reading (current lock)

- Département d'origine of the Noizat surname = **Creuse (23)**.
- French BIP39 1-based rank 23 = **accepter**.
- accepter is in the book's 558 exact-form words (5 occurrences in the Everand text).
- Confidence: high (about 75–80 %). Still an inference, because clue 11 says « nom », not explicitly « département ».

## Alternative name / département links worth carrying

| Département / link | Number | Rank | Word | In 558? | Notes |
|---|---|---|---|---|---|
| Creuse (primary) | 23 | 23 | accepter | yes | strongest |
| Allier | 03 | 3 | abdiquer | yes | third-strongest concentration |
| Indre | 36 | 36 | acteur | **no** (book has only the plural « acteurs ») | second-strongest |
| adopter | - | 46 | adopter | yes | weaker name-play |
| creuser | - | 470 | creuser | **no** (not printed in the book) | direct Creuse verb |

Ranks checked against the official French BIP39 list. "In 558?" checked against `book_bip39_exact_558.tsv` and the Everand page text. The surname-concentration order (Creuse, then Indre, then Allier) is as supplied by the user, not re-verified here.

Do not include pierre (already used for 13–14).

## Tests already run (from SETTLED / runs.csv)

- accepter: held in the main frame.
- pierre / abdiquer: 0, but only on old 1–12 prefixes.
- adopter: Q5, 14.6k, 0 hits (4 Dec 2026).

## Recommendation / status

User expanded the held set to {accepter, abdiquer, adopter} on 6 Dec 2026. accepter remains the lead. acteur stays out (plural only in book). pierre stays out of 17 (held 13–14 under no-repeat).


## Cross-refs (5 Dec 2026 audit)

See [words_15_24_audit.md](words_15_24_audit.md). Concrete weakness restated: clue 3 (« Département d'origine ») and clue 11 (« en lien avec le nom de l'auteur ») are the only batch-1/batch-2 pair that change the *subject* of a slot rather than only naming its position (`clue_split_analysis.md`). accepter is the combined reading (département of the surname → rank 23). It is not forced by either clue alone. pierre remains the literal-name alternative; it collides with held 13–14 only under a no-repeat rule the clues never state.
