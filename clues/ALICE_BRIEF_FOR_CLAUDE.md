# Alice hunt — compact brief for Claude
28 Nov 2026, Asia/Singapore (UTC+8). **Never write a 24-word phrase, a seed, or any secret/password.** Official clues: https://bitcoin.fr/chasse-au-tresor/ (last dated 25 Dec 2024).

## 1. Setup
Target `bc1q8zfy6wvvtskzkg4s343x42pyf363nmejspgc02`, path `m/84'/0'/0'/0/0`, no passphrase. Final 24 words have **no BIP39 checksum** (author: « no checksum »). Words **1–21** are French BIP39 words from *L'énergie, face cachée de la monnaie*, swapped for the English word of the same **1-based** rank (clue 8; « staff (1697) » confirms 1-based). Words **22–24** are fixed English: **open, always, win** (Samsung 2024 / TXT; “wins” is not on the list). Clue 9’s eight author last-words are a **64-bit fingerprint** of words 1–23 (a verifier, not a pre-filter).

## 2. Locked words
**A = settled. B = soft hold.** A 0-hit kills a B-word, not an A-slot.

**A:** 22–24 = open / always / win (never brute-forced). Picture **slots** 1–14 are exactly 14 (clue 1 « huit images en valent quatorze » + clue 10 « les 14 premiers mots »). Pool may be >14; no 15th slot. 13–14 are **on the cover** (clue 10 « Les 13e et 14e mots sont sur la couverture ») — slots A, pair B. Cover-first (cover as words 1–2) is **killed** by that sentence. Image order = « prises dans l'ordre » (A across images; B within one). Slots: 15–16 Olympic years; 17 département/name; 18–19 sommaire; 20–21 start of a central-theme chapter. Do **not** apply the clue-10 repeat/plural filter to clues 11–13. Out-of-book name plays (noisette, querelle, creuser, alchimie) **killed** under clue 8. “Repeats count across all images” was A, **re-graded B** on 27 Nov (the three named examples are all plural-only; no clean across-image witness if captions/German stamps are out).

**Suspect block: 1–12.** Held “classic loose-12” (B): `échelle libre fossile manuel bilan indice baguette acheter pluie soleil joindre métier`. Launch pictures: p17, p37, p116, p151, p158, p165, p244 + cover. It keeps within-picture repeats (bilan ×2, baguette ×3, acheter ×2) and drops the singleton physique, so it fits no single stated rule. If 1–12 is wrong, almost every later-slot 0 is void. Held 13–21 are all B (20–21 is circular if physique is reserved out of 1–12).

## 3. Per slot 1–21

| Slot | Held | Strength | Alternatives tried (all 0) | Key clue |
|---|---|---|---|---|
| 1 | échelle | Medium | Kept in classic, H1, USER, W1 | 10 · p17 |
| 2 | libre | Medium | W1 inserts énergie before; eye-slip inserts source after | 10 · p37 |
| 3–4 | fossile, manuel | Medium | W1 adds travail + physique; eye-slip adds source | 10 · p116 |
| 5 | **bilan** | **Vague** | Dropped by USER / tight-A2 / W1 (×2 in p151) | 10 · p151 |
| 6 | indice | Medium | Kept in most readings | 10 · p158 |
| 7–8 | **baguette, acheter** | **Vague** | Dropped by USER / A2 / W1 (×3 / ×2 in p158) | 10 · p158 |
| 9–12 | pluie, soleil, joindre, métier | Medium | Kept in classic / W1 | 10 · p165, p244 |
| 13–14 | monnaie / pierre, both | Medium | W1 énergie/monnaie; J1 back-cover science/théorie/économie; G9 (300); cover-first killed by text | 10 last sentence |
| 15–16 | vision / vitesse (2018/2022), both | Medium | All ~41 Olympic (G7; W1Y); bio 1960/1980/2012/2024; no-pool 446; 558² | 2+11 |
| 17 | accepter | Medium | pierre; abdiquer; ±1 accabler/acclamer; 558 book words (G11); G25-T7 ~623. Out-of-book names rejected | 3+11 |
| 18–19 | sommaire 5-pool, 20 pairs | Medium (location **Strong**) | 7-word / 42 pairs (G8); recon33 F4; 558² (G13) | 4+12 |
| 20–21 | énergie / physique | Medium (circular) | Swap; ch4 first 12/19; ch9 monnaie/octobre; ch11 monnaie/pièce; first-page 101; G25-T5; G26-a | 5+13 |
| 22–24 | open, always, win | **Strong** | Never opened | 7+14 |

## 4. Every hypothesis
All complete runs **0 hits**. 22–24 were `open always win` in every run. Early print/e8/focus used the clue-9 64-bit gate (`--fast`); G1–G21 used full derivation (no gate). recon15/30–34 morning claims were voided (wrong directory); afternoon reruns from `~` count. Same-number clue pairing (1↔8 … 7↔14) was dropped.

**Early gated:** outer_v1 829M; h2_bracket 1.74B; e8_fixed 14.63B (8-image, 17=pierre); e8_ch11 54.87B (20–21 = ch11 in-order 10); print7/7d/7v/7s 46+138+77+314B (7-image, 17=accepter); print8 box **1.004T** (8-image, 17=pierre, 72% of planned; phone share unconfirmed); focus13 7.04M (drop-one of 13); focus13A 20.55M (year widen); focus13C 22.06M (20–21 from 101 first-page words); focus13D 5.14M (reverse order); overnight A–H 0.27M (likely ⊂ focus13); Trinity A/B 2.88M + 12 checks.

**Incomplete (0 so far, not in the 1.65T):** print7p 548.75B tested (864/1200, 17=accepter); G17a 11.0M (~95%); G26-a hail-mary ~95k (~70%).

**G-series** (classic 1–12 unless noted): G1–G3 held frame or 15–16/20–21 swap, 40+40+40; G4 drop-one of 13, 1,040; G5 48 within-pic orders, 3,840 ⊂ G23; G6 utopie + vision/vitesse, 80; G7/G8 all Olympic pairs × 20/42 sommaire, 65,600 / 137,760 union; G9 cover variants, 300 (G9a contaminated 1–12); G10 tight-10 + gap 11–12, 6,240; G11 word 17 over 558, 22,320; G12/G13 558² on 15–16 or 18–19, 622,728 / 311,364; G14 clue-pool, 144,060; G15/G16 no-pool 446 on 11–12 or 15–16, 7.96M each; G17b never started; G18 title-order 32 + USER prefixes 22,800; G19 ⊂ G7/G8; G20/G21 physique into 1–12, 20–21 = ch4 first 12/19, 591,360 + 1.17M; G22 cover no-repeat dropped 504 ⊂ G23 24,192; G24 284 G18 sets × within-pic order, 6,459,264; G25 H1/H3, 8,962,760; G26-a H1 × author years × ch first-2 × 49 sommaire, 211,680 primary complete; G26-b word-17 name shortlist (note only; pierre/abdiquer already 0; out-of-book names killed); G26-c three-block on H1, **untested**, ≈195M not 9.7M, bottom (wrong 1–12).

**Membership / recon:** cover-first **killed by clue 10** (G9 also 0). USER rule (drop within-pic repeats + plurals) 0 in G18/G24/recon15. H1 (physique back in 1–12, ~30 prefixes) 0 in G25/G26-a. I1 mondial+mesure, 160, 0. I2 17 × ch11 20–21 on H1, ~151k, **untested** (only after a new 1–12). M1 stamp-in / p151-out H1, 80, 0. recon15 USER+travail-once+mondial, 916, 0. recon30 later-edition single swaps + 17 ±1, 2,400, 0. recon31 / **J1** back-cover 13–14 (science/théorie/économie) on classic+H1 + leftover later-edition exact-12, 22,640, 0. recon32 A1/A2 exact-12 × front/back 13–14, 52,640, 0. recon33 one lock off on 83 picture strings, 724,424, 0. recon34 two locks off, 2,106,720, 0. **Eye-slip** recon35/recon36: source@p116 as 13th interior, then × soft 15–21, 1,040 + 21,120, 0, **lead closed**. pick7 S1/S4 0 (in G24). O1 / pick7 S2+S3+S5 **killed** (drops p158, the author’s « minutes » page).

**W1 family (new 1–14):** W1 = within-picture + names-out + Source-labels-out. 1–12 = `échelle énergie libre fossile travail manuel physique indice pluie soleil joindre métier`; 13–14 = énergie/monnaie. 3,840 (core 160), 48/48, 0 — first pack with énergie+travail+physique in 1–12. **W1A** (risk-A scoped) = same 3,840, gate off, 48/48, 0. **W1Y** = W1 hedges × all 41 Olympic-year pairs, 3,148,800, 48/48, 0 — hard wall on this membership. Broad risk-A (no-gate on ~10k other Termux frames) still **untested**.

## 5. Tested ranges

| Class | Meaning | Complete, 0 |
|---|---|---:|
| **A.** C-engine / `--fast` (clue-9 64-bit gate) | Fingerprint-checked; address derive only on rare passers | **≈ 1.65T** (1,650,435,495,860) |
| **B.** Full derivation, no gate | Every phrase address-checked | **≈ 18.54M** unique (raw 18,747,873; drop G19, keep W1A) |
| **C.** Later Termux `--fast` (G22–W1Y) | Same gate, later readings | **≈ 21.74M** unique (raw 21,743,180; drop G22, W1) |
| **Complete total A+B+C** | Re-runs in raw | **≈ 1.65T** (1,650,475,986,913) |

**Partial, not in the 1.65T:** print7p 548.75B + G17a 11.0M + G26-a hm ≈95k → raw ≈ **2.20T**. A `--fast` 0-hit clears a reading **only if clue 9 is read correctly** (expected accidental passers across 1.65T ≈ 9×10⁻⁸). Share of 2048^21 is ~10⁻⁵⁷: these *hypotheses* are exhausted; the space is not. Do not add: speedtest (dummy words), unconfirmed print7n/print7z/print8-phone (391B planned), or G17b.

## 6. Open questions and untested queue (ranked)
After W1 + W1A + W1Y all 0, the 27 Nov joint plan called a **hard wall on this membership**. Next is a **physical first-print check**, not more search on classic/H1/W1. The ebook may differ from the May 2024 launch print (16 Nov “original copy” claims still have no photo; p95 axis to 2025 is later-edition). See Q1–Q3. Also: the pierre-as-13–14 hedge on the W1 1–12 was **not** in the 3,840; if the p116 « Source d'énergie » header counts, W1’s 14-count breaks. The user is @iwhhto (not an independent hunter). The author did not answer @tandakidd (19 Nov).

**Queue (no go, no run):** 1. Print-copy check (p17 énergie count, p116 header, later-only pages p24/p41/p50/p95/p291). 2. Fork A large — every exact token except the three named; pick 12 in order (not built). 3. W1 1–12 × pierre as 13–14; optional J1 back-cover on that 1–12. 4. risk-A no-gate on other Termux frames (~10k), not just W1A. 5. I2 (~151k) only on a new 1–12. 6. G26-c ≈195M on H1 — bottom (wrong base). 7. O1 killed; G17b do not revive. No new official clue since Dec 2024.

## 7. Three sharp questions (this is what we want from you)
Answer from the **original French**. Do not propose large searches on the classic loose-12 or H1. Do not write any 24-word phrase.

**Q1.** Indice 10: « Les mots million, minutes et opinions ne font pas partie de la solution **car utilisés plusieurs fois dans les images ou au pluriel**. » Is this a standing rule for every picture word, or only an explanation of those three? If standing, does « plusieurs fois dans les images » count repeats *across* pictures, *inside one* picture, or both? After classic, USER, tight-A2, H1 and W1 all returned 0, what next rule still yields exactly 14 words from 8 images, with 13–14 on the cover?

**Q2.** Indice 8 « Les 21 premiers mots **à trouver (dans le livre)** » vs indice 11 « Les années olympiques sont **en lien avec la biographie** de l'auteur … **Attention, il y a de fausses infos sur certains sites peu fiables**. » Must the 15–16 rank-words be printed in the book, or may the *years* come from the external bio even when the rank-word is not printed? What does the false-info warning most naturally attach to?

**Q3.** A physical first-print check is now our top non-compute step. Which picture facts would most change words 1–14 if the launch print differs from the ebook (énergie count on p17, the p116 « Source d'énergie » header, whether pierre on the cover is a picture word, captions/German stamps, later-edition pages)? Give the smallest set of visual checks that confirm or kill the remaining membership forks, including the untested “non-universal exclusion” reading.
