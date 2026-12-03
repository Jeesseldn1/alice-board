# Research: words 22-23 (and 24): is "open always" a trap?  (compiled 2026-11-14 ~05:30 SGT, read-only)
No searches were run or queued. The only commands were wordlist rank lookups and reads of public pages/tweets.

## 1. Exact official wording (verbatim)
Original tweets fetched via api.fxtwitter.com, with times converted to SGT. The bitcoin.fr/chasse-au-tresor (25 Dec 2024) wording is identical apart from punctuation and line breaks.

- **Indice 7/7** (26 Sep 2024, 8:32 PM SGT) https://x.com/e_ducat/status/1839281849475973429
  > "A la fin, les réseaux décentralisés s’imposent toujours."
- **Indice 8/14** (28 Nov 2024, 6:29 PM SGT) https://x.com/e_ducat/status/1862081394848989485
  > "Indice 8/14: tous les mots se trouvent sur la liste normalisée http://github.com/bitcoin/bips/blob/master/bip-0039/.
  > Les 21 premiers mots à trouver (dans le livre) sont en français et les 3 derniers en anglais. Remplacer ensuite chacun des 21 mots français par celui du même rang dans la liste english.txt"
- **Indice 9** (4 Dec 2024, 10:37 PM SGT) https://x.com/e_ducat/status/1864318001815634116
  > "Indice 9: pour vérifier que vous avez bien trouvé les 23 premiers mots, le mot staff (1697) peut être utilisé en 24e position pour former une phrase mnémonique valide compatible avec les wallets permettant d’utiliser des phrases de 24 mots, notamment Green wallet de Blockstream."
  Follow-up (10:43 PM SGT) https://x.com/e_ducat/status/1864319521533706382
  > "En fait, n’importe lequel de ces 8 mots peut être utilisé en 24e position comme mot de vérification (checksum):
  > alien detect flip gas organ peasant staff trigger
  > Il suffit alors de le remplacer par le 24e mot (qui n’est PAS parmi les 8 mots ci-dessus) et de calculer la “seed”."
- **Indice 14/14** (25 Dec 2024, 4:58 PM SGT) https://x.com/e_ducat/status/1871842977611665462
  > "Indice 14/14: les mots en 22e, 23e et 24e position forment un slogan utilisé en 2024 par une marque connue dans le monde entier, inspiré par un titre du groupe Tomorrow x Together."
- Root post (15 Aug 2024): "...dérivée d'une phrase de 24 mots (BIP39, no checksum) dont 21 sont cachés dans ce livre". The blog post https://e-ducat.fr/2024-09-29-adresses-et-chemins/ adds: seed = hash of the phrase itself, path m/84'/0'/0' then m/0/0, no passphrase.

### What the wording settles
- **Rank mapping applies only to the 21 French words.** Clue 8 says "Remplacer ... chacun des **21** mots français". The 3 English words are used as written, with no translation and no rank mapping. The wallet string is therefore `<21 English words mapped by rank> open always win`.
- **Order comes from the slogan.** "forment un slogan" ("form a slogan") means positions 22, 23, 24 follow the slogan's own word order. No other ordering rule is given.
- **Source of the words.** The 3 English words are not in the book ("21 sont cachés dans ce livre"). They come from the slogan, which the clue says was "inspiré par un titre" (inspired by a title) of TXT.
- **Clue 9's check covers exactly the first 23 words.** That includes 22 and 23, so open/always are inside the checksum test. Word 24 is excluded on purpose.
- **Clue 7 matches the slogan.** "Decentralised networks always prevail in the end" is effectively a French rendering of "Open always wins". The author pointed at the slogan in September 2024, before clue 14.

## 2. The slogan
- Samsung Global Newsroom, 17 Jul 2024: "Samsung Releases Galaxy Brand Anthem ‘Open Always Wins’ With TOMORROW X TOGETHER". The guitar riff was teased at Galaxy Unpacked **Paris** on 10 Jul 2024. It is tied to Team Samsung Galaxy and the Paris 2024 Olympics, and there was an "Open Always Wins" dance challenge. Joongang Daily, Billboard, Forbes and Aju Press report the same.
  https://news.samsung.com/global/samsung-releases-galaxy-brand-anthem-open-always-wins-with-tomorrow-x-together
- The direction is technically reversed: Samsung's "Open always wins" (Galaxy "openness" positioning) gave the TXT song its title, not the other way round. The author's "inspiré par un titre du groupe" is loose wording, not a hint at a different phrase. No other TXT title yields 3 BIP39 English words that a world brand used as a slogan. Checked: titles such as "Do It Like That", "Back for More", "Sugar Rush Ride" and "Deja Vu" contain non-BIP39 words or aren't brand slogans. **Unverified:** I did not review all TXT titles exhaustively, but nothing else fits "2024 + world brand + TXT".
- Timeline: book May 2024, slogan July 2024, hunt launched 15 Aug 2024. A post-book slogan explains why 3 words are "outside" the book.

### Ranks (1-based, checked in en.txt = official english.txt)
| word | rank | 0-based | in en.txt | French word at same rank |
|---|---|---|---|---|
| open | 1242 | 1241 | yes | meuble |
| always | 61 | 60 | yes | agencer |
| win | 2011 | 2010 | yes | violon |
| wins | — | — | **no** | — |
| reopen | 1460 | | yes | (not plausible) |
French equivalents in fr.txt: ouvert/ouvrir/toujours are **not** in the French list, while gagner (889) and victoire (2003) are. A French-language version of the slogan therefore can't be built from the list, which agrees with clue 8 saying these 3 are English.

### Candidate 3-word sequences using BIP39 English words
1. **open always win**: the slogan with "wins" singularised, because "wins" isn't on the list. This is the current assumption.
2. always open win: no source anywhere uses this order. It only covers an author typo.
3. open always + some other 24th word: irrelevant to hits (see section 5).
No other 2024 world-brand slogan made of 3 BIP39 words that links to TXT was found.

## 3. Logic check: is the wallet string really "... open always win"?
- Yes. Clue 8 maps only the 21 French words. The English words are already English-list words, so mapping them again (to meuble/agencer or anything else) contradicts the clue text.
- The engine is consistent with this. The templates use `22: en:open`, `23: en:always` (English indexes 1241/60). audit/AUDIT.md recorded end-to-end planted-phrase tests (HIT + ADDRESS MATCH, 0 failures) and states "0-hit results depend ONLY on words 1-23 indexes".
- fastsolve.c reports a HIT only when all 8 author checksum bytes match (64-bit filter over words 1-23). Word 24 is used only afterwards, to derive the address.

## 4. Hunters on the last 3 words (see research_hunters_comments.md, research_x_article.md)
- Every hunter found locks "open always win": the jeuxvideo.com thread (Sep 2025), the JVC hunter who is "sure" (Samsung + TXT), @jollyroger1480 (8 Nov 2026: "all fails with open always win locked"), and @gabrielbtc21.
- @gabrielbtc21 (3 Nov 2026) explicitly lists "le slogan ?" among the assumptions that might be false. He also ran scenarios "jusqu'à 2048×2048 mots libres sur deux positions", but **which** two positions is unknown. If they were 22-23 with a correct 1-21, he would have found it, so this is weak evidence against a 22-23 trap. Unverified.
- New web search this session: no hunter proposes a different slogan or order. stacker.news item 1609956 (7 Nov 2026, OP = Konsensus) repeats clue 14 in English and adds nothing.
- Precedent: in the author's 2015 hunt, the author himself made 2 bit errors in the puzzle image (solved June 2025). An author error is possible in principle, but would more likely sit in his own 8-word computation or in the 1-21 content than in a famous slogan.

## 5. Checksum consistency (clue 9 vs win)
- The 8 words' 0-based indexes split into top 3 bits (entropy bits 254-256) and low 8 bits (checksum byte):
  alien 0/50, detect 1/227, flip 2/200, gas 3/0, organ 4/227, peasant 5/17, staff 6/160, trigger 7/68.
  The top 3 bits are exactly 0..7, one each. This is the correct pattern for "all valid 24th words of a fixed 23-word prefix", so the author computed the list properly. The checksum bytes look random (two 227s are just chance).
- win = 2010 → top3 7, low8 218. It shares entropy bits with trigger but has the wrong checksum byte, so it's correctly "NOT among the 8" and "no checksum" holds. **Fully consistent, and it implies nothing about 22-23.** SHA-256 mixes all 253 bits, so nothing in the 8 words can reveal words 22-23 separately.
- The user's point stands: word 24 can't explain 0 hits. Only words 1-23 can.

## 6. Ranked alternatives for words 22-23
| # | words 22-23 | evidence | confidence |
|---|---|---|---|
| 1 | **open always** | clue 14 + Samsung/TXT 2024 anthem (exact match, Paris 2024 Olympics fits the hunt's themes), clue 7 paraphrases it, clue 8 says English used as written, all words on the list | **~95%** |
| 2 | always open (order swap) | no source; covers only an author typo | ~1% |
| 3 | author computed the 8 words from a different 23-word prefix (error in his own calculation) | 2015 hunt precedent of author errors; can't be told apart from a wrong 1-21 | ~2-3%, not specific to 22-23 |
| 4 | a different slogan or a mapped/translated form (e.g. meuble agencer) | contradicts clue 8's "21 mots français"; no fitting slogan exists | <1% |

## 7. Bottom line, and what this changes
- **No finding overturns "open always" for 22-23.** The clue text, slogan, ranks, checksum structure and engine handling all agree. It's the best-supported part of the phrase. The user's hunch that 22-23 are the trap is **not supported** by the evidence. The 0 hits point back to words 1-21, especially 1-14 from the 2024 print images, 13-14 and the years.
- Clue 7 is extra confirmation, already published in Sep 2024, and it hadn't been listed as support before.
- **If the user still wants it tested later (not run, hold in force):** the cheapest hedge is a ×2 order swap (always open) on an otherwise-best template. A ×2048 "free word 23" or ×4.2M "free 22+23" sweep would only be informative on a 1-21 template we're confident in, and there's no such template yet. Recommend not spending compute on 22-23 until the 2024 book is verified.
