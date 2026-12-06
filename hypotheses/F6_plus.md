# F6+ — F6 core + wordless-picture swap + lemma slip (words 1–12)

6 Dec 2026 (Asia/Singapore). **Counting only: no solver, no PBKDF2, no addresses, no phrases written.** `clues/SETTLED.md` wins; held 13–24 sets unchanged. Generator: `analysis/f6_plus/f6_plus.py`; counts: `analysis/f6_plus/counts_kW{1,2,3}[_noguess].json`.

## 0. Headline

- **F6 core = 319,205 distinct ordered lists, not 360,510.** 360,510 is the number of (composition, picks) parses; different parses can yield the same 12 words. Use 319,205 for runs (360,510 is confirmed only as the parse count). Same correction applies to F4 near (24,488,328 distinct vs 25,126,398 parses) and inside-only (1,834 vs 2,567); see correction note in `F4_F5_F6.md`.
- **F6+ main definition is ~334× the core, not “tightly capped”:** 106,533,028 distinct lists. The two additions interact (one swap × one slip) and the wordless pool is wide. A **no-GUESS** version (hedge words with evidence only, GUESS dropped) is 9,225,285 lists (29×). Options are in §5. User decision needed.

## 1. Definitions

- **Core (F6):** classic 7 = p17, p37, p116, p151, p158, p165, p244; pool per picture = ICA (Text inside + Caption + Sentence after; no sentence-before), first-occurrence order, exact-form official French BIP39 (NFC), clue-10 words (million, minutes, opinions) out. Yield k∈{1,2,3} per picture, Σk=12 (266 compositions), order-preserving subsequence per picture, pictures in page order, **no repeated word within 1–12**, and a list counts only if it has ≥1 no-repeat completion in the held 13–24 frame (all do).
- **Swap (MAIN definition for roster integration):** a wordless picture (p5, p74, or p154) enters **only by replacing exactly one classic picture** (7 choices); page order kept; **at most one** wordless picture per list. Its pool = its hedge list (below), yield 1–3 like any picture. 3 × 7 = 21 swap rosters.
- **Attach (alternative, shown only for comparison):** the hedge words of one wordless picture are appended to one existing classic picture's pool (that picture still yields 1–3 words in total, no extra picture). 21 attach variants.
- **Slip:** at most **one** documented feminine/plural → masculine singular correction per list, applied only to a word printed in the ICA pool of a classic picture (list in §3). Slip may combine with a swap (swap+slip) if the slip is in a picture that was not swapped out.
- **Components (sequential, no double counting via a set of 12-word tuples):** core ∪ swap ∪ slip ∪ swap+slip. “new” = distinct tuples not already counted by earlier components.

## 2. Hedge words for wordless pictures

Only official French BIP39 words (NFC) are allowed. Tags: **ADJ** = printed in the caption/sentence before/after that touches the figure; **PAGE** = printed elsewhere on the same page or derived from a printed plural; **GUESS** = pure meaning guess. Most natural meaning words are not on the list (e.g. yin, yang, tao, timbre, inflation, mark, publisher, logo, hyperinflation, éditeur), so pools are short and mostly guesses.

**p74 — yin-yang (5 words, reading order as listed)**
1. **énergie** — ADJ: sentence before “…ils traitent des flux d'énergie entre des stocks d'énergie polarisés.” and after “Dans le taoïsme, le yin et le yang sont deux formes d'énergie de polarités opposées…”. Strongest.
2. cercle — GUESS (shape).
3. harmonie — GUESS (yin-yang meaning).
4. polaire — GUESS; the text prints “polarisés / polarités”, which are not list words.
5. **symbole** — PAGE: “cette symbolique taoïste de yin et yang… Ces symboles…” (derived from printed symbolique/symboles; the next paragraph, not the sentence adjacent to the figure).

**p154 — Weimar stamp (4 words)**
1. chiffre — GUESS (the printed numeral 2, 5 000).
2. papier — GUESS (paper note/stamp).
3. argent — GUESS (money).
4. **monnaie** — ADJ: sentence after “Un État ne peut assurer une monnaie-promesse nationale stable…”.
- **million is deliberately not a hedge word**: clue 10 names “million” as excluded, although “2 millions de marks” is in the caption and “2 | Millionen | MARK” is inside the stamp. “mark/marks” and “timbre” are not on the list.

**p5 — star / publisher logo (6 words)**
1. **énergie** — PAGE: title “L'ÉNERGIE, FACE CACHÉE DE LA MONNAIE” printed on the page.
2. **monnaie** — PAGE: same title.
3. étoile — GUESS (star glyph).
4. astre — GUESS.
5. symbole — GUESS (logo).
6. label — GUESS (publisher mark; “Mise en page / Edition : Edouard Gallego” are printed, but no list word comes from them).

## 3. Lemma-slip candidates (ICA pools; one correction max per list)

Rule: the printed surface is feminine or plural, its masculine singular lemma is an official list word, and the surface is printed in the ICA of a classic picture. Clue-10 words excluded.

| Page | Printed surface (where) | Lemma added to the ICA pool | Pool after slip |
|---|---|---|---|
| p17 | “Echelle **mondiale**” (inside) | mondial | échelle, mondial, énergie, source |
| p116 | “Energie **future**” (inside ×2); after: “Dès lors qu'une énergie **future** est monétisée…” | futur | source, énergie, fossile, travail, manuel, physique, futur, central |
| p244 | “**Achats** / Ce que j'achète” (inside) | achat | achat, joindre, métier |
| p244 | “Hobbies / Mes **passions**” (inside) | passion | passion, joindre, métier |

- **Excluded by clue 10 (not slips):** p151 “millions” (million), p158 “minutes” (minute), p244 “Opinions” (opinion).
- **Not new slips:** p165 “systèmes” (after) — système is already in the ICA pool as an exact form.
- p37, p151 (bilan, actif) and the other p158/p165 words have no further candidates in ICA. Only 4 slips apply.
- Core pools: p17 échelle, énergie, source; p37 énergie, libre; p116 source, énergie, fossile, travail, manuel, physique, central; p151 bilan, actif; p158 indice, baguette, travail, acheter, source; p165 pluie, soleil, utile, système, monnaie; p244 joindre, métier.

## 4. Exact counts (distinct ordered 1–12 lists)

Joint = exact number of (1–12 list × 13–24 phrase) with no repeated word across 1–24 (held 13–24 raw 181,440, no-repeat 103,680). Naive = lists × 103,680.

### Main definition (hedge pools as in §2, wordless picture yields 1–3)

| Component | Parses | New distinct lists | Joint phrases (exact) |
|---|---:|---:|---:|
| Core (ICA, classic 7) | 360,510 | **319,205** | 9,975,958,704 |
| + one wordless swap | 30,413,521 | 25,340,146 | 801,529,090,128 |
| + one slip | 3,029,720 | 1,402,785 | 41,897,136,240 |
| + swap and slip | 199,977,646 | 79,470,892 | 2,413,724,365,488 |
| **F6+ union** | | **106,533,028** | **3,267,126,550,560** |

Phrases at 103,680: **11,045,344,343,040** (1.10e13). Gated @1e6/s: **127.8 d** (naive), **37.8 d** on exact joint. No-gate @7k/s: ~50 years. Components are disjoint by construction (sequential de-duplication), so union = sum of the “new” column.

Attach alternative (hedge on one existing classic picture): 58,073,460 new beyond core → **58,392,665** lists (more than swap alone, because hedge words pool into one picture's yield).

### Capped options (all counts exact)

| Variant | Union lists | Phrases ×103,680 | Exact joint | Gated @1e6/s (naive / exact) |
|---|---:|---:|---:|---|
| Core only (F6) | 319,205 | 33,095,174,400 | 9,975,958,704 | 9.2 h / 2.8 h |
| **Main, wordless yields 1–3** | 106,533,028 | 1.10e13 | 3.27e12 | 127.8 d / 37.8 d |
| Wordless yields ≤2 | 80,900,802 | 8.39e12 | 2.50e12 | 97.1 d / 28.9 d |
| Wordless yields exactly 1 | 33,513,561 | 3.47e12 | 1.03e12 | 40.2 d / 11.9 d |
| **No-GUESS hedges (ADJ/PAGE only), yields ≤3** | **9,225,285** | 9.56e11 | 2.28e11 | 11.1 d / 2.6 d |
| No-GUESS, yield exactly 1 | 8,219,916 | 8.52e11 | 2.08e11 | 9.9 d / 2.4 d |

No-GUESS hedges: p5 {énergie, monnaie}, p74 {énergie, symbole}, p154 {monnaie}. Component split (no-GUESS, yields ≤3): core 319,205; swap 1,527,808; slip 1,402,785; swap+slip 5,975,487. Attach no-GUESS: 4,517,262 lists in total with core.

**Slip alone adds 1.40M lists (4.4× core)**, mostly because p244 “achat”/“passion” and p17 “mondial” add words to pools that can mix with the rest. If the budget must stay ≲ 1 day gated, the only fitting option is the core, or core plus a subset (e.g. exactly one of the four slips — each is available through `specs_slip`, not separately tabulated).

## 5. Judgment calls

1. **Size blow-up.** The earlier estimate (“a few×10²–10³ lists if tightly capped”) was wrong; swap and slip each multiply the list count a lot. F6+ is not a one-day run on any definition except the core. Cheapest meaningful extension: no-GUESS union 9.2M (~2.6–11 d gated).
2. Hedge pools are small because most meaning words are not on the BIP39 list; the 10 GUESS words are my meaning choices, not text-derived.
3. million (p154) not used; mark/timbre not on the list.
4. Slips only in ICA pools; sentence-before excluded as in the core.
5. Swap is the main definition (one wordless picture replaces one classic picture); the attach count is shown only to compare.
6. Counts use distinct tuples (set-deduplicated), not parse counts; this lowers earlier F4/F6 figures (see §0).
7. Gated runtime is an assumption (clue-9 early fail ~1e6/s); no-gate ~7k/s measured.

## Files

- `analysis/f6_plus/f6_plus.py` — counter (`check`, `inside_regression`, `main kW`; env `F6P_NOGUESS=1`)
- `analysis/f6_plus/counts_kW*.json` — per-component counts for each variant
