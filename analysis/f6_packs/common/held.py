"""SETTLED held frame for words 13-24. Raw 181,440; no-repeat 103,680.
30 / 2 / 3 / 42 / 24 / open always win.
"""
from __future__ import annotations
import itertools
import unicodedata

def nf(s: str) -> str:
    return unicodedata.normalize("NFC", s)

COVER6 = [nf(w) for w in ("économie", "monnaie", "passion", "pierre", "science", "théorie")]
S1314 = [(a, b) for a in COVER6 for b in COVER6 if a != b]  # 30
assert len(S1314) == 30
S1516 = [(nf("vision"), nf("vitesse")), (nf("vitesse"), nf("vision"))]
S17 = [nf(w) for w in ("accepter", "abdiquer", "adopter")]
SOM7 = [nf(w) for w in ("amour", "bonheur", "économie", "progrès", "science", "énergie", "monnaie")]
S1819 = [(a, b) for a in SOM7 for b in SOM7 if a != b]  # 42
assert len(S1819) == 42
CH4 = [nf(w) for w in ("énergie", "physique", "source", "relatif")]
CH11 = [nf(w) for w in ("monnaie", "pièce", "métal", "mesure")]
S2021 = [(a, b) for a in CH4 for b in CH4 if a != b] + [(a, b) for a in CH11 for b in CH11 if a != b]
assert len(S2021) == 24
S22, S23, S24 = "open", "always", "win"
HELD_WORDS = set(COVER6) | {nf("vision"), nf("vitesse")} | set(S17) | set(SOM7) | set(CH4) | set(CH11)

def raw_product() -> int:
    return 30 * 2 * 3 * 42 * 24  # 181440

def template_tail_lines() -> str:
    """hunt.py template lines for 13-24. 20-21 must be split by the runner into ch4|ch11
    OR the stream runner expands S2021 directly. This string uses both chapters via a comment;
    stream_run.py does not use this as a single solvefile template (prune would be too slow).
    """
    return "\n".join([
        "13-14: pick " + " ".join(COVER6),
        "15-16: perm vision vitesse",
        "17: accepter abdiquer adopter",
        "18-19: pick " + " ".join(SOM7),
        "# 20-21: 24 pairs = pick over CH4 union pick over CH11 (stream_run expands)",
        "20-21: pick " + " ".join(CH4 + CH11),  # NOTE: this is 12*11=132, NOT the 24; do not solvefile this
        "22: en:open",
        "23: en:always",
        "24: win",
        ""
    ])
