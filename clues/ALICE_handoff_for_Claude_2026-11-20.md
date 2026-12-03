# Alice: handoff for Claude (20 Nov 2026, 14:00 SGT)

## Fixed frame (slots 13–24): unchanged from 19 Nov, all tested around the loose 12 → 0 hits
| Slot | Value | Status / evidence |
|---|---|---|
| 13–14 | monnaie / pierre, both orders | Hold. Front cover BIP39 = énergie, monnaie, pierre; énergie taken by 20 |
| 15–16 | vision (#2018) / vitesse (#2022), both orders | Only Olympic-year pair whose French rank-words are printed in the book (tweet 8/14: all 21 words "à trouver dans le livre"). Hail Mary adds utopie (1960) + vitrine (2024) |
| 17 | accepter | LOCKED. Creuse = dept 23; his pseudonym "Boussac" is a Creuse town |
| 18–19 | sommaire pairs from amour, bonheur, économie, progrès, science (20 ordered) | Small pool |
| 20–21 | énergie, physique | LOCKED. First two BIP39 words of the ch4 opening |
| 22–24 | open, always, win | FIXED English |

Target bc1q8zfy6wvvtskzkg4s343x42pyf363nmejspgc02 · m/84'/0'/0'/0/0 · no passphrase · no checksum · French→English by 1-based rank.
Conversion and engine audit: PASS.

## Conclusion: the error is in slots 1–12
Loose 12 (classic seven p17 p37 p116 p151 p158 p165 p244, page order), tested many times, 0 hits:
échelle libre fossile manuel bilan indice baguette acheter pluie soleil joindre métier

## Visual audit of all pictures (20 Nov, by eye)
- Clue 10: « million, minutes et opinions … utilisés plusieurs fois dans les images ou au pluriel ».
  - millions: once inside p151 (plural). p154 = German "Millionen" on stamp + French "millions" in caption.
  - minutes: once, p158, plural. opinions: once, p244, plural.
  - None is repeated inside one picture. "Plusieurs fois" only fits million, across pictures.
- All loose-12 words confirmed printed. Within-picture repeats: bilan ×2 (p151), baguette ×3, acheter ×2 (p158).
- "public" is on the back cover ×2 (correction).

## Candidate 1–12 sets for the next run (with the frame above held)
1. **USER rule** (cross-picture repeats OK; drop within-picture repeats and plurals). Classic 7 → 10 words:
   échelle, source, libre, fossile, manuel, indice, pluie, soleil, joindre, métier.
   12 via p95 instead of p151 (+ampleur, mesure; p95 axis to 2025 = later edition?)
   or classic 7 + p24 + p41 (+mesure, séquence).
2. **Your set A**: classic 7, 13 words, choose 12 → 1,008 ordered. **Which 13th word did you add (source or travail)?**
3. **Your set B**: + p24 mesure, 14 choose 12 → 4,320.

## Already tested (do not repeat)
- Loose 12 forward, current frame: many groups, 0 hits.
- G10: tight 10 *including physique at position 5* + 156 pairs at 11–12 (extras + bilan/baguette/acheter): 0 hits. Source was never used.
- focus13 D: 13 tight survivors, drop one, REVERSED, with 15–16 = utopie/vitrine: 0 hits. Not forward, not vision/vitesse.
- Not yet run: picture-block reverse of the loose 12 (keep within-picture order) under the current frame.

Rules: no seed phrases in chat or files, FOUND_SECRET only.
