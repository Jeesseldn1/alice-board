# Project Espior

Espior turns the 2024 book file into a search, with one command. It reads the book, finds the pictures, applies our agreed rules, writes the search templates, and runs them. It stops on its own if it finds the wallet.

## Launch (one command)

```
cd /workspace/noizat-hunt/espior
./run_espior.sh /path/to/book.pdf        # or book.epub
```

To try only the 4 quickest searches first, add `--tiny`. To test without the book, run `./run_espior.sh --everand`.

## What it does, step by step

| Step | File | What happens |
|---|---|---|
| 1 | `ingest.py` / `ingest.sh` | Splits the book into pages, saves every picture, and reads the text inside each picture (OCR in French). It also finds the sommaire and the first sentence and first paragraph of every chapter. |
| 2 | `extract_bip39.py` | Lists every French BIP39 word in the book in its exact printed form, page by page, marked "picture" or "body". |
| 3 | `trinity.py` | Words 1–14. Uses only text inside pictures, exact forms only, drops words that appear in more than one picture, and drops million/minute/opinion. It reports how many words survive (we expect 13 for 12 slots). |
| 4 | `build_templates.py` | Writes the search files. Words 15–16 are utopie/vitrine (Olympic 1960/2024). Word 17 is accepter (Creuse 23), with pierre as backup. Words 18–19 come from the sommaire. Words 20–21 come from the opening of the Énergie or Monnaie chapter. Words 22–24 are "open always win". |
| 5 | `run_espior.sh` | Runs the search files in order: picture order forward first, then reversed. Every search is logged in `searches.log`. |

Search families, run in this order:
- **A**: main guess, using the central chapters.
- **B**: backup Olympic words (vipère, vedette, veston, verser).
- **C**: every other chapter's opening.
- **G**: the generic "only clue 7" ending, where 22–23 are picked from open/always/network/end and 24 is win/always/network/end.

## What to expect

- Reading the book takes about 1–3 minutes. The full search takes about 10–20 minutes.
- Most likely result: `0 hits`. That means one of our guesses is wrong, and the log shows exactly which guesses were tried.
- **If it finds the wallet**, the screen shows `*** HIT: template <name> ***`. The phrase is **never shown**. It is saved only in `engine/FOUND_SECRET.txt`, which only you can read.

## Check these before trusting a 0

1. **`work/<book>/figures_review.txt`** lists every picture and the text read inside it. If a chart was drawn as lines instead of an image, it appears as a "vector candidate". To count it, set `"include": true` for it in `figures.json` and rerun steps 3–5 (or simply rerun the command).
2. **The trinity report on screen** should show 7 pictures plus the cover and 13 survivors. If the numbers differ, the edition or the picture reading differs.

## Safety

- Works only on the box. Nothing is sent or posted, and nothing signs in.
- Uses its own copy of the search engine in `engine/`, so the production `hunt.py` is untouched.
- Runs at low priority (`nice`), so other jobs are not slowed down.
- DRM-protected files are not unlocked. If an EPUB is protected, export a PDF from your reading app instead.

## Dry run (17 Nov 2026, Everand stand-in, no book file yet)

- The trinity step reproduced the agreed result: 7 pictures plus the cover, and **13 survivors** (échelle, libre, fossile, manuel, physique, bilan, indice, baguette, acheter, pluie, soleil, joindre, métier). The cover survivors are monnaie and pierre.
- The tiny batch ran 4 templates, 646,464 combinations, with **0 hits**.
- The full batch ran 106 templates, 49.6 million combinations, in about 6 minutes, with **0 hits**.
- The PDF and EPUB readers were also tested on small test files built from our own material.
