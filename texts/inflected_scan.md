# Inflected-form BIP39 scan

Source texts: `/workspace/noizat-hunt/images_text/`.
Lists: official `fr.txt` / `en.txt`, compared NFC-normalized (and accent-insensitive).
Ranks are 1-based French BIP39 indices; English is the word at the same rank.

Two match categories besides exact:
1. **Inflected (noun/adjective)** — plural (`-s`, `-x`, `-aux`), feminine (`-e`, `-es`, `-ne`, `-le`, `-euse`, `-rice`, `-ive`), and plural feminine. This is the category that can change templates.
2. **Verb forms (weaker)** — conjugated or participle forms whose infinitive is on the list, reported separately.

Elision (`l'énergie` → `énergie`) is stripped before matching and already handled.
Official clue 10 excludes the surface words **million**, **minutes**, **opinions** (and therefore their exact lemmas million / minute / opinion).

Figure transcripts contain the text *in the graphic and its caption*, not the surrounding body prose, except a short lead-in when it sits immediately against the figure (noted in the transcript).

## Per-page results

### Everand p17 — chart « Echelle mondiale » (slot words 1–12, current template: échelle)

Transcript: `images_text/p17.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 1 | Echelle | échelle | 612 | erase | exact |
| 12 | énergie | énergie | 670 | father | exact |
| 16 | Source | source | 1802 | thrive | exact |

**NEW inflected matches** (noun/adjective morphology)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 2 | mondiale | mondial | 1263 | oven | feminine -e |

**Verb forms:** none.

### Everand p22 — caisson of 10 dots (extra figure; no text in the graphic)

Transcript: `images_text/p22.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 9 | système | système | 1843 | town | exact |
| 12 | caisson | caisson | 313 | check | exact |

**NEW inflected matches:** none.

**Verb forms:** none.

### Everand p24 — spread-dots + combination/Pascal diagram (extra figure)

Transcript: `images_text/p24.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 9 | nature | nature | 1303 | people | exact |
| 14 | théorie | théorie | 1878 | turkey | exact |
| 28 | mesure | mesure | 1237 | once | exact |
| 35 | caisson | caisson | 313 | check | exact |

**NEW inflected matches** (noun/adjective morphology)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 40 | positions | position | 1525 | salon | plural -s |

**Verb forms:** none.

### Everand p25 — red bell-curve / Probabilité (extra figure; print used cloche/hasard/chance)

Transcript: `images_text/p25.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 35 | mesure | mesure | 1237 | once | exact |

**NEW inflected matches:** none.

**Verb forms:** none.

### Everand p37 — « Énergie libre » bar (slot words 1–12, current: libre / énergie)

Transcript: `images_text/p37.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 1 | Énergie | énergie | 670 | father | exact |
| 2 | libre | libre | 1135 | miss | exact |
| 3 | énergie | énergie | 670 | father | exact |
| 4 | libre | libre | 1135 | miss | exact |
| 10 | énergie | énergie | 670 | father | exact |
| 19 | travail | travail | 1914 | upset | exact |
| 24 | énergie | énergie | 670 | father | exact |
| 25 | libre | libre | 1135 | miss | exact |
| 29 | chaleur | chaleur | 367 | column | exact |
| 30 | utile | utile | 1959 | visit | exact |
| 31 | énergie | énergie | 670 | father | exact |
| 33 | énergie | énergie | 670 | father | exact |
| 35 | énergie | énergie | 670 | father | exact |
| 37 | énergie | énergie | 670 | father | exact |
| 43 | Energie | énergie | 670 | father | exact |
| 45 | Energie | énergie | 670 | father | exact |
| 47 | Energie | énergie | 670 | father | exact |
| 49 | Energie | énergie | 670 | father | exact |
| 51 | Energie | énergie | 670 | father | exact |
| 53 | ÉNERGIE | énergie | 670 | father | exact |
| 54 | LIBRE | libre | 1135 | miss | exact |

**NEW inflected matches** (noun/adjective morphology)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 42 | exemples | exemple | 766 | garden | plural -s of a -le word |

**Verb forms:** none.

### Everand p41 — tree of life (extra figure)

Transcript: `images_text/p41.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 42 | séquence | séquence | 1751 | suspect | exact |

**NEW inflected matches** (noun/adjective morphology)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 25 | Animals | animal | 111 | assist | plural -s |

**Verb forms:** none.

### Everand p50 — outils / états boxes (slot words 1–12, current: outil nombreux)

Transcript: `images_text/p50.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 34 | nombreux | nombreux | 1329 | plastic | exact |
| 39 | outil | outil | 1404 | quarter | exact |

**NEW inflected matches** (noun/adjective morphology)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 1 | outils | outil | 1404 | quarter | plural -s |
| 23 | outils | outil | 1404 | quarter | plural -s |

**Verb forms (weaker)**

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 11 | sorti | sortir | 1794 | then | verb bare stem + r |
| 20 | sortent | sortir | 1794 | then | verb 3pl -ent → -ir |
| 37 | énumérés | énumérer | 691 | film | verb participle -és/-ées → -er |
| 45 | sorti | sortir | 1794 | then | verb bare stem + r |

### Everand p67 — portrait of Rudolf Clausius (extra figure; no text on the photo)

Transcript: `images_text/p67.txt`

**Exact matches:** none.

**NEW inflected matches:** none.

**Verb forms (weaker)**

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 3 | observe | observer | 1352 | pottery | verb participle -é/-e → -er |

### Everand p74 — yin-yang symbol (extra figure; print rebus noirceur/blanchir)

Transcript: `images_text/p74.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 12 | énergie | énergie | 670 | father | exact |
| 25 | énergie | énergie | 670 | father | exact |

**NEW inflected matches:** none.

**Verb forms:** none.

### Everand p95 — Dévaluation monétaire chart through 2025 (extra figure; likely absent from 2024 print)

Transcript: `images_text/p95.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 9 | ampleur | ampleur | 100 | arrest | exact |
| 24 | mesure | mesure | 1237 | once | exact |
| 31 | Source | source | 1802 | thrive | exact |

**NEW inflected matches:** none.

**Verb forms:** none.

### Everand p116 — Source d'énergie table (extra figure)

Transcript: `images_text/p116.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 1 | Source | source | 1802 | thrive | exact |
| 2 | énergie | énergie | 670 | father | exact |
| 9 | Energie | énergie | 670 | father | exact |
| 13 | Fossile | fossile | 856 | helmet | exact |
| 14 | travail | travail | 1914 | upset | exact |
| 15 | manuel | manuel | 1199 | noise | exact |
| 16 | Energie | énergie | 670 | father | exact |
| 18 | Physique | physique | 1478 | reward | exact |
| 21 | Energie | énergie | 670 | father | exact |
| 26 | Energie | énergie | 670 | father | exact |

**NEW inflected matches** (noun/adjective morphology)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 22 | future | futur | 888 | humble | feminine -e |
| 27 | future | futur | 888 | humble | feminine -e |

**Verb forms:** none.

### Everand p151 — Évolution du bilan de la BCE (slot words 1–12, current: bilan)

Transcript: `images_text/p151.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 3 | bilan | bilan | 234 | brush | exact |
| 7 | Bilan | bilan | 234 | brush | exact |

**NEW inflected matches** (noun/adjective morphology)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 9 | millions | million | 1249 | orchard | plural -s — OFFICIALLY EXCLUDED |

**Verb forms:** none.

### Everand p154 — Weimar stamp (excluded « million »; dropped from some print templates)

Transcript: `images_text/p154.txt`

**Exact matches:** none.

**NEW inflected matches** (noun/adjective morphology)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 14 | millions | million | 1249 | orchard | plural -s — OFFICIALLY EXCLUDED |

**Verb forms:** none.

### Everand p158 — indice baguette chart (slot words 1–12, current: indice baguette acheter travail; minutes excluded)

Transcript: `images_text/p158.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 2 | indice | indice | 1030 | level | exact |
| 3 | baguette | baguette | 194 | blouse | exact |
| 12 | baguette | baguette | 194 | blouse | exact |
| 20 | travail | travail | 1914 | upset | exact |
| 24 | acheter | acheter | 30 | admit | exact |
| 31 | travail | travail | 1914 | upset | exact |
| 33 | acheter | acheter | 30 | admit | exact |
| 35 | baguette | baguette | 194 | blouse | exact |
| 50 | Source | source | 1802 | thrive | exact |
| 52 | indice | indice | 1030 | level | exact |
| 53 | baguette | baguette | 194 | blouse | exact |
| 58 | travail | travail | 1914 | upset | exact |
| 61 | acheter | acheter | 30 | admit | exact |

**NEW inflected matches** (noun/adjective morphology)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 37 | minutes | minute | 1255 | orphan | plural -s of a word ending in -e — OFFICIALLY EXCLUDED |

**Verb forms:** none.

### Everand p165 — Pluie/Soleil decision tree (slot words 1–12, current: pluie soleil)

Transcript: `images_text/p165.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 7 | Pluie | pluie | 1506 | rotate | exact |
| 12 | Soleil | soleil | 1783 | tell | exact |

**NEW inflected matches:** none.

**Verb forms (weaker)**

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 9 | protégé | protéger | 1562 | segment | verb participle -é/-e → -er |

### Everand p244 — identity web (slot words 1–12, current: joindre métier achat; opinions excluded)

Transcript: `images_text/p244.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 47 | joindre | joindre | 1083 | mansion | exact |
| 55 | métier | métier | 1241 | only | exact |

**NEW inflected matches** (noun/adjective morphology)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 26 | Achats | achat | 29 | adjust | plural -s |
| 30 | Opinions | opinion | 1382 | protect | plural -s — OFFICIALLY EXCLUDED |
| 41 | passions | passion | 1438 | recipe | plural -s |
| 59 | travaille | travail | 1914 | upset | feminine -le |

**Verb forms (weaker)**

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 25 | partage | partager | 1435 | rebuild | verb participle -é/-e → -er |
| 29 | achète | acheter | 30 | admit | verb participle -é/-e → -er |
| 38 | sais | saisir | 1705 | steak | verb bare stem + ir |

### Everand p291 — YIN/YANG opposites table (slot words 1–12, current: automne hiver élève silence parole recevoir donner)

Transcript: `images_text/p291.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 8 | soleil | soleil | 1783 | tell | exact |
| 14 | chaleur | chaleur | 367 | column | exact |
| 27 | Automne | automne | 174 | between | exact |
| 29 | Hiver | hiver | 982 | kingdom | exact |
| 57 | Élève | élève | 643 | expect | exact |
| 59 | Silence | silence | 1768 | table | exact |
| 60 | Parole | parole | 1432 | real | exact |
| 61 | Recevoir | recevoir | 1604 | silent | exact |
| 62 | Donner | donner | 586 | empty | exact |

**NEW inflected matches** (noun/adjective morphology)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 46 | Nobles | noble | 1323 | pipe | plural -s of a -le word |

**Verb forms (weaker)**

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 55 | Occupé | occuper | 1357 | praise | verb participle -é/-e → -er |
| 56 | Occupant | occuper | 1357 | praise | verb participle -ant → -er |

### Front cover (slot words 13–14, current: énergie monnaie)

Transcript: `images_text/cover.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 1 | ÉNERGIE | énergie | 670 | father | exact |
| 6 | MONNAIE | monnaie | 1265 | own | exact |
| 7 | PIERRE | pierre | 1482 | rice | exact |

**NEW inflected matches:** none.

**Verb forms:** none.

### Sommaire / table of contents (slot words 18–19)

Transcript: `images_text/sommaire.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 5 | énergie | énergie | 670 | father | exact |
| 14 | économie | économie | 618 | essay | exact |
| 15 | monnaie | monnaie | 1265 | own | exact |
| 18 | progrès | progrès | 1555 | seat | exact |
| 25 | amour | amour | 97 | army | exact |
| 26 | bonheur | bonheur | 261 | calm | exact |
| 30 | science | science | 1728 | subject | exact |

**NEW inflected matches:** none.

**Verb forms:** none.

### Back cover (optional reading of « couverture » for 13–14)

Transcript: `images_text/backcover.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 15 | public | public | 1568 | sentence | exact |
| 21 | énergie | énergie | 670 | father | exact |
| 31 | énergie | énergie | 670 | father | exact |
| 54 | public | public | 1568 | sentence | exact |
| 87 | énergie | énergie | 670 | father | exact |
| 101 | monnaie | monnaie | 1265 | own | exact |
| 103 | énergie | énergie | 670 | father | exact |
| 118 | Pierre | pierre | 1482 | rice | exact |
| 130 | passion | passion | 1438 | recipe | exact |
| 133 | science | science | 1728 | subject | exact |
| 135 | énergie | énergie | 670 | father | exact |
| 142 | énergie | énergie | 670 | father | exact |
| 144 | théorie | théorie | 1878 | turkey | exact |
| 150 | économie | économie | 618 | essay | exact |

**NEW inflected matches** (noun/adjective morphology)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 19 | physiques | physique | 1478 | reward | plural -s of a word ending in -e |
| 25 | méconnus | méconnu | 1218 | oblige | plural -s |
| 43 | sociaux | social | 1778 | taste | plural -aux → -al |
| 83 | exemples | exemple | 766 | garden | plural -s of a -le word |

**Verb forms (weaker)**

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 24 | restent | rester | 1649 | sock | verb 3pl -ent → -er |
| 47 | ignorés | ignorer | 1008 | law | verb participle -és/-ées → -er |
| 94 | données | donner | 586 | empty | verb participle -ées → -er |

### À propos de l'auteur (biography text; years/word 17 context, not 1–14)

Transcript: `images_text/bio.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 5 | Pierre | pierre | 1482 | rice | exact |
| 17 | passion | passion | 1438 | recipe | exact |
| 20 | science | science | 1728 | subject | exact |
| 22 | énergie | énergie | 670 | father | exact |
| 29 | énergie | énergie | 670 | father | exact |
| 31 | théorie | théorie | 1878 | turkey | exact |
| 37 | économie | économie | 618 | essay | exact |
| 62 | nombreux | nombreux | 1329 | plastic | exact |
| 80 | adresse | adresse | 49 | alcohol | exact |
| 93 | économie | économie | 618 | essay | exact |

**NEW inflected matches:** none.

**Verb forms (weaker)**

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 54 | Inspiré | inspirer | 1051 | local | verb participle -é/-e → -er |

### Chapter openings combined (slot words 20–21)

Transcript: `images_text/chapter_openings.txt`

**Exact matches** (confirms existing lists)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 36 | énergie | énergie | 670 | father | exact |
| 54 | énergie | énergie | 670 | father | exact |
| 69 | énergie | énergie | 670 | father | exact |
| 72 | énergie | énergie | 670 | father | exact |
| 74 | système | système | 1843 | town | exact |
| 108 | énergie | énergie | 670 | father | exact |
| 139 | énergie | énergie | 670 | father | exact |
| 149 | physique | physique | 1478 | reward | exact |
| 188 | mesure | mesure | 1237 | once | exact |
| 194 | énergie | énergie | 670 | father | exact |
| 204 | mesure | mesure | 1237 | once | exact |
| 222 | libérer | libérer | 1134 | misery | exact |
| 227 | énergie | énergie | 670 | father | exact |
| 230 | système | système | 1843 | town | exact |
| 232 | mesure | mesure | 1237 | once | exact |
| 238 | système | système | 1843 | town | exact |
| 241 | énergie | énergie | 670 | father | exact |
| 249 | infini | infini | 1035 | life | exact |
| 251 | énergie | énergie | 670 | father | exact |
| 266 | physique | physique | 1478 | reward | exact |
| 294 | monnaie | monnaie | 1265 | own | exact |
| 313 | octobre | octobre | 1359 | prefer | exact |
| 321 | janvier | janvier | 1074 | mail | exact |
| 325 | système | système | 1843 | town | exact |
| 336 | système | système | 1843 | town | exact |
| 354 | niveau | niveau | 1322 | pioneer | exact |
| 386 | monnaie | monnaie | 1265 | own | exact |
| 389 | pièce | pièce | 1481 | ribbon | exact |
| 391 | métal | métal | 1238 | one | exact |
| 400 | mesure | mesure | 1237 | once | exact |
| 406 | épargne | épargne | 698 | fire | exact |
| 407 | monnaie | monnaie | 1265 | own | exact |
| 409 | argent | argent | 136 | axis | exact |
| 411 | cuivre | cuivre | 486 | device | exact |
| 415 | légal | légal | 1125 | milk | exact |
| 420 | monnaie | monnaie | 1265 | own | exact |
| 422 | papier | papier | 1424 | rapid | exact |
| 423 | monnaie | monnaie | 1265 | own | exact |
| 434 | monnaie | monnaie | 1265 | own | exact |
| 440 | dépenser | dépenser | 536 | drill | exact |
| 467 | progrès | progrès | 1555 | seat | exact |
| 479 | énergie | énergie | 670 | father | exact |
| 505 | monnaie | monnaie | 1265 | own | exact |
| 528 | nombreux | nombreux | 1329 | plastic | exact |
| 535 | pénurie | pénurie | 1458 | renew | exact |
| 559 | acheter | acheter | 30 | admit | exact |
| 565 | réaliser | réaliser | 1602 | sight | exact |
| 567 | bénéfice | bénéfice | 221 | breeze | exact |
| 588 | désigner | désigner | 545 | dune | exact |
| 606 | chose | chose | 389 | correct | exact |
| 611 | chose | chose | 389 | correct | exact |
| 619 | chose | chose | 389 | correct | exact |

**NEW inflected matches** (noun/adjective morphology)

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 56 | siècles | siècle | 1763 | sword | plural -s of a -le word |
| 160 | angoisses | angoisse | 109 | assault | plural -s of a word ending in -e |
| 277 | physiques | physique | 1478 | reward | plural -s of a word ending in -e |
| 284 | grande | grand | 937 | insect | feminine -e |
| 329 | centrale | central | 358 | coach | feminine -e |
| 367 | banquiers | banquier | 205 | book | plural -s |
| 474 | humains | humain | 998 | lake | plural -s |
| 624 | grande | grand | 937 | insect | feminine -e |

**Verb forms (weaker)**

| pos | surface | official FR | rank | English | rule |
|---:|---|---|---:|---|---|
| 15 | inspiré | inspirer | 1051 | local | verb participle -é/-e → -er |
| 18 | reste | rester | 1649 | sock | verb participle -é/-e → -er |
| 43 | exprimait | exprimer | 777 | genre | verb imperfect/cond -ait → -er |
| 110 | capte | capter | 333 | civil | verb participle -é/-e → -er |
| 218 | donnée | donner | 586 | empty | verb participle -ée → -er |
| 231 | observé | observer | 1352 | pottery | verb participle -é/-e → -er |
| 392 | frappée | frapper | 865 | hire | verb participle -ée → -er |
| 446 | disposons | disposer | 572 | electric | verb 1pl -ons → -er |
| 470 | libère | libérer | 1134 | misery | verb participle -é/-e → -er |
| 497 | engage | engager | 674 | feature | verb participle -é/-e → -er |
| 540 | arrive | arriver | 144 | ball | verb participle -é/-e → -er |
| 585 | employé | employer | 658 | fall | verb participle -é/-e → -er |

## New candidates that would change templates

Only **new inflected (or newly noticed exact) lemmas that are not already in the current template for that slot**, and not officially excluded.
Verb forms are listed after, as a weaker add-on.

### 1-12 images (current Everand 8)

Newly noticed **exact** list words in this slot's text (not already in the current template):

| page | surface | official FR | rank | English |
|---|---|---|---:|---|
| p17 | Source | source | 1802 | thrive |
| p37 | chaleur | chaleur | 367 | column |
| p37 | utile | utile | 1959 | visit |
| p158 | Source | source | 1802 | thrive |
| p291 | chaleur | chaleur | 367 | column |

**New inflected** lemmas:

| page | surface | official FR | rank | English | rule |
|---|---|---|---:|---|---|
| p17 | mondiale | mondial | 1263 | oven | feminine -e |
| p37 | exemples | exemple | 766 | garden | plural -s of a -le word |
| p244 | passions | passion | 1438 | recipe | plural -s |
| p291 | Nobles | noble | 1323 | pipe | plural -s of a -le word |

Weaker **verb-form** candidates:

| page | surface | official FR | rank | English | rule |
|---|---|---|---:|---|---|
| p50 | sorti | sortir | 1794 | then | verb bare stem + r |
| p50 | sortent | sortir | 1794 | then | verb 3pl -ent → -ir |
| p50 | énumérés | énumérer | 691 | film | verb participle -és/-ées → -er |
| p165 | protégé | protéger | 1562 | segment | verb participle -é/-e → -er |
| p244 | partage | partager | 1435 | rebuild | verb participle -é/-e → -er |
| p244 | sais | saisir | 1705 | steak | verb bare stem + ir |
| p291 | Occupé | occuper | 1357 | praise | verb participle -é/-e → -er |
| p291 | Occupant | occuper | 1357 | praise | verb participle -ant → -er |

### 1-12 extra figures (not in current 8)

Newly noticed **exact** list words in this slot's text (not already in the current template):

| page | surface | official FR | rank | English |
|---|---|---|---:|---|
| p22 | système | système | 1843 | town |
| p22 | caisson | caisson | 313 | check |
| p24 | nature | nature | 1303 | people |
| p24 | théorie | théorie | 1878 | turkey |
| p24 | mesure | mesure | 1237 | once |
| p24 | caisson | caisson | 313 | check |
| p25 | mesure | mesure | 1237 | once |
| p41 | séquence | séquence | 1751 | suspect |
| p74 | énergie | énergie | 670 | father |
| p95 | ampleur | ampleur | 100 | arrest |
| p95 | mesure | mesure | 1237 | once |
| p95 | Source | source | 1802 | thrive |
| p116 | Source | source | 1802 | thrive |
| p116 | énergie | énergie | 670 | father |
| p116 | Fossile | fossile | 856 | helmet |
| p116 | travail | travail | 1914 | upset |
| p116 | manuel | manuel | 1199 | noise |
| p116 | Physique | physique | 1478 | reward |

**New inflected** lemmas:

| page | surface | official FR | rank | English | rule |
|---|---|---|---:|---|---|
| p24 | positions | position | 1525 | salon | plural -s |
| p41 | Animals | animal | 111 | assist | plural -s |
| p116 | future | futur | 888 | humble | feminine -e |

Weaker **verb-form** candidates:

| page | surface | official FR | rank | English | rule |
|---|---|---|---:|---|---|
| p67 | observe | observer | 1352 | pottery | verb participle -é/-e → -er |

### 13-14 cover

No new noun/adjective candidates that would change the current template.

### 13-14 back cover (hypothesis only)

**New inflected** lemmas:

| page | surface | official FR | rank | English | rule |
|---|---|---|---:|---|---|
| backcover | physiques | physique | 1478 | reward | plural -s of a word ending in -e |
| backcover | méconnus | méconnu | 1218 | oblige | plural -s |
| backcover | sociaux | social | 1778 | taste | plural -aux → -al |
| backcover | exemples | exemple | 766 | garden | plural -s of a -le word |

Weaker **verb-form** candidates:

| page | surface | official FR | rank | English | rule |
|---|---|---|---:|---|---|
| backcover | restent | rester | 1649 | sock | verb 3pl -ent → -er |
| backcover | ignorés | ignorer | 1008 | law | verb participle -és/-ées → -er |
| backcover | données | donner | 586 | empty | verb participle -ées → -er |

### 18-19 sommaire

No new noun/adjective candidates that would change the current template.

### 20-21 chapter openings

Newly noticed **exact** list words in this slot's text (not already in the current template):

| page | surface | official FR | rank | English |
|---|---|---|---:|---|
| chapter_openings | système | système | 1843 | town |
| chapter_openings | mesure | mesure | 1237 | once |
| chapter_openings | libérer | libérer | 1134 | misery |
| chapter_openings | infini | infini | 1035 | life |
| chapter_openings | monnaie | monnaie | 1265 | own |
| chapter_openings | octobre | octobre | 1359 | prefer |
| chapter_openings | janvier | janvier | 1074 | mail |
| chapter_openings | niveau | niveau | 1322 | pioneer |
| chapter_openings | épargne | épargne | 698 | fire |
| chapter_openings | argent | argent | 136 | axis |
| chapter_openings | cuivre | cuivre | 486 | device |
| chapter_openings | légal | légal | 1125 | milk |
| chapter_openings | papier | papier | 1424 | rapid |
| chapter_openings | dépenser | dépenser | 536 | drill |
| chapter_openings | progrès | progrès | 1555 | seat |
| chapter_openings | nombreux | nombreux | 1329 | plastic |
| chapter_openings | pénurie | pénurie | 1458 | renew |
| chapter_openings | acheter | acheter | 30 | admit |
| chapter_openings | réaliser | réaliser | 1602 | sight |
| chapter_openings | bénéfice | bénéfice | 221 | breeze |
| chapter_openings | désigner | désigner | 545 | dune |
| chapter_openings | chose | chose | 389 | correct |

**New inflected** lemmas:

| page | surface | official FR | rank | English | rule |
|---|---|---|---:|---|---|
| chapter_openings | siècles | siècle | 1763 | sword | plural -s of a -le word |
| chapter_openings | angoisses | angoisse | 109 | assault | plural -s of a word ending in -e |
| chapter_openings | grande | grand | 937 | insect | feminine -e |
| chapter_openings | centrale | central | 358 | coach | feminine -e |
| chapter_openings | banquiers | banquier | 205 | book | plural -s |
| chapter_openings | humains | humain | 998 | lake | plural -s |

Weaker **verb-form** candidates:

| page | surface | official FR | rank | English | rule |
|---|---|---|---:|---|---|
| chapter_openings | inspiré | inspirer | 1051 | local | verb participle -é/-e → -er |
| chapter_openings | reste | rester | 1649 | sock | verb participle -é/-e → -er |
| chapter_openings | exprimait | exprimer | 777 | genre | verb imperfect/cond -ait → -er |
| chapter_openings | capte | capter | 333 | civil | verb participle -é/-e → -er |
| chapter_openings | donnée | donner | 586 | empty | verb participle -ée → -er |
| chapter_openings | observé | observer | 1352 | pottery | verb participle -é/-e → -er |
| chapter_openings | frappée | frapper | 865 | hire | verb participle -ée → -er |
| chapter_openings | disposons | disposer | 572 | electric | verb 1pl -ons → -er |
| chapter_openings | libère | libérer | 1134 | misery | verb participle -é/-e → -er |
| chapter_openings | engage | engager | 674 | feature | verb participle -é/-e → -er |
| chapter_openings | arrive | arriver | 144 | ball | verb participle -é/-e → -er |
| chapter_openings | employé | employer | 658 | fall | verb participle -é/-e → -er |

## Image pages vs ordinary text, and ambiguities

Classified from the 40 Everand / related screenshots (plus `cover.png`).

**Figure / image pages (charts, illustrations, stamps, tables, photos, captions):**

- p17 — « Echelle mondiale » PIB vs energy chart (also re-cropped as a later screenshot)
- p22 — textless 10-dot caisson diagram
- p24 — textless spread-dots diagram + Pascal/combination diagram with a « mesure de pression » callout
- p25 — red Probabilité bell curve
- p37 — Énergie libre grey bar
- p41 — tree of life (Bactéries / Archaea / Eucarya / l'origine)
- p50 — 2 outils / 5 outils state boxes
- p67 — photographic portrait of Rudolf Clausius (thermodynamic physicist). No text on the photo. Duplicate screenshot exists.
- p74 — yin-yang symbol, no text in the glyph (a later screenshot repeats this page)
- p95 — Dévaluation monétaire vs inflation officielle, series through 2025
- p116 — Source d'énergie / Temporalité / Preuve table
- p151 — Évolution du bilan de la BCE (also re-cropped later)
- p154 — Weimar « 2 Millionen » stamp
- p158 — indice baguette chart (also re-cropped later)
- p165 — Pluie / Soleil decision tree
- p244 — identity web
- p291 — YIN / YANG opposites table
- front cover (`cover.png`)
- back cover (yellow 2024 print rear, ISBN 978-9916-723-86-9)

**Ordinary text or non-figure book pages:** chapter-opening spreads (chs. 1, 3–16 and others), sommaire, « À propos de l'auteur » / book blurb, plus one X/Twitter screenshot that is not from the book.

**Ambiguous / limited text:**

- p22 diagram: no printed words inside the graphic.
- p67 portrait: no printed words on the photograph; identification as Rudolf Clausius comes from the sentence above it.
- p74 yin-yang: no printed words in the symbol.
- p41 tree of life: many taxon labels; a couple of legend lines are small and only partly legible.
- p154 stamp: German text (`Deutsches Reich`, `2 Millionen`, `MARK`), not French.
- p50 right-hand box: labels are small but were readable on a zoomed crop (`Trop nombreux pour être énumérés`, `Stocké ou sorti de l'établi`).
- p95 is a digital-edition chart running to 2025; hunters have said this later series is not in the 2024 print, so words from this figure are a weak basis for a 2024-print phrase.

## Judgement

The scan was worth doing. A handful of real missed forms sit *inside the current eight hunt images*, and one of them is strong.

1. **Strong: `mondiale` → `mondial` (rank 1263, English **oven**) on p17.** It is in the chart title itself, `Echelle mondiale`, beside the word already used (`échelle` / English **erase**). If the author counted inflected forms, the first image is two words (`échelle`, `mondial`) rather than one. That is the hunter's exact example, and it would change the 1–12 layout, not just add a synonym to a pick list.
2. **Solid but secondary: `passions` → `passion` (1438, **recipe**) on p244, under Hobbies (« Mes passions »).** It is in the identity-web figure. It would be added to the existing `joindre / métier / achat` group. Official exclusion of `opinions` does not apply here.
3. **Solid but secondary: `Nobles` → `noble` (1323, **pipe**) in the p291 table, YANG column, opposite `Roturiers`.** Same kind of miss as (2): a plural sitting in a table we already mine. It would widen the already long p291 pick list (`automne hiver élève silence parole recevoir donner` + `noble`).
4. **`Achats` → `achat` and `outils` → `outil` are inflections we already treated as the singular list word, because the singular also appears (`Chaque outil`, and `achat` was already stemmed).** Not a change.
5. **Officially excluded and should stay out:** `millions` → `million` (p151 axis and p154 caption/stamp), `minutes` → `minute` (p158), `opinions` → `opinion` (p244). These confirm the extraction, they do not add candidates.
6. **Weaker verb/participle forms that appear as *diagram labels* (more interesting than body-text conjugations, still weaker than 1–3):** p50 `énumérés` → `énumérer` (691, **film**) and `sorti` / `sortent` → `sortir` (1794, **then**); p165 `protégé` → `protéger` (1562, **segment**), a consequence label in the decision tree.
7. **Adjacent exact words, not previously in the 8-image template, but not as strong as (1)–(3):** p17 and p158 chart attribution `Source` → `source` (1802, **thrive**); p37 definition sentence `chaleur` (367, **column**) and `utile` (1959, **visit**), plus `exemples` → `exemple` (766, **garden**); p291 lead-in `chaleur` again. These are printed next to the figures but are either boilerplate (`Source :`) or prose, not labels in the graphic.
8. **Extra figures not in the current eight.** If any of these were later judged to be among the eight images, they do have list words: p24 caption/callout has exact `nature`, `théorie`, `mesure`; p95 has exact `ampleur` and `mesure` (but the 2025 chart is a poor 2024-print source); p116 table has exact `énergie`, `fossile`, `travail`, `manuel`, `physique` and inflected `future` → `futur` (888, **humble**). The Clausius portrait and the yin-yang glyph have no printed BIP39 text of their own. The p41 tree has an English label `Animals`; stemming that to French `animal` (111, **assist**) is not a legitimate French inflection.
9. **Cover / sommaire / chapter openings.** The front cover has no new inflection (`face`, `cachée` / `cacher` are not on the list). Sommaire titles are already the known exact pool; `libertés` does not stem to a list word. Chapter openings already supply `pièce` and `métal`. Openings do contain other list words and a few inflections (`grande` → `grand`, `centrale` → `central`, `siècles` → `siècle`, `banquiers` → `banquier`, `humains` → `humain`, `angoisses` → `angoisse`), but none is as tightly targeted as the ch.11 `pièce de métal` pair, so I would not change 20–21 on this alone. Back-cover `méconnus` → `méconnu` (1218, **oblige**) and `sociaux` → `social` (1778, **taste**) are real but only matter under the back-cover 13–14 hypothesis, which remains weak next to the title words `énergie` and `monnaie`.

Verb-form matching is noisy and should not be trusted blindly: `sais` (from *savoir*, « Ce que je sais ») was also mapped to `saisir` (1705, **steak**), and back-cover `données` (the noun *data*) was mapped to `donner`. Those are false friends, which is why verbs stay in reserve.

**Bottom line:** the one change I would actually put into a template is adding **`mondial` (`oven`)** alongside **`échelle` (`erase`)** for the p17 image. I would also be willing to add **`passion` (`recipe`)** to the p244 group and **`noble` (`pipe`)** to the p291 group, as low-cost extras. I would not, on this evidence, swap cover words, run a backwards reading, or pull years out of anything new here. Verb forms can stay in reserve.

