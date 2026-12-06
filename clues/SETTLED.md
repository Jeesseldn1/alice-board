# ALICE — SETTLED BASICS
Last corrected 2026-12-06 12:07 SGT (17 hedge ×3; sommaire risk closed by user ruling).

## Book corpus — DO NOT GET WRONG AGAIN
- The **140 Everand screenshots ARE the full ebook**, not 140 of 299. Each screenshot is one **two-column screen**. Everand’s « PAGE X OF 299 » counter skips numbers. All 139 joins checked 19 Nov (`trinity_full_2026-11-19.md` §0): **0 real gaps**. Only p299 (endnotes) was not captured.
- **558** = every exact-form French BIP39 word in that full ebook. Independent hunter Lamoly counted 557. Not a lower bound. Not “159 pages missing.”
- 75 lemmas that appear only as plural or feminine are **not** in the 558.
- 4 Dec 2026: strict accent-exact count is **556**: *vétuste* (book has *vétusté*) and *réformer* (book has *reformer*) in the 558 are accent-fold artifacts. Neither is a picture word.
- Everand is the **later digital text**, not the May 2024 print (p95 axis runs to 2025). User **cannot obtain other editions**. Do not wait on a Konsensus PDF. Do not push it.
- Later-edition pictures OUT of the launch inventory: p22, p24, p25, p41, p50, p67, p95.
- Launch pictures if p291 counts: cover p2, p5 wordless, p17, p37, p74 wordless, p116, p151, p154 wordless FR (German inside), p158, p165, p244, 2024 back-cover author photo wordless, p291. **p291 counting is the user’s call, not a lock.**

## Engine / search rules
- **hunt.py hardened** (4 Dec): production sha was 8ca1a7da, backed up as `hunt_8ca1a7da.bak.py`; live is proposed (4bf71a53). Engine exit/DONE and pthread_create now fail loud. Planted-position 230/0 and failure tests pass.
- **nogate_c** (4 Dec): C full-derivation engine (PBKDF2+BIP84), validated vs BIP84 vectors and 1000 random phrases; planted hit found. Throughput ~7k phrases/s on this box (gap=1).
- Target `bc1q8zfy6wvvtskzkg4s343x42pyf363nmejspgc02`, path `m/84'/0'/0'/0/0`, no passphrase, **no checksum** on the real 24.
- Words 1–21 French BIP39 → English by **1-based** rank. 22–24 = `open always win`. `always`/`open` swap has **never** been run.
- **énergie IS a French BIP39 word** (rank 670 → father). The old "absent" grep was an accent-normalization artifact; hunt.py accent-folds.
- Clue 9 eight: alien detect flip gas organ peasant staff trigger. Confirmed 1 Dec 19:55: one per 256-word English block `[0..7]`. That proves they *can* be a checksum set, **not** that they are the author’s real eight. `--fast` / C-engine zeros (~1.65T) trust those eight. No-gate fully derived only ~18.54M. `win` in `--fast` does **not** hide a hit.
- **Run no Alice test or solver unless the user says go.** Analysis / word counts / list lookups are fine. User runs packs in Termux.
- Never put a seed, phrase, or FOUND_SECRET in chat or logs. On a hit the user says only the template name or “hit”.
- Do not search the prize address on-chain unless asked.
- **No-repeat (standing, user 6 Dec 2026 11:18 SGT, t1003u):** no BIP39 word may appear twice anywhere in one 24-word phrase (NFC surface form). Default in `hunt.py` and `nogate_c` pack builders; pass `--allow-repeats` only for the old behaviour. Prune while building combinations (used-word set), do not generate then filter.
- Do **not** sort the 14 clues into original vs patch until the user asks.

## How we talk and decide
- Code name **Alice**. Repo https://github.com/Jeesseldn1/alice-board made **public** by the user 4 Dec 2026 18:26 SGT (was private). Full archive (daily records from 12 Nov, tools, 51 hypotheses, run tables, plain-language article with charts, clues, photos; no secrets) pushed there 4 Dec ~07:25 SGT; box is signed in to GitHub as Jeesseldn1, so later updates push directly. User X is @iwhhto; not “another hunter.”
- Partner is **@Computah**. Richot rejoined for recon on 3 Dec (user t817u: "push hard together with @Richot").
- Plain prose. Full clue template only when the message ends with **T**.
- Interpret French from the **original French**, not English translations.
- User forgets easily: restate settled context briefly. User **hates** this bot forgetting settled facts.
- User brings judgment and tries to think like Pierre. This bot brings precision. Push back when evidence disagrees; still give weight to the user’s instinct.
- User hypotheses live in `USER_HYPOTHESES.md` (#1–#51 as of 4 Dec; #48–#51 are bot-proposed, not locks). A user reading is **not a lock** unless they lock it.

## Held frame (soft where marked)
- 1–12 classic loose-12: `échelle libre fossile manuel bilan indice baguette acheter pluie soleil joindre métier` — **NEXT TO REWORK**. Almost every later-slot 0 sat on this prefix, so those zeros do not clear 15–24 if 1–12 is wrong.
- 13–14: held set of 30 ordered pairs, accepted by the user 6 Dec 2026 03:39 SGT (t1002u). Lead: monnaie/pierre both orders (front cover). Plus every ordered pair of two different words from the 6 once-only back-cover words (économie, monnaie, passion, pierre, science, théorie; énergie×6 and public×2 dropped as back-cover repeats). Pairs: monnaie/pierre, pierre/monnaie, économie/monnaie, économie/passion, économie/pierre, économie/science, économie/théorie, monnaie/économie, monnaie/passion, monnaie/science, monnaie/théorie, passion/économie, passion/monnaie, passion/pierre, passion/science, passion/théorie, pierre/économie, pierre/passion, pierre/science, pierre/théorie, science/économie, science/monnaie, science/passion, science/pierre, science/théorie, théorie/économie, théorie/monnaie, théorie/passion, théorie/pierre, théorie/science. Raw product was ×60480 (30×2×1×42×24×1); after standing no-repeat prune the held 13–24 frame was **×34560** with 17={accepter}; with 17 hedge ×3 (t1007u) raw **×181440**, no-repeat **×103680**. Cross-slot collisions: économie/monnaie/science between 13–14 and 18–19; monnaie between 13–14 and 20–21; monnaie/énergie between 18–19 and 20–21.
- 15–16: vision / vitesse, user lock. Fork B still open: clue 11 may mean the rank-word need not be printed.
  - 4 Dec corpus fact: of all Olympic years 1960–2024, **only 2018 vision and 2022 vitesse** map to an exact word printed in the book (launch post 15 Aug 2024: « dont 21 sont cachés dans ce livre »). Fork B is the only way any other year comes back. See analysis/heavy_research_2026-12-04.md.
- 17: held set **{accepter, abdiquer, adopter}** (×3), user hedge 6 Dec 2026 12:07 SGT (t1007u). Lead/default remains accepter (Creuse 23). abdiquer = Allier 03; adopter = name-play rank 46; both NFC French BIP39 and in the 558. pierre burned as 13–14 under no-repeat; acteur out (book only has plural acteurs). Clue 11 says the name; clue 3 says département. Held 13–24 raw ×181440 (30×2×3×42×24×1); no-repeat ×103680 (abdiquer/adopter collide with nothing in 13–24).
- 18–19: full sommaire 7 (amour bonheur économie progrès science énergie monnaie), 42 ordered pairs. User decision 6 Dec 2026 02:39 SGT (t995u), replacing the no-repeat trim to 5. **Print-sommaire photo risk closed 6 Dec 2026 12:07 SGT (user ruling):** « our sommaire is the same as the first print ». No May 2024 print sommaire photo is on file (only Everand p002–p003 + Kindle/Amazon sample_pages); closed by ruling, not by a print photo.
- 20–21: held set of 24 ordered pairs, accepted by the user 6 Dec 2026 03:23 SGT (t1000u): every ordered pair of two different words within the first four BIP39 words of ch4 opening p34 (énergie physique source relatif) or of ch11 opening p108 (monnaie pièce métal mesure); no cross-chapter pairs. Pairs: énergie/physique, énergie/source, énergie/relatif, physique/énergie, physique/source, physique/relatif, source/énergie, source/physique, source/relatif, relatif/énergie, relatif/physique, relatif/source, monnaie/pièce, monnaie/métal, monnaie/mesure, pièce/monnaie, pièce/métal, pièce/mesure, métal/monnaie, métal/pièce, métal/mesure, mesure/monnaie, mesure/pièce, mesure/métal. Lead pair still énergie/physique. Held 13–24 raw product was ×60480 with 13–14 at 30 pairs; with 17={accepter} no-repeat was **×34560**; with 17 hedge ×3 (t1007u) raw **×181440** / no-repeat **×103680** (see 13–14 / Engine rule). Replaces the 8-pair set of 03:04. Physique reservation out of 1–12 remains circular and now also conflicts with the standing no-repeat rule when physique is in 1–12.
- Do not re-sweep 15–21 on the classic prefix.
- 1 Dec arithmetic: “only plurals banned” on the classic 7 gives 14 *interior* words; adding cover monnaie/pierre makes 16. Clue 10 puts 13–14 inside the 14. Same problem for “only the three named” if every survivor must be the 14. Fork A (three out, then choose from a larger pool) is not killed by that alone.

## Open, do not treat as settled
- Whether clue 10’s « car » is a standing filter for every picture word, or only explains million / minutes / opinions.
- Cover as one of the 8 vs prime example of the filter (#39, #40): user readings, not locks. **#40 is about the BACK cover** (user, 2 Dec t778): its filter = within-picture repeats out (énergie×6, public×2 drop; monnaie, pierre survive once each on back alone).
- Whether the eight checksum words are correct. User **trusts clue 9** (2 Dec t809u: it describes all 8 words) — user stance, not proof.
- Original May 2024 print not seen: biggest risk sits in words 1–12 (picture set/wording). 3 Dec t826u: today = recon on print pictures; user allows contacting people (Gmail/X), every message as a draft card the user sends.

- 2026-12-03 10:10 SGT: w2021 RUN by user in Termux. 10/10 templates (1,600 phrases, --fast clue-9 gate), hits 0, no FOUND_SECRET. Words 20-21 pairs over {énergie, physique, source, travail, chaleur} are cleared under the held frame (incl. physique/source).
- 2026-12-04 01:33 SGT, box heavy run (user go t887u/t892u), all 0, no FOUND_SECRET:
  - Cleared with the clue-9 gate: Q1, Fork A N=16 (both credit orders) × 18–19 any 2 of the 7 sommaire words × 20–21 over {énergie/physique, physique/source, monnaie/pièce, pièce/métal}, 4.89M. Q3, the same frame on the p291 N=23 pool, both credit orders, 1.82B each. Q3 reserve (21-word, énergie/physique held out of 1–12, credits-IN), same frame, 395M. Q4, back-cover 13–14, 874k. Q5, word 17 = adopter, 14.6k.
  - Cleared WITHOUT the gate (full derivation, independent of clue 9): Q2, the A0-reserve 91 twelves × held 160 + 8 pairs, 72.8k.
  - Single-slot slip (any one of slots 1–23 = any word) cleared under the gate on the held, W1, Fork A, recon30–32/15, I1, M1 and G25-T1 bases, 19.2B.
  - Within the Everand pictures + clue-9 gate, the frame around 1–12 is now spent. The live risks are print-vs-ebook pictures (Konsensus EPUB), the clue-9 eight, and 22–24.
- 2026-12-04 02:09 SGT, box (user go t895u), both remaining p291 variants 0, no FOUND_SECRET: Q3 credits-OUT 1,817,192,832; Q3 reserve 21-word (credits-IN) 395,041,920. G25 slips and always/open swap not run. Q1INV not run here (user's phone).

- 2026-12-04 03:32 SGT: F3 overlap rerun (print7p_p06_t017, recheck_p05_t027, print7p_p06_t018) under hardened hunt.py --fast: all 0, no FOUND_SECRET. Combos 1.219B + 2.032B + 0.203B.
- 2026-12-04 04:59 SGT: NG1 no-gate full derivation (w2021, Q5, Q4, Q1INV, Q1, SLIP1-held) ~16.63M phrases, 0 hits, no FOUND_SECRET. Independent of clue-9. Path m/84h/0h/0h/0/0 gap=1.
- 2026-12-04 08:28 SGT: R1 page-text #41 (p37 chaleur/utile, N=18) held frame 2,970,240 --fast: 0 hits, no FOUND_SECRET. Q1-wide extension 24,950,016 also 0 (same go t938u).
- 2026-12-06 ~15:38 SGT: F4 inside-only (yield sequence, 7 classic pictures, words inside the picture only) × held 13–24 (103,680, no-repeat): all 1,834 lists / 76,397,040 phrases run on the phone (Termux, stream_run, path m/84h/0h/0h/0/0 gap=1, ~148k/s, 716.6 s): **0 hits**, no FOUND_SECRET. Subset of F6 Core (F6 Core finished 0 hits).
- 2026-12-06 ~19:41 SGT: F6 Core + slip × held 13–24 (103,680, no-repeat): all 1,721,990 lists / 51,873,094,944 phrases run on the box (stream_run, switched at 68,800 lists to stream_run_fast.py 8 workers ~17–21M/s; path m/84h/0h/0h/0/0 gap=1): **0 hits**, no FOUND_SECRET. Gated by clue 9's eight (counts only if those eight are right). Contains F4 inside-only.
- 2026-12-06 ~19:49 SGT: Planted-answer solver test (synthetic 23 + 'win' with invalid checksum, its own eight as gate, Alice-shaped frame): every path (solvefile --fast, Python gated, nogate, nogate_c, stream_run, stream_run_fast, v2 alice_run) **found it**. No code path discards a valid answer. Misses only if clue 9's eight are wrong (all gated paths miss; only full derivation finds) or if word 24 isn't 'win' (gate passes, prints 'hits found, but no address match').
- 2026-12-06 ~20:12 SGT: Planted test #2 (user spec: random 23, random checksum-INVALID 24th word, 23 scattered across decoy pools, ~15M combos): solvefile --fast, stream_run, stream_run_fast, v2 alice_run all **hit**. derive_addresses passes the BIP84 test vector (standard BIP39/BIP84, as Blockstream Green). Side find: solvefile --fast after apply_norepeat runs single-thread (~173k/s); slow, not wrong.
- 2026-12-04 08:31 SGT: R2 print-soft belly 7,680 gated + 7,680 no-gate derived: 0, no FOUND_SECRET (t939u). R3 local-within 640 no-gate: 0. R4 mondial 160 no-gate: 0.

- Spine (print, 4 Dec 2026, from @MarseilleBTC photo 1804057304662225115): only author name, title and Konsensus star logo; nothing hidden. Back cover still unseen.
- Back cover (4 Dec 2026): identical across paperback, Kindle and hardcover (user cross-checked); standard blurb, author bio, Konsensus Network logo, barcode; nothing hidden. Whole outside (cover, spine, back) is now checked.
