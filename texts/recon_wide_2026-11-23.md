# Wide recon — Alice / Noizat BIP39 hunt (23 Nov 2026, early morning SGT / UTC+8)

Analysis only. No address searches, no seed phrases printed or derived.
X reads this session: ~12 `search_posts_all` calls (well under the 150 budget).
Shared burn target: 30% weekly (user-authorised).

Working frame held unless noted: 13–14 monnaie/pierre, 15–16 vision/vitesse, 17 accepter, 18–19 sommaire pool, 20–21 énergie/physique, 22–24 open always win.

---

## 1. X complaints recon (new vs existing files)

Prior files already covered JVC volume claims, Rudys post-mortem, edition PDF requests, and the "author error" rumor. What is **new or freshly verified** from the archive:

### 1.1 Author posts (verbatim French, with date SGT)

**Clue 6 — English translation (the post the user flagged):**
- 20 Sep 2024, 14:14 SGT — https://x.com/e_ducat/status/1837012513575055390
  > « Indice 6/7: Une traduction en anglais est en cours. »

**Order-of-appearance clarification (hedged):**
- 13 Oct 2024, 04:37 SGT — https://x.com/e_ducat/status/1845202074864402482
  > « @Cpt_Crypto_boy Je pense, sans autre indication, que les mots sont à prendre dans l’ordre d’apparition dans les images, non ? »

**Clue 10 (reconfirmed from archive):**
- 12 Dec 2024, 18:14 SGT — https://x.com/e_ducat/status/1867151102333919401
  > « Indice 10/14: les 14 premiers mots sont contenus dans les images du livre, prises dans l’ordre. Les mots million, minutes et opinions ne font pas partie de la solution car utilisés plusieurs fois dans les images ou au pluriel. Les 13e et 14e mots sont sur la couverture. »

**Silence that matters:** no author reply was found to LePetitInvest (paper vs ebook), jollyroger1480 (chapter openings / 2024 PDF), mattofdoors (English ebook), or Lamoly62304J (clarification list). Edition questions went unanswered on X.

### 1.2 Hunter edition claims (skeptical — conflict each other)

| Date SGT | Who | Claim | Trust |
|---|---|---|---|
| 1 Jan 2026, 03:19 | @LePetitInvest | Paper has images not in ebook (dominos); text also differs. Asks which version to use. | Primary question; **unanswered by author** |
| 20 Jan 2026, 05:48 | @Cpt_Crypto_boy | « Les images ajoutées de la version papier ne contiennent aucun mot de la list bip39. Les images de le version numérique sont toutes présentes dans la version papier. » | Conflicts with "Everand later pages hold new BIP39 words." If true, paper⊇digital for BIP39 images, and paper-only extras are wordless. |
| 15 Nov 2026 | @pywy18 | 2026 vs 2024 paper differ on images too. | Unverified |
| 15 Nov 2026 | @jollyroger1480 | Ebook chapter text changed; asks paper owners for first two lines of ch 4/9/10/11/12. | Unanswered |
| 28 Aug 2025 / 6 Nov 2025 | @Cpt_Crypto_boy | More than 14 picture words; cover/repeat fight; 8B+ seeds tried. | Volume, not inventory |

**Skeptical take:** we cannot trust either "later editions only add pictures" (JVC/gabrielbtc21 line) or "paper adds only wordless images" (Cpt) until a verified 2024 print is read. User direction stands: treat **all** Everand pictures as candidates.

### 1.3 Other new-ish thread noise (low value)

- @tandakidd (19 Nov 2026): asks whether 15–16 must be written in the book or only deduced from biography. No author reply in the pull.
- @LucciCrypto: misreads clue as "8 words in images" (it is 14 from 8 images).
- PDF-request pile-on (Nov 2026) — already known pattern.

### 1.4 What is NOT new

Rudys 5T write-up, BuffaloDyl volume claim, Konsensus PDF shop route, JVC "erreur dans sa chasse" — already in `hunter_complaints_2026-11-19.md` / `research_complaints_2.md`.

---

## 2. All pictures, later editions included

### 2.1 Inventory (by-eye, visual_audit_clue10)

Interior candidates: p5, p17, p22, p24, p25, p37, p41, p50, p67, p74, p95, p116, p151, p154, p158, p165, p244, p291 (+ front cover p2 for 13–14).

Hunter-flagged later: p22, p24, p25, p41, p50, p67, p95 (p95 axis to 2025). Launch classic seven: p17, p37, p116, p151, p158, p165, p244.

### 2.2 Exact-12 counts from 7 interiors (require every picture contributes ≥1 word)

From `enum_recon30.py` (credits IN; reserved énergie/physique/monnaie/pierre):

| Filter | Scope | # sets | # unique 12-strings | Launch-only | With ≥1 later page |
|---|---|---|---|---|---|
| H1 (cross-pic out) | global | 6 | 6 | 0 | 6 |
| H1 | subset | 9 | 9 | 0 | 9 |
| tight | global | 0 | 0 | 0 | 0 |
| tight | subset | 5 | 5 | 0 | 5 |
| USER | global | 10 | 10 | 0 | 10 |
| USER | subset | 19 | 19 | 0 | 19 |
| loose | global | 40 | 40 | **1** | 39 |
| loose | subset | 79 | 79 | **1** | 78 |

**Launch-only hard wall** under H1 / tight / USER: **0** exact-12 sets (matches Richot recon M). The only launch-only exact-12 is **loose classic7**:
`échelle libre fossile manuel bilan indice baguette acheter pluie soleil joindre métier`.

### 2.3 Diff vs already templated

- **G24 (284 templates, ~6.46M, 0 hits)** already covered essentially all **USER** later-edition exact-12 sets (including G1: p95 for p151), with within-picture order open, and cover pick {énergie,monnaie,pierre}. Confirmed: g24/t001 = G1 USER string.
- **G25 H1** covered later pages under cross-picture-out (séquence, nombreux, ampleur, bilan, baguette…) with physique inside 1–12 — 0 hits.
- **g24 has 0 templates** whose 1–12 pool jointly contains **baguette AND (séquence|ampleur|nombreux)**. So **LOOSE + later** (keep within-picture repeats, swap in a later page) was **not** exhausted.

### 2.4 Never-tested rosters ranked by evidence

1. **LOOSE + one later swap** (minimal change from the only launch exact-12). Six strings — see §Top leads / pack A.
2. USER G1 already tested in G24 — do not re-burn.
3. H1 sets that keep **million/minute** — invalid under clue 10; ignore.
4. tight subset (5) — weaker (within-ban has no witness among the author's three banned words).

Full JSON: `enum_recon30_out.json`, untested lists: `enum_untested.json`.

---

## 3. Full BIP39 catalog patterns

Source: `book_bip39_558_locations_2026-11-19.tsv` (558 words).

| Rule | Count | Notes |
|---|---|---|
| Exactly once anywhere in book | 204 | Too big; not a seed |
| Exactly once in pictures (sum of picture counts = 1) | **23** | Includes monnaie, pierre, physique, outil, p291 seven… |
| In exactly one picture page | 26 | |
| Once in one pic-or-cover slot | **21** | Striking (clue: 21 French words) but ordered page list does **not** place monnaie/pierre at 13–14 or accepter at 17 |
| Picture-only (no body/caption) | **3** | ampleur, joindre, séquence — not 14 |
| Any picture print | 30 | |
| USER survivors over **all** interiors | **21** | = 14 (no p291) + 7 p291. Coincidence with "21 French words"; contradicts slot clues 2–5 / 11–13 if used as the whole 1–21 |
| USER all interiors **without p291** | **14** | Exact 14, but from **10** contributing pictures, not 8 |
| Classic7 under loose | **12** | Our long-held roster |
| Year-rank words present in book vocab | vaincre… + **vision=2018, vitesse=2022, vétuste=1998** | Supports solid 15–16 lock |
| Locked words without being designed as picture words | accepter (body×5, rank 23), vision/vitesse (body only) | Confirms 15–17 are **not** from the picture filter |

**No new rule** cleanly yields ordered 14 / 21 / 24 strings that also reproduce monnaie/pierre @13–14, accepter @17, énergie/physique @20–21 without special-casing. The 21-count coincidences are noted, not promoted.

---

## 4. Author-error angle (2015 hunt)

### 4.1 Primary French quotes

**Author blog, 13 Feb 2015** — https://e-ducat.fr/2015-02-13-crypto-art-2/
> « …j’avais fait une erreur de codage couleur sur un des 256 carrés. … L’algorithme était résolument simple (1 pour un carré clair et 0 pour un foncé) mais l’erreur confirme qu’il ne faut pas faire de cryptographie à la main ! »

**Author on Bitcointalk (Boussac), ~10 Feb 2015** (quoted in research_x_article / thread):
> « Vérification faite (merci à Spoke999) une erreur s’était glissée sur la dernière ligne (troisième carré en partant de la droite). Elle est maintenant corrigée… »

**JVC solver, 11 Jun 2025** (jeuxvideo 25k$ thread p2):
> « Sur bitcointalk, il disait avoir fait une erreur sur le troisième carré en partant de la fin mais, comme ça ne correspondait toujours pas, je me suis dit qu’il avait sûrement fait une autre erreur. Et c’était bien le cas, sur le huitième en partant de la fin. »

So: **two** bit flips in a hand-made 256-bit image, only one admitted until the second was found by a hunter.

### 4.2 Concrete error models for *this* hunt

| Model | Mapping from 2015 | Bounded test | Already tested? |
|---|---|---|---|
| E1. Off-by-one **rank** on word 17 (département 23) | Single wrong cell → single wrong index | FR ranks 22/23/24 = accabler / accepter / acclamer × classic loose12 × standard = **240** | **No** (pack B) |
| E2. Off-by-one rank on one of 1–12 | Same | 12 × 2 × 80 ≈ 2k if rest locked — still needs a locked 1–12 | Partial (Rudys tried ±1 globally) |
| E3. Typo / wrong lemma (accent) | Hand encoding | `Echelle`→échelle already handled; mondiale→mondial is recon15 Lead D (pending) | Partial |
| E4. Swapped adjacent slots | Two cells swapped | 11 adjacent swaps × 80 ≈ 880 on a locked 12 | Not packed (weaker without a preferred 12) |
| E5. 22–24 in French instead of English | Wrong list language | Only if slogan candidates known in FR — open | No |
| E6. Author checksum from wrong 23 | His 8-word list is still correct for *some* 23 | Cannot localise without a candidate 23 | No |
| E7. Two independent errors (2015 precedent) | Two wrong bits | Combinatorial blow-up unless both are local (e.g. w17 ±1 **and** one picture swap) | Pack crosses A×B cheaply via separate templates |

**Best bounded error lead:** E1 (word 17 ±1), alone and crossed with the best later-edition LOOSE/USER strings.

---

## Top 3 testable leads

### Lead 1 — LOOSE + single later-edition swap (pack A)
- **Rule:** clue-10 LOOSE (drop cross-picture + plural-only; **keep** within-picture repeats), classic7 with exactly one later page swapped in.
- **Candidates (6 strings):**
  1. p41 for p37 → `échelle séquence fossile manuel bilan indice baguette acheter pluie soleil joindre métier`
  2. p41 for p151 → `échelle libre séquence fossile manuel indice baguette acheter pluie soleil joindre métier`
  3. p95 for p151 → `échelle libre ampleur fossile manuel indice baguette acheter pluie soleil joindre métier`
  4. p95 for p37 → `échelle ampleur fossile manuel bilan indice baguette acheter pluie soleil joindre métier`
  5. drop p17, add p41 → `libre séquence fossile manuel bilan indice baguette acheter pluie soleil joindre métier`
  6. drop p17, add p95 → `libre ampleur fossile manuel bilan indice baguette acheter pluie soleil joindre métier`
- **Phrase count:** 6×80 standard = 480; + top3×years4 = 1440; **subtotal 1920**
- **Evidence:** LOOSE matches the author's three banned words; single swap is the smallest edition move; g24 has **0** baguette∧(séquence|ampleur|nombreux) templates.
- **What refutes it:** Cpt_Crypto_boy's claim that digital BIP39 images ⊆ paper and paper-only adds are wordless (then later Everand pages should already be in the launch set — conflict). Also p95's 2025 axis post-dates clue 10.
- **Already tested?** No for this LOOSE+later slice. USER+later was G24.

### Lead 2 — Word-17 off-by-one (pack B)
- **Rule:** département index ±1 (2015 single-cell error analogue).
- **Candidates:** accabler (22), accepter (23), acclamer (24) on classic LOOSE12 × standard.
- **Phrase count:** **240**
- **Evidence:** Only author-admitted error class with a primary quote; rank 23 is already our lock.
- **What refutes it:** Clue 3 is « Département d’origine » not « numéro ±1 »; accepter is the natural reading.
- **Already tested?** Open-17 against other cores by hunters; **not** this tight ±1 on our classic12 under the current frame.

### Lead 3 — USER G1 × word-17 ±1 (pack C)
- **Rule:** best later-edition USER set (p95 for p151) already in G24 with accepter; reopen only w17 ±1.
- **Candidates:** G1 USER 12 × {accabler, accepter, acclamer} × standard.
- **Phrase count:** **240**
- **Evidence:** G1 was the #1 later-edition USER set in the visual audit; combining with E1 is the 2015 "two errors" pattern at minimal cost.
- **What refutes it:** G24 already missed G1×accepter; only valuable if w17 is wrong.
- **Already tested?** G1×accepter yes (G24); G1×±1 **no**.

**Pack total: 1920 + 240 + 240 = 2400 phrases** (≪ 50k).

---

## Pack built

- Dir: `/workspace/noizat-hunt/recon30/`
- Tarball: `/workspace/noizat-hunt/recon30.tar.gz`
- Runner: `recon30/run_recon30.sh` (hunt.py solvefile --fast, password-file ~/.huntpw, prints template name + hit count only)
- Dry-run totals verified:
  - a1–a6 std: 80 each
  - a1–a3 y4: 480 each
  - b1 w17: 240
  - c1 g1×w17: 240
  - **Grand total: 2400**

## Also pending (not in this pack)

- **recon15** Lead D/E (916 phrases, USER+travail_single+mondial) — still awaiting Termux from prior turn.
- J1 back-cover 13–14 (480 / 14.4k) — on hold.
- Full LOOSE×later 40-set sweep — larger; only the six single-swaps packed.

## Skeptical bottom line

1. Clue 6 *does* say an English translation was in progress (20 Sep 2024) — so later-edition images are fair game, but G24 already burned the USER reading of them.
2. Hunter edition claims **contradict** each other; author is silent; we stay edition-agnostic and test LOOSE+later next.
3. Catalog coincidences (21 USER words; 21 once-in-pic-or-cover) look seductive and **do not** produce a slot-consistent ordered seed.
4. 2015 really had **two** hand-encoding bit errors; the cheap analogue here is w17 ±1, not a fantasy "the whole hunt is broken."
