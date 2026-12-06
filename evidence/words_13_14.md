# Evidence: words 13–14 (cover)

Accepted by the user 6 Dec 2026 03:39 SGT (Asia/Singapore). No solver run. `clues/SETTLED.md` wins.

## Clue
Clue 10 (12 Dec 2024): « Les 14 premiers mots sont contenus dans les images du livre, prises dans l'ordre. […] Les 13e et 14e mots sont sur la couverture. » No clue says recto, verso or « quatrième de couverture ».

## Words on each side
- Front cover: énergie, monnaie, pierre (each once).
- Back cover (2024 blurb, identical on paperback, Kindle, hardcover; `clues/backcover.txt`): énergie ×6, public ×2, économie, monnaie, passion, pierre, science, théorie (once each). Once-only set: économie, monnaie, passion, pierre, science, théorie.

## Held set (30 ordered pairs)
Lead monnaie/pierre both orders (front). Plus every ordered pair from the 6 back-cover once-only words (monnaie/pierre is in both).

| # | 13 | 14 | Source |
|---|---|---|---|
| 1 | monnaie | pierre | front (lead) |
| 2 | pierre | monnaie | front (lead) |
| 3 | économie | monnaie | back cover |
| 4 | économie | passion | back cover |
| 5 | économie | pierre | back cover |
| 6 | économie | science | back cover |
| 7 | économie | théorie | back cover |
| 8 | monnaie | économie | back cover |
| 9 | monnaie | passion | back cover |
| 10 | monnaie | science | back cover |
| 11 | monnaie | théorie | back cover |
| 12 | passion | économie | back cover |
| 13 | passion | monnaie | back cover |
| 14 | passion | pierre | back cover |
| 15 | passion | science | back cover |
| 16 | passion | théorie | back cover |
| 17 | pierre | économie | back cover |
| 18 | pierre | passion | back cover |
| 19 | pierre | science | back cover |
| 20 | pierre | théorie | back cover |
| 21 | science | économie | back cover |
| 22 | science | monnaie | back cover |
| 23 | science | passion | back cover |
| 24 | science | pierre | back cover |
| 25 | science | théorie | back cover |
| 26 | théorie | économie | back cover |
| 27 | théorie | monnaie | back cover |
| 28 | théorie | passion | back cover |
| 29 | théorie | pierre | back cover |
| 30 | théorie | science | back cover |

Held 13–24 raw product (with 17 hedge ×3): 30 × 2 (15–16) × 3 (17) × 42 (18–19) × 24 (20–21) × 1 (22–24) = **181,440** per 1–12 list.

**Update 6 Dec 2026 (12:07 SGT, t1007u):** slot 17 = {accepter, abdiquer, adopter}. Raw **×181,440**; no-repeat **×103,680** (abdiquer/adopter collide with nothing in 13–24). F1/F2/F3 contain neither hedge.

**Update 6 Dec 2026 (11:19 SGT, t1003u):** standing no-repeat rule — no BIP39 word twice in one phrase (NFC). With 17={accepter} only, pruned frame was **×34,560** (25,920 dropped). Main collisions unchanged: économie, monnaie, science (13–14∩18–19); monnaie (13–14∩20–21); monnaie, énergie (18–19∩20–21).

## Residual risks
- « la couverture » most naturally means the front; the back is usually « quatrième de couverture ». Back is a hedge.
- Clue 10 says « dans les images »; the back is running text plus a wordless author photo.
- énergie (front cover) is not in the set: it repeats across pictures and is used in 20–21. Not re-added here.
- Front+back read as one wrap: monnaie and pierre then repeat and would drop under a repeat ban (survivors économie, passion, science, théorie), all still inside this set.
- If Pierre intended a cross-slot repeat (économie/monnaie/science/énergie), the standing no-repeat rule wrongly drops those 25,920 phrases.

## Earlier runs
recon31/recon32 (23 Nov) and Q4 (4 Dec, science/théorie/économie only, gated and no-gate) — all 0, on older frames. passion never tested before.
