# Exact French BIP39 words in the Noizat ebook — locations

This file is a page-by-page location index for every **exact** French BIP39 word found in *L'énergie, face cachée de la monnaie* (Pierre Noizat, Konsensus Network), as captured from Everand screenshots. It is meant to be sent with the companion table:

`/workspace/noizat-hunt/book_bip39_558_locations_2026-11-19.tsv`

Analysis only: no seed phrases, no address tests.

## What the 558 are

The French BIP39 list is `wordlists/french.txt` (2048 words, 1-based index). A printed token counts as a list word if it matches that spelling, case ignored. A missing accent on the same letters is typography and is counted (`Echelle` → `échelle`, `Energie` → `énergie`). A different form is **not** counted (`mondiale` ≠ `mondial`, `future` ≠ `futur`, `mesuré` ≠ `mesure`, `outils` ≠ `outil`, English `Animals` ≠ `animal`, German `Millionen` ≠ `million`).

**True count of distinct exact-form words in the captured material: 558.**

That is the same 558 as `book_bip39_exact_558.tsv`. Every one of them has at least one exact-form print in the captured set. Lemmas that appear only as a plural or feminine (and never in exact list form) are not in this file; there are 75 such lemmas in the occurrence scan, and they are out of scope here.

## How the counts work

Page numbers are **Everand pages** (the ebook is “PAGE X OF 299”), not paperback folios. Pictures are the 19 Everand figure screenshots (cover included). The picture pages are: p2, p5, p17, p22, p24, p25, p37, p41, p50, p67, p74, p95, p116, p151, p154, p158, p165, p244, p291.

Columns in the TSV:

| Column | Meaning |
|---|---|
| `word` | French BIP39 word, NFC spelling |
| `bip39_index_1based` | 1-based index in `wordlists/french.txt` |
| `total_count` | Exact-form prints in the captured set, **no double counting** |
| `picture_pages` | Exact-form prints **inside** a picture, as `p17:1;p37:6` |
| `body_pages` | Exact-form prints in running text. p6–p280 = chapter body on captured pages; p281–p298 = end matter (author bio, bibliography, glossary & notes) |
| `caption_pages` | Exact-form prints in a caption **under** a picture, not inside it |
| `cover` | Front-cover **image** only (a subset of `picture_pages` for p2). Does not include the sommaire heading or the copyright-page title |
| `sommaire` | Table of contents on p2–p3, from the by-eye transcript, one copy of the TOC |
| `credit` | Chart source-lines (`Source : The Shift Project` on p17, `Source: FRED` on p95, `Source: Statista.` on p158). These are also in `picture_pages` |
| `notes` | Exceptions, later-edition pictures, end-matter flags, and typography |

`cover` and `credit` are subsets of `picture_pages`. They are **not** added again in `total_count`. The sommaire heading on p2 is next to the cover image, not inside it, so it is extra.

**Chart credits, main reading.** The three `Source :` lines are counted as inside the picture (and listed under `credit`). The one word this changes is `source`: four picture prints (p17 credit, p95 credit, p116 table header `Source d'énergie`, p158 credit). If those three credits were treated as captions instead, `source` would have a single inside-picture print (the p116 header).

## Pictures are by eye, not OCR

Picture counts follow the by-eye inventory in `tight_trinity_2026-11-19.md` (Everand screenshots in `everand/pages/`). `trinity_full/occ.json` and `everand/figures/figures.json` were used only as a cross-check. Where they disagree, the by-eye report wins. In particular:

- `sphère` is **not** printed on the front cover. The half-sphere is only a graphic.
- English `Animals` on p41 is not the French list word `animal`.
- `mesure` on p25 sits in the caption (in the phrase « au fur et à mesure »), not inside the picture.
- The p154 stamp is German `Millionen`; French `millions` is in the caption only. Neither is an exact singular, so `million` has no picture or caption count here.
- The second `indice` on p158 is in the caption, not in the chart. That caption line also has exact `baguette`, `travail` and `acheter`. It continues onto **missing p159**, so those caption counts are from the visible line only.
- p37’s section heading « Énergie libre » above the bar is body text, not a caption.

30 of the 558 words have at least one exact print inside a picture (52 picture prints in all). 5 words appear in a caption. Cover-image words: `énergie`, `monnaie`, `pierre` (one each). Sommaire exact words: `énergie` (p2×3), `monnaie` (p2×3), `économie` (p2×1), `progrès` (p2×1), `amour` (p3×1), `bonheur` (p3×1), `science` (p3×1). Other chapter titles in the sommaire (`Liberté`, `Identité`, `Temps`, …) are not in the French BIP39 list.

The classic seven interior pictures are p17, p37, p116, p151, p158, p165, p244. Later-edition pictures flagged in the inventory are p41, p50 and p95. p291 is a typographic YIN/YANG table in the end matter; hunters disagree on whether it counts as an image.

## Coverage limit (important)

The ebook text is from **140 Everand screenshots out of 299 pages**. All 19 pictures and the full sommaire were captured. Chapter body and end-matter counts are only for those 140 pages, so they are a **lower bound**. 159 Everand pages were never photographed (including p159, which continues the p158 caption). Words that appear only on a missing page are not in the 558.

Front-matter extras that are not cover, sommaire, or body are recorded in `notes` and in `total_count`: the title on p3 right (`énergie`, `monnaie`) and the copyright-page title on p5 (same two words).

`pierre` is in the list because the exact spelling appears, but every captured print is the given name Pierre (the author, and two other people), not the common noun “stone”.

## Source files

- Word list: `/workspace/noizat-hunt/wordlists/french.txt`
- 558 headwords: `/workspace/noizat-hunt/book_bip39_exact_558.tsv`
- Occurrence scan (body and end matter): `/workspace/noizat-hunt/trinity_full/occ.json`
- By-eye picture inventory: `/workspace/noizat-hunt/tight_trinity_2026-11-19.md`
- Everand screenshots and page map: `/workspace/noizat-hunt/everand/`
