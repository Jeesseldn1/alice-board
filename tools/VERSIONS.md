# Tool versions

Version history, SHA-256 prefix (8 hex) of the exact file in this repo, line count and what changed. File modification times on the box were reset, so dates come from STATE_NOW.md. Compiled binaries are **not** in the repo; build them from source (see `README.md` in this folder).

| Tool | Version | sha256[:8] | Lines | What it is / what changed |
|---|---|---|---:|---|
| `hunt.py` | **v2 hardened (live from 4 Dec 2026, "proposed" 4bf71a53)** | `4bf71a53` | 1283 | Production engine (Python driver + embedded C `fastsolve`). Changes vs v1: engine exit status and a `DONE <done> <total>` line are checked, so a crashed engine can no longer be logged as a finished 0-hit run; `pthread_create` failure is fatal (partial coverage never looks like success); malloc and 64-bit overflow checks; gate "staff" word derived from AUTHOR_EIGHT instead of hard-coded, with a one-per-256-block check; private per-process temp dir and one compile per process (fixes the same-directory race F3). Validated: planted-position test 230/0 and failure-injection tests pass (`texts/analysis/kernel_audit_2026-12-04.md`). |
| `hunt_8ca1a7da.bak.py` | v1 (production until 4 Dec 2026) | `8ca1a7da` | 1239 | Original production kernel used by all runs through the 4 Dec heavy run (q1204, q1204b, slip1, box8, focus13 copies carry this version). Audit found 3 silent-failure paths (F1-F3), none observed in past runs. |
| `nogate.py` | v1 (Python PBKDF2, no gate) | `7f89dd9d` | 80 | Full-derivation, no clue-9 gate; used for W1A and Q2. Never prints a phrase. |
| `fastsolve.c` | v1 (standalone copy) | `73aca84e` | 124 | C fingerprint/gate engine source (embedded copy lives inside hunt.py). |
| `nogate_c/nogate_c.c` | 4 Dec 2026 | `d4d63fe8` | 318 | 4 Dec 01:58. First C full-derivation engine: OpenSSL PBKDF2-HMAC-SHA512 + libsecp256k1 BIP84. Validated against BIP84 vectors and 1000 random phrases; planted-hit test found. ~7k phrases/s at gap 1. |
| `nogate_c/nogate_batch.c` | 4 Dec 2026 | `5e13d861` | 354 | 4 Dec 02:02. Batch variant: many templates per process (block lists), used for Q1INV, Q1, SLIP1; ~7-7.8k/s gap 1, ~1.5k/s gap 5. |
| `nogate_c/nogate_c.c` | **v2, 5 Dec 2026 (seed reuse)** | `f4d4ac3a` | 335 | 5 Dec 2026. `derive_h160` split into `derive_chain` (PBKDF2 + master + m/84'/0'/0'/0, once per phrase) and `derive_child_h160` (one CKD + hash160 per index). Derive failures are counted atomically and printed as a `FAILS n` stdout line before `DONE a b` (DONE format unchanged, so all runners parse as before) plus a stderr WARNING if non-zero. `--one` uses the new path. No checksum gate added. Validation (public/synthetic only): BIP84 vector idx 0/1 correct; 1000 random valid 24-word phrases x idx 0-4 identical to v1 and to bip_utils (0 mismatches); planted hit at idx 3 found at gap 4/5 and missed at gap 3, FOUND file correct; no-hit run prints `FAILS 0` + `DONE n n`. Speed (8 threads, 20k synthetic phrases): gap 1 ~6.1k -> ~7.0k/s (noise), gap 5 ~1.35k -> ~5.9k/s (4.4x). v1 = commit before this change (sha `d4d63fe8`). |
| `nogate_c/nogate_batch.c` | **v2, 5 Dec 2026 (seed reuse)** | `824ee393` | 373 | 5 Dec 2026. Same change as nogate_c.c v2. In `--batch` mode a `FAILS <job> n` line follows each `JOB ...` line (runners ignore unknown lines; JOB format unchanged); single-template mode prints `FAILS n` before `DONE`. Validation as above, plus a 2-job miss list (`MISS`, `FAILS 0`, `BATCHDONE 2`). Speed gap 5: ~1.4k -> ~5.9k/s. v1 = sha `5e13d861`. Known quirk unchanged from v1: on a hit the engine stops early (`DONE` < total), so the batch binary then prints `HIT` and `JOBFAIL ... rc=4`. |
| `termux/nogate_v2_build.sh` | 5 Dec 2026 | `be403c61` | 94 | Termux build + self-test for nogate v2: installs clang/openssl/git/libsecp256k1 (pkg, source build v0.7.1 as fallback), downloads the two v2 sources into `~/nogate_v2/` (never touches existing `~/nogate*`), builds `nogate_c_v2` and `nogate_batch_v2`, runs only the public BIP84 vector `--one` self-test (PASS/FAIL). Fails loudly with the step name. `tools/termux/nogate_v2_PASTE.txt` is the same script wrapped as a one-paste block. Tested on the box (PASS via system lib and via source-build fallback, FAIL path verified); not yet run on Android. |
| `nogate_c/nogate.c` | 4 Dec 2026 | `a667abca` | 34 | 4 Dec 01:58. Small helper source from the first build. |
| `nogate_c/nogate_c.py` | 4 Dec 2026 | `9aeaf3e9` | 132 | 4 Dec 01:59. Python wrapper for nogate_c (single template, `--gap`). |
| `nogate_c/nogate_c_lib.py` | 4 Dec 2026 | `9aeaf3e9` | 132 | 4 Dec 01:59. Shared pack/count helpers (identical to nogate_c.py at creation). |
| `nogate_c/run_ng1.py` | 4 Dec 2026 | `3e5d1378` | 160 | 4 Dec 01:59. NG1 runner (Lead order: w2021, Q5, Q4, Q1INV, Q1, SLIP1 held). |
| `nogate_c/run_ng1_batch.py` | 4 Dec 2026 | `e4d97e74` | 182 | 4 Dec 02:02. NG1 batch version (Q1INV/Q1/SLIP1). |
| `nogate_c/run_ng3.py` | 4 Dec 2026 | `b5909a9d` | 34 | 4 Dec 03:32. NG3: noreserve credits-OUT held + Q4 gap 5. |
| `nogate_c/run_ng4.py` | 4 Dec 2026 | `d184b3d2` | 37 | 4 Dec 03:44. NG4: gap 5 forka noreserve held IN+OUT, then Q1 (16 templates). |
| `nogate_c/run_ng5.py` | 4 Dec 2026 | `39c04b8b` | 188 | 4 Dec 04:43. NG5: resume-safe, loud failures; pass 1 Q1INV gap 5 (900 templates), pass 2 SLIP1 held gap 5 (s01-s23). Logs to ng1_progress.txt and searches.log. **Running at archive time.** |
| `nogate_c/start_ng5_after_ng4.sh` | 4 Dec 2026 | `852353ce` | 26 | 4 Dec 04:43. Waiter: starts NG5 only after NG4 prints ALLDONE with no HIT and no FOUND_SECRET. |
| `nogate_c/run_post_ng1.py` | 4 Dec 2026 | `355cedd8` | 111 | 4 Dec 03:29. NG2: forka noreserve held, reserve credits-OUT under the gate, gap 5 on w2021/Q5. |
| `nogate_c/run_resout_gated.sh` | 4 Dec 2026 | `650d888c` | 17 | 4 Dec 03:29. Gated reserve credits-OUT run. |

## Hardening timeline (hunt.py)

- 12 Nov - 3 Dec 2026: v1 (sha 8ca1a7da) used for every gated run (print7/print8 families, focus13, G22-G26, recon, W1Y, Fork A, SLIP1, Q1-Q5).
- 4 Dec ~03:30 SGT: v2 (sha 4bf71a53) applied as hunt.py; v1 kept as hunt_8ca1a7da.bak.py. F3 overlap reruns (print7p_p06_t017, recheck_p05_t027, print7p_p06_t018) rerun: 0 hits.
- Termux packs: always run from `~` with `~/hunt.py` forced (the 23 Nov VOID incident came from running in `~/downloads`); single in-place counter; resume support; errors shown.

## Pack builders and runners

`tools/pack_builders_and_runners/` holds each pack's generator (`gen*.py`, `build*.py`), dry-run checker and `run_*.sh`; `tools/termux/` holds the paste blocks and READMEs. Template content itself is archived in `tested/packs/`.
