# Pierre Noizat BIP39 treasure hunt — state (saved 2026-11-12)
Target: bc1q8zfy6wvvtskzkg4s343x42pyf363nmejspgc02, path m/84'/0'/0'/0/0, 0.2024 BTC unspent (Nov 2026)
- 24 words; 1-21 French (map by BIP39 index to English), 22-24 English = open always win
- Checksum: first 23 words must make exactly these valid 24th words: alien detect flip gas organ peasant staff trigger
- 18-19 from Table of Contents: monnaie | progrès | amour | bonheur | science | énergie
- 17 linked to author: pierre | alchimie (dept 75)
- 15-16: two Olympic years
- 1-14: rebuses from 8 images of 2024 PRINT edition, in order ("huit images en valent quatorze")
- Excluded: million, minutes, opinions
Images: P14 energy bar chart (Énergie libre); P42 yin-yang; P72 table of opposites (silence/parole, automne/printemps, donner/recevoir);
P99 ECB balance sheet spike; P101 Weimar stamp 2 Millionen; P105 baguette price vs work time; P109 bell curve; P174 identity web (opinions, achats, profession)
Verified French BIP39 (index, English): libre 1135 miss; noirceur 1326 pizza; blanchir 248 bus; silence 1768 table; parole 1432 real;
automne 174 between; donner 586 empty; recevoir 1604 silent; bilan 234 brush; baguette 194 blouse; travail 1914 upset; cloche 414 crisp;
hasard 969 jungle; chance 369 come; achat 29 adjust; métier 1241 only; pierre 1482 rice; alchimie 75 announce; monnaie 1265 own;
progrès 1555 seat; amour 97 army; bonheur 261 calm; science 1728 subject; énergie 670 father
NOT in list: printemps, noir, blanc, opinions (opinion is), profession, courbe, timbre, prix, pain
Note: official french.txt is NFD-encoded; normalize to NFC before lookups (naive grep misses accented words).
hunt.py notes: fold() strips accents, so accent handling is fine. Template syntax "pos[-pos]: [fixed|alt|perm|pick|inorder|seq] words"; seq groups split by " | "; tokens olympic/olympic0/olympic2/olympic48/dept; fr:/en: prefixes; "24: win". Must cover 1-23 exactly.
OPEN GAP: words 20-21 have no clue in the stated facts.

## Official clues (@e_ducat thread https://x.com/e_ducat/status/1824061155599438263), added 2026-11-12
1 "Une image vaut mille mots mais huit images en valent quatorze." 2 two Olympic years. 3 Département d'origine. 4 two in the sommaire.
5 two in a chapter on a central theme. 6 English translation in progress. 7 "A la fin, les réseaux décentralisés s'imposent toujours."
8 all on BIP39 list; 21 FR then 3 EN; map FR->EN by rank. 9 staff (1697) checksum + 8 words.
10 words 1-14 in book images in order; million/minutes/opinions excluded; WORDS 13-14 ARE ON THE COVER.
11 Olympic years tied to AUTHOR'S BIOGRAPHY (beware false info online); word 17 tied to author's NAME.
12 words 18-19 in sommaire. 13 WORDS 20-21 APPEAR AT THE START of a chapter on a central theme of the book.
14 words 22-24 = 2024 slogan of world brand inspired by TXT title (open always win).
Implications: cover image counts among the 8 images, so pages give words 1-12 across 7 interior images. Word 17 = pierre (name), not alchimie (dept clue 3 likely = 17? or concerns 17 only). Olympic years from bio (e.g. birth year, competed?).
Book = "Konsensus" (2024, ~200 pp; money/energy/information/entropy). Author born 1965 (not Olympic), Polytechnique, Columbia MBA 1991, Bitcoin from 2009, Paymium 2011, books 2011-2012 (Bitcoin Book, Bitcoin monnaie libre), 2015 (mode d'emploi), 2024 Konsensus. Olympic-year bio candidates to verify: 1984/1988 (school years?), 1992, 2012, 2024. Clue 9 uses 1-based ranks (staff = 1697), so hunt.py "olympic" (year counted from 1) is the right token.
The 9 image groups in template_draft.txt currently cover 8 interior images guesses; with the cover as one of the 8 images, only 7 interior images feed words 1-12.

## 2026-11-12 evening research
- Book TITLE is "L'énergie, face cachée de la monnaie" (ISBN 9789916723869, 29 May 2024). Konsensus / Konsensus Liberty Press is the PUBLISHER, not the title. Inner-ring earlier error corrected.
- Cover image saved as cover.png from konsensus.net. Printed BIP39 words on cover text: only énergie and monnaie. Graphic is abstract yellow/blue torus (network vs solid). Words 13-14 most likely perm energie monnaie.
- Chapter openings: no public full 2024 text found. Blog notes (questioneurope, Jul 2024) paraphrase ch.11 as starting with a definition of monnaie. Zoboko TOC dead. Everand 2025 still needed for exact openings.
- Sommaire chapter titles that are BIP39 FR: énergie, monnaie, progrès, amour, bonheur, science (matches the 18-19 pool). liberté/identité/etc. are NOT in the French BIP39 list.
- No 4.97B search was ever started; only a ~4 min C speed-test with dummy olympic words (0 hits).
- Tighter t_cover.txt dry-run: ~742M combos (runnable in ~1 min with --fast) but picture groups still guessed.
2026-11-12T13:12:40+00:00 outer_v1: 829440000 combos, 0 hits, 24s C

## 2026-11-16 ~20:35 SGT: print8 (word 17 LOCKED = pierre, user decision t187)
- Correction: author born May 1960 (not 1965).
- print8v/8n/8s/8p = print7v/7n(+audit gap)/7s/7p with only "17: accepter" -> "17: pierre". 1813 templates, 1,394,847,901,440 combos, 0 exact dupes vs print7.
- Split: split8_manifest.md. Box (box8/ working dir, prod hunt.py) runs box8_list.txt via run_print8_box.sh -> run_print8_box.out. Phone: phone8.zip (print8x/ + run_hunt.sh, v2 encrypted).
- print7p PAUSED (SIGSTOP) at 865/1200 (p08_t025); no auto-resume.
