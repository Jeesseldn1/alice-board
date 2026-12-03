# Alice hunt — combinations eliminated (tally 28 Nov 2026)

Written 28 Nov 2026, Asia/Singapore (UTC+8). Analysis only. No searches were run for this tally. No seed phrases appear here.

**Question:** how many phrase combinations have been tested and found not to be the target (0 hits) so far?

## Headline

There is no single honest number, because two different engines were used.

| Class | What “a phrase” means here | Confirmed complete, 0 hits (raw) | Best de-duplicated estimate |
|---|---|---:|---:|
| **A. C-engine / `--fast`** (clue-9 AUTHOR_EIGHT fingerprint gate) | Every template combination was fingerprint-checked. Address derivation happens only on the rare passers. Pack size is almost always ≪ 2^64, so most of these runs are expected to derive **zero** addresses. | **1,650,435,495,860** | **≈ 1,650,435,228,060** (drop the overnight batch as a likely subset of focus13, and the 12 Trinity-B re-checks of 4 sentences) |
| **B. Full derivation, no checksum gate** (Python `derive_addresses`) | Every enumerated phrase had an address derived. These are the only runs that unconditionally rule a phrase out. | **18,747,873** (includes the G19 re-run and W1A) | **18,544,345** (drop G19 as a repeat of G7∪G8; keep W1A’s 3,840, which address-check the same prefixes W1 only fingerprint-checked) |
| **C. Later Termux `--fast` packs** (G22–W1Y) | Same gate as class A, on later membership/year/lock readings. | **21,743,180** | **21,738,836** (drop G22 ⊂ G23 and W1 ⊂ W1Y) |

**Raw sum of every confirmed-complete 0-hit run, classes A+B+C, counting re-runs:** **1,650,475,986,913** (about **1.650 trillion**).

**Best de-duplicated complete total, still mixing both engines:** about **1,650,475,511,241**. Subtracting the known exact repeats changes the trillion-scale total only in the last few hundred thousand. Unknown overlaps inside the early print/e8 families are not subtracted (see Overlaps).

If the unfinished but already-tested slices are added (not in the “confirmed complete” total): print7p **548,747,942,400** (864 of 1,200 templates finished, 0 hits) + G17a **10,996,916** (stopped at ~95% of its remaining space) + G26-a hail-mary **≈ 95,452** (stopped at `r021_y03_p03`, about 67–70%). That raises the raw figure to about **2.199 trillion**, still dominated by incomplete print7p.

**Top contributors (complete runs):**

- print8 on the box (word 17 = pierre): **1,003,681,002,240** (72% of class A)
- print7s: **314,129,168,640**
- print7d: **137,910,366,720**
- print7v: **76,616,870,400**
- e8_ch11: **54,867,456,000**
- print7: **45,970,122,240**
- e8_fixed: **14,631,321,600**

Among full-derivation runs, the large ones are G15 (**7,956,640**), G16 (**7,558,808** new), G21 (**1,165,920** new), G12 (**622,616** new) and G20 (**591,360**).

---

## How to read the two engines

- **C engine / `hunt.py --fast`.** Used for the early print/e8/focus/overnight work, for G22–G24, and for later Termux packs. It applies clue 9’s eight author checksum words as a **64-bit fingerprint of the 23-word prefix** (AUTHOR_EIGHT). A 0-hit result means: none of those prefixes both passed that fingerprint and matched the target address. The W1 pack note itself says expected fingerprint survivors are “~0 (pool ≪ 2^64; filter is a verifier, not a pre-filter)”. Across all **1.65 trillion** complete class-A combinations, the expected number of *accidental* fingerprint passers is about **9×10⁻⁸**. So these runs are a real clearance **only if clue 9 is being read correctly**. They barely address-check anything otherwise. That is why W1A later re-ran the W1 prefixes with the gate off.
- **Python, checksum not required.** Used for G1–G21 on the box, and for W1A in Termux (`nogate.py`). Every phrase was derived at `m/84'/0'/0'/0/0` against `bc1q8zfy6wvvtskzkg4s343x42pyf363nmejspgc02`. A 0-hit result rules those phrases out whether or not they pass clue 9.

Words 22–24 were held as `open always win` in every run below. No run brute-forced those three words.

All dates below are Asia/Singapore (UTC+8). Times taken from logs in UTC have been converted.

---

## Table A — C-engine / `--fast`, confirmed complete, 0 hits (box)

| Run | Date (SGT) | Phrases (template combinations) | Where | Notes |
|---|---|---:|---|---|
| outer_v1 | 12 Nov 2026, 21:12 | 829,440,000 | box | Early wide template; real (not the dummy speed test). |
| h2_bracket | 12 Nov 2026, 21:23 | 1,741,824,000 | box | Early wide template. |
| e8_fixed | 12 Nov 2026, 23:37 | 14,631,321,600 | box | 8-image fixed counts; word 17 = pierre; 20–21 pick-4. 454 s, 0 hits. |
| e8_ch11 | 13 Nov 2026, 00:18 | 54,867,456,000 | box | Same 1–19 as e8_fixed; 20–21 = ch11 inorder-10. 1,586 s, 0 hits. |
| print7 | 13 Nov 2026, 00:51–01:14 | 45,970,122,240 | box | 120/120 templates, ALLDONE. Word 17 = accepter family. |
| print7d | 13 Nov 2026, 01:42–18:53 | 137,910,366,720 | box | 120/120, ALLDONE. |
| print7v | 13 Nov 2026, 18:54–22:54 | 76,616,870,400 | box | 120/120, ALLDONE. |
| print7s | 15 Nov 00:19 – 16 Nov 12:17 | 314,129,168,640 | box | 360/360, ALLDONE (a/b/c splits). |
| print8 (box) | 16 Nov 20:34 – 18 Nov 18:34 | 1,003,681,002,240 | box | 1,440/1,440, ALLDONE. Word 17 = pierre. Families: print8v 76,616,870,400; print8s 314,129,168,640; print8p 612,934,963,200. This is 72% of the planned print8 space; the remaining 28% was a phone pack that was never confirmed run. |
| focus13 (base) | 17 Nov 2026, 18:54 | 7,036,848 | box | 26/26. Drop-one of 13 Trinity survivors; utopie/vitrine; w300 + page 20–21 pools. Log sum (README stated 7,036,968). |
| focus13A | 17 Nov 2026, 18:58–18:59 | 20,547,072 | box | 52/52. Year widen: vipère/vedette/veston/verser. |
| focus13C | 17 Nov 2026, 18:59–19:00 | 22,058,400 | box | 13/13. 20–21 pick from 101 first-page words. |
| focus13D | 17 Nov 2026, 19:00 | 5,136,768 | box | 13/13. Reverse picture order. |
| overnight A–H | 17 Nov 2026, 22:53–23:09 | 267,800 | box | 338/338, ALLDONE. Likely mostly a subset of focus13 (same drop-one + utopie/vitrine frame, smaller 20–21 pools). |
| Trinity A | 19 Nov 2026, 13:12 | 2,877,120 | box | A1 37,440 + A3 144,000 + A2 2,695,680. AUTHOR_EIGHT checksum hits = 0. |
| Trinity B | 19 Nov 2026, 13:12 | 12 checks (4 sentences) | box | Four fixed 21-word sentences, each tried three ways. Unique sentences: **4**. |

**Class A raw total:** 1,650,435,495,860 (counting Trinity B as 12).

Excluded from this table, though present in `searches.log`: **speedtest** (2,641,751,040, 12 Nov 20:56 SGT) — documented as a C speed-test with dummy Olympic words, so it does not eliminate real hunt phrases. **recheck_p05_t027** (2,032,128,000, 16 Nov 18:29 SGT) — an exact repeat of already-finished `print7p/p05_t027.txt`.

---

## Table B — Full derivation, no checksum gate, confirmed complete, 0 hits

Box runs used Python `derive_addresses` (often 7 workers). “New” counts already subtract phrases the runner skipped as previously tested.

| Run | Date (SGT) | Phrases tested | Where | Notes |
|---|---|---:|---|---|
| G1 | 19 Nov 2026, 14:43 | 40 | box | Loose-12, vision→vitesse, 20 sommaire pairs. |
| G2 | 19 Nov 2026, 14:43 | 40 | box | 15–16 swapped. |
| G3 | 19 Nov 2026, 14:48 | 40 | box | 20–21 swapped. |
| G4 a+b | 19 Nov 2026, 15:18 | 1,040 | box | Drop-one of 13; 20–21 = monnaie/pièce or pièce/métal. |
| G5 a+b | 19 Nov 2026, 16:01 | 3,840 | box | 48 within-picture orders × 2 cover × 20 sommaire × 2 for 20–21. G5a ⊂ later G23. |
| G6 a+b | 19 Nov 2026, 16:06 | 80 | box | 15 = utopie, 16 = vision or vitesse. |
| G7 | 19 Nov 2026, 16:12 | 65,600 | box | 1,640 Olympic year pairs × 2 cover × 20 sommaire. |
| G8 | 19 Nov 2026, 16:20 | 72,160 new (full space 137,760) | box | Same as G7 with 42 sommaire pairs; 65,600 already in G7 were skipped. Unique G7∪G8 = **137,760**. |
| G9 a+b+c | 19 Nov 2026, 17:25 | 300 | box | Cover-first / énergie-monnaie / monnaie-pierre. All new. G9a put monnaie/pierre into 1–12 (contaminated for later J1). |
| G10 | 19 Nov 2026, 17:25 | 6,240 | box | Tight-10 + gap at 11–12. All new. |
| G11 | 19 Nov 2026, 17:48 | 22,280 new (full 22,320) | box | Word 17 open over 558 book words; 40 already tested. |
| G13 | 19 Nov 2026, 18:08 | 311,322 new (full 311,364) | box | 18–19 = 558×558 including repeats. |
| G12 | 19 Nov 2026, 18:33 | 622,616 new (full 622,728) | box | 15–16 = 558×558; 18–19 two pairs only. |
| G14 | 19 Nov 2026, 20:05 | 139,351 new (full 144,060) | box | Clue-pool cross. |
| G15 a+b | 19 Nov 2026, 20:40–21:20 | 7,956,640 | box | 11–12 open over no-pool 446. All new. 15a 1,310,440 + 15b 6,646,200. |
| G16 | 19 Nov 2026, 23:36 | 7,558,808 new (full 7,956,640) | box | 15–16 open over no-pool 446; 397,832 skipped (mostly G12). |
| G18 libre-title | 19 Nov 2026, 23:31 | 28 new (full 32) | box | Small title-order batch. Distinct from the 20 Nov G18. |
| G18 user-rule | 20 Nov 2026, 14:26 | 22,800 | box | U1 / U-all / U-min / Claude A / B prefixes × standard frame. All new. |
| G19 A/B/C | 20 Nov 2026, 14:38–14:39 | 65,600 + 168 + 137,760 | box | **Re-verification only.** G19A = G7; G19C = G7∪G8; G19B ⊂ G19C. No new space. Drop from the de-duplicated total. |
| G20 P1+P2 | 20 Nov 2026, 14:46–14:48 | 591,360 | box | Physique (±énergie) admitted into 1–12; 20–21 from first 12 ch4 words. P1+P2 disjoint. |
| G21 P1+P2 | 20 Nov 2026, 14:54–15:00 | 1,165,920 new | box | Same prefixes as G20; 20–21 widened to 19 ch4 words, new pairs only. |
| W1A | 27 Nov 2026, 14:34 | 3,840 | Termux | No-gate re-check of the same 3,840 W1 prefixes (`nogate.py`). 48/48, 0 hits. New as *address* checks, not as new prefixes. |

**Class B raw total (including G19 and W1A):** 18,747,873.

**Class B de-duplicated (drop G19, keep W1A):** 18,544,345.

Internal new-only already applied for G8, G11–G14, G16, G21, G18-libre.

---

## Table C — Later Termux `--fast` packs, confirmed complete, 0 hits

These used `hunt.py --fast` on the user’s phone. Phrase counts are official dry-run / manifest totals. The first claims for recon15 and recon30–34 (23 Nov ~00:10–04:28 SGT) were **voided** at 05:15 SGT (the runner had started in `~/downloads`, so `hunt.py` never ran). Only the **reruns from `~`**, verified 23 Nov 15:09–15:14 SGT, are counted, once each.

| Run | Date (SGT) | Phrases | Where | Notes |
|---|---|---:|---|---|
| G22 | 20 Nov 2026, 15:08 | 504 | Termux | Cover no-repeat dropped (6 pairs from énergie/monnaie/pierre) × vision/vitesse × 42 sommaire, loose 12 held. ⊂ G23. |
| G23 | 20 Nov 2026, 15:13 | 24,192 | Termux | 48 within-picture orders × the G22 frame. |
| G24 | 20 Nov 2026, 15:31 | 6,459,264 | Termux | 284/284 templates (285 G18 sets after within-picture-run dedup). Exact count from RESULTS.md (STATE_NOW rounded this to ~6.46M). |
| G25 T1+T4+T2+T5+T7+T6 | 21 Nov 2026, ~08:25–22:44 | 8,962,760 | Termux | H1/H3 roster pack, all six ranks. 3,367 templates. |
| G26-a ss+sw+ww | 22 Nov 2026, ~11:48 | 211,680 | Termux | Primary author-year three-block (2,160 templates). Hail-mary tier **not** complete — see Incomplete. |
| I1 | 22 Nov 2026, ~19:17 | 160 | Termux | N1/N2 (mondial + mesure) × standard frame. |
| M1 | 22 Nov 2026, ~23:50 | 80 | Termux | Stamp-in / p151-out H1 × standard frame. |
| recon15 (rerun) | 23 Nov 2026, 15:14 | 916 | Termux | 5/5 labels. Lead D/E. |
| recon30 (rerun) | 23 Nov 2026, 15:09 | 2,400 | Termux | LOOSE+later single swaps + word-17 ±1. |
| recon31 (rerun) | 23 Nov 2026, 15:09 | 22,640 | Termux | J1 back-cover 13–14 + remaining loose later-edition exact-12. Already-tested strings were dropped at build. |
| recon32 (rerun) | 23 Nov 2026, 15:09 | 52,640 | Termux | A1/A2 exact-12 × front/back 13–14. Already-tested dropped at build. |
| recon33 (rerun) | 23 Nov 2026, 15:09 | 724,424 | Termux | One lock off (F3/F4/F2/F5) on 83 picture strings. Gap 4,551/4,731 filled by resume, then ALLDONE. |
| recon34 (rerun) | 23 Nov 2026, 15:09 | 2,106,720 | Termux | Two locks off, 1,421/1,421. One-lock-off slices already in recon33 were dropped at build. |
| recon35 | 23 Nov 2026, 15:37 | 1,040 | Termux | Eye-slip `source` @ p116, 14/14. |
| recon36 | 23 Nov 2026, 15:37 | 21,120 | Termux | Eye-slip × soft 15–21 (Q2/Q3/Q4), 96/96. |
| W1 | 27 Nov 2026, 13:00 | 3,840 | Termux | New 1–14 (`énergie`/`travail`/`physique` in 1–12; 13–14 énergie/monnaie). 48/48. ⊂ W1Y. |
| W1Y | 27 Nov 2026, 14:34 | 3,148,800 | Termux | Same 1–14 hedges, 15–16 opened to 41 Olympic-year pairs. 48/48. |

**Class C raw total:** 21,743,180.

**Class C de-duplicated (drop G22 and W1):** 21,738,836.

Packs already subtracted known overlaps at build time (recon31 vs recon30/G24; recon32 vs classic/recon30/31/G24; recon34 vs recon33 F2/F3/F5). Residual overlap between G25-T1/T2 and later G25 ranks, or between G26-a ss and G25-T6 on locked 20–21, is small relative to the millions and is not fully subtracted.

---

## Incomplete runs (0 hits reported, not confirmed complete)

Not included in the headline “confirmed complete” totals.

| Run | Date (SGT) | Tested so far | Planned | Where | Status |
|---|---|---:|---:|---|---|
| print7p | 13 Nov 22:54 – 16 Nov 20:28 | **548,747,942,400** (864 templates) | 1,200 templates (p08_t025 never finished) | box | Paused / stopped mid-template. Finished templates all 0 hits. Word 17 = accepter; the pierre twin of this family is the completed print8p (960 templates). |
| G17a | 19 Nov 23:36 – 20 Nov 12:40 | **10,996,916** | 11,537,128 remaining (full space 19,493,768, of which 7,956,640 were pre-skipped from G16) | box | Stopped by the user at ~95.3% of the remaining space. No-gate, 0 hits to the checkpoint. G17b never started. |
| G26-a hm | 22 Nov 2026, stopped at `r021_y03_p03` (~70% as reported) | **≈ 95,452** if every template before that file finished (974 × 98). Not confirmed to the template. | 141,120 (1,440 templates) | Termux | Primary ss/sw/ww **did** finish and are in Table C. Do not treat the hail-mary tier as complete. |

---

## Built but never confirmed run, or voided

Do **not** add these to the eliminated total.

- **speedtest** (2,641,751,040, box, 12 Nov): dummy Olympic words, C speed-test only.
- **print7n, print7z, print8n / phone8** (print8 phone share = 373 templates, **391,166,899,200** planned): packs exist; no ALLDONE log and no confirmed user result.
- **print7n_gap** (audit templates): documented as not run.
- **G17b:** never ran.
- **First recon15 / recon30–34 claims** (23 Nov early morning): voided; superseded by the afternoon reruns in Table C.
- Queue items not run as of this tally: G26-c, I2, O1, and any further no-gate check beyond W1A.

---

## Overlaps and de-duplication

Known exact or near-exact repeats (handled in the “best de-duplicated” column):

- G19 is a clean re-run of G7 and G8 (checksum-valid counts match).
- W1 ⊂ W1Y (W1’s vision/vitesse pairs sit inside the 41-year opening).
- W1A uses the same 3,840 prefixes as W1, but is the no-gate address check, so it stays in class B.
- G22 ⊂ G23.
- G5a (énergie/physique, 20 sommaire, 2 cover orders) ⊂ G23.
- `recheck_p05_t027` = already-finished print7p template (excluded from class A).
- Overnight A–H is very likely a subset of the earlier focus13 batches (same drop-one 1–12 and utopie/vitrine, narrower 20–21). Subtracted only in the tight class-A estimate.
- Several recon packs dropped already-tested 1–12 strings at build time (documented in their manifests and in STATE_NOW).

Structural but not exact overlaps, **not** subtracted:

- print8v/s are the word-17=pierre twins of print7v/s (accepter). Different phrases; both count.
- print7 / print7d / print7v / print7s / e8 / outer_v1 / h2_bracket share early 8-image or 7-image hypotheses and some later-slot pools. Some phrases almost certainly appear in more than one family. There is no phrase-level ledger across those C-engine runs, so the class-A total is a **raw (slightly high)** figure.
- G1–G16, G18-libre, and G22–G23 mostly hold the same loose 12 and then open later slots; later groups often subsume earlier ones (G7∪G8 already folds G1/G2/G6-style year/sommaire slices). New-only fields catch some of this; a fully unique class-B figure would be slightly under 18.54M, not enough to change the story.
- G25-T6 already crossed H1 prefixes with author years at locked 20–21; G26-a’s value was opening 20–21, so the ss/locked-20–21 corner overlaps G25-T6.
- Almost all G1–G26 and recon15/30–36 work held a classic-style 1–12. W1/W1A/W1Y are the first completed packs with énergie + travail + physique in 1–12, so they are new ground relative to that block.

---

## Share of the full candidate space

Honestly: **vanishingly small**. These runs test specific readings, not a meaningful fraction of all phrases.

With words 22–24 fixed as `open always win`, the open space for words 1–21 is 2048^21 = 2^231 ≈ **3.5 × 10^69** French prefixes (mapped to English by rank). A standard BIP39 8-bit checksum on that fixed 24-word ending would still leave about 2^223 ≈ **1.4 × 10^67** prefixes.

- 1.65 trillion fingerprint-checked combinations is about **10^−57** of the ungated 21-word space, and about **10^−55** of the 8-bit-checksummed space.
- 18.5 million fully derived phrases is another three orders of magnitude smaller.
- Clue 9, read as a 64-bit fingerprint (2^64 ≈ 1.8 × 10^19 buckets), is a verifier: a pack of millions, or even a trillion, is not expected to contain a random passer. A 0-hit `--fast` run therefore means “this reading did not produce the author’s fingerprint,” not “we exhausted a visible share of BIP39.”

The right way to use these totals is: **these particular hypotheses are exhausted (with the caveats above).** The remaining space is still astronomically large. Further compute on the same 1–12 frame adds almost no coverage. That is why the joint plan after W1Y stopped at a print-copy check rather than another large search.

---

## Sources

- `/workspace/noizat-hunt/STATE_NOW.md`
- `/workspace/noizat-hunt/espior/work/hand_solve_2026-11-19/RESULTS.md` and `runlogs/*summary*.json`, `G17a_checkpoint.json`
- `/workspace/noizat-hunt/espior/work/trinity_batch/RESULTS_2026-11-19.md`
- `/workspace/noizat-hunt/ALICE_handoff_2026-11-20_1615.md`
- `/workspace/noizat-hunt/overnight_2026-11-18.md`, `focus13/README.md`
- Box run logs: `run_print7.out`, `run_print7d.out`, `run_print7v.out`, `run_print7s.out`, `run_print7p.out`, `run_print8_box.out`, `noizat_print8_check.log`, `run_e8_fixed.out`, `run_e8_ch11.out`, `run_focus13.out`, `run_focus13A.out`, `run_focus13C.out`, `run_focus13D.out`, `run_overnight.out`
- `/workspace/noizat-hunt/searches.log` (for outer_v1, h2_bracket, speedtest, recheck, and G-run confirmation). `found_secret` fields were not opened or copied.
- `/workspace/noizat-hunt/split8_manifest.md`
- Pack manifests / READMEs: `g25/`, `g26a/`, `recon31`–`recon36`, `w1/`, `w1y/`
- User-confirmed Termux finishes recorded in STATE_NOW (G22–G26-a, I1, M1, recon15/30–36 reruns, W1, W1A, W1Y)

Tally computed 28 Nov 2026, Asia/Singapore (UTC+8).
