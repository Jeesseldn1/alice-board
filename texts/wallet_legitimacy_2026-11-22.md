# Alice wallet — creation, funding, legitimacy (refreshed 22 Nov 2026 ~23:40 SGT)

## Target (live check, mempool.space)
- Address: `bc1q8zfy6wvvtskzkg4s343x42pyf363nmejspgc02`
- Balance: **0.2024 BTC** (20,240,000 sat) still unspent
- tx_count: **1** (funding only). Mempool empty. Prize not claimed as of this check.

## Funding
- Tx: `de1558d3986831fe49e48e3dfad8c8e4f381d7a3f3c9a1cde7089d795ba8058e`
- Block time: **15 Aug 2024 17:46:49 SGT** (09:46:49 UTC), block 856866
- Root hunt post (@e_ducat): **15 Aug 2024 ~20:30 SGT** — funding is ~**2 h 44 min earlier**
- Pattern: custodial peel-chain (fee 10,000 sat, P2PKH change). Prior recon traced change/common-input to **Paymium.com**-labelled hot wallet (WalletExplorer). Paymium = exchange co-founded/run by Pierre Noizat.

## Derivation (author-stated)
- BIP39 24 words, **no checksum**, no passphrase
- Path `m/84'/0'/0'/0/0` (native segwit first receive) — matches e-ducat.fr path article
- Words 1–21 French list → English by 1-based rank; 22–24 English (`open always win` is our hold for those)

## People / accounts (X, this turn)
- [@e_ducat](https://x.com/e_ducat): clue publisher since 2011; Paris; ~670 followers; posts the hunt thread
- [@PierreNoizat](https://x.com/PierreNoizat): author; verified blue; ~15.4k followers; bio names the book
- [@paymium](https://x.com/paymium): exchange; verified; ~16.6k followers

## Legitimacy verdict
| Claim | Evidence | Strength |
|---|---|---|
| Prize is real BTC on-chain | Single UTXO 0.2024 still there | **Hard** |
| Funded before announcement | Chain time vs root post | **Hard** |
| Funded from author's exchange circle | Paymium-labelled peel chain (heuristic) | **High** |
| Same circle as older bitcoin.fr brainwallet hunts | Public history / hunter notes | Medium |
| "Friend poured" story | Consistent with Paymium withdrawal; not independently identified | Soft |
| Scam / exit risk | Address still funded 15+ months; public author + licensed exchange | Low concern |

**Bottom line:** the wallet is legitimate prize money, not a vapor address. Solving difficulty is the puzzle, not whether the coins exist. Nothing new on-chain since 17 Nov recon (still 1 tx, unspent).

## What this does NOT unlock
- No OP_RETURN, no second deposit, no vanity beyond 0.2024
- No phrase leak on X in this refresh (search returned mostly RTs of the root post)
- Does not choose picture membership

## Sources
- mempool.space address + tx API (22 Nov 2026)
- `/workspace/noizat-hunt/recon_2026-11-17.md` §2 (Paymium hops)
- X profiles e_ducat / PierreNoizat / paymium (this turn)
