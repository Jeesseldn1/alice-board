# hunt.py / fastsolve audit — 13 Nov 2026 (~23:00 SGT)
hunt.py sha256 8ca1a7da2995e940... (unchanged; audited copy identical). fastsolve.c == FASTSOLVE_C embedded in hunt.py.

## Verdict: no bug found that can make the engine miss the phrase.
Verified:
- Wordlists: wordlists/english.txt + french.txt (what hunt.py actually loads) and en.txt/fr.txt are byte-identical to
  github bitcoin/bips master (sha256 2f5eed53... EN, ebc3959a... FR), 2048 words, no CR.
- FR list is NFD; load() normalizes to NFC; fold() = NFKD+strip combining, so "piece"/"pièce" both -> pièce 1481.
  No accent-folding collisions among the 2048 FR words (2048 distinct folded keys). All template words map to intended ranks.
- Checksum/filter: the author's 8 words have top-3 bits 0..7 exactly once each (alien 0, detect 1, flip 2, gas 3, organ 4,
  peasant 5, staff 6, trigger 7) -> consistent with standard BIP39 valid-last-word computation (chance 0.24% if random).
  Engine prefilter (b=6 -> staff low byte 160) and full 8-word check are correct. 'win' as the 24th word is correct per
  clue 9 follow-up ("24e mot qui n'est PAS parmi les 8") + "no checksum".
- 0-hit results depend ONLY on words 1-23 indexes; path, passphrase, mnemonic language, and 24th word cannot cause a 0.
- selftest ALL OK (RIPEMD160, BIP39 vectors, BIP84 test vectors).
- End-to-end planted-phrase tests (copy in audit/, fake AUTHOR_EIGHT/target): real print7v t001 template -> HIT + ADDRESS MATCH;
  lazy 'seq' path (554 scenarios) -> 2/2 found; fuzz of ~60 random templates (alt/pick/perm/inorder/seq): C and Python engines
  agree and find the plant every time, 0 failures.
- searches.log: 331 runs, no non-zero hits, no zero-combination templates, no real time overlaps (no blocks.bin race happened).
- All print7/7d/7v/7b/7z sets cover all 120 valid word-count distributions; every template under the 50B limit; every
  queued template has a 'hits:' line (print7v: 120/120, ALLDONE, 0 hits).

## Real findings
1. print7n (phone) coverage gap: adding 'passion' makes the p174 group 4 words, but the 120 templates reuse the old
   distributions -> 13 distributions (all 4 of achat/métier/joindre/passion at 9-12) never generated. ~3.87B combos.
   Ready-made templates: audit/print7n_gap/g01..g13.txt (NOT run).
2. Logic: 'passion' (only "passions", p244) and 'noble' (only "Nobles", p291) exist only in plural; clue 10 excludes words
   "au pluriel" (opinions). So print7n's additions contradict the official rule -> low prior; gap #1 is low priority too.
   (Same rule suggests 'achat' — only "Achats" on p244 — is excluded; keeping it is a harmless superset.)
3. Redundant compute: print7v's 15-16 pool still holds utopie/verser/veston/vitrine; 12 of its 20 ordered year pairs (60%)
   were already covered by print7d (17=accepter). Same in print7p. Not a miss, just wasted time.
4. Robustness (no impact so far): fixed paths HERE/fastsolve.c, fastsolve, blocks.bin -> two runs in one folder would race;
   engine is recompiled on every call (src rewritten each time) -> slow on Termux and in seq runs; 'pick' with fewer words
   than slots yields 0 options silently (none in current templates); queue only stops on FOUND_SECRET.txt.
5. Timing: box clock is UTC; searches.log times are UTC (+8h for SGT). Normal speed is 17-39 M combos/s. The "multi-hour"
   templates are NOT size-driven: e.g. t043 = 135M combos took 7707 s (0.02 M/s) while t039 = 4.06B took 107 s. Wall time
   includes periods when the box was paused/starved; the engine itself is not slow.
6. Phone: its hunt.py version is unknown. Ask user to run `sha256sum hunt.py` (expect 8ca1a7da...) and `python hunt.py selftest`.
