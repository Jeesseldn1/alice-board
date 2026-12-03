"""Independent from-scratch reference implementations (BIP39 checksum, BIP32, BIP84 p2wpkh, bech32). No import of hunt.py."""
import hashlib, hmac, unicodedata
# --- BIP39
def load(path):
    return [unicodedata.normalize('NFC', w.strip()) for w in open(path, encoding='utf-8') if w.strip()]
def entropy_bits_from_indices(idx):             # list of 11-bit ints -> string of bits
    return ''.join(format(i, '011b') for i in idx)
def valid_last_words(first23_idx):
    """Return the 8 indexes w such that first23+[w] is a valid 24-word BIP39 phrase (spec: 256 bit entropy + 8 bit checksum)."""
    bits = entropy_bits_from_indices(first23_idx)      # 253 bits
    assert len(bits) == 253
    out = []
    for extra in range(8):
        eb = bits + format(extra, '03b')                # 256 bits entropy
        ent = int(eb, 2).to_bytes(32, 'big')
        cs = format(hashlib.sha256(ent).digest()[0], '08b')   # checksum = ENT/32 = 8 bits
        out.append(int(format(extra, '03b') + cs, 2))
    return sorted(out)
def mnemonic_valid(idx):
    n = len(idx); bits = entropy_bits_from_indices(idx)
    cslen = n // 3; eb, cs = bits[:-cslen], bits[-cslen:]
    h = format(int.from_bytes(hashlib.sha256(int(eb, 2).to_bytes(len(eb)//8, 'big')).digest(), 'big'), '0256b')
    return h[:cslen] == cs
def seed(mn, pw=''):
    return hashlib.pbkdf2_hmac('sha512', unicodedata.normalize('NFKD', mn).encode(), ('mnemonic' + unicodedata.normalize('NFKD', pw)).encode(), 2048)
# --- secp256k1 (affine, plain double-and-add: slow but obviously correct)
P = 2**256 - 2**32 - 977
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G = (0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798, 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)
def padd(a, b):
    if a is None: return b
    if b is None: return a
    if a[0] == b[0] and (a[1] + b[1]) % P == 0: return None
    if a == b: l = 3 * a[0] * a[0] * pow(2 * a[1], -1, P) % P
    else: l = (b[1] - a[1]) * pow(b[0] - a[0], -1, P) % P
    x = (l * l - a[0] - b[0]) % P
    return (x, (l * (a[0] - x) - a[1]) % P)
def pmul(k, pt=G):
    r = None
    while k:
        if k & 1: r = padd(r, pt)
        pt = padd(pt, pt); k >>= 1
    return r
def compressed(k):
    x, y = pmul(k); return bytes([2 + (y & 1)]) + x.to_bytes(32, 'big')
# --- BIP32
def master(sd):
    I = hmac.new(b'Bitcoin seed', sd, hashlib.sha512).digest(); return int.from_bytes(I[:32], 'big'), I[32:]
def child(k, c, i):
    d = (b'\x00' + k.to_bytes(32, 'big') if i >= 2**31 else compressed(k)) + i.to_bytes(4, 'big')
    I = hmac.new(c, d, hashlib.sha512).digest(); il = int.from_bytes(I[:32], 'big')
    assert il < N
    return (il + k) % N, I[32:]
def derive_path(sd, path):
    k, c = master(sd)
    for part in path.split('/')[1:]:
        h = part[-1] in "'hH"; i = int(part.rstrip("'hH")) + (2**31 if h else 0); k, c = child(k, c, i)
    return k, c
# --- bech32 (BIP173 reference algorithm)
CH = 'qpzry9x8gf2tvdw0s3jn54khce6mua7l'
def polymod(v):
    gen = [0x3b6a57b2, 0x26508e6d, 0x1ea119fa, 0x3d4233dd, 0x2a1462b3]; chk = 1
    for x in v:
        b = chk >> 25; chk = (chk & 0x1ffffff) << 5 ^ x
        for i in range(5): chk ^= gen[i] if (b >> i) & 1 else 0
    return chk
def hrp_exp(h): return [ord(x) >> 5 for x in h] + [0] + [ord(x) & 31 for x in h]
def convertbits(data, f, t, pad=True):
    acc = 0; bits = 0; ret = []; maxv = (1 << t) - 1
    for v in data:
        acc = (acc << f) | v; bits += f
        while bits >= t: bits -= t; ret.append((acc >> bits) & maxv)
    if pad and bits: ret.append((acc << (t - bits)) & maxv)
    return ret
def segwit_addr(hrp, ver, prog):
    d = [ver] + convertbits(prog, 8, 5)
    pm = polymod(hrp_exp(hrp) + d + [0]*6) ^ 1
    return hrp + '1' + ''.join(CH[x] for x in d + [(pm >> 5*(5-i)) & 31 for i in range(6)])
def bech32_valid(addr):
    hrp, data = addr.rsplit('1', 1)
    return polymod(hrp_exp(hrp) + [CH.index(c) for c in data]) == 1
def hash160(b): return hashlib.new('ripemd160', hashlib.sha256(b).digest()).digest()
def p2wpkh(mn, path, pw=''):
    k, _ = derive_path(seed(mn, pw), path)
    return segwit_addr('bc', 0, hash160(compressed(k)))
