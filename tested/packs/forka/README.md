# forka — soft A0 Termux pack (2 Dec 2026)

Built Asia/Singapore (UTC+8). **Dry-run / generate only on the box.** You run it in Termux. No seeds in this pack.

## Idea

Fork A: clue 10 bans only *million / minutes / opinions*. Author chose **12** interior words from the leftover exact-BIP39 pool, in picture print order. Cover **monnaie / pierre** = 13–14 (both orders). Soft A0 = that ban + exact forms + feminine out. Credits-**IN** order (p17 keeps *source*).

## Frame (every template)

| slots | rule |
|------|------|
| 1–12 | picture-order `inorder` over the slice pool (or fixed W1-gap 12) |
| 13–14 | `perm monnaie pierre` |
| 15–16 | `perm vision vitesse` |
| 17 | `accepter` |
| 18–19 | `pick amour bonheur economie progres science` → P(5,2)=20 |
| 20–21 | `perm energie physique` |
| 22–24 | `open always win` |

**160 phrases per 12.** French words; hunt.py maps 1–21 to English by 1-based rank.

## Slices (run order)

| stage | folder | 12s | phrases | notes |
|------|--------|-----|---------|-------|
| 00 | `w1_gap/` | 1 | **160** | W1 local-within 12 + monnaie/pierre (W1 used énergie/monnaie) |
| 01 | `a0_classic_reserve/` | 91 | **14,560** | C(14,12); énergie/physique reserved for 20–21. **Run this first.** |
| 02 | `a0_classic_noreserve/` | 1,820 | **291,200** | C(16,12); pool may still contain énergie/physique |
| 03 | `a0_p291_noreserve/` | 1,352,078 | **216,332,480** | 128 shards by which p291 words are forced in |
| 04 | `a0_p291_reserve/` | 293,930 | **47,028,800** | same sharding on the 14-word reserve pool |

Pools (ascii / fold forms):

- classic16: `echelle energie source libre fossile travail manuel physique bilan indice baguette acheter pluie soleil joindre metier`
- classic14 reserve: drop `energie physique`
- p291: `automne hiver eleve silence parole recevoir donner` (after classic pages)

## Already tested (caveat)

Scanner on 6,705 templates / 252 fixed prefixes: **14** of the classic C(16,12) lists were already searched as fixed 1–12 with monnaie/pierre (held classic, M1, p37-out, p1_dropone family). **1,806 are new.** This pack’s `inorder` will re-touch those 14 (cheap). It does **not** skip them inside the combinatorial template; resume only skips labels already in `~/searches.log`.

Credits-**OUT** (source after libre) is a different picture order when *source* is in the 12. Not in this pack.

`--fast` 0-hit only clears a set if clue 9’s eight checksum words are trusted.

## ETA (Termux `--fast`)

Yardstick from `next_move_grokbot_2026-11-27.md`: phone packs ~2M phrases ≈ ~1 h (startup + fingerprint). Rough:

| slice | phrases | ballpark |
|------|---------|----------|
| w1_gap | 160 | seconds |
| classic reserve | 14.5k | minutes |
| classic noreserve | 291k | ~10–20 min |
| p291 noreserve | 216M | ~4–5 days at ~0.5–1M/s phone; much less if closer to box 5–40M/s |
| p291 reserve | 47M | ~1 day at the slow end |

Stop after stage 01/02 if you only wanted the small slices; stages 03–04 are the big ones you asked for.

## Hit rule

On a hit the runner prints **only** `HIT in FORKA_<template>` and stops. Phrase goes to `~/FOUND_SECRET.txt` (never printed). End lines check `address_match` count and whether that file exists.
