# Cover BIP39 extract — front + back (22 Nov 2026 ~23:00 SGT)

Sources: `images_text/cover.txt`, `images_text/backcover.txt`.
Tokenisation: split on non-letters (so `L'énergie` → `énergie`). Match = exact French BIP39 after accent-fold.

## FILTER OFF (raw)

| Zone | Unique BIP39 | Hit count | Words (×count) |
|---|---:|---:|---|
| Front only | 3 | 3 | énergie×1, monnaie×1, pierre×1 |
| Back only | 8 | 14 | énergie×6, public×2, économie×1, monnaie×1, passion×1, pierre×1, science×1, théorie×1 |
| Front+back | **8** | **17** | énergie×7, monnaie×2, pierre×2, public×2, économie×1, passion×1, science×1, théorie×1 |

## FILTER ON variants (exact survivor sets)

| Rule | Survivors | Count | Notes |
|---|---|---:|---|
| A. Within-cover once-only (F+B count==1) | économie, passion, science, théorie | **4** | Drops énergie×7, public×2, **and also monnaie×2, pierre×2** |
| B. Front cover as the only image; back = prose out | énergie, monnaie, pierre | **3** | Matches current cover pool before Trinity |
| C. B + drop words that appear in other pictures | monnaie, pierre | **2** | Current hold. énergie dies (p17, p37×6, p116×5). monnaie/pierre picture_pages = p2 only in the 558 TSV |
| D. Whole wrap as « couverture », once-only, back prose allowed | same as A | **4** | Opposite of our hold |
| E. Whole wrap, allow repeats, drop only plurals | all 8 (none are plural forms) | **8** | No plural surface on cover BIP39 hits |

## Ordered pairs for slots 13–14

| Pool | Ordered pairs | Already tested? |
|---|---:|---|
| C {monnaie, pierre} | 2 | Yes — dominant frame through G26/I1 |
| B 3-choose-2 from {énergie, monnaie, pierre} | 6 | Partial (énergie+monnaie G9b; monnaie+pierre many; énergie+pierre thin) |
| A {économie, passion, science, théorie} | 12 | G9a under one 1–12 frame; Richot J1 queues × H1 |
| E all 8, any ordered distinct pair | 56 | Mostly untested as free 13–14 |

## Sharp finding

Under rule A (the same "used more than once on the cover" instinct that drops public), **monnaie and pierre do NOT survive** — each appears once on the front and once on the back. The only once-only cover words are the four back-blurb words. So "monnaie/pierre are the only two that get out" is true only under rule C (front image + cross-picture Trinity), not under a whole-cover reading.

