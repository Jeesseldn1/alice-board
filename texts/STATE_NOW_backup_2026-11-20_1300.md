# Alice hunt — current state (2026-11-20 ~12:30 SGT)

## Target
- Address: `bc1q8zfy6wvvtskzkg4s343x42pyf363nmejspgc02`
- Path: `m/84'/0'/0'/0/0`, no passphrase, no checksum
- Words 1–21 French BIP39 → English by 1-based index; 22–24 English

## Locked (user)
| Slots | Words | Evidence |
|---|---|---|
| 17 | accepter | Clue 3 département d'origine + clue 11 "nom"; Creuse=23; surname + his pseudonym **Boussac** (Monnaie Libre, Bitcointalk, StackExchange) |
| 20–21 | énergie, physique | Clue 5/13 "au début" of central-theme chapter; first two distinct BIP39 words of ch4 opening sentence |
| 22–24 | open always win | Clue 7 / slogan |

## Strong holds
| Slots | Words | Note |
|---|---|---|
| 1–12 | échelle libre fossile manuel bilan indice baguette acheter pluie soleil joindre métier | Looser Trinity; author: order of appearance in pictures |
| 13–14 | monnaie/pierre both orders | Clue 10: 13–14 on the cover. Front cover BIP39 = énergie, monnaie, pierre. With énergie locked at 20 and no cross-slot repeat → only monnaie & pierre |

## Open
| Slots | Pool | Status |
|---|---|---|
| 15–16 | Olympic year → French BIP39 rank, AND that French word must be printed in the book. Only pair that passes: vision (#2018, PyeongChang, Blockchain.io) + vitesse (#2022, Beijing, Paymium 10-yr relaunch/merger), either order | Weakest; vision/vitesse tested in many groups → 0 |
| 18–19 | sommaire 7: amour bonheur économie énergie monnaie progrès science | Small pool; many pairs already crossed |

## Cover facts (2026-11-20)
- Front: énergie, monnaie, pierre only
- Back: public, énergie, monnaie, pierre, passion, science, théorie, économie
- Do not reopen 17 or 20–21 without user unlock

## Engine
- No-checksum Python `derive_addresses` (fastsolve C is checksum-only → not used for these runs)
- Conversion audit 2026-11-20: PASS (`audit/conv/AUDIT_conv_2026-11-20.md`)
- Author path article: https://e-ducat.fr/2024-09-29-adresses-et-chemins/

## Active run
- G17a: 15–16 = 446×446 no-pool; 17=accepter; 18–19=all 49 P5 pairs; holds as above — STOPPED by user 12:40 SGT at ~94% (10.8M/11.54M), no match. G17b never ran. Progress routine paused.
- G17b (30 département words at 17) is mostly redundant now that 17 is locked → ask user before starting/keeping it

## Rule (20 Nov, author tweet Index 8/14, @e_ducat 28 Nov 2024)
"Les 21 premiers mots à trouver (dans le livre) sont en français, les 3 derniers en anglais."
→ ALL words 1–21 must be French words printed in the book (the 558 book BIP39 words).
→ Years 2024/1960 appear only as digits (2024: p97,p264,p296,p298; 1960: p27,p99,p118), so a year whose French rank-word is NOT printed in the book is dropped (e.g. 1960, 2024). Year→rank still works if the word is in the book.

## 15–16 pool (user-set 20 Nov 12:49 SGT)
4 years: 1960 utopie (#1960), 2018 vision, 2022 vitesse, 2024 vitrine. 12 ordered pairs (no repeat).
Caveat: utopie and vitrine are NOT printed in the ebook (vs tweet 8/14). vision/vitesse already tested heavily.
UPDATE 12:54 SGT (user): next run uses 15–16 = vision/vitesse (both orders) ONLY. If no hit, Hail Mary uses all 4 years (utopie, vision, vitesse, vitrine; 12 pairs).
