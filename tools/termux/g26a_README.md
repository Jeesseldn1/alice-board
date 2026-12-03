# G26-a — author-year three-block (solid years first)

Built 22 Nov 2026 Asia/Singapore (UTC+8). **Pack built, not yet run.**
User runs in Termux. Hits → `FOUND_SECRET.txt` (chmod 600) only; never print seeds.

T7′ was **skipped**: its 99 name-linked words sit inside the 623 already searched by G25-T7 (0 hits).
G25 finished with 0 hits (~8.96M). G25-T6 already crossed author years against locked `énergie physique`; the new value here is opening 20–21.

## How to run
```bash
# from the noizat-hunt directory (hunt.py + fr.txt/en.txt + fastsolve beside it)
bash g26a/run_g26a.sh          # all tiers in order ss → sw → ww → hm
bash g26a/run_g26a.sh ss       # one tier (then sw, ww; skip hm if you want)
```
Needs `~/.huntpw` and a C compiler for `--fast`. Output: `g26a/run_g26a.out` (truncated each run; template name + hit count only).

Dry-run only (no search):
```bash
python3 hunt.py solvefile g26a/ss/r001_y01_p01.txt --dry-run
# expected: total combinations: 98
```

After all tiers, from home:
```bash
grep -c '"address_match": true' ~/searches.log; ls -l ~/FOUND_SECRET.txt
```
If you get `0` and "No such file", there was no hit. If the file exists, do not open or paste it.

## Frame (held)
- 1–12: H1 rosters from g25 (30 prefixes). Within-picture order fixed (`inorder`).
- 13–14: `perm monnaie pierre` (2)
- 17: `accepter`
- 22–24: open always win

## Under test
### 15–16 author years (ordered pairs), by tier

Verified against fr.txt (1-based FR BIP39 rank = year; fold/ASCII as hunt.py): vision=2018, vitesse=2022, vedette=1980, vipère→vipere=2012, utopie=1960.

| Tier | Dir | Pairs (run order) | n |
|---|---|---|---:|
| ss strong×strong | `ss/` | vision↔vitesse | 2 |
| sw strong×weak | `sw/` | vision/vitesse × vedette/vipere, both directions | 8 |
| ww weak×weak | `ww/` | vedette↔vipere | 2 |
| hm Hail Mary | `hm/` | any ordered pair that includes utopie with the other four | 8 |

Primary = ss+sw+ww = 12 pairs from {vedette, vipere, vision, vitesse}.
hm is optional; skip it with `bash g26a/run_g26a.sh` stopped after ww, or run ss/sw/ww one at a time.

### 18–19: 49 sommaire
Independent alts, same as G25-T6:
```
18: energie economie monnaie progres amour bonheur science
19: energie economie monnaie progres amour bonheur science
```

### 20–21: first-2 of ch4, ch9, ch11 (both orders) = 6
| Chapter | First two BIP39 (first-para) | Both orders |
|---|---|---|
| ch4 | energie, physique | energie/physique, physique/energie |
| ch9 | monnaie, octobre | monnaie/octobre, octobre/monnaie |
| ch11 | monnaie, piece | monnaie/piece, piece/monnaie |

All six are distinct. No same-word pair.

## Tests (tier order)

One template file per (H1 roster × year-ordered-pair × 20–21-ordered-pair). Each file: `15-16: inorder A B` and `20-21: inorder C D`, plus cover perm and 49 sommaire → **98 phrases**. Dry-run of `ss/r001_y01_p01.txt` confirmed `total combinations: 98`.

| Tier | Templates | Phrases |
|---|---:|---:|
| ss | 360 | 35,280 |
| sw | 1,440 | 141,120 |
| ww | 360 | 35,280 |
| **Primary** | **2,160** | **211,680** |
| hm | 1,440 | 141,120 |
| **All** | **3,600** | **352,800** |

Formula: 30 × Y(years) × 6(20–21) × 2(cover) × 49(sommaire).

Filenames: `rNNN_yYY_pKK.txt` (roster, year-pair index inside the tier, 20–21-pair index).

## Syntax note
`pick A B C D` on a 2-slot line is all ordered pairs (`permutations(pool, 2)`). A pick of the four primary year words would mix ss, sw and ww, so tiers would not stay separated. Each year pair is therefore a fixed `inorder`. `inorder` itself is `combinations` of the listed words (one pair, listed order) — confirmed in the dry-run (15–16 and 20–21 each show 1 option).

## Files
- `gen.py` — idempotent regenerator (also writes `meta.json`)
- `ss/` `sw/` `ww/` `hm/` — templates
- `run_g26a.sh` — Termux runner
- `meta.json` — exact pair lists and counts
