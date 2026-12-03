#!/usr/bin/env python3
"""Pre-commit safety scan. Usage: python3 tools/safety_scan.py [repo_root]
Flags: secret-like file names, credential patterns, vault references, and any run of >=12 consecutive
BIP39 words (English or French, accent-folded) in text files and inside .tar.gz archives."""
import os, re, sys, tarfile, unicodedata
root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
W = set()
for f in ('english.txt', 'french.txt'):
    p = os.path.join(root, 'tested', 'wordlists', f)
    if os.path.exists(p): W |= {fold(x.strip()) for x in open(p, encoding='utf-8') if x.strip()}
NAME = re.compile(r'FOUND|secret|\.enc$|\.pem$|\.key$|(^|/)\.env', re.I)
PAT = re.compile(r'ghp_[A-Za-z0-9]{20,}|github_pat_|sk-[A-Za-z0-9]{20,}|BEGIN (RSA |OPENSSH |EC )?PRIVATE KEY|xox[bp]-|AKIA[0-9A-Z]{16}|vault_\d+|grokbot://|[Pp]assword\s*[:=]\s*\S+|[Tt]oken\s*[:=]\s*\S{12,}|\b[xyz]prv[0-9A-Za-z]{20,}|\b[5KL][1-9A-HJ-NP-Za-km-z]{50,51}\b')
WORD = re.compile(r"[A-Za-zÀ-ÿ']+")
def runs(text):
    out = []
    for i, line in enumerate(text.split('\n'), 1):
        toks = [fold(t) for t in WORD.findall(line)]
        best = cur = 0
        for t in toks:
            cur = cur + 1 if t in W else 0; best = max(best, cur)
        if best >= 12: out.append((i, best))
    return out
bad = 0
def report(kind, where, detail=''):
    global bad; bad += 1; print(f'[{kind}] {where} {detail}')
for dp, dn, fn in os.walk(root):
    dn[:] = [d for d in dn if d != '.git']
    for f in fn:
        p = os.path.join(dp, f); rel = os.path.relpath(p, root)
        if NAME.search(rel) and rel not in ('tools/safety_scan.py',): report('NAME', rel)
        if f.endswith('.tar.gz'):
            with tarfile.open(p) as tf:
                for m in tf:
                    if not m.isfile(): continue
                    if NAME.search(m.name): report('NAME-IN-TAR', rel, m.name)
                    t = tf.extractfile(m).read().decode('utf-8', 'replace')
                    for mm in PAT.finditer(t): report('PATTERN-IN-TAR', rel, m.name + ': ' + mm.group(0)[:30])
                    for ln, k in runs(t): report('WORDRUN-IN-TAR', rel, f'{m.name}:{ln} run={k}')
            continue
        if f.endswith(('.jpg', '.png', '.so', '.pyc')): continue
        try: t = open(p, encoding='utf-8').read()
        except Exception: continue
        if rel == 'tools/safety_scan.py': continue
        for mm in PAT.finditer(t): report('PATTERN', rel, mm.group(0)[:30])
        for ln, k in runs(t): report('WORDRUN', rel, f'line {ln} run={k}')
print('SCAN CLEAN' if not bad else f'{bad} findings - review before commit')
sys.exit(1 if bad else 0)
