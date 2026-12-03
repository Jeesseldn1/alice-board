# Alice — full reconnaissance sweep, 3 Dec 2026

Read-only sweep requested by the user (t817u/t818u) to spend usage before the Fri 4 Dec reset.
No solver/test run. No seed phrase, no FOUND_SECRET, no on-chain lookup. @iwhhto = the user (not a hunter).
All times Asia/Singapore (SGT, UTC+8); X timestamps were UTC and are converted.
Sources read this pass: `x` namespace public reads (author thread conversation_id 1824061155599438263, quote posts, archive search of hunters), web search for Pierre Noizat's past puzzles, and the box book corpus (fr.txt/en.txt, chopen/, sommaire.txt).

---

## 0. Bottom line
- **No new author clue and no author answer to any hunt question.** Last clue is 14/14, 25 Dec 2024. Since then @e_ducat only relays/retweets unrelated (politics, book) content.
- **The single substantive author reply is hedged** (see A2): the "words in order of appearance in the images" rule is the author's *own tentative guess*, not a hard rule.
- **Primary-source corroboration of word 17 = accepter:** Noizat's BitcoinTalk handle is **"Boussac"** (a Creuse town). That independently supports the Creuse(23)→accepter reading already locked.
- **Past-puzzle precedent:** his 2015 cover puzzle shipped with **two manual transcription errors**; he later switched to auto-generated art to avoid them. Author-introduced error is a real precedent.
- **Everything else is corroboration**, not new word evidence. The weight of hunter testimony keeps pointing at an *interpretive* mistake (picture membership / count rule), not missing compute.
- **énergie is a valid BIP39 word (rank 670 → father).** (An earlier plain `grep` gave a false "absent"; hunt.py accent-folds, and the fold lookup confirms it. No contradiction with SETTLED's 20-21 = énergie/physique.)

---

## 1. Author posts (verbatim, reconfirmed 3 Dec)
All in thread conversation_id 1824061155599438263 unless noted.
- Root 15 Aug 2024: "...phrase de 24 mots (BIP39, no checksum) dont 21 sont cachés dans ce livre." https://x.com/e_ducat/status/1824061155599438263
- A2 (the only substantive reply), 12 Oct 2024, to @Cpt_Crypto_boy: **"Je pense, sans autre indication, que les mots sont à prendre dans l'ordre d'apparition dans les images, non ?"** https://x.com/e_ducat/status/1845202074864402482 — note the hedge "je pense… non ?": the image-order rule is his guess.
- 25 Aug 2024: "Je ne fais que publier les indices et ne peux répondre à aucune question." https://x.com/e_ducat/status/1827730578449330273 — he is only a relay for "un ami".
- Clues 1–14 re-read verbatim; wording matches our files exactly (clue 9 staff(1697); clue 10 million/minutes/opinions "car utilisés plusieurs fois dans les images ou au pluriel", 13–14 sur la couverture; clue 11 years↔biography + 17e↔nom; clue 13 "au début d'un chapitre"; clue 14 slogan 2024 d'une marque mondiale inspiré d'un titre de Tomorrow x Together). No edits since posting.

## 2. Hunters / other sources (new or newly-noted)
- **@andrewXXVIII**, 15 Nov 2026 6:35 PM SGT: "tested well over 25 QUADRILLION combinations across different theories… bought the physical book AND three different ebooks… I DON'T EVEN SPEAK FRENCH." Still nothing. https://x.com/andrewXXVIII/status/2121915057848177061 — strongest statement yet that raw compute across editions is not the blocker.
- **@MarkSilen**, 29 Nov 2026: his copy is the revised edition (215 pages, FRED 2025 chart p.61), asks @gabrielbtc21 for the 2024 image inventory. https://x.com/MarkSilen/status/2126732046928126308 (already in hunter_comments_2026-12-01.md).
- **Hunter Discord forming** — @meiljcqb, 2 Dec 2026 7:17 PM SGT, invites solvers to pool ideas: "L'énigme ne sera jamais résolue si chacun reste dans son coin avec ses IA." https://x.com/meiljcqb/status/2128086176082927970 (brand-new 1-follower account; link not opened).
- **@Cpt_Crypto_boy** detail thread (4–6 Nov 2025) restated the core pain, useful verbatim: "Le problème des 14 premiers mots, c'est qu'il y en a plus de 14. Lesquels ignorer?"; "Mots 20/21, j'ai plus d'une centaine de mots"; floats name wordplay "Pierre? Noizat donc noisette?"; "énergie apparaît plusieurs fois… monnaie aussi… il reste que pierre pour 2 positions?" https://x.com/Cpt_Crypto_boy/status/2118892829930115368 and /1986363094608847190 — reinforces overshoot (#41) and repeat-word (#27) tensions; noisette already covered in g26b.
- **@TacyTurnh**, 18 May 2025: "pouvez vous confirmer que les mots doivent être écrits en toutes lettres et que les tableaux ne sont pas des images ?" https://x.com/TacyTurnh/status/1924069755779940582 — the "are the tables pictures?" question (p291 debate) was asked publicly; author never answered.
- No prize claim anywhere; address not checked on-chain.

## 3. Pierre Noizat — past-puzzle style (web, primary sources)
- **BitcoinTalk handle = "Boussac".** The 2015 "Bitcoin, mode d'emploi" announcement thread is authored by user **Boussac(OP)**. https://bitcointalk.org/index.php?topic=943177.0 — Boussac is a commune in the **Creuse (23)**. This is an independent, primary-source corroboration of the pseudonym→Creuse→accepter(23) chain behind word 17.
- **2015 cover puzzle mechanics:** the cover held a 16×16 = **256-square grid = a raw 256-bit private key**, squares read dark=0 / light=1 in natural reading order (left→right, top→bottom), 1-based. Solved by **spoke999** (June 2025). https://e-ducat.fr/2015-01-31-bitcoin-mode-demploi/ , https://bitcoin.fr/bitcoin-mode-d-emploi/
- **Author-error precedent:** Noizat admitted on BitcoinTalk a slip "sur la dernière ligne (troisième carré en partant de la droite)"; the solver then found a *second* error "sur le huitième en partant de la fin." Author said he'd regenerate the art with D3 "pour éviter toute erreur manuelle." https://bitcointalk.org/index.php?topic=943177.0 — his hand-built puzzles can contain transcription/computation mistakes.
- **Style habits drawn out:** (a) positional/ordinal encodings read in natural reading order, 1-based; (b) comfortable hiding keys in book artwork/covers; (c) uses OP_RETURN/SHA256 proofs, Creative Commons; (d) says he makes no profit from book sales, so the hunt is sincere, not pure marketing; (e) prior books "Bitcoin Book"/"Bitcoin, monnaie libre" (2011–12) → **"monnaie libre"** is his signature phrase (ties to #43 offshoot). All consistent with our rank-mapping + "ordre d'apparition" approach.

## 4. Book re-mine (box corpus)
- Chapter-opening BIP39 words (chopen/, in reading order, fr-rank→en):
  - ch4 **Énergie**: énergie(670→father), physique(1478→reward) — the held 20-21 pair, first two BIP39 words of the title chapter's opening sentence ("…l'énergie ? … réalité physique universelle…").
  - If énergie is dropped as a repeat (user's clue-10-style doubt), the first once-only survivors on the ch4 page are **physique, source** (see ch4_page_scan_2026-12-02.md).
  - Other central-theme openings: Monnaie → monnaie(1265→own); Inflation → niveau; others give mesure/infini/nombreux/acheter — none as clean as énergie/physique.
- sommaire.txt central themes: énergie, entropie, information, économie, monnaie, bitcoin, inflation, progrès, rareté. The 18-19 sommaire BIP39 pool (amour bonheur économie progrès science) is unchanged.
- No new book detail overturns the held frame; the énergie/physique 20-21 reading is the most natural, with physique/source the only evidence-based alternative.

---

## New hypotheses (bot-proposed from this recon; see USER_HYPOTHESES #44–#47)
| # | Hypothesis | Evidence | Strength | Actionable? |
|---|---|---|---|---|
| 44 | The real 24 may carry an author slip (as in 2015), most plausibly in his 8 checksum words or one content word, NOT the famous slogan | 2015 BitcoinTalk 2 manual errors | Medium | Only via no-gate (infeasible at scale) → low |
| 45 | "Ordre d'apparition dans les images" is the author's own hedged guess, so strict picture reading-order is soft; BIP39-rank order (#19) stays live | A2 hedge "je pense… non?" | Medium | Needs settled membership first |
| 46 | "Boussac" handle = Creuse town → corroborates accepter(23) for word 17 from a primary source | bitcointalk 943177 | High (corroboration) | Strengthens existing lock |
| 47 | Noizat's encoding style is positional/ordinal, natural reading order, 1-based | 2015 grid mechanics | Context | Supports current approach |

## Pack queued (NOT run)
- **w2021** — word 20/21 reassessment. 10 unordered pairs × 160 = **1,600 combos (1,440 new)**. Holds the strong frame (1-12 held classic loose-12, 13-14 monnaie/pierre, 15-16 vision/vitesse, 17 accepter, 18-19 sommaire5, 22-24 open always win); varies 20-21 over {énergie, physique, source, travail, chaleur}. Paths: `/workspace/noizat-hunt/w2021/`, `w2021.tar.gz`, paste block `w2021/RUN.txt`. Caveats: keeps the exhausted classic 1-12 prefix; --fast trusts clue-9's eight.

Nothing contradicts SETTLED.md. (The énergie "absent" scare was a grep/normalization artifact, resolved above.)
