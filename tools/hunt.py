#!/usr/bin/env python3
"""hunt.py - offline helper for the e_ducat / Pierre Noizat BIP39 treasure hunt.

Pure Python 3, no pip packages. Termux:  pkg install python
Run  python hunt.py -h  for the command list.  Everything works offline
except the one-time 'setup' command that downloads the two BIP39 word lists.
"""
import argparse
import hashlib
import hmac
import html
import itertools
import json
import math
import os
import posixpath
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
import atexit
import shutil
import struct
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
WL = os.path.join(HERE, "wordlists")
RAW = "https://raw.githubusercontent.com/bitcoin/bips/master/bip-0039/%s.txt"
TARGET = "bc1q8zfy6wvvtskzkg4s343x42pyf363nmejspgc02"
AUTHOR_EIGHT = {"alien", "detect", "flip", "gas", "organ", "peasant", "staff", "trigger"}


def gate_staff(L):
    """(sb, sc) of the word used by the cheap prefilter. PROPOSED: derived from AUTHOR_EIGHT, never hard-coded, and the
    eight must sit in eight different 256-word blocks (otherwise the gate can never be satisfied / C 'expected[]' would be overwritten)."""
    blocks = [L.enmap[w] >> 8 for w in AUTHOR_EIGHT]
    if len(AUTHOR_EIGHT) != 8 or sorted(blocks) != list(range(8)):
        sys.exit("AUTHOR_EIGHT must be 8 words, one in each 256-word block of the English list")
    w = "staff" if "staff" in AUTHOR_EIGHT else sorted(AUTHOR_EIGHT)[0]
    i = L.enmap[w]
    return i >> 8, i & 255


# ----------------------------------------------------------------- word lists
def fold(s):
    """lowercase + strip accents, so 'Énergie' matches 'energie'."""
    s = unicodedata.normalize("NFKD", s.strip().lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def load(lang):
    p = os.path.join(WL, lang + ".txt")
    if not os.path.exists(p):
        sys.exit("Missing %s - run:  python hunt.py setup" % p)
    with open(p, encoding="utf-8") as f:
        words = [unicodedata.normalize("NFC", w.strip()) for w in f if w.strip()]
    if len(words) != 2048:
        sys.exit("%s should hold 2048 words, found %d" % (p, len(words)))
    return words


def fold_index(words):
    d = {}
    for i, w in enumerate(words):
        k = fold(w)
        if k in d:
            print("warning: accent-folded collision: %s / %s" % (w, words[d[k]]), file=sys.stderr)
        d.setdefault(k, i)
    return d



def nfc(s):
    return unicodedata.normalize("NFC", s)


def opt_surface_words(L, p0, opt):
    """NFC surface form of each index in opt for 1-based positions starting at p0.
    Positions 1-21 use the French list word; 22-23 use English (as written in the template)."""
    out = []
    for j, idx in enumerate(opt):
        pos = p0 + j
        out.append(nfc(L.fr[idx] if pos <= 21 else L.en[idx]))
    return out


def raw_combination_count(blocks):
    """Independent product of block option counts (old behaviour, allows repeats)."""
    t = 1
    for p0, p1, kind, opts, contribs in blocks:
        if kind == "seq" and opts is None:
            raise ValueError("streamed seq: count with seq_count separately")
        t *= len(opts)
    return t


def norepeat_combination_count(blocks, L):
    """Count assignments where no NFC surface word repeats across positions 1-23."""
    blocks = sorted(blocks, key=lambda b: b[0])
    n = [0]

    def rec(i, used):
        if i == len(blocks):
            n[0] += 1
            return
        p0, p1, kind, opts, contribs = blocks[i]
        if kind == "seq" and opts is None:
            raise ValueError("streamed seq not supported with no-repeat prune")
        for opt in opts:
            ws = opt_surface_words(L, p0, opt)
            if len(ws) != len(set(ws)):
                continue
            if used & set(ws):
                continue
            rec(i + 1, used | set(ws))

    rec(0, set())
    return n[0]


def apply_norepeat(blocks, L):
    """Rebuild blocks so the search product cannot produce a repeated NFC word.

    Fixed (single-option) blocks stay as-is and seed the used set. All multi-option
    blocks are replaced by one synthetic block whose contrib list is exactly the
    jointly pruned combinations (OR of their contribs). Prunes while building — no
    post-filter of a full cartesian product kept in memory beyond the recursive walk.
    Returns (new_blocks, n_valid). If a fixed block already repeats, n_valid is 0.
    """
    blocks = sorted(blocks, key=lambda b: b[0])
    fixed, variable = [], []
    used = set()
    for b in blocks:
        p0, p1, kind, opts, contribs = b
        if kind == "seq" and opts is None:
            raise ValueError("streamed seq not supported with no-repeat prune")
        if len(opts) == 1:
            ws = opt_surface_words(L, p0, opts[0])
            if len(ws) != len(set(ws)) or used & set(ws):
                return blocks, 0
            used |= set(ws)
            fixed.append(b)
        else:
            variable.append(b)

    if not variable:
        return blocks, 1

    valid_contribs = []

    def rec(i, used_now, acc):
        if i == len(variable):
            valid_contribs.append(acc)
            return
        p0, p1, kind, opts, contribs = variable[i]
        for opt, c in zip(opts, contribs):
            ws = opt_surface_words(L, p0, opt)
            if len(ws) != len(set(ws)):
                continue
            if used_now & set(ws):
                continue
            rec(i + 1, used_now | set(ws), acc | c)

    rec(0, used, 0)
    # Synthetic block: positions marker unused by search (contribs alone matter).
    # Cover the first variable span for template bookkeeping displays.
    p0 = variable[0][0]
    p1 = variable[-1][1]
    dummy_opts = [tuple() for _ in valid_contribs]  # length match only
    synth = (p0, p1, "norepeat", dummy_opts, valid_contribs)
    return fixed + [synth], len(valid_contribs)

class Lists:
    def __init__(self):
        self.en = load("english")
        self.fr = load("french")
        self.enmap = fold_index(self.en)
        self.frmap = fold_index(self.fr)


def one_word(t, pos, lang, L):
    pref = None
    if ":" in t:
        pref, t = t.split(":", 1)
    if pref is None:
        pref = "fr" if (lang == "puzzle" and pos < 21) else "en"
    m = L.frmap if pref == "fr" else L.enmap
    i = m.get(fold(t))
    if i is None:
        sys.exit("word %r (position %d) is not in the %s list" % (t, pos + 1, pref))
    return i


def parse_tokens(tokens, lang, L):
    """Words -> per position: int index, None (unknown) or a list of candidate indexes.
    lang 'puzzle': positions 1-21 French, 22+ English.  lang 'en': all English.
    Unknown word:   _   (or ?)        Alternatives:   energie|monnaie|pierre
    A word can force a list with a prefix:  fr:pomme  or  en:apple"""
    out = []
    for pos, t in enumerate(tokens):
        if t in ("?", "_"):
            out.append(None)
        elif "|" in t:
            out.append(sorted({one_word(x, pos, lang, L) for x in t.split("|") if x}))
        else:
            out.append(one_word(t, pos, lang, L))
    return out


# ------------------------------------------------------------------- checksum
def idx_value(idxs):
    v = 0
    for i in idxs:
        v = (v << 11) | i
    return v


def is_valid(idxs):
    n = len(idxs)
    if n not in (12, 15, 18, 21, 24):
        raise ValueError("bad length")
    cs = n // 3
    v = idx_value(idxs)
    ent = v >> cs
    nbytes = (n * 11 - cs) // 8
    return hashlib.sha256(ent.to_bytes(nbytes, "big")).digest()[0] >> (8 - cs) == v & ((1 << cs) - 1)


def valid_last(first23):
    """Exactly 8 words make a 24-word phrase valid; return their indexes."""
    v23 = idx_value(first23)
    out = []
    for b in range(8):
        ent = (v23 << 3) | b
        chk = hashlib.sha256(ent.to_bytes(32, "big")).digest()[0]
        out.append((b << 8) | chk)
    return sorted(out)


# ------------------------------------------------------------------ ripemd160
def _rmd160_py(data):
    def rol(x, n):
        return ((x << n) | (x >> (32 - n))) & 0xFFFFFFFF
    RL = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15,
          7, 4, 13, 1, 10, 6, 15, 3, 12, 0, 9, 5, 2, 14, 11, 8,
          3, 10, 14, 4, 9, 15, 8, 1, 2, 7, 0, 6, 13, 11, 5, 12,
          1, 9, 11, 10, 0, 8, 12, 4, 13, 3, 7, 15, 14, 5, 6, 2,
          4, 0, 5, 9, 7, 12, 2, 10, 14, 1, 3, 8, 11, 6, 15, 13]
    RR = [5, 14, 7, 0, 9, 2, 11, 4, 13, 6, 15, 8, 1, 10, 3, 12,
          6, 11, 3, 7, 0, 13, 5, 10, 14, 15, 8, 12, 4, 9, 1, 2,
          15, 5, 1, 3, 7, 14, 6, 9, 11, 8, 12, 2, 10, 0, 4, 13,
          8, 6, 4, 1, 3, 11, 15, 0, 5, 12, 2, 13, 9, 7, 10, 14,
          12, 15, 10, 4, 1, 5, 8, 7, 6, 2, 13, 14, 0, 3, 9, 11]
    SL = [11, 14, 15, 12, 5, 8, 7, 9, 11, 13, 14, 15, 6, 7, 9, 8,
          7, 6, 8, 13, 11, 9, 7, 15, 7, 12, 15, 9, 11, 7, 13, 12,
          11, 13, 6, 7, 14, 9, 13, 15, 14, 8, 13, 6, 5, 12, 7, 5,
          11, 12, 14, 15, 14, 15, 9, 8, 9, 14, 5, 6, 8, 6, 5, 12,
          9, 15, 5, 11, 6, 8, 13, 12, 5, 12, 13, 14, 11, 8, 5, 6]
    SR = [8, 9, 9, 11, 13, 15, 15, 5, 7, 7, 8, 11, 14, 14, 12, 6,
          9, 13, 15, 7, 12, 8, 9, 11, 7, 7, 12, 7, 6, 15, 13, 11,
          9, 7, 15, 11, 8, 6, 6, 14, 12, 13, 5, 14, 13, 13, 7, 5,
          15, 5, 8, 11, 14, 14, 6, 14, 6, 9, 12, 9, 12, 5, 15, 8,
          8, 5, 12, 9, 12, 5, 14, 6, 8, 13, 6, 5, 15, 13, 11, 11]
    KL = [0x00000000, 0x5A827999, 0x6ED9EBA1, 0x8F1BBCDC, 0xA953FD4E]
    KR = [0x50A28BE6, 0x5C4DD124, 0x6D703EF3, 0x7A6D76E9, 0x00000000]

    def f(j, x, y, z):
        if j < 16:
            return x ^ y ^ z
        if j < 32:
            return (x & y) | (~x & 0xFFFFFFFF & z)
        if j < 48:
            return (x | (~y & 0xFFFFFFFF)) ^ z
        if j < 64:
            return (x & z) | (y & (~z & 0xFFFFFFFF))
        return x ^ (y | (~z & 0xFFFFFFFF))

    msg = bytearray(data) + b"\x80"
    while len(msg) % 64 != 56:
        msg += b"\x00"
    msg += (len(data) * 8).to_bytes(8, "little")
    h = [0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476, 0xC3D2E1F0]
    for off in range(0, len(msg), 64):
        X = [int.from_bytes(msg[off + 4 * i:off + 4 * i + 4], "little") for i in range(16)]
        al, bl, cl, dl, el = h
        ar, br, cr, dr, er = h
        for j in range(80):
            t = (al + f(j, bl, cl, dl) + X[RL[j]] + KL[j // 16]) & 0xFFFFFFFF
            t = (rol(t, SL[j]) + el) & 0xFFFFFFFF
            al, el, dl, cl, bl = el, dl, rol(cl, 10), bl, t
            t = (ar + f(79 - j, br, cr, dr) + X[RR[j]] + KR[j // 16]) & 0xFFFFFFFF
            t = (rol(t, SR[j]) + er) & 0xFFFFFFFF
            ar, er, dr, cr, br = er, dr, rol(cr, 10), br, t
        t = (h[1] + cl + dr) & 0xFFFFFFFF
        h[1] = (h[2] + dl + er) & 0xFFFFFFFF
        h[2] = (h[3] + el + ar) & 0xFFFFFFFF
        h[3] = (h[4] + al + br) & 0xFFFFFFFF
        h[4] = (h[0] + bl + cr) & 0xFFFFFFFF
        h[0] = t
    return b"".join(x.to_bytes(4, "little") for x in h)


def ripemd160(data):
    try:
        return hashlib.new("ripemd160", data).digest()
    except Exception:
        return _rmd160_py(data)


def hash160(b):
    return ripemd160(hashlib.sha256(b).digest())


# ------------------------------------------------------- secp256k1 / BIP32
P = 2 ** 256 - 2 ** 32 - 977
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
GX = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
GY = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
_TABLE = []


def _dbl(X, Y, Z):
    if Y == 0:
        return (0, 1, 0)
    S = 4 * X * Y * Y % P
    M = 3 * X * X % P
    X3 = (M * M - 2 * S) % P
    Y3 = (M * (S - X3) - 8 * pow(Y, 4, P)) % P
    return X3, Y3, 2 * Y * Z % P


def _add_mixed(X1, Y1, Z1, x2, y2):
    if Z1 == 0:
        return (x2, y2, 1)
    Z1Z1 = Z1 * Z1 % P
    U2 = x2 * Z1Z1 % P
    S2 = y2 * Z1 * Z1Z1 % P
    H = (U2 - X1) % P
    R = (S2 - Y1) % P
    if H == 0:
        if R == 0:
            return _dbl(X1, Y1, Z1)
        return (0, 1, 0)
    HH = H * H % P
    HHH = H * HH % P
    V = X1 * HH % P
    X3 = (R * R - HHH - 2 * V) % P
    Y3 = (R * (V - X3) - Y1 * HHH) % P
    return X3, Y3, Z1 * H % P


def _build_table():
    X, Y, Z = GX, GY, 1
    for _ in range(256):
        zi = pow(Z, -1, P)
        _TABLE.append((X * zi * zi % P, Y * zi * zi * zi % P))
        X, Y, Z = _dbl(X, Y, Z)


def pubkey(k):
    """compressed public key of private key k (always k*G)."""
    if not _TABLE:
        _build_table()
    X, Y, Z = 0, 1, 0
    for i in range(256):
        if (k >> i) & 1:
            X, Y, Z = _add_mixed(X, Y, Z, *_TABLE[i])
    zi = pow(Z, -1, P)
    x = X * zi * zi % P
    y = Y * zi * zi * zi % P
    return bytes([2 + (y & 1)]) + x.to_bytes(32, "big")


def ckd(k, c, i):
    if i >= 0x80000000:
        data = b"\x00" + k.to_bytes(32, "big") + i.to_bytes(4, "big")
    else:
        data = pubkey(k) + i.to_bytes(4, "big")
    I = hmac.new(c, data, hashlib.sha512).digest()
    return (int.from_bytes(I[:32], "big") + k) % N, I[32:]


def parse_path(p):
    parts = p.strip().split("/")
    if parts[0] != "m":
        raise ValueError("path must start with m/")
    out = []
    for s in parts[1:]:
        h = s.endswith("'") or s.endswith("h") or s.endswith("H")
        n = int(s.rstrip("'hH"))
        out.append(n + 0x80000000 if h else n)
    return out


# ---------------------------------------------------------------------- bech32
CH = "qpzry9x8gf2tvdw0s3jn54khce6mua7l"


def _polymod(values):
    gen = [0x3B6A57B2, 0x26508E6D, 0x1EA119FA, 0x3D4233DD, 0x2A1462B3]
    chk = 1
    for v in values:
        b = chk >> 25
        chk = (chk & 0x1FFFFFF) << 5 ^ v
        for i in range(5):
            if (b >> i) & 1:
                chk ^= gen[i]
    return chk


def p2wpkh(h160):
    bits = "".join(format(b, "08b") for b in h160)
    bits += "0" * (-len(bits) % 5)
    data = [0] + [int(bits[i:i + 5], 2) for i in range(0, len(bits), 5)]
    hrp = "bc"
    exp = [ord(x) >> 5 for x in hrp] + [0] + [ord(x) & 31 for x in hrp]
    pm = _polymod(exp + data + [0] * 6) ^ 1
    cs = [(pm >> 5 * (5 - i)) & 31 for i in range(6)]
    return hrp + "1" + "".join(CH[d] for d in data + cs)


def derive_addresses(mnemonic, path_tmpl, gap, passphrase=""):
    seed = hashlib.pbkdf2_hmac("sha512", unicodedata.normalize("NFKD", mnemonic).encode(),
                               b"mnemonic" + unicodedata.normalize("NFKD", passphrase).encode(), 2048)
    I = hmac.new(b"Bitcoin seed", seed, hashlib.sha512).digest()
    out = []
    for i in range(gap):
        k, c = int.from_bytes(I[:32], "big"), I[32:]
        for step in parse_path(path_tmpl.replace("{i}", str(i))):
            k, c = ckd(k, c, step)
        out.append(p2wpkh(hash160(pubkey(k))))
    return out


# ------------------------------------------------------------ book extraction
def strip_html(s):
    s = re.sub(r"(?is)<(script|style).*?</\1>", " ", s)
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    return html.unescape(s)


def epub_text(path):
    z = zipfile.ZipFile(path)
    names = set(z.namelist())
    order = []
    opf = next((n for n in z.namelist() if n.lower().endswith(".opf")), None)
    if opf:
        try:
            root = ET.fromstring(z.read(opf))
            base = posixpath.dirname(opf)
            manifest, spine = {}, []
            for el in root.iter():
                t = el.tag.split("}")[-1]
                if t == "item":
                    manifest[el.get("id")] = el.get("href")
                elif t == "itemref":
                    spine.append(el.get("idref"))
            for r in spine:
                h = manifest.get(r)
                if h:
                    order.append(posixpath.normpath(posixpath.join(base, urllib.parse.unquote(h))))
        except Exception:
            order = []
    if not order:
        order = sorted(n for n in names if n.lower().endswith((".xhtml", ".html", ".htm")))
    parts = []
    for n in order:
        if n in names and n.lower().endswith((".xhtml", ".html", ".htm", ".xml")):
            parts.append(strip_html(z.read(n).decode("utf-8", "ignore")))
    return "\n".join(parts)


def read_text(path):
    low = path.lower()
    if low.endswith(".epub"):
        return epub_text(path)
    txt = open(path, "rb").read().decode("utf-8", "ignore")
    if low.endswith((".html", ".htm", ".xhtml")):
        txt = strip_html(txt)
    return txt


# -------------------------------------------------------------------- commands
def cmd_setup(a):
    os.makedirs(WL, exist_ok=True)
    for lang in ("english", "french"):
        try:
            data = urllib.request.urlopen(RAW % lang, timeout=30).read()
        except Exception as e:
            sys.exit("Download failed (%s).\nSave %s.txt from the bip-0039 folder of github.com/bitcoin/bips "
                     "into %s and re-run." % (e, lang, WL))
        n = len([l for l in data.decode("utf-8").splitlines() if l.strip()])
        if n != 2048:
            sys.exit("%s.txt has %d lines, expected 2048" % (lang, n))
        with open(os.path.join(WL, lang + ".txt"), "wb") as f:
            f.write(data)
        print("saved %s.txt (2048 words)" % lang)


def cmd_extract(a):
    L = Lists()
    toks = re.findall(r"[^\W\d_]+", read_text(a.book))
    seen = {}
    for pos, t in enumerate(toks):
        k = fold(t)
        i = L.frmap.get(k)
        if i is None and a.plural and len(k) > 3 and k[-1] in "sx":
            i = L.frmap.get(k[:-1])
        if i is None:
            continue
        if i not in seen:
            seen[i] = [0, pos]
        seen[i][0] += 1
    rows = sorted(seen.items(), key=lambda kv: kv[1][1])
    print("tokens read: %d   unique BIP39 French words found: %d" % (len(toks), len(rows)))
    print("(other solvers report 552 and 557; small differences come from plurals/hyphens/accents)")
    with open(a.out, "w", encoding="utf-8") as f:
        f.write("index_1based\tfrench\tenglish\tcount\tfirst_token_pos\n")
        for i, (c, p) in rows:
            f.write("%d\t%s\t%s\t%d\t%d\n" % (i + 1, L.fr[i], L.en[i], c, p))
    print("wrote", a.out)


def cmd_fr2en(a):
    L = Lists()
    for w in a.words:
        i = L.frmap.get(fold(w))
        if i is None:
            print("%s -> not in the French list" % w)
        else:
            print("%s -> position %d (0-based %d) -> %s" % (w, i + 1, i, L.en[i]))


def cmd_idx(a):
    L = Lists()
    for n in a.numbers:
        for base in (1, 0):
            i = n - base
            if 0 <= i < 2048:
                print("%d counted from %d: french=%s english=%s" % (n, base, L.fr[i], L.en[i]))


def cmd_check23(a):
    L = Lists()
    idxs = parse_tokens(a.words, a.lang, L)
    if len(idxs) != 23 or any(not isinstance(i, int) for i in idxs):
        sys.exit("give exactly 23 plain words (use solve for _ and a|b alternatives)")
    print("English phrase:", " ".join(L.en[i] for i in idxs))
    vl = valid_last(idxs)
    words = sorted(L.en[i] for i in vl)
    print("valid 24th words:", ", ".join(words))
    print("'staff' among them:", "staff" in words)
    print("matches the author's list of eight exactly:", set(words) == AUTHOR_EIGHT)


def load_pool(path):
    pool = []
    with open(path, encoding="utf-8") as f:
        next(f)
        for line in f:
            if line.strip():
                pool.append(int(line.split("\t")[0]) - 1)
    return pool


def cmd_solve(a):
    L = Lists()
    items = parse_tokens(a.words, a.lang, L)
    if len(items) != 23:
        sys.exit("give exactly 23 tokens; use _ for an unknown word, a|b|c for alternatives")
    allpool = load_pool(a.pool) if a.pool else list(range(2048))
    unk, pools = [], []
    for p, v in enumerate(items):
        if isinstance(v, list) and len(v) == 1:
            items[p] = v = v[0]
        if v is None:
            unk.append(p)
            pools.append(allpool)
        elif isinstance(v, list):
            unk.append(p)
            pools.append(v)
    if not unk:
        sys.exit("nothing unknown in the template - use check23 instead")
    combos = 1
    for pl in pools:
        combos *= len(pl)
    print("open positions:", [p + 1 for p in unk], " candidates each:", [len(pl) for pl in pools],
          " total combinations:", combos)
    if combos > 5 * 10 ** 7 and not a.force:
        sys.exit("too many combinations for a phone; narrow with a|b alternatives or --pool, or use --force")
    base = [v if isinstance(v, int) else 0 for v in items]
    v23 = idx_value(base)
    shifts = [(22 - p) * 11 for p in unk]
    sb, sc = gate_staff(L)
    sha = hashlib.sha256
    hits = []
    done = 0

    def full_check(v):
        ci = []
        for b in range(8):
            ent = (v << 3) | b
            ci.append((b << 8) | sha(ent.to_bytes(32, "big")).digest()[0])
        return {L.en[i] for i in ci} == AUTHOR_EIGHT

    for combo in itertools.product(*pools):
        v = v23
        for c, s_ in zip(combo, shifts):
            v |= c << s_
        ent = (v << 3) | sb
        if sha(ent.to_bytes(32, "big")).digest()[0] == sc and full_check(v):
            hits.append(combo)
            print("HIT:", " ".join(L.en[i] for i in _fill(base, unk, combo)))
            print("   French view of positions 1-21:",
                  " ".join(L.fr[i] for i in _fill(base, unk, combo)[:21]))
        done += 1
        if done % 500000 == 0:
            print("  %d / %d (%.0f%%)" % (done, combos, 100.0 * done / combos), flush=True)
    print("finished. matches against the author's eight-word list:", len(hits))
    if not hits or not a.final:
        return
    fin = a.final.lower()
    if fin not in L.enmap:
        sys.exit("--final must be an English BIP39 word")
    for combo in hits:
        words = [L.en[i] for i in _fill(base, unk, combo)] + [fin]
        mn = " ".join(words)
        addrs = derive_addresses(mn, a.path, a.gap, a.passphrase)
        if a.target in addrs:
            print("\nADDRESS MATCH at index %d" % addrs.index(a.target))
            print("KEEP THIS SECRET:", mn)
            return
    print("no address match with final word %r on path %s (indexes 0..%d)" % (fin, a.path, a.gap - 1))


def _fill(base, unk, combo):
    out = list(base)
    for p, c in zip(unk, combo):
        out[p] = c
    return out


def cmd_derive(a):
    mn = " ".join(a.phrase)
    addrs = derive_addresses(mn, a.path, a.gap, a.passphrase)
    for i, ad in enumerate(addrs):
        print(i, ad, "<-- TARGET" if ad == a.target else "")



PICS = os.path.join(HERE, "pics.json")


def load_pics():
    if os.path.exists(PICS):
        with open(PICS, encoding="utf-8") as f:
            return json.load(f)
    return {}


def cmd_pic(a):
    """Record the French words printed inside ONE picture and show which are BIP39 words."""
    L = Lists()
    toks = re.findall(r"[^\W\d_]+", " ".join(a.words))
    exact, infl = {}, {}
    for t in toks:
        k = fold(t)
        i = L.frmap.get(k)
        if i is not None:
            exact[i] = exact.get(i, 0) + 1
        elif len(k) > 3 and k[-1] in "sx":
            j = L.frmap.get(k[:-1])
            if j is not None:
                infl[j] = infl.get(j, 0) + 1
    d = load_pics()
    d[a.name] = {"exact": {str(i): c for i, c in exact.items()},
                 "plural": {str(i): c for i, c in infl.items()}}
    with open(PICS, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    print("picture %r saved (%d words read)" % (a.name, len(toks)))
    for i, c in sorted(exact.items()):
        print("   list word: %s  (position %d = %s)%s" % (L.fr[i], i + 1, L.en[i], "  x%d" % c if c > 1 else ""))
    for i, c in sorted(infl.items()):
        print("   plural form only: %s+s  (position %d = %s)  -> probably excluded" % (L.fr[i], i + 1, L.en[i]))
    if not exact and not infl:
        print("   no list words in this picture")


def cmd_pics(a):
    """Summary over all recorded pictures: which list words are candidates, which are excluded."""
    L = Lists()
    if a.reset:
        if os.path.exists(PICS):
            os.remove(PICS)
        print("all recorded pictures cleared")
        return
    d = load_pics()
    if not d:
        sys.exit("no pictures recorded yet - use:  python hunt.py pic NAME word word ...")
    words = {}
    for name, rec in d.items():
        for i, c in rec["exact"].items():
            words.setdefault(int(i), {"pics": {}, "plural": {}})["pics"][name] = c
        for i, c in rec["plural"].items():
            words.setdefault(int(i), {"pics": {}, "plural": {}})["plural"][name] = c
    cands, excl = [], []
    for i in sorted(words):
        w = words[i]
        npic = len(w["pics"])
        if npic == 1:
            where = list(w["pics"])[0]
            note = ""
            if w["plural"]:
                note = "  (also in plural in: %s)" % ", ".join(w["plural"])
            if w["pics"][where] > 1:
                note += "  (printed %d times in that picture)" % w["pics"][where]
            cands.append((i, where, note))
        elif npic > 1:
            excl.append((i, "repeated in %d pictures: %s" % (npic, ", ".join(w["pics"]))))
        else:
            excl.append((i, "only a plural form seen in: %s" % ", ".join(w["plural"])))
    print("pictures recorded: %d (%s)\n" % (len(d), ", ".join(d)))
    print("CANDIDATES (singular, in exactly one picture):")
    for i, where, note in cands:
        print("  %-12s position %4d = %-10s  in %s%s" % (L.fr[i], i + 1, L.en[i], where, note))
    print("\nEXCLUDED:")
    for i, why in excl:
        print("  %-12s position %4d = %-10s  %s" % (L.fr[i], i + 1, L.en[i], why))
    if cands:
        print("\npool for solve:  '%s'" % "|".join(fold(L.fr[i]) for i, _, _ in cands))



def olympic_years(lo, hi):
    summer = [y for y in range(1896, 2029, 4) if y not in (1916, 1940, 1944)]
    winter = [y for y in range(1924, 1993, 4) if y not in (1940, 1944)] + list(range(1994, 2027, 4))
    return sorted({y for y in summer + winter if lo <= y <= hi})


def cmd_olympic(a):
    """Words at the list positions of all Olympic years (summer + winter): a pool for words 15 and 16."""
    L = Lists()
    years = olympic_years(a.first, a.last)
    off = 0 if a.zero else 1
    print("Olympic years %d-%d, position = year (counted from %d)\n" % (a.first, a.last, 0 if a.zero else 1))
    for y in years:
        i = y - off
        print("  %d  position %4d  french=%-12s english=%s" % (y, y, L.fr[i], L.en[i]))
    print("\npool for solve (use at positions 15 and 16):\n  '%s'" % "|".join(fold(L.fr[y - off]) for y in years))
    print("\n%d candidate years -> %d ordered pairs" % (len(years), len(years) ** 2))



def parse_positions(txt):
    if "-" in txt:
        a, b = txt.split("-", 1)
        return int(a), int(b)
    return int(txt), int(txt)


FASTSOLVE_C = r'''// fastsolve.c - multi-threaded brute force for hunt.py (BIP39 "eight valid last words" test)
// usage: ./fastsolve blocks.bin
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>
#include <unistd.h>

static const uint32_t K[64] = {
0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2};

static inline uint32_t rotr(uint32_t x, int n) { return (x >> n) | (x << (32 - n)); }

// first byte of SHA-256 of a 32-byte message given as 8 big-endian words
static inline uint32_t sha_first_byte(const uint32_t m[8]) {
    uint32_t w[64];
    int i;
    for (i = 0; i < 8; i++) w[i] = m[i];
    w[8] = 0x80000000u;
    for (i = 9; i < 15; i++) w[i] = 0;
    w[15] = 256;
    for (i = 16; i < 64; i++) {
        uint32_t s0 = rotr(w[i-15], 7) ^ rotr(w[i-15], 18) ^ (w[i-15] >> 3);
        uint32_t s1 = rotr(w[i-2], 17) ^ rotr(w[i-2], 19) ^ (w[i-2] >> 10);
        w[i] = w[i-16] + s0 + w[i-7] + s1;
    }
    uint32_t a = 0x6a09e667, b = 0xbb67ae85, c = 0x3c6ef372, d = 0xa54ff53a;
    uint32_t e = 0x510e527f, f = 0x9b05688c, g = 0x1f83d9ab, h = 0x5be0cd19;
    for (i = 0; i < 64; i++) {
        uint32_t S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25);
        uint32_t ch = (e & f) ^ (~e & g);
        uint32_t t1 = h + S1 + ch + K[i] + w[i];
        uint32_t S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22);
        uint32_t mj = (a & b) ^ (a & c) ^ (b & c);
        uint32_t t2 = S0 + mj;
        h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2;
    }
    return (0x6a09e667u + a) >> 24;
}

typedef struct { uint32_t n; uint64_t *v; } List;   // v has 4 limbs per entry
static List *lists; static uint32_t nl;
static uint64_t base[4]; static uint32_t sc; static uint32_t expected[8];
static uint64_t outer_total; static volatile uint64_t outer_done;
static pthread_mutex_t mu = PTHREAD_MUTEX_INITIALIZER;
static int nthreads;

static void load_msg(const uint64_t w[4], uint32_t m[8]) {
    m[0] = (uint32_t)(w[3] >> 32); m[1] = (uint32_t)w[3];
    m[2] = (uint32_t)(w[2] >> 32); m[3] = (uint32_t)w[2];
    m[4] = (uint32_t)(w[1] >> 32); m[5] = (uint32_t)w[1];
    m[6] = (uint32_t)(w[0] >> 32); m[7] = (uint32_t)w[0];
}

static void *worker(void *arg) {
    int t = (int)(intptr_t)arg;
    List *last = &lists[nl - 1];
    uint64_t report = outer_total / 100; if (report == 0) report = 1;
    for (uint64_t o = t; o < outer_total; o += nthreads) {
        uint64_t v[4] = { base[0], base[1], base[2], base[3] };
        uint64_t r = o;
        for (uint32_t li = 0; li + 1 < nl; li++) {
            uint64_t idx = r % lists[li].n; r /= lists[li].n;
            const uint64_t *x = &lists[li].v[idx * 4];
            v[0] |= x[0]; v[1] |= x[1]; v[2] |= x[2]; v[3] |= x[3];
        }
        for (uint32_t j = 0; j < last->n; j++) {
            const uint64_t *x = &last->v[(uint64_t)j * 4];
            uint64_t w[4] = { v[0] | x[0], v[1] | x[1], v[2] | x[2], v[3] | x[3] };
            uint32_t m[8];
            load_msg(w, m);
            if (sha_first_byte(m) != sc) continue;
            int ok = 1;
            for (uint32_t b = 0; b < 8 && ok; b++) {
                m[7] = (uint32_t)((w[0] & ~7ULL) | b);
                if (sha_first_byte(m) != expected[b]) ok = 0;
            }
            if (ok) {
                pthread_mutex_lock(&mu);
                printf("HIT %016llx%016llx%016llx%016llx\n", (unsigned long long)w[3], (unsigned long long)w[2],
                       (unsigned long long)w[1], (unsigned long long)w[0]);
                fflush(stdout);
                pthread_mutex_unlock(&mu);
            }
        }
        uint64_t d = __sync_add_and_fetch(&outer_done, 1);
        if (d % report == 0) { fprintf(stderr, "  %llu%%\r", (unsigned long long)(100 * d / outer_total)); }
    }
    return NULL;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: fastsolve blocks.bin\n"); return 2; }
    FILE *f = fopen(argv[1], "rb");
    if (!f) { perror("open"); return 2; }
    uint8_t scb; uint8_t exb[8];
    if (fread(&nl, 4, 1, f) != 1 || fread(base, 8, 4, f) != 4 || fread(&scb, 1, 1, f) != 1 || fread(exb, 1, 8, f) != 8) { fprintf(stderr, "bad file\n"); return 2; }
    sc = scb; for (int i = 0; i < 8; i++) expected[i] = exb[i];
    lists = calloc(nl, sizeof(List));
    for (uint32_t i = 0; i < nl; i++) {
        if (fread(&lists[i].n, 4, 1, f) != 1) { fprintf(stderr, "bad list\n"); return 2; }
        lists[i].v = malloc((size_t)lists[i].n * 32 + 1); if (!lists[i].v) { fprintf(stderr, "malloc failed\n"); return 6; }
        if (fread(lists[i].v, 8, (size_t)lists[i].n * 4, f) != (size_t)lists[i].n * 4) { fprintf(stderr, "bad list data\n"); return 2; }
    }
    fclose(f);
    outer_total = 1;
    for (uint32_t i = 0; i + 1 < nl; i++) { if (__builtin_mul_overflow(outer_total, (uint64_t)lists[i].n, &outer_total)) { fprintf(stderr, "outer product overflows 64 bits\n"); return 5; } }
    nthreads = (int)sysconf(_SC_NPROCESSORS_ONLN); if (nthreads < 1) nthreads = 1; if (nthreads > 16) nthreads = 16;
    fprintf(stderr, "fastsolve: %u lists, %llu outer x %u inner, %d threads\n", nl,
            (unsigned long long)outer_total, lists[nl - 1].n, nthreads);
    pthread_t th[16];
    int started = 0;
    for (int t = 0; t < nthreads; t++) {
        int rc = pthread_create(&th[t], NULL, worker, (void *)(intptr_t)t);
        if (rc != 0) { fprintf(stderr, "fastsolve: pthread_create failed (%d) for thread %d\n", rc, t); break; }
        started++;
    }
    for (int t = 0; t < started; t++) pthread_join(th[t], NULL);
    if (started != nthreads) return 3;                       /* partial coverage must never look like success */
    printf("DONE %llu %llu\n", (unsigned long long)outer_done, (unsigned long long)outer_total); fflush(stdout);
    fprintf(stderr, "\nfastsolve: done\n");
    return (outer_done == outer_total) ? 0 : 4;
}
'''


_FS = {}


def _fs_exe():
    """Compile the C engine ONCE per process into a private directory (no sharing between concurrent runs)."""
    if "exe" in _FS:
        return _FS["dir"], _FS["exe"]
    d = tempfile.mkdtemp(prefix="fs_", dir=HERE)
    atexit.register(shutil.rmtree, d, True)
    src, exe = os.path.join(d, "fastsolve.c"), os.path.join(d, "fastsolve")
    with open(src, "w") as f:
        f.write(FASTSOLVE_C)
    ok = False
    for cc in ("clang", "cc", "gcc"):
        try:
            r = subprocess.run([cc, "-O3", "-pthread", "-o", exe, src], capture_output=True, text=True)
        except FileNotFoundError:
            continue
        if r.returncode == 0:
            ok = True
            break
        print(r.stderr)
    if not ok:
        sys.exit("no C compiler found. In Termux run:  pkg install clang   then try again")
    _FS["dir"], _FS["exe"] = d, exe
    return d, exe


def run_fast(L, lists, base, sb, sc, quiet=False):
    """Run the compiled C engine. Returns a list of hits (each a list of 23 word indexes).
    PROPOSED: raises (never returns a silent 'no hit') if the engine fails, exits non-zero, or does not report that
    it processed every outer index."""
    d, exe = _fs_exe()
    expected = [0] * 8
    for w in AUTHOR_EIGHT:
        i = L.enmap[w]
        expected[i >> 8] = i & 255
    ordered = sorted(lists, key=len)
    mask = 2 ** 64 - 1
    parts = [struct.pack("<I", len(ordered))]
    b3 = (base << 3) | sb
    parts.append(struct.pack("<4Q", *[(b3 >> (64 * k)) & mask for k in range(4)]))
    parts.append(struct.pack("<B", sc) + bytes(expected))
    for lst in ordered:
        parts.append(struct.pack("<I", len(lst)))
        parts.extend(struct.pack("<4Q", *[((c << 3) >> (64 * k)) & mask for k in range(4)]) for c in lst)
    binf = os.path.join(d, "blocks.bin")
    with open(binf, "wb") as f:
        f.write(b"".join(parts))
    if not quiet:
        print("running the C engine (all CPU cores) ...")
    errf = os.path.join(d, "engine.err")
    with open(errf, "w") as ef:
        p = subprocess.Popen([exe, binf], stdout=subprocess.PIPE, stderr=(ef if quiet else None), text=True)
        hits, done_line = [], None
        for line in p.stdout:
            if line.startswith("HIT "):
                ent = int(line.split()[1], 16)
                v = ent >> 3
                hits.append([(v >> ((23 - q) * 11)) & 2047 for q in range(1, 24)])
            elif line.startswith("DONE "):
                done_line = line.split()
        rc = p.wait()
    try:
        os.remove(binf)
    except OSError:
        pass
    if rc != 0 or not done_line or done_line[1] != done_line[2]:
        tail = ""
        try:
            tail = open(errf).read()[-500:]
        except OSError:
            pass
        raise RuntimeError("C engine FAILED (exit %s, done=%s). The search is INCOMPLETE and was NOT logged. %s" % (rc, done_line, tail))
    return hits


SEQ_EXPAND_LIMIT = 200000


def seq_count_vectors(sizes, k):
    """All (k_1..k_n) with 0 <= k_i <= size_i and sum == k  (how many words are kept from each picture)."""
    out = []

    def go(i, left, cur):
        if i == len(sizes):
            if left == 0:
                out.append(tuple(cur))
            return
        if left > sum(sizes[i:]):
            return
        for ki in range(0, min(sizes[i], left) + 1):
            go(i + 1, left - ki, cur + [ki])
    go(0, k, [])
    return out


def seq_count(groups, k):
    n = 0
    for vec in seq_count_vectors([len(g) for g in groups], k):
        c = 1
        for g, ki in zip(groups, vec):
            c *= math.perm(len(g), ki)
        n += c
    return n


def gen_seq(groups, k):
    for vec in seq_count_vectors([len(g) for g in groups], k):
        parts = [list(itertools.permutations(g, ki)) for g, ki in zip(groups, vec)]
        for combo in itertools.product(*parts):
            yield tuple(i for part in combo for i in part)


def parse_template(L, path, final=None):
    """Template file -> (blocks, final_word). blocks = [(p0, p1, kind, options, contributions)]."""
    blocks = []
    with open(path, encoding="utf-8") as f:
        for raw in f:
            line = raw.split("#", 1)[0].strip()
            if not line:
                continue
            if ":" not in line:
                sys.exit("bad line (need  positions: words ):  " + raw.strip())
            pos_txt, rest = line.split(":", 1)
            p0, p1 = parse_positions(pos_txt.strip())
            toks = rest.split()
            if p0 == 24:
                final = [t.replace("en:", "") for t in toks]
                continue
            k = p1 - p0 + 1
            kind = "alt"
            if toks and toks[0] in ("perm", "pick", "inorder", "alt", "seq"):
                kind, toks = toks[0], toks[1:]
            elif len(toks) == 1 and k == 1:
                kind = "fixed"

            def resolve(tok_list):
                out = []
                for t in tok_list:
                    if t == "olympic":
                        out.extend(y - 1 for y in olympic_years(1960, 2024))
                    elif t == "olympic0":      # same years, positions counted from 0
                        out.extend(y for y in olympic_years(1960, 2024))
                    elif t == "olympic2":      # two-digit year as the position (1984 -> 84, 2012 -> 12)
                        out.extend(((y % 100) or 100) - 1 for y in olympic_years(1960, 2024))
                    elif t == "olympic48":     # years widened to 1948-2024
                        out.extend(y - 1 for y in olympic_years(1948, 2024))
                    elif t == "dept":
                        out.extend(n - 1 for n in list(range(1, 96)) + list(range(971, 977)))
                    else:
                        pref = None
                        w = t
                        if ":" in w:
                            pref, w = w.split(":", 1)
                        if pref is None:
                            if p0 <= 21 < p1:
                                sys.exit("block %d-%d spans positions 21/22: prefix every word with fr: or en: (line %r)" % (p0, p1, raw.strip()))
                            pref = "fr" if p0 <= 21 else "en"
                        m = L.frmap if pref == "fr" else L.enmap
                        i = m.get(fold(w))
                        if i is None:
                            sys.exit("word %r on line %r is not in the %s list" % (w, raw.strip(), pref))
                        out.append(i)
                return list(dict.fromkeys(out))

            if kind == "seq":
                groups, cur = [], []
                for t in toks:
                    if t == "|":
                        groups.append(cur)
                        cur = []
                    else:
                        cur.append(t)
                groups.append(cur)
                groups = [resolve(g) for g in groups]
                if seq_count(groups, k) > SEQ_EXPAND_LIMIT:
                    blocks.append((p0, p1, "seq", None, groups))      # streamed later, one scenario per word-count vector
                    continue
                opts = list(gen_seq(groups, k))
            else:
                idxs = resolve(toks)
                if kind in ("fixed", "alt"):
                    if k != 1:
                        sys.exit("'alt'/fixed words cover one position: " + raw.strip())
                    opts = [(i,) for i in idxs]
                elif kind == "perm":
                    if len(idxs) != k:
                        sys.exit("perm needs exactly %d words: %s" % (k, raw.strip()))
                    opts = list(itertools.permutations(idxs))
                elif kind == "pick":
                    opts = list(itertools.permutations(idxs, k))
                else:
                    opts = list(itertools.combinations(idxs, k))
            contribs = []
            for t in opts:
                v = 0
                for j, i in enumerate(t):
                    v |= i << ((23 - (p0 + j)) * 11)
                contribs.append(v)
            blocks.append((p0, p1, kind, opts, contribs))
    covered = sorted(q for p0, p1, *_ in blocks for q in range(p0, p1 + 1))
    if covered != list(range(1, 24)):
        missing = sorted(set(range(1, 24)) - set(covered))
        sys.exit("template must cover positions 1-23 exactly once; problem near: %s" % (missing or "overlap"))
    return blocks, final


def report_match(mn, index, a):
    """Save the winning phrase to a private file; print it only if explicitly asked."""
    path = os.path.join(HERE, "FOUND_SECRET.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(mn + "\n")
    print("\nADDRESS MATCH at index %d" % index)
    print("The phrase was saved to %s (private, permissions 600) and was NOT printed." % path)
    if getattr(a, "print_secret", False):
        print("KEEP THIS SECRET:", mn)


def log_search(a, total, hits, engine, seconds, matched):
    try:
        with open(a.template, "rb") as f:
            th = hashlib.sha256(f.read()).hexdigest()[:12]
    except OSError:
        th = "?"
    rec = {"time": time.strftime("%Y-%m-%d %H:%M:%S"), "label": getattr(a, "label", "") or "",
           "template": os.path.basename(a.template), "template_sha": th, "combinations": total,
           "engine": engine, "seconds": round(seconds, 1), "hits": hits, "address_match": bool(matched)}
    with open(os.path.join(HERE, "searches.log"), "a") as f:
        f.write(json.dumps(rec) + "\n")


def cmd_searches(a):
    p = os.path.join(HERE, "searches.log")
    if not os.path.exists(p):
        print("no searches logged yet")
        return
    print("%-19s %-22s %-18s %-13s %14s %-6s %7s %4s %s" % ("time", "label", "template", "sha", "combinations",
                                                         "engine", "seconds", "hits", "address"))
    with open(p) as f:
        for line in f:
            r = json.loads(line)
            print("%-19s %-22s %-18s %-13s %14d %-6s %7s %4d %s" % (
                r["time"], r["label"][:22], r["template"][:18], r["template_sha"], r["combinations"],
                r["engine"], r["seconds"], r["hits"], "MATCH" if r["address_match"] else "-"))


def cmd_solvefile(a):
    """Search driven by a template file: fixed words, alternatives, permutations, ordered picks, picture sequences."""
    L = Lists()
    blocks, final = parse_template(L, a.template, a.final)
    if not final:
        sys.exit("no 24th word: add a line  24: win  or use --final win")
    if isinstance(final, str):
        final = [w for w in re.split(r"[,\s|]+", final) if w]
    finals = [w.lower() for w in final]      # several candidates are fine; the 24th word need not be a list word
    lazy = [b for b in blocks if b[2] == "seq" and b[3] is None]
    if len(lazy) > 1:
        sys.exit("only one large 'seq' line is supported")
    normal = [b for b in blocks if not (b[2] == "seq" and b[3] is None)]
    others = 1
    n_seq, vecs = 1, []
    print("blocks:")
    for p0, p1, kind, opts, contribs in sorted(blocks, key=lambda b: b[0]):
        if kind == "seq" and opts is None:
            k = p1 - p0 + 1
            vecs = seq_count_vectors([len(g) for g in contribs], k)
            n_seq = seq_count(contribs, k)
            print("  positions %2d-%-2d seq      %d sequences, streamed in %d scenarios" % (p0, p1, n_seq, len(vecs)))
        else:
            others *= len(opts)
            print("  positions %2d-%-2d %-8s %d option(s)" % (p0, p1, kind, len(opts)))
    raw_total = others * n_seq
    allow_repeats = getattr(a, "allow_repeats", False)
    if lazy and not allow_repeats:
        sys.exit("no-repeat prune does not support streamed seq yet; use --allow-repeats or shrink the seq")
    if allow_repeats:
        total = raw_total
        print("total combinations: %d  (repeats allowed)\n" % total)
    else:
        total = norepeat_combination_count(blocks, L) if not lazy else raw_total
        print("total combinations: %d  (no-repeat; raw product would be %d)\n" % (total, raw_total))
        blocks, n_pruned = apply_norepeat(blocks, L)
        if n_pruned != total:
            sys.exit("internal no-repeat count mismatch: walk=%d prune=%d" % (total, n_pruned))
        if total == 0:
            print("no combinations left after no-repeat prune")
            if a.dry_run:
                return []
            log_search(a, 0, 0, "none", 0, False)
            return []
    if a.dump_options:
        with open(a.dump_options, "w") as f:
            json.dump([{"positions": [p0, p1], "kind": kind,
                        "options": ([list(t) for t in opts] if opts is not None else "streamed")}
                       for p0, p1, kind, opts, _ in sorted(blocks, key=lambda b: b[0])], f)
    if a.dry_run:
        return []
    limit = 50 * 10 ** 9 if a.fast else a.limit
    if total > limit and not a.force:
        sys.exit("more than %d combinations - narrow the template or use --force" % limit)
    sb, sc = gate_staff(L)
    sha = hashlib.sha256

    def full_check(v):
        ci = []
        for b in range(8):
            ent = (v << 3) | b
            ci.append((b << 8) | sha(ent.to_bytes(32, "big")).digest()[0])
        return {L.en[i] for i in ci} == AUTHOR_EIGHT

    def search(blks, quiet):
        base = 0
        lists = []
        for p0, p1, kind, opts, contribs in blks:
            if len(contribs) == 1:
                base |= contribs[0]
            else:
                lists.append(contribs)
        lists.sort(key=len)
        comb = [0]
        while lists and len(comb) * len(lists[0]) <= 5000:
            nxt = lists.pop(0)
            comb = [x | y for x in comb for y in nxt]
        lists.insert(0, comb)
        if a.fast:
            return run_fast(L, lists, base, sb, sc, quiet=quiet)
        found = []
        for combo in itertools.product(*lists):
            v = base
            for c in combo:
                v |= c
            ent = (v << 3) | sb
            if sha(ent.to_bytes(32, "big")).digest()[0] == sc and full_check(v):
                found.append([(v >> ((23 - p) * 11)) & 2047 for p in range(1, 24)])
        return found

    def scenario_blocks(vec):
        p0, p1, _, _, groups = lazy[0]
        blks = list(normal)
        pos = p0
        for g, ki in zip(groups, vec):
            if ki == 0:
                continue
            opts_i = list(itertools.permutations(g, ki))
            contribs = []
            for t in opts_i:
                v = 0
                for j, i in enumerate(t):
                    v |= i << ((23 - (pos + j)) * 11)
                contribs.append(v)
            blks.append((pos, pos + ki - 1, "pick", opts_i, contribs))
            pos += ki
        return blks

    t0 = time.time()
    hits = []
    engine = "C" if a.fast else "python"
    if lazy:
        step = max(1, len(vecs) // 50)
        for n, vec in enumerate(vecs, 1):
            hits += search(scenario_blocks(vec), True)
            if n % step == 0 or n == len(vecs):
                print("  scenario %d/%d  (%.0f s)  hits so far: %d" % (n, len(vecs), time.time() - t0, len(hits)), flush=True)
    else:
        hits = search(blocks, False)
    secs = time.time() - t0
    print("finished. hits: %d  (%.0f s, engine: %s)" % (len(hits), secs, engine))
    for n, idxs in enumerate(hits, 1):
        if a.show_words:
            print("HIT %d  French view of positions 1-21: %s" % (n, " ".join(L.fr[i] for i in idxs[:21])))
        else:
            print("HIT %d  (words hidden; add --show-words to display them)" % n)
    matched = False
    if not hits:
        print("No combination matched: at least one assumption in the template is wrong.")
    else:
        for idxs in hits:
            for fin in finals:
                mn = " ".join(L.en[i] for i in idxs) + " " + fin
                addrs = derive_addresses(mn, a.path, a.gap, a.passphrase)
                if a.target in addrs:
                    report_match(mn, addrs.index(a.target), a)
                    matched = True
                    break
            if matched:
                break
        if not matched:
            print("hits found, but no address match for 24th word(s) %s on path %s (indexes 0..%d)" % (
                ", ".join(finals), a.path, a.gap - 1))
    log_search(a, total, len(hits), engine, secs, matched)
    return hits


def cmd_selftest(a):
    ok = True

    def chk(name, cond):
        nonlocal ok
        ok &= bool(cond)
        print("PASS" if cond else "FAIL", name)
    chk("ripemd160 python fallback (empty)", _rmd160_py(b"").hex() == "9c1185a5c5e9fc54612808977ee8f548b2258d31")
    chk("ripemd160 python fallback (abc)", _rmd160_py(b"abc").hex() == "8eb208f7e05d987a9b044a8e98c6b087f15a0bfc")
    chk("12-word zero vector valid (abandon x11 + about)", is_valid([0] * 11 + [3]))
    chk("12-word zero vector invalid with wrong last word", not is_valid([0] * 11 + [4]))
    chk("24-word zero vector valid (abandon x23 + art)", is_valid([0] * 23 + [102]))
    chk("valid_last for 23 zeros contains art", 102 in valid_last([0] * 23))
    chk("valid_last returns 8 words", len(valid_last([0] * 23)) == 8)
    mn = "abandon " * 11 + "about"
    ad = derive_addresses(mn, "m/84'/0'/0'/0/{i}", 2)
    chk("BIP84 test vector index 0", ad[0] == "bc1qcr8te4kr609gcawutmrza0j4xv80jy8z306fyu")
    chk("BIP84 test vector index 1", ad[1] == "bc1qnjg0jd8228aq7egyzacy8cys3knf9xvrerkf9g")
    print("\nALL OK" if ok else "\nSOMETHING FAILED - do not trust results")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("setup", help="download the English and French BIP39 lists").set_defaults(fn=cmd_setup)
    sp.add_parser("selftest", help="check the maths against known test vectors").set_defaults(fn=cmd_selftest)

    p = sp.add_parser("extract", help="list the BIP39 French words found in your book file")
    p.add_argument("book", help=".epub, .html or .txt file of YOUR copy of the book")
    p.add_argument("--plural", action="store_true", help="also match plurals (minutes -> minute)")
    p.add_argument("--out", default="matches.tsv")
    p.set_defaults(fn=cmd_extract)

    p = sp.add_parser("fr2en", help="French BIP39 word -> English word at the same position")
    p.add_argument("words", nargs="+")
    p.set_defaults(fn=cmd_fr2en)

    p = sp.add_parser("idx", help="show the words at a list position, counted from 1 and from 0")
    p.add_argument("numbers", nargs="+", type=int)
    p.set_defaults(fn=cmd_idx)

    p = sp.add_parser("check23", help="test your first 23 words against the author's eight-word list")
    p.add_argument("words", nargs="+")
    p.add_argument("--lang", choices=["puzzle", "en"], default="puzzle")
    p.set_defaults(fn=cmd_check23)

    p = sp.add_parser("solve", help="brute-force the '?' words in a 23-word template")
    p.add_argument("words", nargs="+", help="23 tokens: word, _ for unknown, or a|b|c for alternatives (quote the | in the shell)")
    p.add_argument("--lang", choices=["puzzle", "en"], default="puzzle")
    p.add_argument("--pool", help="matches.tsv from 'extract' to limit candidates")
    p.add_argument("--force", action="store_true")
    p.add_argument("--final", help="English 24th word (from the slogan) to derive and compare addresses")
    p.add_argument("--target", default=TARGET)
    p.add_argument("--path", default="m/84'/0'/0'/0/{i}")
    p.add_argument("--gap", type=int, default=5)
    p.add_argument("--passphrase", default="")
    p.set_defaults(fn=cmd_solve)

    p = sp.add_parser("pic", help="record the French words printed in ONE picture")
    p.add_argument("name", help="a label for the picture, e.g. baguette")
    p.add_argument("words", nargs="+", help="the words printed in the picture")
    p.set_defaults(fn=cmd_pic)

    p = sp.add_parser("pics", help="show candidates and exclusions over all recorded pictures")
    p.add_argument("--reset", action="store_true", help="forget all recorded pictures")
    p.set_defaults(fn=cmd_pics)

    p = sp.add_parser("olympic", help="words at the positions of all Olympic years (pool for words 15 and 16)")
    p.add_argument("--first", type=int, default=1960)
    p.add_argument("--last", type=int, default=2024)
    p.add_argument("--zero", action="store_true", help="count positions from 0 instead of 1")
    p.set_defaults(fn=cmd_olympic)

    p = sp.add_parser("solvefile", help="search driven by a template file (see template.txt)")
    p.add_argument("template")
    p.add_argument("--final", help="the English 24th word (or put a line '24: win' in the file)")
    p.add_argument("--target", default=TARGET)
    p.add_argument("--path", default="m/84'/0'/0'/0/{i}")
    p.add_argument("--gap", type=int, default=1)
    p.add_argument("--passphrase", default="")
    p.add_argument("--limit", type=int, default=100000000)
    p.add_argument("--force", action="store_true")
    p.add_argument("--fast", action="store_true", help="use the compiled C engine (needs a C compiler)")
    p.add_argument("--label", default="", help="a name for this search, recorded in searches.log")
    p.add_argument("--show-words", action="store_true", help="print the French words of any hit (off by default)")
    p.add_argument("--print-secret", action="store_true", help="print the winning phrase (default: only save to FOUND_SECRET.txt)")
    p.add_argument("--dry-run", action="store_true", help="only show the block table and total, do not search")
    p.add_argument("--dump-options", help="write every block's expanded options to this JSON file (for testing)")
    p.add_argument("--allow-repeats", action="store_true",
                   help="allow the same BIP39 word in more than one slot (old behaviour). Default: no repeats (NFC surface form)")
    p.set_defaults(fn=cmd_solvefile)

    sp.add_parser("searches", help="list all completed solvefile searches").set_defaults(fn=cmd_searches)


    p = sp.add_parser("derive", help="derive addresses from a 24-word English phrase (no checksum needed)")
    p.add_argument("phrase", nargs="+")
    p.add_argument("--target", default=TARGET)
    p.add_argument("--path", default="m/84'/0'/0'/0/{i}")
    p.add_argument("--gap", type=int, default=5)
    p.add_argument("--passphrase", default="")
    p.set_defaults(fn=cmd_derive)

    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
