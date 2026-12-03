# G25 — H1/H3 roster pack (ranks 1–6)

Built 21 Nov 2026 Asia/Singapore (UTC+8). **Pack built, not yet run.**
User runs in Termux. Hits → `FOUND_SECRET.txt` (chmod 600) only; never print seeds.

## How to run
```bash
# from the noizat-hunt directory (hunt.py + fr.txt/en.txt + fastsolve beside it)
bash g25/run_g25.sh          # all tests in rank order t1 t4 t2 t5 t7 t6
bash g25/run_g25.sh t1       # one test
```
Needs `~/.huntpw` and a C compiler for `--fast`. Output: `g25/run_g25.out` (template name + hit count only).

Dry-run only (no search):
```bash
python3 hunt.py solvefile g25/t1/r001.txt --dry-run
```

## Rules used (H1 = Richot R-a)
- Singular French BIP39, exact form (H3 also allows feminine→lemma: mondiale→mondial, future→futur).
- Word counts if it appears in **exactly one** interior picture (any count there). Cover participates in the repeat check.
- Plurals out. If a plural form of a word also appears (e.g. outil/outils), the word is out (Richot).
- **Foreign-language tokens do not count** (no membership, no repeat). German OUT/IN variant dropped by parent steering.
- Captions OUT vs IN: both computed; **identical rosters** → emit once (OUT).
- p291 typographic table excluded. Choose 7 interior pictures, page order, counts sum to 12.
- Within-picture order = first appearance (fixed / `inorder`). p116 column-wise variant kept; it only changes order when `futur` is in (H3).

### H1 per-page survivors (captions OUT)
| page | words |
|---|---|
| p17 | échelle |
| p37 | libre |
| p41 | séquence |
| p50 | nombreux |
| p95 | ampleur |
| p116 | fossile, manuel, physique |
| p151 | bilan |
| p158 | indice, baguette, acheter |
| p165 | pluie, soleil |
| p244 | joindre, métier |

30 prefixes: all keep p116+p158, drop exactly one of p165/p244.

### H3 (inflected)
| variant | prefixes (raw) |
|---|---|
| +mondial (p17) | 35 |
| +futur (p116) | 21 |
| +futur column-wise | 21 (order fossile manuel futur physique) |
| both | 26 |
| both column-wise | 26 |
| **unique after dedupe** | **97** |

## Frame (slots not under test)
- 13–14: `perm monnaie pierre` (2)
- 15–16: `perm vision vitesse` (2) — replaced in T6
- 17: `accepter` — replaced in T7
- 18–19: 20 no-repeat pairs from {amour bonheur économie progrès science} — T6 uses 49 (7×7 with repeats)
- 20–21: `inorder énergie physique` — replaced in T4/T5
- 22–24: open always win

## Tests (rank order)
| Rank | Dir | What | Templates | Phrases (dry-run) |
|---|---|---|---:|---:|
| 1 | t1 | H1 × frame | 30 | 2,400 |
| 2 | t4 | H1 × 20–21 = all-chapters first-2 BIP39 (both orders) | 600 | 48,000 |
| 3 | t2 | H3 unique × frame | 97 | 7,760 |
| 4 | t5 | H1 × first-para pairs ch4/9/11 | 2,580 | 206,400 |
| 5 | t7 | H1 × slot 17 over 558∪dept(1–95) | 30 | 1,495,200 |
| 6 | t6 | H1 × Olympic year pairs × 49 sommaire | 30 | 7,203,000 |
| | | **Total** | **3,367** | **8,962,760** |

### T4 first-2 pairs (20)
From every chapter opening with ≥2 BIP39 tokens, both orders (includes ch4 énergie/physique, ch9 monnaie/octobre, ch11 monnaie/pièce).

### T5 first-para pairs (86)
ch4: 2, ch9: 12, ch11: 72 (first line / Larousse paragraph only). Distinct ordered pairs, no repeats within a pair.

### T6 Olympic years (50), rank = year (1-based FR BIP39)
1896 1900 1904 1908 1912 1920 1924 1928 1932 1936 1948 1952 1956 1960 1964 1968 1972 1976 1980 1984 1988 1992 1994 1996 1998 2000 2002 2004 2006 2008 2010 2012 2014 2016 2018 2020 2022 2024 2026 2028 2030 2032 2034 2036 2038 2040 2042 2044 2046 2048.
`pick` → 50×49 = 2,450 distinct ordered pairs. (Richot sized ~1,640 with a shorter year list.)

## Ambiguities resolved
1. Foreign/German: not counted (parent steering 21 Nov). No OUT/IN variant.
2. Captions OUT/IN identical under R-a → single emit.
3. outil out (plural also printed) — follows Richot so p50 count = 1 and 30 prefixes match.
4. 18–19 frame = 20 pairs (5-word, no énergie/monnaie); T6 = 49 with repeats.
5. Within-picture order fixed (not permuted). G24-style perm is out of scope here.
6. No phrase-level subtract of G18/G20/G21: those used loose-12 / choose-12 bases, not H1 picture blocks. Overlap expected ≈0.

## Files
- `gen.py` — regenerates all templates + `meta.json`
- `t1/` … `t6/` — templates
- `run_g25.sh` — Termux runner
- `meta.json` — machine-readable counts
