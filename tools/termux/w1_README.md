# W1 — within-picture exclusion rule (Computah + Grok Bot, 27 Nov 2026)

**Do not run until the user says go.** Dry-run / pack build only. No address search on the box.

## Rule (verified against `images_text/` + by-eye audits)
- Drop a word if it repeats **inside one picture**, or is printed only in the plural.
- Repeats **across** pictures are allowed.
- Exact form only (no feminine→lemma).
- Chart « Source » labels out (p17 `Source : The Shift Project`; p116 header `Source d'énergie`; p158 `Source: Statista`).
- Author name (Pierre) is not a picture word → cover pair = **énergie / monnaie** (title order).

## Verified 1–14
```
1–12: échelle énergie libre fossile travail manuel physique indice pluie soleil joindre métier
13–14: énergie monnaie (both orders; title first)
```
- p17: énergie ×1 (`Consommation d'énergie`); order échelle → énergie.
- p116: without Source header → fossile, travail, manuel, physique (that order).
- p151 contributes 0 (bilan ×2). p158 keeps only indice.

## Counts
| Stage | Templates | Phrases | After clue-9 64-bit filter |
|---|---:|---:|---|
| core | 2 | **160** | ~0 expected (verifier, not a pre-filter; pool ≪ 2⁶⁴) |
| hedged | 46 | **3,680** | ~0 |
| **total** | **48** | **3,840** | ~0 |
| years-open (not built) | — | 3,148,800 | ~0 |

Hedges: ×4 travail insertion positions; ×2 word-17 ∈ {accepter, pierre}; ×3 20–21 ∈ {énergie/physique, monnaie/pièce, monnaie/octobre}. p17 reverse kept in core (Compuh's ×2).

## Dedup
**0** prior templates have énergie+travail+physique together in slots 1–12. W1 is new.

## Termux
```bash
cd ~ && termux-wake-lock
tar xzf ~/storage/shared/Download/w1.tar.gz -C ~
bash w1/run_w1.sh
# hit check (never open FOUND_SECRET):
grep -c '"address_match": true' ~/searches.log; ls -l ~/FOUND_SECRET.txt
```
Labels: `W1_<relpath with / → _, no .txt>`. Skip already-logged. In-place counter. Stop on hit with label only.
