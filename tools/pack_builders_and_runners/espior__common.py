"""Shared helpers for Espior."""
import os, re, sys, json, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "engine"))
from hunt import fold, Lists  # engine copy of focus13 hunt.py (read-only use)

L = Lists()
MARKERS = {"million", "minute", "opinion"}          # clue 10 exclusions
TOKEN = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿœŒæÆ]+")

def nfc(s):
    return unicodedata.normalize("NFC", s)

def tokens(text):
    text = nfc(text).replace("’", "'")
    text = re.sub(r"-\n\s*", "", text)               # join hyphenated line breaks
    return TOKEN.findall(text)

def bip_exact(tok):
    """Return canonical French BIP39 word if token is an EXACT form (accent-insensitive), else None."""
    i = L.frmap.get(fold(tok))
    return L.fr[i] if i is not None else None

def rank(word):
    return L.frmap[fold(word)] + 1                  # 1-based rank, like clue 9 (staff = 1697)

def plain(word):
    """Template spelling used by focus13 templates (accents folded)."""
    return fold(word)

def load_json(p, default=None):
    if os.path.exists(p):
        return json.load(open(p, encoding="utf-8"))
    return default

def save_json(obj, p):
    json.dump(obj, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
