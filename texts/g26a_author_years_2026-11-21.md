# G26-a: author-sourced Olympic years for 15–16 (21 Nov 2026, SGT)
Read-only. No searches run. Builds on bio_olympic_2026-11-19.md + fresh web checks.

## Clue
« Les années olympiques sont en lien avec la biographie de l'auteur (15e et 16e mots). Attention, il y a de fausses infos sur certain sites peu fiables. »

## Author's own sites: no birth year
- e-ducat.fr and Paymium never state a birth year.
- In-book bio (p281) and back cover: no dates.
- So 1960 rests on registries (societe.com / pappers), not on his own pages. Keep it as Med–high, not High.

## Solid four Olympic years (user lock 21 Nov 2026)

User split (do not treat all four as equal):
- **SOLID 2 / Strong:** rank word printed as French text in the book (in the 558 list) AND Author Bio move → **2018 vision** (8× in book), **2022 vitesse** (18× in book)
- **Weak (2):** Author Bio move only; rank word NOT in the book (0×, not in 558) → **1980 vedette**, **2012 vipère**
- (Corrected 21 Nov 17:30 SGT after checking book_bip39_exact_558.tsv + raw book text; first draft had strong/weak swapped.)
- Optional Hail Mary: 1960 utopie (registry birth year; not on his own sites)

When ranking templates, prefer strong×strong and strong×weak over weak×weak.

| Year | Word (FR BIP39 1-based) | Tier | Event | Author-side source | Conf. |
|---|---|---|---|---|---|
| 1980 | vedette | **Weak** (Bio only; not in book) | Enters Polytechnique, promo X80 | Always styled (X80)/(80) on La Jaune et la Rouge, LinkedIn 1980–1983, mind.eu.com | High |
| 2012 | vipère | **Weak** (Bio only; not in book) | First Bitcoin books/talks | e-ducat.fr 24 Sep 2012; e-ducat.fr 31 Jan 2015 (« les deux livres que j'ai écrits en 2011-2012 ») | High |
| 2018 | vision | **SOLID / Strong** (in book 8×) | Blockchain.io founding + ICO | Paymium « Qui sommes-nous »: « Décembre 2018 — Lancement de Blockchain.io »; Journal du Coin interview with Noizat (15 Feb 2018 announce); mind « Fondateur et CEO – Block depuis février 2018 » | High |
| 2022 | vitesse | **SOLID / Strong** (in book 18×) | Paymium 10y relaunch; Blockchain.io merged into Paymium | Journal du Coin 20/22 Jun 2022, quotes Noizat; Cryptonews interview: Noizat says Blockchain.io was merged into Paymium and the new version launches before end-2022; Planet Fintech 12 May 2022 | Med–high as Bio year; in book |
| 1960 | utopie | Hail Mary | Birth (May) | societe.com / pappers only; not on his sites | Med–high |

## Dropped as « sites peu fiables »
- coinaute.com 1974 / Centrale Lyon / ACINQ (online before clue 11)
- Le Figaro 1965 (May 2025, after clue 11; conflicts with X80)

## Proposed 15–16 pool for G26-a
Ordered pairs from {1980, 2012, 2018, 2022} = **12 pairs** (primary).
With 1960 added = **20 pairs**.
Cross: H1(30) × 12 (or 20) × 20–21 first-2(20) × sommaire(20) ≈ 144k (or 240k).
Already covered by G25-T6 if those years sit in the 50-year Olympic list (they do). So G26-a is a **narrower** T6, useful only as a priority slice if T6 is still running or if we want a two-block with 20–21 open at the same time.

## Note vs G25-T6
G25-T6 already crosses H1 × all 50 Olympic years × 49 sommaire, with 20–21 locked to énergie physique. G26-a adds value only when 20–21 is also open (first-2 of ch4/9/11), i.e. three-block with a short year list.
