# hunt.py kernel audit: could it MISS the real phrase? (4 Dec 2026)

Scope: `/workspace/noizat-hunt/hunt.py` (sha256 prefix **8ca1a7da**, unchanged; every `hunt.py` copy in q1204, q1204b, box8, focus13, slip1, audit and espior/engine has the same prefix). All tests and artefacts are in `/workspace/noizat-hunt/audit_kernel/`. No real search was run. Every phrase used was a planted test phrase. The tests ran on a copy in `audit_kernel/work*/` that differs from production by exactly 3 lines: `STAFFW` and `AUTHOR_EIGHT` are made overridable so a planted phrase can stand in for Pierre's eight. The diff is `audit_kernel/test_patch_vs_production.diff`.

## Bottom line

**Nothing found that makes the search logic itself skip or lose a phrase.** The word lists, bit packing, checksum gate, staff prefilter, template parser (alt, perm, pick, inorder, seq eager and lazy), the C engine and `derive_addresses` all behaved correctly in every test (more than 6,000 planted-phrase runs, 0 misses).

There are **three silent-failure paths**. In each, the program can report "0 hits, finished" and log the template as done when the work was not fully done. I reproduced all three artificially. I found no evidence they happened in past runs (see "Past runs"). They are the real remaining kernel risk, and they are cheap to close. There is also one wrapper gap that matters if a gate survivor ever appears.

Assumption outside the code: the whole 1.65T of zeros still rests on clue 9 and Pierre's eight words (`AUTHOR_EIGHT`). This audit cannot test that.

## Findings, by severity

### F1. MEDIUM (silent). The C engine's failure is swallowed, so an incomplete run is logged as a finished, 0-hit run
- `run_fast()` never checks the engine's exit status. In lazy `seq` mode it also sends the engine's stderr to /dev/null (`quiet=True`).
- Any engine death returns `hits=[]`. That includes a segfault, an OOM kill, "open: No such file" for `blocks.bin`, or a failed `malloc` (the code never checks it). The caller prints `finished. hits: 0`, exits 0, and calls `log_search`. The label is then logged as complete, so resume skips it.
- Evidence (`t8_failures.out`): a fake engine that exits 139 gave `rc=0, finished. hits: 0`, and `searches.log` recorded the run as complete. A planted phrase present in that template was not found. Exit 2 (blocks.bin vanished) behaved the same.
- Fix: check `p.wait()`, and have the engine print `DONE <outer_done> <outer_total>` that Python compares. Details are in `proposed/hunt_kernel_hardening.diff`. With the fix both fake failures give `rc=1` with an engine-failed message, and the label is NOT logged (`t8_failures_prop.out`).

### F2. MEDIUM-LOW (silent, environment-dependent). `pthread_create` failure is unchecked and silently drops 1/N of the search space
- `main()` ignores the return value of `pthread_create`. The outer index space is split by stride (thread t does `o = t, t+N, ...`). If one thread fails to start, e.g. a thread cap on Android/Termux or low memory, everything on that thread's stride is never searched. The unstarted thread's `pthread_t` is then joined as garbage, which in my test did not crash.
- Evidence (`t8c_threadfail.out`): an LD_PRELOAD shim made the 3rd of 8 `pthread_create` calls fail. Of 16 outer indexes, 2 were missed (indexes 2 and 10, exactly index % 8 == 2). The run still printed `finished. hits: 0` with rc 0. The failure is not visible through the logged rate either: with 7/8 of the work done in the same wall time, the apparent rate rises only about 14%.
- Probability: low on the box, never observed. I cannot rule it out for phone runs. If creation fails at the very first thread, there is no output at all.
- Fix: check the return value, count started threads, and use the DONE line from F1 (`outer_done == outer_total`). With the fix the same shim gives `rc=1` and no finish line (`t8c_threadfail_prop.out`).

### F3. LOW-MEDIUM. Concurrent runs in the same directory share `fastsolve.c`, `fastsolve` and `blocks.bin`
- `run_fast()` writes the same three fixed files in `HERE` on every call. Two processes in one directory race.
- Measured (`t11_race_k3.out`): 3 simultaneous runs, 20 rounds, 14 of 60 crashed. The errors were `Text file busy` (4) and `PermissionError` on exec (10). With 0.3 s of start jitter, 3 of 75 crashed. With 1.0 s of jitter, 0 of 75 crashed. All of these crashed loudly (rc 1, no log entry). I did not catch a silent loss in 210 runs.
- A silent variant is theoretically possible: another process runs `os.remove(blocks.bin)` between this process's write and the engine's `fopen`. The engine then exits 2, which F1 hides.
- Past runs: the box wrappers run templates one at a time. `q1204` and `q1204b` are separate directories. In the main `searches.log` I found exactly one set of overlapping runs: `print7p_p06_t017`, `recheck_p05_t027` and `print7p_p06_t018` on 4 Dec around 10:27 to 10:29 (box clock). Their rates (2.0 to 2.4e7/s, versus 3.7e7/s alone) match three real jobs sharing the CPU. All three logged 0 hits. If you want a belt-and-braces check, rerunning those three takes about 100 s (about 3.4e9 combinations). The other overlap flagged was a 129,610 s timer jump on one record, which is a clock artefact, not concurrency.
- Fix: private per-process temp dir and a single compile per process (`_fs_exe()` in the proposal). `t11_race_prop.out`: 0 failures.

### F4. LOW (wrapper). The Termux pack silently ignores a clue-9 gate survivor that does not match the address
- If `hits>0` but `ADDRESS MATCH` is absent, the pack just continues and ends with `ALLDONE ... No hit`. Reproduced with a stub (`t10_wrapper.out`).
- Past impact: none. Every `hits` value in all `searches.log` files is 0 and no log has an address match (`hits>0: []`). The box wrappers do flag survivors (`gate-survivors=`).
- Why it still matters: a survivor with no address match would mean the gate passed but the final word, path or index is wrong. That is the most informative result possible, and the phone would hide it.
- Fix: `proposed/q1inv_PASTE_proposed.txt` stops with `survivor: <template>`. Tested with the stub (`t10b_wrapper_prop.out`).

### F5. LOW (wrapper). The pack accepts any `hunt.py` that supports `solvefile`
- The pack never checks the version, and does not ship `hunt.py`. A stale phone copy would be used. The proposal adds a sha-prefix check (8ca1a7da, or the hardened version's prefix once adopted). With the check the stub was refused (`t10b_wrapper_prop.out`).
- The resume logic itself is sound: labels are matched with an exact full-line match, the template-total guard fired correctly, resume skipped 3 pre-logged labels and ran 897 (`t10_wrapper.out`). Its weakness is F1: a failed run is logged as done.

### F6. PERFORMANCE only (not a miss). `run_fast` builds the engine input with quadratic `blob +=`
- 25k entries took 1.8 s, 100k took 9 s, 200k took 39 s, and a 1.2M-entry list ran over 4 minutes (I killed it). `b"".join` takes 0.13 s for 200k (`t9_blob_scaling.out`). Templates with a very large single block (more than about 100k options after merging) will be slow. The runs logged in `searches.log` completed, so past results are unaffected.
- The engine is also recompiled on every `run_fast` call, because the .c file is rewritten each time. That is harmless but slow for lazy `seq`.

### F7. LOW (not silent in practice). The language of an un-prefixed word is set by the block's first position
- `resolve()` uses `p0 <= 21` for the whole block. A block spanning 21 and 22 with an English word and no `en:` fails loudly if the word is not French (`'open' ... not in the fr list`). It would silently map to the French index only for the 123 words present in both lists (e.g. "abandon", "angle").
- Of 14,220 templates on the box, 0 have a block crossing 21/22 (counted), so past runs are unaffected. The proposal makes the template exit unless every word in such a block is prefixed.

### F8. INFO. The staff prefilter is sound
- `staff` is in the hard-coded `AUTHOR_EIGHT`. The eight words sit in eight different 256-word blocks: alien 0, detect 1, flip 2, gas 3, organ 4, peasant 5, staff 6, trigger 7. So the prefilter (`sha(v<<3 | 6)[0] == 160`) is exactly the b=6 component of the full 8-way gate. It is a necessary condition for the gate, so it never removes a true gate pass. It passes about 1/256 of phrases and the remaining 7 components run only on those.
- In C the same logic is `expected[i>>8] = i & 255`. That works only because the eight are in distinct blocks, which they are (and must be for any gate pass to be possible).
- Fragility, not a bug: nothing asserts `staff in AUTHOR_EIGHT` or distinct blocks. If someone edits `AUTHOR_EIGHT` without editing the staff line, every run would silently find nothing. The proposal derives and asserts both.
- Full-gate planted tests with all 8 members in the staff role (sb = 0 to 7) passed on both engines.

### F9. INFO. Coverage limits that are by design (known, not bugs)
- The address check runs only for gate survivors, on one path (`m/84'/0'/0'/0/0`) and one index, with the final word taken from the template (`win`). `report_match` overwrites FOUND_SECRET.txt (O_TRUNC) if there were two matches.
- `ckd` ignores the BIP32 invalid-child case (IL ≥ n or k = 0). The chance is about 2^-127, so it is irrelevant.
- `outer_total` is a uint64 product and could overflow past 1.8e19 combinations, which is unreachable (the `--fast` limit is 5e10 without `--force`). The proposal adds an overflow guard anyway.

### F10. INFO (corpus, not kernel). Re-tokenising the Everand OCR text does not reproduce the 558 list exactly
- Using the same tokenizer `cmd_extract` uses on `everand/text/p*.txt` gives 559 distinct list words. It finds `sentence, station, tarder, tension, texte` that are not in `book_bip39_exact_558.tsv`. It does not find `exécuter, fortune, recruter, évaluer` that are in the TSV. This is probably curation or OCR versus the screenshot readings, and I did not investigate it. The accent and normalisation mapping is not the cause: see "What was verified clean".

## What was verified clean (with evidence)

| Area | Test | Result |
|---|---|---|
| Word lists | byte-identical to the official bitcoin/bips english.txt and french.txt (`t1_wordlists.out`); 2048 unique each | OK |
| `fold()` / accents | 0 folded collisions in either list; every French word round-trips from NFC, NFD, NFKD, UPPER, Capitalised and padded forms; no list word keeps a non a-z character after folding | OK |
| French→English mapping | 1-based rank = index+1; all 558 TSV rows match rank and English word; énergie 670→father, accepter 23→actress, vision 2018→wire, vitesse 2022→witness | OK |
| Ligatures (œ, æ) | no French list word contains one, so book words like cœur and œuvre can never be list words and no list word is lost to them | OK |
| Template keywords | `perm pick inorder alt seq` are not words in either list | OK |
| BIP39 checksum / valid_last | 300 random prefixes: `valid_last` and `is_valid` agree with a from-scratch spec implementation; python-mnemonic accepts the reference words | OK |
| `derive_addresses` | BIP84 vectors idx 0 and 1 (`bc1qcr8te4…fyu`) pass; 200 random 24-word phrases × 5 paths (including `84h`/`0H` spellings and an `m/0'/1/2'` path) equal a from-scratch BIP32/84; 15 phrases equal bip_utils; passphrase works; `pubkey()` equals the reference incl. edge scalars (1, n−1, 2^255…) | OK |
| TARGET | valid bech32 (checksum), witness v0, 20-byte program | OK |
| ripemd160 | python fallback equals hashlib on 180 inputs and also yields the BIP84 vector (matters if Termux's OpenSSL lacks ripemd160) | OK |
| C sha256 / limb order | the production C source compiled with `-Wall -Wextra` (0 warnings); 400,009 messages (including 0, 2^64±1, 2^192±1, all-ones): `sha_first_byte` and every b-variant equal hashlib | OK |
| Bit packing | `(23-p)*11` shifts: planted phrase with the open slot at each position 1..23 over the full 2048-word pool, with random, all-2047, all-0 and alternating prefixes: 230 runs, both engines, hits=1 and address match each time. This covers every 64-bit limb straddle | OK |
| Block types | alt, perm (k=6), pick (4of9, 5of11, 4of20, 6of10, 8of8), inorder (5of12), seq, at start positions 1 to 20 and ending at 23, python and C: 255 runs, 0 misses, totals equal the analytic count (`t5_blocks.out`) | OK |
| Multi-block mix | pick4of9 × perm4 × alt20 × pick3of8 (487M combinations) found by C | OK |
| seq counting/streaming | `seq_count` / `gen_seq` equal a brute-force enumerator on 6 cases; every one of 432 allowed sequences planted at 3 positions was found by python eager and python lazy (`SEQ_EXPAND_LIMIT=0`), with C sampled; disallowed orders correctly not found; a real 18.4M-sequence lazy case (above the real 200,000 limit) found at positions 1 and 17 on C (`t6_seq.out`) | OK |
| Threads / chunks | 7 thread counts (1, 2, 3, 7, 8, 9, 16) × 15 outer sizes (1 to 129) × the true option at every index (or a sample of 14 edges and chunk boundaries) × inner at first/last/random: 3,357 runs, 0 misses (`t7_threads.out`) | OK |
| Test sensitivity | injected bugs (limb order swap, prefilter off by one, inner-list last entry skipped, thread stride off by one) caused misses in the same battery (8/8, 8/8, 4/8, 1/8). Note the stride mutant was caught weakly there; the dedicated thread test is the stronger check | OK |
| Resume | exact-line label match; wrapper guards fire (`t10_wrapper.out`) | OK except F1 / F4 |

## Past runs (could F1, F2 or F3 have hidden a hit?)
- 20,013 C-engine records across all `searches.log` files. Zero have `hits>0` and zero have an address match.
- No run with more than 1e6 combinations shows an impossible rate (above 5e7/s). Observed rates are tight: median 3.7e7/s (main, box8) and 2.8e7/s (slip1), maximum 4.1e7/s. A C engine that crashed early would show a rate far above this, so a silent crash on any large run would have shown up as an outlier. None did. This does not cover runs under 1e6 combinations, or a thread-skip (F2), which raises the rate only about 14%.
- The box wrapper scripts (`run_gated.sh` and friends) check rc, Traceback, and the total-combinations line, but not the engine status, so they cannot see F1 either.
- Conclusion: no sign that a past run missed anything because of these paths. They remain open until patched.

## Recommended fixes (all in `audit_kernel/proposed/`, production untouched)
1. `hunt_kernel_hardening.diff` / `hunt_proposed.py`
   - F1: engine exit status and DONE-count check, with failures raised (no log entry, resume re-runs it).
   - F2: `pthread_create` return checked.
   - F3: per-process private directory, one compile per process.
   - F6: `b"".join` for the input blob.
   - F7: explicit prefixes required in a block spanning 21/22.
   - F8: staff derived from `AUTHOR_EIGHT` with distinct-block assertion.
   - F9: `malloc` and overflow guards.
   Tested: position sweep (230 runs), block types (255 runs) and a reduced thread matrix (432 runs) all pass with 0 failures. The F1, F2 and F3 reproductions now fail loudly or pass (`t8_failures_prop.out`, `t8c_threadfail_prop.out`, `t11_race_prop.out`). `t5` runs in 5 s instead of 2 min 12 s.
2. `q1inv_PASTE_proposed.txt` fixes F4 and F5. Once the hardened `hunt.py` is adopted, replace `HARDENED_SHA_HERE` in the version check with its sha prefix.
3. Optional, no code change: rerun the three overlapping main-directory runs from F3 (about 100 s) if you want that gap closed with certainty.

## Files
- `t1_wordlists.py`, `t2_derive.py`, `t3_sha_c.py`, `t4_positions.py`, `t5_blocks.py`, `t6_seq.py`, `t7_threads.py`, `t8_failures.py`, `t8b_threadfail.py` (inconclusive), `t8c_threadfail.py`, `t9_blob_scaling.py`, `t10_wrapper.sh`, `t11_race.py`, `t12_mutants.py`, `t13_misc.out` (inline snippet) and the `.out` files beside them; `ref.py` (from-scratch BIP39/32/84/bech32); `engine_lib.py` (planting harness).
- `proposed/`: `hunt_proposed.py`, `hunt_kernel_hardening.diff`, `q1inv_PASTE_proposed.txt`.
- Not tested: a real phone, because there is no Termux here. The F2 reproduction is simulated with an LD_PRELOAD shim, and an actual `ulimit -u` attempt was inconclusive. The `t12_mutants` entry for "last b not checked" was a malformed mutation (a no-op) and should be ignored.
