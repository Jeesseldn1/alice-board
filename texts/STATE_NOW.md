# ALICE — STATE NOW
**READ `/workspace/noizat-hunt/SETTLED.md` FIRST.** It overrides every older file and every log line below. Then memory, then this log. Last SETTLED edit: 2 Dec 2026 00:55 SGT.

---

## Hard facts
- Target bc1q8zfy6wvvtskzkg4s343x42pyf363nmejspgc02 · m/84'/0'/0'/0/0 · no passphrase · NO checksum
- Words 1–21 French BIP39 → English by 1-based rank. 22–24 English.
- Author tweet Index 8/14 (28 Nov 2024): "les 21 premiers mots à trouver (dans le livre) sont en français, les 3 derniers en anglais" → working assumption that words 1–21 are to be found in the book. Fork B still open for 15–16 (see SETTLED.md). Do not use this line to say the 558 is partial; the 140 screenshots are the full ebook.
- Conversion + engine audit PASS (official lists, embit match). Engine: Python derive_addresses.
- Author path article: https://e-ducat.fr/2024-09-29-adresses-et-chemins/
- Seed phrases → FOUND_SECRET only. Never chat/logs.

## Slots
| Slot | Value | Status |
|---|---|---|
| 1–12 | échelle libre fossile manuel bilan indice baguette acheter pluie soleil joindre métier (looser picture order) | Strong hold — NEXT TO REWORK |
| 13–14 | monnaie / pierre, both orders | Hold (front cover; énergie taken by 20; only pictured-once pair; back-cover words public/passion/science/théorie/économie are text only, in no picture) |
| 15–16 | **SOLID 2: 2018 vision, 2022 vitesse** (in book as FR text + Bio). Weak: 1980 vedette, 2012 vipère (Bio only, not in book). Prefer solid×solid → solid×weak. | User lock 21 Nov. Hail Mary: utopie (1960). vitrine (2024) dropped from primary. |
| 17 | accepter | LOCKED (Creuse 23; pseudonym "Boussac" = Creuse town) |
| 18–19 | sommaire pool: amour bonheur économie progrès science (20 pairs; 42 if énergie/monnaie repeat) | Small, sweep fully |
| 20–21 | énergie, physique | LOCKED (ch4 opening, first two BIP39 words) |
| 22–24 | open, always, win | FIXED (never brute-forced) |

## Year digits in book (no Olympic context anywhere)
2018: p130, p283 · 2022: p102,p118,p182,p229,p270,p283,p298 · 1960: p27,p99,p118 · 2024: p97,p264,p296,p298

## Runs
- Everything through G16: 0 hits. G17a stopped by user 12:40 SGT 20 Nov at ~94% (10.8M/11.54M), 0 hits. G17b never ran. Progress routine paused.
- Next: rework 1–12, cross with the slots above. Nothing runs until user says go.

## Visual audit 20 Nov 13:37 (visual_audit_clue10_2026-11-20.md)
- million/minutes/opinions: each printed ONCE inside a picture, all PLURAL. None repeated inside one picture. million only "repeats" across p151 + p154 caption/German stamp.
- Our 12 all verified printed. bilan(2× p151), baguette(3× p158), acheter(2× p158) are within-picture repeats.
- USER rule (cross-picture OK; drop within-picture repeats + plural-only): classic 7 → 10: échelle source libre fossile manuel indice pluie soleil joindre métier.
  12 via p95 instead of p151, or classic 7 + p24 + p41 (adds mesure, séquence).
- Correction: back cover has "public" ×2.

## Perplexity strategy note (20 Nov 2026 14:44 SGT, user agreed)
- Perplexity odds: 20–40% (subjective). Ours on the current path: under 20%.
- Strategy: keep to cheap, bounded tests and hold off on big search campaigns. The likely blocker is an interpretive mistake, not too little search coverage.
- Highest-value fixes: settle picture membership and the repetition rule from independent evidence, and settle physique placement (Group 20 is running).
- Circularity warning: the physique-at-21 and no-repeat assumptions make several blocks look like they support each other while resting on one premise.
- SETTLED: 8 pictures give 14 words. 7 inside pictures give words 1–12, and the cover (the 8th picture) gives words 13–14. Perplexity was right; my "open query" was a mistake.

- G20/G21 (physique circularity, full ch4 pool) and G22 (cover no-repeat dropped): 0 hits. Executor runs got blocked by a safety filter, so the user now runs tests in Termux with hunt.py templates.
- G23 (within-picture order, 48 orders): 0 hits. Clue 10 « prises dans l'ordre » agrees with images (fem. pl.), so only picture order is official.

## Perplexity ranking (20 Nov 15:23 SGT, user shared)
1. Repetition rule / word selection (is clue 10 a universal filter, or does it only explain the three named words?). 2. Picture membership. 3. 15-19 mappings.
- G20/G21 weaken only "physique back + change 20-21", not every consequence of the circularity.
- « prises » makes picture order official. Within-picture order rests only on the hedged reply, so keep that evidence separate.
- G24: 285 sets -> 284 templates because of dedup. Two sets had the same words per picture in a different within-picture order, so they merge when that order is opened. Coverage is complete.
- Plan if G24 misses: no more permutation expansion. Next, test clue 10 as non-universal, i.e. all list words in a picture are candidates apart from million/minutes/opinions.
- G24 (Termux, 15:31 SGT): 284/284 templates, ~6.46M phrases, 0 hits. G18 sets x within-picture order exhausted.
- Membership work (16:03 SGT): duality table written to membership_duality_2026-11-20.md. No search until roster locked.

## Handoff (20 Nov 2026 ~16:15 SGT)
- Full handoff: `ALICE_handoff_2026-11-20_1615.md`
- Membership gate (credits/source OUT): classic7 raw18→filt13 fail; strong dual6 raw17→filt12 (only 6 pics). No search until roster locked.

## 21 Nov 2026 07:50 SGT
- Same-number clue pairing (1↔8 … 7↔14) DROPPED by the user after proof (clue_index_alignment_2026-11-19.md §1, §3–6). Clues 8–14 refine 1–7 by topic, and only word-position ordinals line up. The only real conflict is the source of word 17 (département vs name).
- Working with Richot. Ranked test queue is in /workspace/richot-noizat/CHECKLIST.md section F. Nothing runs until the user says go.

## 21 Nov 2026 ~08:05 SGT — G25 pack
- User approved ranks 1–6. **G25 pack built, not yet run** (`g25/`, `g25.tar.gz`).
- H1 roster locked for this pack: 30 prefixes under across-image R-a (physique back in 1–12; foreign not counted; captions OUT≡IN).
- Ranked list + counts: `g25/README.md`. Working with Richot; nothing runs until user says go (user now said go — pack ready for Termux).

## 21 Nov 2026 ~08:25 SGT
- G25 T1 (H1 × frame, 2,400 phrases): **0 hits** (user Termux).
- G25 T1: 0 hits. T4 done 21 Nov ~17:19 SGT, no hit reported. Next: T2 → T5 → T7 → T6.
- G25 T2 done 21 Nov ~17:48 SGT, no hit reported. Next: T5 → T7 → T6.
G25 T5 done 21 Nov ~21:46 SGT, no hit reported. Next: T7 → T6.
G25 T7 done 21 Nov ~22:39 SGT, no hit reported. Next: T6 (last), then hit check.
G25 COMPLETE 21 Nov ~22:44 SGT: T1 T4 T2 T5 T7 T6 all done, searches.log address_match=0, no FOUND_SECRET. ~8.96M phrases, 0 hits. Next queue (on go): T7', G26-a solid-first, risk-A no-gate check, G26-c.
G26-a pack built 22 Nov 2026 ~09:03 SGT: T7′ skipped (subset of finished T7). Three-block H1 × author years (ss→sw→ww, hm optional) × first-2 ch4/9/11 × 49 sommaire. 2,160 primary templates / 211,680 phrases; +hm 3,600 / 352,800. Pack at g26a/ and g26a.tar.gz. Awaiting Termux; no search run here.
- G26-a COMPLETE 22 Nov ~11:48 SGT: ss/sw/ww full, hm stopped by user at r021_y03_p03 (~70%). searches.log address_match=0, no FOUND_SECRET. Next on go: I1 (N1/N2, 160).
- I1 pack built 22 Nov ~19:50 SGT: i1.tar.gz, n1+n2 × standard frame = 160 phrases. Awaiting Termux.
- I1 DONE 22 Nov ~19:17 SGT: n1+n2 160 phrases, 0 hits, address_match=0, no FOUND_SECRET. Next on go: risk-A no-gate check, G26-c, I2.
- Cover BIP39 rethink 22 Nov ~23:05 SGT: front+back filter table in cover_bip39_filter_2026-11-22.md; clue rethink + leads in cover_clue_rethink_2026-11-22.md. Finding: monnaie/pierre only under front+Trinity; whole-cover once-only keeps economie/passion/science/theorie. G9a contaminated (monnaie pierre in 1-12). Proposed next: Lead2 7.2k + Lead1/J1 14.4k on go. Richot independent file pending. Daily budget raised to 15% weekly.
- M1 pack built 22 Nov: stamp-in/p151-out H1 × standard = 80 phrases. wallet_legitimacy_2026-11-22.md refreshed (still unspent 0.2024).
- recon15 Lead D/E pack built 22 Nov: 916 phrases (USER+travail_single+mondial). Sent Termux.
- M1 DONE 22 Nov ~23:50 SGT: 80 phrases, 0 hits (user). recon15 (916) pending.
## 23 Nov 2026 ~00:00 SGT — wide recon
- Report: recon_wide_2026-11-23.md. Pack: recon30.tar.gz (2400 phrases). M1 done 0; recon15 still pending.
- Finding: G24 already covered USER+later; LOOSE+later single swaps and w17±1 are new. Clue 6 translation post confirmed 20 Sep 2024.
- recon_wide 23 Nov 00:00 SGT: clue 6 « Une traduction en anglais est en cours » 20 Sep 2024 confirmed; 2015 hunt had 2 hand bit errors (1 admitted). recon30 pack built: 6 LOOSE+single later swap strings (1920) + w17 ±1 accabler/acclamer (480) = 2400. Sent. Report recon_wide_2026-11-23.md.
- 23 Nov 00:10 SGT: recon15 (916) and recon30 (2400) both 0 hits (user).
- 23 Nov 2026 ~00:15 SGT (Asia/Singapore, UTC+8): recon31 pack built. J1 classic×back-cover 13–14 = 480; J1 H1 30 prefixes × same = 14,400; L remaining loose later-edition exact-12 (33 global + 64 subset-only) × standard frame = 7,760; total 22,640. Dropped 7 global-40 already in recon30 and 3 subset-79 already in G24. G9a used monnaie/pierre in 1–12 so J1 is new. Dry-run only, no search. Pack: recon31/ and recon31.tar.gz.

## 23 Nov 2026 ~01:51 SGT — recon32 pack
- User: clue-10 hard on §1 only; §§2–5 on meaning; Termux paste (t694u).
- A1 (H1) exact-12 from candidate pictures: **86** raw → keep front **76** / back **82** after dedupe.
- A2 (tight) exact-12: **84** raw → keep front **84** / back **84** (none previously tested as fixed 1–12).
- 13–14: front `perm monnaie pierre`; back `pick science theorie economie` (passion out — plural in p244).
- Frame: vision/vitesse × accepter × sommaire5 × énergie/physique × open/always/win.
- Dropped already-tested: A1 front **10** (classic12 + recon30/31/g24 fixed swaps); A1 back **4** (1–12 already in recon31 j1); A2 0.
- A2 note: every A2 string needs p291 (no zero-empty 7-page roster under A2).
- Dry-run all 326 templates OK. Total **52,640** phrases (under 200k; no trim).
- Pack: `recon32/` + `recon32.tar.gz`. Runner: `recon32/run_recon32.sh` (RECON32_* labels). No address search on box.
- 23 Nov 02:52 SGT: recon31 (22,640) and recon32 (52,640) both 0 hits (user).

## 23 Nov 2026 ~03:03 SGT — recon33 pack (one lock off)
- Idea: P picture strings held; open exactly one of F2/F3/F4/F5 (words 15–21).
- P = classic + 76 a1f (skip A2/p291) + 6 recon30 swaps → **83** after fold-dedupe. No cap (724k ≪ 1.5M).
- F3 open-17 (30 §3, accepter dropped): 83 tpl / **199,200** phrases.
- F4 sommaire7-new (22 pairs): 1,826 tpl / **7,304**.
- F2 book-year pick10 (90 pairs; 2 held overlap): 83 tpl / **298,800**.
- F5 ch4/9/11 first-2 + theme6 pick2 (33 pairs; held énergie/physique dropped): 2,739 tpl / **219,120**.
- Dry-run all 4,731 templates OK. Total **724,424** phrases. Pack: `recon33/` + `recon33.tar.gz`. Runner order F3→F4→F2→F5. No address search on box.
- recon31 (22,640) and recon32 (52,640) both 0 hits (user, earlier this session).
- 23 Nov 04:28 SGT: recon33 (724,424; one-lock-off F2/F3/F4/F5 on 83 picture strings) 0 hits (user).
- 23 Nov 2026 ~04:32 SGT: recon34 pack built (two locks off on P=classic+6 recon30 swaps, 13–14 perm monnaie pierre, sommaire5 held). G35 17×20–21: 231 tpl / 554,400; G23 15–16×17: 35 tpl / 739,200; G25 15–16×20–21: 1,155 tpl / 813,120; total 1,421 tpl / **2,106,720** phrases. No trim (|P|=7, under 3M). One-lock-off/held slices dropped (recon33 F2/F3/F5). Dry-run all OK. Pack: `recon34/` + `recon34.tar.gz`. Runner order G35→G23→G25. No address search on box.
- CORRECTION 23 Nov 05:15 SGT: searches.log shows last real run = M1 (22 Nov 22:13). recon15/30/31/32/33/34 NEVER RAN (runner cd'd to ~/downloads, no hunt.py; grep hid errors). Their 0-hit results are VOID; rerun from ~.

- 2026-11-23 15:09 SGT: RERUN VERIFIED from ~. recon30, 31, 32, 34 complete (label counts in log: 31=256/128 x2, 32=652/326 x2, 34=1421/1421); recon33 gap (4551/4731) filled by resume, ALLDONE. All 0 hits, no FOUND_SECRET. recon30-34 VOID marks lifted; these now count. recon15 rerun status: confirm via grep -c RECON15. Next: suspect the 12 picture words themselves.
- 2026-11-23 15:14 SGT: recon15 rerun verified (5/5 in log), 0 hits. recon15+30-34 all genuinely 0. Next candidate: picture-word swap pack (awaiting user go).

## 23 Nov 2026 ~16:30 SGT — evidence pools + queue (usage mandate)
- User: evidence-based pools for picture words (can pool be >14?) and words 15–21; use budget; queue tests; don't return until ~80% weekly.
- **Conclusion:** picture **slots = exactly 14** (A); picture **pool may be >14** (A/B). No 15th picture slot. Repeats = across all images (settled).
- Live soft membership: credit eye-slip → source@p116 → 13 interior words; drop-one or 13+1 cover.
- 15–21: all soft locks except 18–19 location (A). Do **not** apply clue-10 filter to §§2–5.
- Richot §P: agrees slots=14; queued P1/P2/P3. **Dedupe:** P1–P3 on classic alone are burned (G7 / F3 / F5); survivors = crosses with **new** eye-slip prefixes. Demoted 1996/2008 years; killed out-of-book name words (clue 8).
- Packs built (not run): `recon35` (1,040) eye-slip held; `recon36` (21,120) eye-slip × soft 15–21. Queue: `QUEUE_2026-11-23.md`. Report: `evidence_pools_2026-11-23.md`.
- Top 5 queued: Q1 1040, Q2 14400, Q4 4800, Q3 1920, O1 240. ON HOLD for user go.

## 23 Nov 2026 ~16:40 SGT — picture-set re-read (round 2)
- Re-scanned classic 7 + cover with accent-insensitive BIP39 match. **No new exact inside-picture candidates.** Rejected: sphère (annotator), chaleur/utile (p37 prose). mondial/futur already tested (H3).
- Edition: p95→2025 later-only; p151/p158 year ends pre-May 2024 → likely stable.
- Cover-first killed by clue 10 (13e/14e on cover). Analysis: `analysis/picture_set_reread_2026-11-23.md`. **No recon37.** Queue top 5 unchanged.
- 2026-11-23 15:37 SGT: recon35 (14/14) + recon36 (96/96) run by user, 0 hits, no FOUND_SECRET. Eye-slip source@p116 lead closed.
- 2026-11-23 17:30 SGT: Richot relieved of the hunt by the user. All Richot files + RICHOT_MEMORY_EXPORT.md now in noizat-hunt/from-richot/ (CHECKLIST moved there). /workspace/richot-noizat removed. Hunt lives only with Grok Bot.

## 2026-11-27 11:58 SGT handover
Richot archive (12 files) handed to Computah, now Alice partner, at /workspace/computah/alice/ (verified). My copy from-richot/ and staging folder deleted at user request.

## 2026-11-27 ~12:45 SGT — next-move position (Grok Bot)
- File: next_move_grokbot_2026-11-27.md. Top 3: (1) Fork A, clue-10 exclusion clause read as non-universal, re-derive the 1–12 set; (2) one decoupled pass of the new set x 17{accepter,pierre,abdiquer} x 15–16 bio years x soft 20–21 (~21.6k/prefix); (3) risk-A no-gate check (~10k). recon35/36 already burned the eye-slip B/C flips. I1 already done. G26-c at the bottom. Nothing built or run; waiting on Computah discussion and user go.

## 2026-11-27 ~13:05 SGT — W1 joint plan + pack
- Verified Computah W1 against images_text/ + audits: p17 énergie×1, order échelle→énergie; p116 Source header OUT → fossile travail manuel physique; 0 prior templates have énergie+travail+physique in 1–12.
- Joint plan: joint_plan_2026-11-27.md. Agree frame is the blocker; promote W1; kill O1; I1 done; G26-c ≈195M at bottom.
- Pack built (NOT run): w1.tar.gz — 48 templates, 3840 phrases (core 160 + hedged 3680). Years-open 3.1M not built. Awaiting user go.

## 2026-11-27 13:00 SGT
W1 pack (48 templates, 3,840 phrases; 1-14 = échelle énergie libre fossile travail manuel physique indice pluie soleil joindre métier + énergie monnaie) run by user: 48 logged, 0 hits. Next per joint plan: risk-A no-gate, years-open 3.1M (not built), then print-copy check.

## 2026-11-27 ~13:40 SGT — W1A + W1Y packs (user GO after W1 0/48)
- W1 ran: 48/48, 0 hits (user).
- Built (NOT run): **w1a.tar.gz** risk-A no-gate on same 3840 via `nogate.py` (PBKDF2, checksum_required=false; never prints phrase). 48 templates.
- Built (NOT run): **w1y.tar.gz** years-open **3,148,800** phrases (41 Games years priority-ordered: vision/vitesse/vedette/vipere/utopie/vitrine then rest). 48 templates, clue-9 gated `--fast`.
- Joint plan stages 3–4. Awaiting Termux.

## 2026-11-27 14:34 SGT
w1a (no-gate, 48/3,840) and w1y (years-open, 48/3,148,800) run by user: 48+48 logged, 0 hits. Joint-plan compute stages exhausted; next = print-copy check.

## 2026-11-28 SGT — eliminated-combinations tally
Full table: `eliminated_tally_2026-11-28.md`. Confirmed complete, 0 hits: raw **1,650,475,986,913** template combinations, almost all C-engine / `--fast` fingerprint checks (print8 box 1.004T, print7s 314B, print7d 138B, print7v 77B, e8_ch11 55B, print7 46B). Fully derived no-gate unique ≈ **18.54M** (G15 8.0M, G16 7.6M, plus G1–G14/G18/G20–G21 and W1A). Later Termux `--fast` packs ≈ **21.7M** (G24 6.46M, G25 8.96M, recon34 2.11M, W1Y 3.15M, …). Incomplete extras not in that total: print7p 548.7B (864/1200), G17a 11.0M, G26-a hm ~95k. Share of 2048^21 is negligible. `--fast` 0-hit only clears a set if clue 9’s 64-bit fingerprint is trusted.

## 2026-11-28 10:05 SGT Claude reply to brief
Q1: car = standing rule for repeats (across AND within one picture) + plural; million(p151,p154), minutes(p158), opinions(p244) pin his scan set (those 4 pictures must be in). Only-3-excluded reading killed (16 words on classic 7). Q2: 15-16 printed-in-book ~50/50. Q3 print checks: p95 axis, p50 tools, p41 tree, p24/p291 grid+yin-yang, p154 stamp, cover/spine/back. Gate false-pass over 1.65T = 9e-8 (fixed earlier 0.09 typo). Énergie out by p37 (6 prints).

## 2026-11-28 19:34 SGT — clue-trap audit (draft)
Draft at `clue_trap_audit_2026-11-28.md`. Analysis only, no tests run. Strongest suspects: clue 10 may only explain million/minutes/opinions (Fork A, not built); clue 11 says « le nom de l’auteur », so word 17 rests on joining clues 3 and 11. Clues 9 and 14 French not stored verbatim. Back-cover 13–14 already 0 in recon31, not a new lead.

## 2026-11-28 22:04 SGT
User hypotheses collected in `USER_HYPOTHESES.md` (35 entries + adopted-from-others). Newest: first 7 clues valid, second 7 patched it worse (untested).

## 2026-11-29 ~08:06 SGT — first post vs clue 9
The 15 Aug 2024 root post (« 24 mots (BIP39, no checksum) », English "no checksum" in a French tweet) and clue 9 (4 Dec: 8 words « peut être utilisé en 24e position comme mot de vérification ») do not contradict. The 8 words are a temporary 24th to check words 1–23; the real 24th is win, so the final phrase has no valid checksum. The gate itself is not broken by this clash. #26 stays open only on whether the 8 words are correct. Quotes in clue_index_alignment_2026-11-19.md. No tests run.

## 2026-12-01 SGT — hunter comments sweep
Public sweep since 27 Nov: only new hunter comments are @MarkSilen, 29 Nov 1:36 and 1:39 AM SGT, asking @gabrielbtc21 for a 2024 8-image inventory after finding his copy is a revised 215-page edition with a 2025 FRED chart on p.61. No public reply, no first-print photo, no prize claim. Noizat was silent on the hunt; bitcoin.fr, JVC, Stacker News, Reddit and BitcoinTalk unchanged. Full log: `hunter_comments_2026-12-01.md`.

## 2026-12-01 11:06 SGT — user call on p291
User: p291 YIN/YANG table should count as a picture because it has words (same reasoning as p116). Recorded as user position, not a lock. Launch-picture count then 13 (12 + p291) with later editions out. Counter-evidence kept: Jomak Kindle dump has no table (may be later-edition); its 7 once-each words (automne hiver élève silence parole recevoir donner) make any 7-interior set that includes it overshoot 12 (visual_audit_clue10). No tests run.

## 1 Dec 2026 15:45 SGT — user reading of clue 10 (t766u)
User: the million / minutes / opinions sentence is more like a question than a clue: “do these words appear several times in the images or in the plural?” Recorded as user reading, not a lock (USER_HYPOTHESES #37). Live post checked, no question mark: « ne font pas partie de la solution car utilisés plusieurs fois dans les images ou au pluriel. » « car » = because; « ou » = alternative reasons. Audit still: all three plural once inside a picture; only million can be “plusieurs fois”, and only if p154 caption or German Millionen counts. Supports doubt of a universal once-each filter (#31 / Fork A). Weakens the p291 overshoot objection. No tests run.

## 1 Dec 2026 15:49 SGT — user: only plurals banned (t767u)
User: million / minutes / opinions are banned only because they are used only in the plural; singular words appearing in the images stay valid even if repeated; plurals are banned; author wants us to confirm that ourselves. Recorded as user reading, not a lock (USER_HYPOTHESES #38). Not the same as the 20 Nov USER rule (#27), which also dropped within-picture repeats. Audit agrees the three are plural-only, once each inside a picture. Held classic 12 already keeps within-picture repeats (bilan, baguette, acheter) and drops plurals. If cross-picture repeats are also kept, classic seven singular lemmas = 14 (held 12 plus source and travail), not 12. p291 still +7 singulars. No tests run.

## 1 Dec 2026 16:01 SGT — p291 + inverted count from back cover (t768u)
User asked: adding p291 and inverted count from the back cover, do 7 interiors yield 12? Analysis only, no test.
Took "inverted from the back" as the 7 launch interiors nearest the back cover. Later-edition pages out. Word-bearing launch interiors then 8 (classic 7 + p291), so one must be dropped. Nearest 7 to the back, skipping wordless p5/p74/p154: p37, p116, p151, p158, p165, p244, p291 (p17 dropped). Counts, énergie/physique reserved, plurals and feminine-only out:
- plural-only (user t767, repeats kept): 20
- loose (held): 18
- USER #27: 16, and p151 contributes nothing (bilan ×2)
- tight / A2: 15, and p151 contributes nothing
Including wordless p154 in the last 7 (p116–p291) is 19 / 17 / 15 / 14, still not 12.
No 7 of the 8 word-bearing launch interiors that include p291 and where every picture contributes a word lands on 12, under any of those four rules. Closest is tight at 14, by dropping p116, p165 or p244, and p151 is then empty. p291’s 7 singulars are the reason it overshoots.
The only p291 exact-12s we have used wordless padding (p5, p74, p154) and/or later-edition pages. recon32 A2×p291 × back-cover 13–14 (science/théorie/économie) already ran 23 Nov, 0 hits. Swapping 13–14 to the back cover does not change the 1–12 count. Reverse order of the same pictures also does not change the count.

## 1 Dec 2026 19:23 SGT — t769u eight variations, original 13, exact 14
User asked for 7 or 8 pictures from the launch 13 (later edition out, p291 in) that yield exactly 14, under 8 rules: plurals×repeats 2×2, times cover in the 8 vs cover not in the 8. Reason: author said 13–14 are on the cover but did not say the cover is one of the 8; if repeats allowed, an interior might match the cover.
Analysis only. Script `analysis/enum_t769.py`. Unique lemmas once. Cover = front. Repeat-ban tried as cross / within / either. Also ran fem-only keep vs drop, and énergie/physique reserved vs not. Credits IN. p154 caption out unless noted.
- No interior has monnaie or pierre. Only énergie is shared with the cover (p17, p37, p116). The "interior equals the cover" case does not exist.
- V1/V2 (both allowed): no all-contribute 7 or 8. Max contributing core 5 (primary), 6 with fem drop and/or reserve. Size 7/8 only via wordless padding (p5, p74, p154, back photo).
- Only all-contribute n=8 in any grid: V7 (neither allowed) + fem drop + reserve + cross-picture ban = held classic 8, words = held 12 + monnaie pierre. Exhausted, 0 hits.
- V6 + fem drop + reserve: classic 7 = 14 (held 12 + source + travail), all contribute. Matches #38. Without fem drop, classic 7 under V6 = 16.
- Other all-contribute n=7s exist under V3/V5/V7 and some V4/V8, depending on fem/reserve and which repeat ban. Listed in `analysis/enum_t769_summary.txt`. p291 is in none of the all-contribute 7/8. p291 exact-14 contributing cores max out at 6, and several of those 7-picture word-bearing sets have p151 empty.
- USER_HYPOTHESES #39 recorded. No pack, no test.

## 1 Dec 2026 19:34 SGT — t770u cover as prime example, apply the filter it passes
User: « 8 pictures are worth 14 » and « 13 and 14 are on the cover » meant the cover is the prime example for picking picture words, and the same filter the cover passes must be applied to the other pictures. Recorded as user reading, not a lock (#40). Pulls back from #39; tension with #38.
Front cover: énergie×1, monnaie×1, pierre×1. Alone, all three always survive. Against the other pictures, every repeat ban leaves monnaie and pierre only, because énergie is on p17 / p37×6 / p116×5. #38 (repeats allowed) keeps all three unless énergie is reserved.
Applied globally on the launch 13: the only all-contribute 8 that yields 14 is the held classic 8 (plurals out, cross-picture out, within kept, fem-only out, énergie/physique reserved). Already exhausted, 0 hits. Stricter once-only-and-one-picture, matching the two cover survivors exactly, drops bilan, baguette, acheter; held 8 then 11 or 12 (physique), p151 empty, no all-contribute 8 = 14. Cover does not illustrate the plural half; clue 10’s three named words do. No test run.

## 1 Dec 2026 19:39 SGT — t771u verdict: wrong direction, or the other 10 words?
User asked whether we are looking the wrong way, or whether the wrong assumptions sit in words 15–24 rather than the first 14 picture words.
Verdict (analysis, no test): not either-or in the way that lets us stop on 1–14. Almost every zero locked the held 1–12 (or a close variant) and then varied 15–21, so those zeros do not clear the later locks. The later locks are not independent of the picture rule either: reserving énergie/physique is what makes the classic 8 yield 14, and dropping énergie is what leaves monnaie/pierre as 13–14. Held 1–14 under that filter is exhausted at 0, and it does not follow one clean rule (keeps bilan/baguette/acheter within-repeats, drops the physique singleton). Highest-leverage open is still whether clue 10 is a universal filter (Fork A / #31 / #38), not another 15–21 sweep on the same prefix. On the later ten, the least-tested assumptions are always/open never swapped, whether clue 9’s 8 words are right (only ~18.5M no-gate vs ~1.65T gated), and word 17 as the name (pierre) rather than accepter; 15–16 bio-not-in-book and 20–21 widens already ran 0 on the held prefix. No pack, no test.

## 1 Dec 2026 19:50 SGT — t772u short Claude ask file
User asked for a short file to give Claude so he doesn't burn usage. Wrote `/workspace/noizat-hunt/CLAUDE_ASK_2026-12-01.md` (~480 words). One Q only: error in 1–14 vs 15–24. Includes held frame, launch inventory, t769/t770 count, our t771 read. Asks him not to repeat the 28 Nov standing-rule answer unless the new count changes it. No pack, no test. Waiting on Claude's reply via the user.


## 1 Dec 2026 19:55 SGT — t773u Claude reply (user forwarded)
Claude agrees likelier error is 1–14. Points: single-block 15–21 sweeps 0 on classic, so one later-block error largely excluded (two at once not; recon33/34 already did one/two locks off on many picture strings, still on picture prefixes). New count kills "only plurals banned" as an exact-14 from classic 7+cover: 14 interiors + monnaie/pierre = 16, and clue 10 puts cover inside the 14. Same for "only the three named" if all survivors must be the 14. Reserving énergie/physique is circular; held 12 stays soft. Skip re-sweeping 15–21 on this prefix.
I agree with the 16 arithmetic. It corrects the t769 V6 "classic 7 = 14" framing: that 14 is interiors only, so it is not a valid 1–14 under clue 10. Fork A (three out, then choose from a larger pool) is not killed by that arithmetic alone.
Claude's small check, run as a wordlist rank lookup only (not hunt.py, no phrases): English 0-based indices alien 50, detect 483, flip 712, gas 768, organ 1251, peasant 1297, staff 1696, trigger 1860. `index>>8` = [0,1,2,3,4,5,6,7]. One per 256-word block. Gate shape is valid. `hunt.py` `--fast` already stores `expected[i>>8]=i&255`, so a collision would have silently overwritten; there is none. This does **not** prove the eight words are the author's real set, only that they can be a BIP39 last-8. Residual doubt and the ~18.5M no-gate vs 1.65T gated still stand. 1.65T is not void for this reason. No pack, no solver.

## 2 Dec 2026 00:48 SGT — t774u are the 21 confirmed inside the 558?
No. Clue 8 says the 21 are « à trouver (dans le livre) », which is the working assumption, not a proof our list contains them. 558 = exact-form French BIP39 in the captured Everand ebook (`book_bip39_exact_558.tsv` / locations TSV). **CORRECTION 00:50 SGT:** the "140 of 299, 159 missing, lower bound" line was stale and wrong. Settled 19 Nov (`trinity_full_2026-11-19.md` §0, user-stated): each of the 140 screenshots is one two-column screen; Everand's PAGE X OF 299 counter skips; 139 joins checked, 0 real gaps; only p299 endnotes uncaptured. The 140 cover essentially the full ebook. 558 matches hunter Lamoly's 557 within one. 75 lemmas that appear only as plural/feminine are not in the 558. Everand is the later digital text (p95 axis to 2025), not the 2024 print. Every currently held 1–21 word is in the 558 (checked 2 Dec). Fork B still open: 15–16 rank-words might not be printed. No test.

## 2 Dec 2026 00:50 SGT — t775u user correction
User: already told us the 140 screenshots are two pages / two-column screens, so they are the full ebook, not 140 of 299. Confirmed in trinity_full 19 Nov §0 and 30 Nov memory. t774 answer and the locations-file caveat were stale. Apology given. Remaining limits on "21 are in the 558": exact list form only (75 plural/fem-only lemmas out), Everand is later ebook not 2024 print, Fork B 15–16 may not be printed. No test.

## 2 Dec 2026 01:00 SGT — t777u daily progress-review routine
User allowed a review of our conversations, capped at 2% of usage per 24 hours, to retain progress. Created routine "Alice daily progress review" (id alice-daily-progress-review): every day around 9:00 AM SGT (flexible ±30 min), 7 days because they said every 24 hours. Reviews last 24h only, updates SETTLED.md / USER_HYPOTHESES.md / STATE_NOW / memory when something actually settled, no tests, no seeds. Silent when nothing new; short note here only if records changed. Cannot hard-stop at exactly 2%; work is bounded instead. Paused "Alice run progress" (@every 40m) left paused. Weekly usage was 34.6% used, resets Fri 4 Dec 09:13 SGT; limit shared with other apps on the plan.

## 2 Dec 2026 11:53 SGT (t778u)
User: #40 'filter the cover passes' meant BACK cover, not front. Recorded in USER_HYPOTHESES #40 and SETTLED. Back alone passes within-picture repeat ban (énergie×6, public×2 out). User also said remaining weekly usage will be used up over the next 3 days (resets Fri 4 Dec 09:13 SGT). No test run.

## 2 Dec 2026 12:00 SGT — t779u back-cover filter count
User: start the count. Analysis only, no test, no solver, no seeds. Script `analysis/backcover_filter_count.py`, report `analysis/backcover_filter_count_2026-12-02.md`.
Standing filter: within-picture repeats out (the back-cover model) and plurals out. 8-sets from the launch pictures, cover required, later-edition pages out. Crossed cover A/B/C, cross-ban, fem, reserve énergie/physique, p291 in/out, all-contribute vs padding.
Headline: **0** all-contributing 8-sets yield exactly 14. p151 is always empty, so without p291 there are only 7 contributing pictures and every exact-14 8-set is padded. The unique all-contribute 8-set (with p291) has 18–25 words. The held loose-12 cannot arise (bilan, baguette, acheter die). Within-ban is lemma-global: p37/p116 also kill front-cover énergie; p158 also kills p116 travail.
Without p291, a 12+2 exists only for front cover, cross allowed, fem in, reserve no: two **new** lists with monnaie/pierre (classic 7-core + 1 pad, and p158-out swapping travail for indice + 2 pads). Back-blurb cover (B) and front+back wrap (C) only give 8+6 / 9+5 and 10+4 / 11+3; not searched as fixed 14s; économie/science overlap sommaire 18–19. Six p291 12+2 strings with monnaie/pierre already 0 in recon32; 23 such 12+2s are new. USER_HYPOTHESES #40 updated with the counts. No pack, no test.
- 2 Dec 12:13 SGT (t781u): Claude ask written CLAUDE_ASK_2026-12-02.md (back-cover count; flagged mondiale is fem, not exact form).

- 2 Dec 12:16 SGT (t782u): Claude reply on back-cover reading: not credible as written; blurb is running text (6 cover words contradict clue 10); wordless pad = evidence against; mondiale strike. Claude said Fork A gives 16 - true only if every survivor must be in the 14; Fork A (choose 12 from leftover pool) not killed. Back-cover filter lists: no pack. Not a user lock.
- 2 Dec 12:24 SGT (t783u): user hypothesis #41 recorded (8 pics give >14 after filters; some words may be in page text on picture pages). Not a lock.

## 2 Dec 2026 12:36 SGT — t784u Fork A pool count
User: start the count. Analysis only, no test, no solver, no seeds. Script `analysis/forkA_pool_count.py`, report `analysis/forkA_pool_count_2026-12-02.md`.
Fork A = clue 10 bans only million/minutes/opinions; author then chose 12 from the leftover interior pool, in picture/print order; cover monnaie/pierre = 13–14 both orders. Classic 7 interiors, plus a p291 series. Exact BIP39 forms; fem and other-plural switches reported separately. A0 (only the three named out) equals A1 (plurals already out) under exact forms.
Headline: #41 part 1 holds for A0/A1. Classic 7 leave **16** exact interior words, or **14** if énergie/physique are reserved — already more than 14 before the cover. C(16,12)=1,820 ordered 12s (print order known) × 160 standard-frame phrases = **291,200**. All 7 pictures can still contribute (847 / 795 of those 12s, credits in/out). With p291, N=23, C=1,352,078, **216.3M** phrases — too big for a fully derived Termux pass.
A2 + reserve + credits in collapses to the **held classic 12, already exhausted**. A2 + reserve + credits out is held 12 + source, **all 13 subsets already exhausted** (p1_dropone / Q packs). A3/A4 cannot form a 12 from the classic 7: bilan×2 dies, p151 is empty, N=9–11. Those need p291 (and still pad p151) or a local within-ban.
W1 is exactly A3 with a local within-ban and every source out, including the p116 header: one 12, p151 empty. It was run with énergie/monnaie, **not** monnaie/pierre (160 phrases still open). The fixed-prefix scanner (252 prefixes) misses inorder packs such as W1. #41 part 2 (page text around pictures) was not counted; p37 prose and p291 running text stay outside the images. No pack, no test. USER_HYPOTHESES #41 updated with the counts.

## Fork A Termux pack built (2 Dec 2026 ~12:50 PM Asia/Singapore UTC+8)

User go t787u. Soft A0 pack at `forka/` + `forka.tar.gz`. **Not run on the box** (dry-run spot checks only).

Slices (credits-IN, fem-OUT, exact BIP39; frame = perm monnaie/pierre × perm vision/vitesse × accepter × pick sommaire5 × perm energie/physique × open always win = 160/12):

| label | 12s | phrases |
|------|-----|---------|
| w1_gap | 1 | 160 |
| a0_classic_reserve | 91 | 14,560 |
| a0_classic_noreserve | 1,820 | 291,200 |
| a0_p291_noreserve | 1,352,078 (128 shards) | 216,332,480 |
| a0_p291_reserve | 293,930 (128 shards) | 47,028,800 |

Pasteable block: `forka/RUN.txt`. Runner: `forka/run_forka.sh`. Caveats: 14 classic lists already tested with monnaie/pierre will be re-touched cheaply; credits-OUT order not packed; `--fast` 0 only clears if clue-9 gate trusted. ETA: reserve minutes; 291k ~10–20 min phone; 216M multi-day at slow phone fingerprint rate.

- 2 Dec 12:38 SGT (t801-803u): Fork A pack forka RE-RUN with good ~/hunt.py (first 12:05 run used old downloads/hunt.py, no solvefile, silently failed). All 259 labels logged in searches.log; e.g. s127_k7 698,880 combos 1.0s C engine 0 hits. Total ~263.7M --fast, 0 hits. Clears Fork A soft A0 classic+p291 only if clue-9 eight are right.
- 2 Dec 14:26 SGT (t810u): user #42 recorded (shared 22-24 lock open/always/win may be everyone's blind spot). Not a lock.
- 2 Dec 14:39 SGT (t811u): user dropped #42; clue 7 order network->open, always->always, prevail->win. No swap pack.
- 2 Dec 20:45 SGT (t814u): ch4 first page scan -> analysis/ch4_page_scan_2026-12-02.md. 20 BIP39 words; énergie x8 would fail clue-10 repeat filter; first once-only words physique, source. User doubts énergie for word 20 (too obvious, chapter title). Not a lock.
- 2 Dec 21:44 (t815u): user recalled meaningful-sentence hypothesis; recorded as USER_HYPOTHESES #43. Nothing run.
- 3 Dec 2026 ~7:50 AM SGT (t817u/t818u): full recon sweep -> analysis/recon_sweep_2026-12-03.md. X: no new author clue (last 25 Dec 2024), no author answer to any hunt question; the one substantive reply (12 Oct 2024, image order) is hedged "je pense… non?". @andrewXXVIII tested ~25 quadrillion across physical+3 ebooks, 0. New hunter Discord (meiljcqb 2 Dec). Past puzzle: Noizat's BitcoinTalk handle = "Boussac" (Creuse town) -> corroborates accepter(23) for word 17; 2015 cover puzzle = 16x16 256-bit grid, author made 2 manual errors (precedent). énergie IS a BIP39 word (rank 670 father; earlier grep "absent" was a normalization artifact, hunt.py accent-folds). New hypotheses #44–#47 (bot-proposed, not locks). Pack QUEUED not run: w2021 (word 20/21 reassessment, 10 pairs, 1,600 combos / 1,440 new) at w2021/ + w2021.tar.gz, paste w2021/RUN.txt. Richot's /workspace/richot/recon_2026-12-03.md not present at sweep time. Nothing contradicts SETTLED.
- 3 Dec 08:01: Richot recon in /workspace/richot/recon_2026-12-03.md (Kindle ed. dated 23 Sep 2024; no public 2024 print interior photos; @kneisseh p158 baguette+minutes; leads: single-slot slip sweep gated clue 9 (check recon33/34, G15/G16 overlap first), read-only count of 'plusieurs fois' across 36 picture-text files). Nothing run.
- 3 Dec 08:50 (daily review): SETTLED updated — Richot back for recon; énergie is BIP39 (rank 670); user trusts clue 9 (t809u, stance); print-risk + t826u recon mission on print pictures (contacts drafted, nothing sent). t823u: user recalled reverse-picture-order idea (already tested 17 Nov on held set only, dropped 21 Nov). Nothing run.
- 3 Dec 2026 ~09:45 SGT: wrote analysis/print_contacts_2026-12-03.md (print-owner contact list + drafts; nothing sent).
- 3 Dec 2026 ~09:50 SGT: appended 'Circle round 2' (12 candidates, 6 French drafts) to analysis/print_contacts_2026-12-03.md; nothing sent.

- 2026-12-03 10:10 SGT: w2021 RUN by user in Termux. 10/10 templates (1,600 phrases, --fast clue-9 gate), hits 0, no FOUND_SECRET. Words 20-21 pairs over {énergie, physique, source, travail, chaleur} are cleared under the held frame (incl. physique/source).

- 2026-12-03 20:00 SGT: Konsensus 2024 EPUB purchase (bitcoin, $10) put ON HOLD by user (BTC down ~20%); Priority 1 in ROADMAP.md.

- 4 Dec 2026 ~02:15 SGT (t887u go, research only): analysis/heavy_research_2026-12-04.md. Only 2018/2022 Olympic words are in the book (SETTLED updated); 558 strict = 556 (vétuste, réformer artifacts); département method does not extend beyond 15–17; ch11 opening gives 20–21 alt monnaie/pièce, pièce/métal. QUEUED (not run): Q1 Fork A × wide frame 2.45–4.28M, Q2 no-gate 14,560, Q3 p291 1.82B, Q4 back-cover 873,600, Q5 adopter 14,560. 22–24 stay fixed.

## 4 Dec 2026 01:16–01:33 SGT — HEAVY RUN on the box (user go t887u; t888u checksum-only for SLIP1; t892u "Run everything" + address match on survivors approved)
All 0. No checksum survivor anywhere, so nothing was ever derived from a gated run. No FOUND_SECRET. Logs: `slip1/searches.log`, `q1204/searches.log`. hunt.py production sha 8ca1a7da (copied into slip1/ and q1204/). Positive control (planted gate) found 3/3 on held and pool14 before the SLIP1 run.
- **SLIP1, the single-slot slip sweep (Richot lead 1), CHECKSUM-ONLY:** each slot 1–23 opened to all 2048 words, with the rest of that slot's block kept joint. Bases: held (23 slots, 7.0M), W1 core+hedged (48 templates, 169M), Fork A w1_gap + pool14 + pool16 (11.63B), G25-T1 H1 30 (106M), recon30 (101M), recon31 (956M), recon32 (2.24B), recon15 (39M), I1 (7M), M1 (3.5M), G25-T7 partial (44/690 slots, 3.98B; stopped on purpose, redundant). **Total 19.24B, 0 survivors.** Not run: G25 t6/t2/t4 (broad packs, redundant for a one-slot slip).
- **Q1** (#50/51, heavy_research F4): Fork A N=16, credits IN+OUT orders × 13–14 monnaie/pierre × vision/vitesse × accepter × 18–19 pick-2 of 7 sommaire (42) × 20–21 over 8 ordered pairs (énergie/physique, physique/source, monnaie/pièce, pièce/métal). 16 templates, **4,892,160**, gated + derive on survivors, 0. Every-picture subset is contained, so the full Q1 was run.
- **Q2, NO-GATE full derivation (nogate.py):** A0-reserve 91 × held 160 = 14,560, plus the extension 91 × 8 pairs × 2 × 2 × 20 = 58,240. **72,800 derived, 0 address match.** Does not depend on clue 9.
- **Q4:** back-cover 13–14 (pick science/théorie/économie) on Fork A N=16 × held 80 = **873,600**, 0.
- **Q5:** word 17 = adopter (Lot 46 Boussac) on reserve 91 × 160 = **14,560**, 0.
- **Q3:** p291 pool N=23 (credits-IN, 128 forka shards) × Q1 frame = 1024 templates, **1,817,192,832**, gated, 0.
- Remaining queue: nothing built is left unrun. Not run: Q3 credits-OUT order and the reserve p291 pool × Q1 frame; G25 t6/t2/t4 slips; always/open swap (dropped t811u).

## 4 Dec 2026 01:54–02:09 SGT — two remaining p291 variants (user go t895u)
Same method as the 01:33 run: hunt.py solvefile --fast (clue-9 gate, then derive on survivors only). Production hunt.py sha 8ca1a7da, work dir q1204b/. All 0. No checksum survivor, so nothing was derived. No FOUND_SECRET. Did not run G25 slip leftovers, the always/open swap, or Q1INV (user is running that on the phone).
- **Q3 credits-OUT:** p291 pool N=23, classic-16 order with *source* after *libre* (credits do not count), 128 shards × Q1 frame (18–19 pick-2 of 7 sommaire, 20–21 over the 8 pairs). 1024 templates, **1,817,192,832**, 0.
- **Q3 reserve 21-word:** p291 + classic 14 (énergie/physique reserved out of 1–12), credits-IN order as packed in forka/a0_p291_reserve, same Q1 frame. 1024 templates, **395,041,920**, 0.
- Remaining unrun (not requested): Q3 reserve × credits-OUT; G25 t6/t2/t4 slips; always/open swap (dropped t811u).

- 4 Dec 2026 02:47 SGT (user phone, Termux): Q1INV reversed-order pack (packs/q1inv.tar.gz) ALLDONE 900/900, 3,791,424 phrases, clue-9 gate then address on survivors: 0, no hit.

## 2026-12-04 03:32 SGT — Alice auto night (t907u): kernel + nogate_c + NG1
- Applied hunt_proposed.py as hunt.py (bak hunt_8ca1a7da.bak.py). t4 positions 230/0; t8 failures now rc=1; t8c threadfail fails loud.
- Reran F3 overlaps: print7p_p06_t017 / recheck_p05_t027 / print7p_p06_t018 → 0 hits.
- Built nogate_c (OpenSSL PBKDF2 + libsecp256k1 BIP84). BIP84 vector match; 1000 random match; planted HIT. ~7k/s gap=1.
- NG1 (Lead order) running in background: w2021 done 0; Q5 done 0; Q4 done 0; Q1INV in progress; then Q1; then SLIP1 held. Log: nogate_c/ng1_progress.txt

## 4 Dec 2026 04:11 SGT — hourly 6h-run check (routine)
Usage 60.5%, reset 09:13 SGT, stop still 97%. No hunter reply to the @MarseilleBTC post (5 impressions, reply_count 0). No mentions to @iwhhto since the post. Executor still running NG1 no-gate (derive every phrase, word 24 = win, no clue-9 gate): w2021, Q5 and Q4 finished 0; Q1INV at 750/877 remaining batches, 0 so far, then Q1 and SLIP1 held. No FOUND_SECRET file. No new test started (avoid overlapping file use). Labbani/Evrard ask still waiting on the user (readers, not hunters).

## 2026-12-04 04:59 SGT — NG1 complete (nogate_c, gap=1, 0 hits, no FOUND_SECRET)
- Kernel hardened earlier (hunt.py 4bf71a53; bak 8ca1a7da). F3 overlap reruns 0.
- nogate_c ~7-7.8k/s typical.
- NG1: w2021 1600; Q5 14560; Q4 873600; Q1INV 3791424; Q1 4892160; SLIP1 held 7045120. Combined ~16.63M derived. All address_match false.
- Next: reserve credits-OUT under gate; more no-gate insurance.

## 2026-12-04 05:02 SGT — post-NG1
- Reserve credits-OUT under clue-9 gate (9 templates, held+8 pairs): 0 gate hits.
- NG2 no-gate: forka noreserve held 291200; resout held+8pairs ~137k; gap=5 on w2021 (1600x10) and Q5 14560. All 0, no FOUND_SECRET.
- Starting NG3: noreserve credits-OUT held + Q4 gap=5.

## 4 Dec 2026 05:11 SGT — hourly 6h-run check (routine)
Usage 61.6%, reset 09:13 SGT, stop still 97%. No hunter reply to @MarseilleBTC (7 impressions, reply_count 0). No mentions to @iwhhto. NG1 already reported to the user (16.63M derived, 0). NG2 done 0. NG3 still running (noreserve credits-OUT held done 0; Q4 gap=5 in progress). No FOUND_SECRET. LinkedIn sign-in form still waiting on the user.

## 2026-12-04 05:14 SGT — NG3 done
- NG3_noreserve_out_held 291200 gap=1: 0
- NG3_gap5_q4 873600 gap=5 (~1535/s): 0
- Next NG4: gap5 forka noreserve held IN+OUT, then gap5 Q1 (16 tmpl).

## 4 Dec 2026 06:10 SGT — hourly 6h-run check (routine)
Usage 62.3%, reset 09:13 SGT, stop still 97%. No hunter reply to @MarseilleBTC (9 impressions, reply_count 0). No mentions to @iwhhto. No new Richot or Lead files since the last check. NG4 still running (gap=5 Q1: 12 of 16 templates done, all 0 so far; about 13 minutes left). No FOUND_SECRET. LinkedIn sign-in form still waiting on the user. Next insurance (NG5) is queued to start when NG4 finishes: no-gate gap=5 on Q1INV (~3.79M) then SLIP1 held (~7.05M), about two hours, due to finish before the 9:10 stop. No new outreach (too few impressions, late evening in France).

## 4 Dec 2026 07:13 SGT — hourly 6h-run check
Usage 66.3%, reset 09:13 SGT, stop still 97%. No new mentions; @MarseilleBTC's earlier reply still has reply_count 0 and 8 impressions (our first reply is at 15 impressions). Thank-you draft still waiting on the user's OK. No new Richot or Lead files. Labbani LinkedIn invite already sent (Pending). NG4 finished 06:31 SGT: remaining Q1 gap-5 templates all 0, no hit. NG5 pass 1 (Q1INV gap 5) running, 250/900 at 07:10 SGT, all 0; ETA about 08:54 SGT. Pass 2 (SLIP1 held, ~7.05M, ~76 min) would end around 10:10, past the 9:10 stop, so it will not be started after pass 1. No new hunter DMs (midnight in France). GitHub push still waiting on the user signing in on the box.

## 4 Dec 2026 08:15 SGT — hourly 6h-run check
- NG5 (no-gate, Q1INV gap 5) process gone; last log 07:29 SGT at ~360/900 (385 log lines), all address_match false, no FOUND_SECRET. Stopped early, cause unknown. Not restarted (remaining ~540 would overrun 9:10 test stop).
- Weekly usage 71.9%. Words 1-12 rework rank 1 on user hold (t929u).

## 2026-12-04 08:28 SGT — R1 page-text #41 (user go t938u)
Rank 1 from analysis/rework_1to12_2026-12-04.md: p37 prose in (chaleur, utile), A0 credits-IN pool N=18, C(18,12)=18,564 twelves. Hardened hunt.py (4bf71a53) --fast clue-9 gate. Pack: `r1_pagetext/`.
- **R1_pagetext_held** (held 15–24 ×160): **2,970,240** combos, 0 hits, 0.5s C engine, address_match=false, no FOUND_SECRET. Complete 08:28:14 SGT.
- **R1_pagetext_q1_*** (Q1-wide: som7 × 8 pairs for 20–21): 8/8 templates, **24,950,016** combos, 0 gate survivors, ~3s total, no FOUND_SECRET. Complete 08:28:27 SGT.
Clears Rank 1 under the clue-9 gate for held + Q1-wide frames. Does not clear print-vs-ebook or clue-9 itself.

## 2026-12-04 08:31 SGT — R2/R3/R4 (user go t939u)
From analysis/rework_1to12_2026-12-04.md. Packs: `r2_soft/`, `r3_local/`, `r4_fem/`. Hardened hunt.py --fast for gate; python-nogate for full derivation (nogate_c binary missing libsecp256k1.so.2 this session). All complete, 0 hits, no FOUND_SECRET.
- **Rank 2 print-soft belly** (48 twelves × held): gated **7,680** (R2_soft_held_gated, C engine 0.2s, 08:30:11 SGT) 0; no-gate **7,680** derived (R2_soft_held_nogate, 23.2s) 0. Finish ~08:30:57 SGT.
- **Rank 3 USER local-within source kept** (4 lists × 160 = 640): no-gate full derivation all 0 — drop_metier, drop_joindre, credout_drop_metier, credout_drop_joindre. Finish ~08:30:59 SGT.
- **Rank 4 fem-in mondial** (160): no-gate full derivation 0 (R4_fem_mondial_nogate). Finish 08:31:00 SGT.
- 2026-12-04 08:34 SGT: nogate_c FIXED. Installed libsecp256k1-2 (0.5.0-2+b1); ldd resolves libsecp256k1.so.2. Validated: BIP84 official vector h160 c0cebcd6… matches; 50/50 random 24-word phrases match python derive. NG5 not restarted (needs user go).

## 2026-12-04 08:45 SGT — daily review
- SETTLED: hypotheses count fixed to #1–#51; alice-board full archive push (07:25 SGT, box signed in to GitHub) recorded. The 07:13 line "GitHub push still waiting" is superseded.
- 2026-12-04 10:41 SGT: User found MarseilleBTC post 1804057304662225115 (21 Jun 2024) with a print-copy photo of the book's spine. Saved spine/marseille_shelf.jpg + spine_zoom.png. Spine reads title (small, blurry) + PIERRE NOIZAT; second yellow copy shows PIERRE N... on its cover/back. 843x946, too low-res to read any extra mark or word. Spine stays on the print-check list (cover/spine/back) as partly seen, nothing new legible.
- 2026-12-04 10:46 SGT: SPINE SETTLED (user read it from the MarseilleBTC photo): only PIERRE NOIZAT + title + Konsensus star (publisher) logo. No extra word, number or mark. Back cover not yet seen.
- 2026-12-04 10:49 SGT: BACK COVER SETTLED: user cross-checked paperback, Kindle and hardcover; all identical (A propos du livre / A propos de l'auteur / Konsensus Network star / barcode). Image spine/back_cover.jpg. Outside of book fully checked, nothing hidden.

## 2026-12-05 18:38 SGT — next_frames 1–12 (user go t993u)

Three frames from `hypotheses/next_frames.md` (commit 1a42209) plus Frame 1's credit-in alternate (source in slot 2). Held 15–24 expansion ×160 each (13–14 perm monnaie/pierre, 15–16 perm vision/vitesse, 17 accepter, 18–19 pick 2 of sommaire 5, 20–21 perm énergie/physique, 22–24 open always win). Pack: `nf_frames/`. No FOUND_SECRET on either pass. Complete 18:38:19 SGT.

**Duplicate convention:** `hunt.py` does not drop a word that already appears in another slot. W1 already ran with physique (and énergie) in 1–12 and again in 20–21 / 13–14. Frame 1 and the slot-2 alternate follow that: held 20–21 stays `perm energie physique`, so all 160 phrases of those two templates contain physique twice (slot 7 and slot 20 or 21). Frames 2 and 3 have no overlap with 20–21.

**Self-test (before the run):** `nogate_c_v2` and `nogate_batch_v2` both PASS the official BIP84 vector (index 0 prefix c0cebcd6, index 1 prefix 9c90f934).

**(a) Gated** — hardened hunt.py (sha 4bf71a53) `--fast` clue-9 C engine, gap=1, path `m/84'/0'/0'/0/0`:

- **NF_F1_w1sib_held_gated**: 160 combos, 0 gate survivors, 0 hits, C engine 0.2s (wall 0.34s), address_match=false.
- **NF_F1alt_source2_held_gated**: 160, 0 gate survivors, 0 hits, 0.1s (wall 0.21s).
- **NF_F2_rarity_held_gated**: 160, 0 gate survivors, 0 hits, 0.1s (wall 0.20s).
- **NF_F3_two_per_pic_held_gated**: 160, 0 gate survivors, 0 hits, 0.1s (wall 0.23s).

Total gated: **640** combos, 0 gate survivors, 0 hits.

**(b) No-gate** — `nogate_batch_v2` (seed-reuse), gap=5, path `m/84'/0'/0'/0/0..4`, 0 derive failures, BATCHDONE 4, rc=0, no JOBFAIL, no FOUND file, wall 0.887s:

- **NF_F1_w1sib_held_nogate**: 160 derived (800 addresses), MISS, 0.
- **NF_F1alt_source2_held_nogate**: 160 derived (800 addresses), MISS, 0.
- **NF_F2_rarity_held_nogate**: 160 derived (800 addresses), MISS, 0.
- **NF_F3_two_per_pic_held_nogate**: 160 derived (800 addresses), MISS, 0.

Total no-gate: **640** phrases fully derived, **3,200** addresses, 0 hits.

These lists sit inside the N=16 (Frames 1, 1-alt, 3) or N=23 (Frame 2) pools already swept under the clue-9 gate with this same held frame; the gated zeros are therefore expected if clue 9 is trusted. The no-gate pass is new for these exact 12s and is independent of clue 9. Does not clear print-vs-ebook pictures, a different 15–24 frame, or 22–24 always/open swap.

## 2026-12-06 02:40 SGT — 18–19 pool raised to 7 (user t995u)
- Held 18–19 = any ordered pair from the full sommaire 7 (42), not 5 (20). Held frame ×336. No run started.

## 2026-12-06 03:05 SGT — 20–21 held set = 8 ordered pairs (user t998u)
- énergie/physique, physique/source, monnaie/pièce, pièce/métal, both orders. Held 13–24 ×1344. Repo clues/SETTLED.md also fixed for 18–19 = 7. No run started.

## 2026-12-06 03:24 SGT — 20–21 held = 24 ordered pairs (user t1000u)
- First four BIP39 words of ch4 p34 and ch11 p108, within-chapter, both orders. Held 13–24 ×4032. No run started.

## 2026-12-06 03:40 SGT — 13–14 held = 30 ordered pairs (user t1002u)
- Front monnaie/pierre lead + all ordered pairs of back-cover once-only six. Held 13–24 ×60480. No run started.

## 2026-12-06 11:19 SGT — no-repeat standing rule (user t1003u)
- Standing: no BIP39 word twice in one 24-word phrase (NFC). Default prune in hunt.py + nogate pack builders; `--allow-repeats` restores old behaviour.
- Held 13–24: raw ×60480 → **×34560** after prune (25,920 dropped). Main collisions: économie/monnaie/science (13–14∩18–19), monnaie (13–14∩20–21), monnaie/énergie (18–19∩20–21).
- Against next_frames 1–12 (no internal repeats in any): F1 18720 (physique+source collide 20–21), F2 34560 (no overlap), F3 24816 (source). No solver run.
- Evidence `words_13_14.md` / `words_15_24_audit.md` updated to ×34560. SETTLED (box + clues/) updated.

## 2026-12-06 12:07 SGT — 17 hedge ×3 + sommaire risk closed (user t1007u)
- Slot 17 held set expanded to {accepter, abdiquer, adopter}. Both hedges are NFC French BIP39 (ranks 3, 46) and in the 558; neither appears in F1/F2/F3.
- Held 13–24: raw **×181,440** (was ×60,480); no-repeat **×103,680** (was ×34,560). Pure enum via hunt.py norepeat_combination_count; no solver.
- Against next_frames: F1 56,160; F2 103,680; F3 74,448 (all ×3 vs prior joint counts).
- Sommaire print-photo risk: **no print photo on file** (Everand p002–p003 + Kindle sample only). Closed by **user ruling** « our sommaire is the same as the first print », not by a photo.
- p34/p108 print photos: optional only (would catch print-vs-ebook wording on ch4/ch11 openings); 24-pair set stays locked without them.

## 2026-12-06 12:21 SGT — F4/F5/F6 1–12 frames (user t1009u)
- Analysis only (no solver). Doc: `hypotheses/F4_F5_F6.md`; generator `analysis/f4_f5_f6/`.
- Multipliers: raw 181,440; no-repeat **103,680** (accepter-only historical 34,560).
- F4 (classic7, near pool, 266 yields, reading order): **25,126,398** unique 1–12 lists; ×103,680 ≈ 2.61e12 phrases. Inside-only 2,567; ICA 360,510.
- F5: C(12,7)=792 rosters; 120 with nonempty near pools; exact total 5,706,582,436 lists (×103,680 ≈ 5.92e+14); loose-12 rosters 0.
- F6 core = ICA 360,510 lists → 37.4B phrases @103,680 → ~10.4 h gated @1e6/s (~62 d nogate @7k/s). Held sets unchanged.
- 6 Dec 2026 F6+ (counting only): F6 core is **319,205 distinct** ordered lists (360,510 was the parse count; F4 near 24,488,328 distinct, inside 1,834). F6+ main (swap one wordless p5/p74/p154 for one classic + ≤1 lemma slip) = **106,533,028** lists (3.27e12 exact joint; ×103,680 = 1.10e13; 127.8 d gated @1e6/s). No-GUESS version 9,225,285. Doc: `hypotheses/F6_plus.md`; generator `analysis/f6_plus/`. Held sets unchanged.
- 6 Dec 2026 ~14:40 SGT F6 variants BUILT (no solver): (1) Core+slip 1,721,990 lists / joint 51,873,094,944 (~14.4 h @1e6/s) TODAY; (2) F6+ evidence 9,225,285 / 228,021,389,568 (~2.6 d); (3) F6++ yield-1 33,513,561 NEXT TARGET; (4) Hail Mary 106,533,028 / 3.267e12 (~37.8 d). Held 13–24 SETTLED 30/2/3/42/24 unchanged (reworked 15–21 used). Packs: f6_packs/* . Docs: hypotheses/F6_variants.md, HAIL_MARY.md. Measured gate ~9.59e5/s (stream_run --gate-only).
- 6 Dec 2026 ~15:16 SGT F4 inside-only Termux pack BUILT (no real search; smoke in fake HOME, 2+1 shards): `f6_packs/f4_inside.tar.gz` (45.8 KB). 1,834 distinct lists, exact joint 76,397,040 phrases (~80 s gated @9.6e5/s on box; phone slower). All 1,834 lists are already inside F6 Core (subset, 0 new). Not run.
- 6 Dec 2026 ~15:38 SGT F4 inside-only RUN on phone: 1,834 lists / 76,397,040 phrases, 0 hits (716.6 s, ~148k/s). Fix: packs now ship hunt_new.py (phone hunt.py lacked gate_staff).
- 6 Dec 2026 ~19:41 SGT F6 Core + slip FINISHED on box: 1,721,990 lists / 51,873,094,944 phrases, 0 hits (fast script from 68,800 lists). Keep-alive routine paused.
- 6 Dec 2026 ~19:49 SGT planted-answer test: all solver paths find a checksum-invalid win wallet; the risk is only the clue 9 eight / word 24 assumptions. Faster v2 engine prepared in f6_packs/common/v2/ (needs an approved real check).
- 6 Dec 2026 ~20:12 SGT planted test #2 (random invalid 24th word, scattered, ~15M): all engines hit; BIP84 vector pass; hunt.py --fast single-thread slowdown noted.
