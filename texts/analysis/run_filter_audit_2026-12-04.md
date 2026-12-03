# Alice hunt — run filter audit (4 Dec 2026)

Written 4 Dec 2026, Asia/Singapore (UTC+8). Read-only: no tests were run for this audit. No seed phrases, no FOUND_SECRET contents, and no word lists from hits appear here.

**Question:** are past Alice runs (some at trillion scale) valid cuts, given that some used a “checksum” filter and some did not?

**Short answer:** almost every large run used the clue-9 eight-word gate, not a plain BIP39 checksum. Those zeros are a real cut only if Pierre’s eight checksum words, and our reading of clue 9, are right. The only runs that remain valid if clue 9 is wrong are the no-gate address derivations, about **18.6 million** unique phrases, plus an incomplete slice of G17a. There is no production run whose sole filter was a standard BIP39 checksum of the final 24-word phrase. That kind of filter would actually be unsafe here, because the author said the real 24 has no checksum.

This audit’s category letters follow the user’s request of 4 Dec (t897u). They are **not** the same letters as in `eliminated_tally_2026-11-28.md` (that file’s “Class A” is this file’s category B).

---

## How the engines actually filter

Verified against `/workspace/noizat-hunt/hunt.py`, `fastsolve.c`, `nogate.py`, `slip1/slip1.py`, the Q1204 runners, and the hand-solve / Espior scripts. No tests were executed.

### Standard BIP39 checksum (the `is_valid` / `valid_last` code)

`hunt.py` implements the ordinary BIP39 rule: for 24 words, 256 bits of entropy plus an 8-bit checksum equal to the first byte of SHA-256(entropy). `valid_last(first23)` returns the eight last-word indexes that make a 24-word mnemonic valid, one for each value of the leftover three entropy bits. The built-in self-test checks the 12- and 24-word zero vectors and the BIP-84 address test vectors. That code is standard.

**`solvefile` and `--fast` do not use this as the search gate.**

### What `--fast` / the C engine / default `solvefile` actually do (category B)

Both `hunt.py solvefile --fast` (C engine) and `solvefile` without `--fast` (Python engine, `engine: "python"`) apply the **clue-9 AUTHOR_EIGHT fingerprint**:

`{"alien", "detect", "flip", "gas", "organ", "peasant", "staff", "trigger"}`

A 23-word prefix passes only if its eight BIP39-valid last words are exactly that set (one word in each 256-word English block). That is a ~64-bit check (about 1 in 2^64 prefixes), not the ordinary 8-bit / 1-in-256 BIP39 checksum. SETTLED already states this: “`--fast` / C-engine zeros trust those eight.” The 1 Dec rank check confirmed the eight words *can* form such a set (`index>>8` = 0..7, no collisions). It does not prove they are the author’s real eight.

On a passer, `solvefile` then derives addresses for the template’s 24th-word list (almost always `win`) at `m/84'/0'/0'/0/{i}` and writes a log hit only if the prize address matches. SETTLED: “`win` in `--fast` does not hide a hit.” If the first 23 had matched clue 9 but `win` / the path had been wrong, the log would show `hits > 0` and `address_match: false`. Across every production log opened for this audit, **that never happened**: gate survivors were 0, so those trillion-scale runs never derived an address at all.

`mode: "checksum_only"` in the 3–4 Dec SLIP1 log is still this same clue-9 C-engine gate. The only difference is that SLIP1 does not derive addresses even if a prefix passes. In that run, none passed.

### What no-gate derivation does (category C)

`nogate.py` and the G1–G21 hand-solve runners (`engine: "python-nogate"` or `"python-derive_addresses"` / `"python-derive_addresses-mp7"`, `checksum_required: false`) derive the prize address for **every** enumerated 24-word phrase, including those that fail both BIP39 and clue 9. These are the only runs that unconditionally rule a phrase out. They still assume: path `m/84'/0'/0'/0/0`, gap 1 (index 0 only), empty passphrase, and 24th word `win` (or the template’s finals).

Hand-solve also *counted* how many phrases would have passed ordinary BIP39 with `win` as the last word (`valid_checksum_count`). That count was a side statistic. Those phrases were still all derived. That is not a category A cut.

### Why a plain BIP39 cut of the final 24 would be unsafe

SETTLED and STATE_NOW (29 Nov, first post vs clue 9): the 15 Aug 2024 post says “24 mots (BIP39, no checksum)”. The working reading is that the eight clue-9 words are a temporary 24th used to check words 1–23, and the real 24th is `win`, so the **final phrase is not expected to have a valid BIP39 checksum**. A filter that kept only 24-word phrases ending in `win` that pass `is_valid` would be able to miss the prize. `--fast` does not apply that filter.

---

## Headline totals

All times below are Asia/Singapore (UTC+8). Early untagged C-engine stamps from 12–18 Nov in `searches.log` / `box8/` / `focus13/` line up with UTC (the 28 Nov tally already converted them, e.g. speedtest `12:56` → 12 Nov 20:56 SGT). Stamps that already say SGT or UTC were converted. Untagged 3–4 Dec stamps are treated as SGT (box-local; they match the SETTLED night-of-3-Dec window). `q1204b`’s runner wrote ALLDONE at 4 Dec 02:09:05 SGT; its `searches.log` stamps are 00:24–00:39 the same day. Labels were complete and unique either way.

Zero production records in the logs below have `hits > 0`, `address_match: true`, or a logged `found_secret` (FOUND_SECRET files were not opened). Encrypt-review end-to-end fixtures, which plant dummy hits, were excluded.

| Category | What it is | Confirmed complete, 0 hits | If clue 9 is wrong |
|---|---|---:|---|
| **A. Plain BIP39 checksum only** | Filter on a standard 8-bit checksum of the final 24 | **None** (0 phrases) | Not used. If it had been used on phrases ending in `win`, it would not be a safe cut (see above). |
| **B. Clue-9 AUTHOR_EIGHT gate** | `--fast` / C engine / default `solvefile` / SLIP1 `checksum_only` | **≈ 1,670,122,193,988** template combinations (about **1.670 trillion**), of which ≈ 1,669.84 billion are on-box logs and ≈ 285.4 million are Termux packs reported in STATE_NOW | **Not a valid cut.** The real phrase would have been skipped. |
| **C. Full address derivation, no filter** | `nogate.py` / hand-solve `checksum_required: false` | **18,617,145** unique phrases fully derived (raw 18,820,673 if G19’s re-run is counted) | **Still a valid cut** (for those phrases, under the path / gap / passphrase / word-24 assumptions below). |
| **D. Unclear** | Engine or filter not recoverable | **0** after shadow-log and label de-duplication | — |

Incomplete slices (0 hits reported, not in the “confirmed complete” totals): print7p **548,747,942,400** (864 of 1,200 templates); SLIP1 G25-T7 **3,981,148,160** (44 of 690 slots, stopped on purpose); G17a no-gate **10,996,916** of a larger planned space; G26-a hail-mary ≈ **95,452**. In progress on the user’s phone as of t895u, no result on this box: Q1INV **3,791,424** (clue-9 `--fast`).

---

## Category A — plain BIP39 checksum only

**No production hunt run used this as its only filter.**

`is_valid` / `valid_last` exist, are standard, and appear in self-test, in hand-solve’s side counts, and in Trinity B’s four fixed sentences (those four 23-word lines were address-checked against each of their eight ordinary BIP39 last words and against `win`; none matched the prize, and their eight last words were not AUTHOR_EIGHT). That last check is a tiny category C derivation, not a large checksum-only cut.

If conversation shorthand called `--fast` or SLIP1 “checksum-only,” that meant the clue-9 gate. It is category B.

---

## Category B — clue-9 filter (valid only if the eight words and our reading of clue 9 are right)

A 0-hit result here means: no prefix in the template space produced exactly Pierre’s eight last words (and, except for SLIP1, no such prefix then derived the prize address with `win`). Over ~1.67 trillion complete combinations the expected number of *accidental* fingerprint passers is about 10^−7. These runs almost never address-check anything. They clear a *reading*, not a visible share of BIP39.

### B1. On-box, confirmed complete, unique labels, 0 hits

Cross-log label de-duplication applied (print8v had three reruns of t001/t060/t120, dropped; focus13/overnight had 364 duplicate labels, dropped; Trinity A/B were logged in both `searches.log` and `espior/engine/searches.log`, counted once). Dummy and exact-repeat runs are listed separately and are not in this subtotal.

| Run | Date (SGT) | Phrases | Templates | Log | Notes |
|---|---|---:|---:|---|---|
| print8p | 17 Nov 09:18 – 18 Nov 18:34 | 612,934,963,200 | 960 | box8/searches.log | Word 17 = pierre. Part of the print8 box family. |
| print7s | 15 Nov 00:19 – 16 Nov 12:17 | 314,129,168,640 | 360 | searches.log | ALLDONE. |
| print8s | 16 Nov 22:16 – 17 Nov 09:18 | 314,129,168,640 | 360 | box8/searches.log | Pierre twin of print7s. |
| print7d | 13 Nov 01:42 – 13 Nov 18:53 | 137,910,366,720 | 120 | searches.log | ALLDONE. |
| print7v | 13 Nov 18:54 – 13 Nov 22:54 | 76,616,870,400 | 120 | searches.log | ALLDONE. |
| print8v | 16 Nov 20:33 – 16 Nov 22:16 | 76,616,870,400 | 120 | box8/searches.log | After dropping 3 reruns (extra 880,588,800 not counted). |
| e8_ch11 | 13 Nov 00:18 | 54,867,456,000 | 1 | searches.log | 20–21 = ch11 inorder-10. |
| print7 | 13 Nov 00:51 – 13 Nov 01:14 | 45,970,122,240 | 120 | searches.log | Word 17 = accepter family. ALLDONE. |
| e8_fixed | 12 Nov 23:37 | 14,631,321,600 | 1 | searches.log | 8-image fixed counts; word 17 = pierre. |
| SLIP1 (complete bases) | 3 Dec 23:46 – 3 Dec 23:58 | 15,254,921,216 | 12,765 | slip1/searches.log | Single-slot slip, clue-9, **no derivation**. Breakdown below. |
| Q3 credits-IN | 3 Dec 23:51 – 4 Dec 00:03 | 1,817,192,832 | 1,024 | q1204/searches.log | p291 N=23 × Q1 frame. `--fast` then derive-on-survivors; survivors 0. Path `m/84'/0'/0'/0/0`, gap 1. |
| Q3out credits-OUT | 4 Dec (ALLDONE 02:09:05) | 1,817,192,832 | 1,024 | q1204b/searches.log | Same pool, credits-OUT order. Survivors 0. |
| h2_bracket | 12 Nov 21:23 | 1,741,824,000 | 1 | searches.log | Early wide template. |
| outer_v1 | 12 Nov 21:12 | 829,440,000 | 1 | searches.log | Early wide template; real, not the dummy speed test. |
| Q3res reserve-21 | 4 Dec (ALLDONE 02:09:05) | 395,041,920 | 1,024 | q1204b/searches.log | p291 + classic 14 reserve, Q1 frame. Survivors 0. |
| Espior everand + duality + ranksort + attr8 | 17 Nov 23:22 – 18 Nov 00:09 | 111,156,864 | 255 | espior/engine/searches.log | C-engine `--fast`, path `/0/0`, gap 1. Not in the 28 Nov table. Shadow rows in `espior/searches.log` (no `engine` field) are the same work and were not double-counted. |
| focus13 C / A / base / D | 17 Nov 18:54 – 19:00 | 54,779,088 | 104 | focus13/searches.log | 13+52+26+13 templates. Matches the 28 Nov counts after de-dup. |
| Q1 | 3 Dec 23:51 | 4,892,160 | 16 | q1204/searches.log | Fork A N=16 × wide 18–21 frame. Survivors 0. |
| Trinity A | 19 Nov 13:12 | 2,877,120 | 3 | searches.log + espior/engine | A1 37,440 + A3 144,000 + A2 2,695,680. AUTHOR_EIGHT hits 0. Counted once. |
| Q4 | 3 Dec 23:51 | 873,600 | 1 | q1204/searches.log | Back-cover 13–14 on Fork A N=16. |
| overnight A–H | 17 Nov 22:53 – 23:09 | 267,968 | 339 | focus13/searches.log | Likely a subset of focus13 (narrower 20–21). 28 Nov had 267,800 / 338; unique labels here give one extra 168-combo row. Negligible. |
| Q5 | 3 Dec 23:51 | 14,560 | 1 | q1204/searches.log | Word 17 = adopter. |
| Trinity B oaw + any8 | 19 Nov 13:12 | 8 | 8 | searches.log + espior/engine | Four fixed sentences, AUTHOR_EIGHT gate, 24 = `win` or 24 ∈ {win}+AUTHOR_EIGHT. The `validlast` third way is category C, below. |

**On-box complete B subtotal: 1,669,836,782,008.**

SLIP1 complete breakdown (all `mode: checksum_only`, `address_match` left unset, 0 gate survivors):

| Base | Phrases | Slots / labels |
|---|---:|---:|
| Fork A | 11,630,018,560 | 69 |
| recon32 | 2,236,252,160 | 7,498 |
| recon31 | 956,252,160 | 2,944 |
| W1 | 169,082,880 | 1,104 |
| G25-T1 | 105,676,800 | 690 |
| recon30 | 101,089,280 | 253 |
| recon15 | 38,936,576 | 115 |
| held | 7,045,120 | 23 |
| I1 | 7,045,120 | 46 |
| M1 | 3,522,560 | 23 |
| **SLIP1 complete** | **15,254,921,216** | **12,765** |

print8 box complete (v+s+p) = 1,003,681,002,240, matching the 28 Nov tally.

### B2. Termux packs, confirmed complete in STATE_NOW, searches.log not on this box

These used `hunt.py --fast` on the user’s phone. Counts are official dry-run / manifest / user-confirmed totals. The first recon15 / recon30–34 claims on 23 Nov morning were voided (runner started in `~/downloads`, `hunt.py` never ran). Only the afternoon reruns from `~` count.

| Run | Date (SGT) | Phrases | Notes |
|---|---|---:|---|
| G22 | 20 Nov 15:08 | 504 | ⊂ G23. |
| G23 | 20 Nov 15:13 | 24,192 | 48 within-picture orders. |
| G24 | 20 Nov 15:31 | 6,459,264 | 284/284 templates. |
| G25 T1+T4+T2+T5+T7+T6 | 21 Nov 08:25–22:44 | 8,962,760 | H1/H3, 3,367 templates. |
| G26-a ss+sw+ww | 22 Nov ~11:48 | 211,680 | Primary author-year three-block. Hail-mary not complete. |
| I1 | 22 Nov ~19:17 | 160 | N1/N2. |
| M1 | 22 Nov ~23:50 | 80 | Stamp-in / p151-out. |
| recon15 (rerun) | 23 Nov 15:14 | 916 | 5/5. |
| recon30 (rerun) | 23 Nov 15:09 | 2,400 | |
| recon31 (rerun) | 23 Nov 15:09 | 22,640 | |
| recon32 (rerun) | 23 Nov 15:09 | 52,640 | |
| recon33 (rerun) | 23 Nov 15:09 | 724,424 | Resume filled a 4,551/4,731 gap, then ALLDONE. |
| recon34 (rerun) | 23 Nov 15:09 | 2,106,720 | 1,421/1,421. |
| recon35 | 23 Nov 15:37 | 1,040 | 14/14. |
| recon36 | 23 Nov 15:37 | 21,120 | 96/96. |
| W1 | 27 Nov 13:00 | 3,840 | 48/48. ⊂ W1Y. |
| W1Y | 27 Nov 14:34 | 3,148,800 | 48/48, years-open. |
| Fork A soft A0 | 2 Dec 12:38 | 263,667,200 | 259 labels logged on the phone after a failed first start (old `hunt.py` without `solvefile`). Planned manifest total 160+14,560+291,200+216,332,480+47,028,800. STATE_NOW rounded this to ~263.7M. |
| w2021 | 3 Dec 10:10 | 1,600 | 10/10. Words 20–21 over {énergie, physique, source, travail, chaleur} on the held 1–12. |

**Termux complete B subtotal: 285,411,980** (includes G22 and W1, which are subsets of G23 and W1Y).

**Category B confirmed-complete total: 1,670,122,193,988.**

### B3. Incomplete, dummy, repeat, or never confirmed (not in the complete total)

| Run | Phrases | Status |
|---|---:|---|
| print7p | 548,747,942,400 (864 templates) | Incomplete. Planned 1,200; p08_t025 never finished. Finished templates 0 hits. 13 Nov 22:54 – 16 Nov 20:28 SGT. |
| SLIP1 G25-T7 | 3,981,148,160 (44 slots) | Stopped on purpose as redundant. 3 Dec 23:58 – 4 Dec 00:01 SGT. 0 survivors. |
| G26-a hail-mary | ≈ 95,452 | Termux, stopped at `r021_y03_p03` (~70% of 141,120). Not confirmed to the template. |
| Q1INV (phone, in progress) | 3,791,424 planned (900 templates) | User started this after t894u/t895u. Reversed picture order, no overlap with box Q1. Engine: `--fast` (clue-9, then address-check survivors). No result on this box as of this audit. |
| print8 phone share (print8n / phone8) | 391,166,899,200 planned | Pack exists; no ALLDONE and no confirmed user result. |
| print7n, print7z | — | Packs exist; never confirmed run. |
| speedtest | 2,641,751,040 | Dummy Olympic words, 12 Nov 20:56 SGT. Excluded. |
| Espior speedtest | 4,822,272 | Two labels, dummy. Excluded. |
| recheck_p05_t027 | 2,032,128,000 | Exact repeat of a finished print7p template. Excluded. |

Rerun records dropped from unique counts: 373 extra log lines, 891,794,072 combinations (mostly the print8v three-template rerun and focus13/overnight repeats).

---

## Category C — full address derivation, no filter (valid regardless of clue 9)

Every phrase below was derived at `m/84'/0'/0'/0/0` against the prize address, empty passphrase, 24th word `win` unless noted. `checksum_required` is false. 0 address matches. No FOUND_SECRET.

“Tested” is the number actually derived (some runners skipped phrases already tested and logged `new_only` / a lower `tested` than `combinations`).

| Run | Date (SGT) | Combinations | Actually derived | Notes |
|---|---|---:|---:|---|
| G15 a+b | 19 Nov 20:40–21:20 | 7,956,640 | 7,956,640 | 11–12 open over no-pool 446. All new. |
| G16 | 19 Nov 23:36 | 7,956,640 | 7,558,808 | 15–16 open over no-pool 446; 397,832 skipped (mostly G12). |
| G21 P1+P2 | 20 Nov 14:54–15:00 | 1,165,920 | 1,165,920 | G20 prefixes; 20–21 widened to 19 ch4 words, new pairs only. |
| G12 | 19 Nov 18:33 | 622,728 | 622,616 | 15–16 = 558×558. |
| G20 P1+P2 | 20 Nov 14:46–14:48 | 591,360 | 591,360 | Physique (±énergie) in 1–12; 20–21 from first 12 ch4 words. |
| G13 | 19 Nov 18:08 | 311,364 | 311,322 | 18–19 = 558×558. |
| G19 A/B/C | 20 Nov 14:38–14:39 | 203,528 | 203,528 | **Re-run of G7 and G8.** Drop from the unique total. |
| G14 | 19 Nov 20:05 | 144,060 | 139,351 | Clue-pool cross. |
| G8 | 19 Nov 16:20 | 137,760 | 72,160 | 42 sommaire pairs; 65,600 already in G7 skipped. |
| Q2 | 3 Dec 23:52–23:52 | 72,800 | 72,800 | `nogate.py`. A0-reserve 91 twelves × held 160 + 8 pairs. Independent of clue 9. |
| G7 | 19 Nov 16:12 | 65,600 | 65,600 | 1,640 Olympic year pairs. |
| G18 libre + user-rule | 19 Nov 23:31 and 20 Nov 14:26 | 22,832 | 22,828 | Two batches. |
| G11 | 19 Nov 17:48 | 22,320 | 22,280 | Word 17 open over 558. |
| G10 | 19 Nov 17:25 | 6,240 | 6,240 | Tight-10 + gap at 11–12. |
| W1A | 27 Nov 14:34 | 3,840 | 3,840 | Termux `nogate.py` on the same 3,840 W1 prefixes. **Not in a box searches.log;** counted from STATE_NOW. New as *address* checks, not as new prefixes. |
| G5 a+b | 19 Nov 16:01 | 3,840 | 3,840 | 48 within-picture orders. |
| G4 a+b | 19 Nov 15:18 | 1,040 | 1,040 | |
| G9 a+b+c | 19 Nov 17:25 | 300 | 300 | |
| G6 a+b | 19 Nov 16:06 | 80 | 80 | |
| G1, G2, G3 | 19 Nov 14:43–14:48 | 120 | 120 | 40 each. |
| Trinity B validlast | 19 Nov 13:12 | 4 sentences × (8 BIP39 last words + `win`) | 36 derivations | Fixed 23-word sentences; ordinary `valid_last` plus `win`, then derive. Not AUTHOR_EIGHT. No address match. |

**Raw C (including G19 and W1A and Q2): 18,820,673** derived (W1A 3,840 sits only in STATE_NOW; box logs alone derive 18,816,833 including G19 and Q2).

**Unique C (drop G19, keep W1A and Q2): 18,617,145.** Trinity B’s 36 derivations are negligible on top of that.

### C incomplete

| Run | Derived so far | Planned | Status |
|---|---:|---:|---|
| G17a | 10,996,916 | 11,537,128 remaining (full space 19,493,768, of which 7,956,640 were pre-skipped from G16) | Stopped by the user 20 Nov 12:40 SGT at ~95% of the remaining space. No-gate, 0 hits to the checkpoint. Not in `searches.log` as a finished record. G17b never started. |

---

## Category D — unclear

**0 runs remain unclear** after reading the code and de-duplicating logs.

`espior/searches.log` has 260 rows with no `engine` field (everand, duality_cover, attr8_dual, ranksort). Those are a shadow log written by `run_espior.sh` while the same templates were run with `engine/hunt.py solvefile --fast`. The C-engine copies in `espior/engine/searches.log` are the authoritative records and are in category B. Encrypt-review `searches.log` files are planted end-to-end tests, not hunt cuts.

---

## Settings that could have missed a hit even when the filter is right

These apply on top of the category B / C split. None of them is a reason to throw out a no-gate zero on the intended path; they are the residual ways a derived 0 could still miss.

1. **Derivation path and gap.** Production address checks used `m/84'/0'/0'/0/0` and `gap=1` (index 0 only). That is the settled target path. If the prize sits at a later index, a different account, or a different script path, every category C zero and every post-gate address check would miss. `solvefile`’s default path template is `m/84'/0'/0'/0/{i}` with default gap 1, which is the same single address. The older `solve` command defaults to gap 5, but the logged G-runs passed gap 1 explicitly.

2. **Passphrase.** All logged runs used an empty passphrase.

3. **Words 22–24.** Held as `open always win` in every run above. The `always` / `open` swap has never been run (dropped by the user, 2 Dec t811u). On category B, a wrong 24th word would only matter after a clue-9 passer; we had none, so this did not hide a B-gate hit. On category C, a wrong 24th word would make the derived address the wrong one, so those zeros would not clear the first 23 with a different ending.

4. **SLIP1 `checksum_only`.** Even a real clue-9 passer would not have been address-checked. In the event, survivors were 0, so this did not hide an address match. Any future checksum-only survivors still need a separate address pass.

5. **French → English by 1-based rank.** Settled, and the conversion audit is recorded as PASS. If that mapping were wrong, every run would be testing the wrong English phrases.

6. **Wrong picture words or the wrong 1–12.** A valid filter can still clear only the template it was given. SETTLED already warns that most later-slot zeros sat on the classic 1–12, so they do not clear 15–24 if 1–12 is wrong. The live risks named on 4 Dec are print-vs-ebook pictures, the clue-9 eight, and 22–24.

---

## What is actually “safe,” and what is at risk if clue 9 is wrong

**Safe even if clue 9 is wrong (or misread):** the category C derivations — about **18.62 million** unique phrases fully compared to the prize address, plus G17a’s unfinished **10,996,916**. That includes G1–G16, G18, G20–G21, W1A, and Q2. It is three orders of magnitude smaller than the fingerprint totals, and it is the only figure that “rules a phrase out” with no dependence on Pierre’s eight words.

**Safe only if clue 9’s eight words are the real checksum set:** the category B total, about **1.670 trillion** complete template combinations (and the incomplete print7p / SLIP1-T7 / G26-a hm / in-progress Q1INV slices). A 0 there means “this reading did not produce the author’s fingerprint,” not “we exhausted a visible share of BIP39.” If the eight words are wrong, **every one of those trillion-scale zeros is an invalid cut**, and the real phrase may sit inside a space we already “cleared.”

**Not a safety net we have already used:** a plain BIP39 checksum of the final 24-word phrase. We did not run the big jobs that way, and given “no checksum” on the real 24, we should not treat that filter as automatically valid.

**What this does not change:** the 28 Nov overlap caveats still hold. print7 / print7d / print7v / print7s / print8 twins / e8 / outer / h2 share early 8-image or 7-image hypotheses, so the raw 1.67 trillion slightly over-counts unique phrases. G22 ⊂ G23, W1 ⊂ W1Y, G19 = G7∪G8, overnight is likely inside focus13. Those overlaps do not move the headline: almost all of the compute is a clue-9 verifier, and only ~18.6 million phrases have been unconditionally derived.

---

## Sources

- `/workspace/noizat-hunt/SETTLED.md` (read first)
- `/workspace/noizat-hunt/STATE_NOW.md` (Termux confirmations: G22–W1Y, Fork A, w2021, W1A, Q1INV in progress, voided then rerun recon15/30–34)
- `/workspace/noizat-hunt/eliminated_tally_2026-11-28.md` (earlier tally; category letters differ; figures through 28 Nov re-checked against the logs)
- Code: `hunt.py` (`is_valid`, `valid_last`, `run_fast`, `cmd_solvefile`, `derive_addresses`, `AUTHOR_EIGHT`), `fastsolve.c`, `nogate.py`, `slip1/slip1.py`, `q1204/run_gated.sh`, `q1204/run_q2.sh`, `q1204b/run_gated.sh`, `espior/run_espior.sh`, `espior/work/trinity_batch/run_batches.sh` and `RESULTS_2026-11-19.md`, `espior/work/hand_solve_2026-11-19/run_hand_solve.py` (`PATH = m/84'/0'/0'/0/0`)
- Logs (unique-by-label; shadow `espior/searches.log` and encrypt-review fixtures not counted as extra cuts): `searches.log`, `box8/searches.log`, `focus13/searches.log`, `slip1/searches.log`, `q1204/searches.log`, `q1204b/searches.log`, `espior/engine/searches.log`
- Pack notes: `forka/README.md`, `packs/q1inv/README.md`, `w2021/README.md`

Audit computed 4 Dec 2026, Asia/Singapore (UTC+8).
