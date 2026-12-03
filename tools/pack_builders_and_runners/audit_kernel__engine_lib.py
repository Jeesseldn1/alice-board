import sys, os, io, random, contextlib, argparse, importlib
WORK = os.environ.get('AUDIT_WORK', '/workspace/noizat-hunt/audit_kernel/work')
sys.path.insert(0, WORK); sys.path.insert(0, '/workspace/noizat-hunt/audit_kernel')
import hunt as h
import ref
L = h.Lists(); EN, FR = L.en, L.fr
def fname(i): return h.fold(FR[i])           # token for a French word
def tok(p, i):                                  # template token for position p (1-based) word index i; explicit prefix so p>=22 / cross-21 are safe
    return ('fr:' + fname(i)) if p <= 21 else ('en:' + EN[i])
class Plant:
    def __init__(self, prefix, staff_choice=0):
        self.prefix = list(prefix); assert len(prefix) == 23
        last = ref.valid_last_words(prefix)
        self.eight = [EN[i] for i in last]
        self.staffw = self.eight[staff_choice % 8]
        self.mn = ' '.join(EN[i] for i in prefix) + ' win'
        self.addr = ref.p2wpkh(self.mn, "m/84'/0'/0'/0/0")
    def activate(self):
        h.AUTHOR_EIGHT = set(self.eight); h.STAFFW = self.staffw
def run(plant, template_text, fast, label='t', limit_seq=None, extra=None, show=False):
    """Run cmd_solvefile in-process on a planted case. Returns dict(hits, matched, total, out)."""
    plant.activate()
    if limit_seq is not None: h.SEQ_EXPAND_LIMIT = limit_seq
    path = WORK + '/_tpl.txt'
    open(path, 'w').write(template_text)
    a = argparse.Namespace(template=path, final=None, target=plant.addr, path="m/84'/0'/0'/0/0", gap=1, passphrase='', limit=10**8,
                           force=False, fast=fast, label=label, show_words=False, print_secret=False, dry_run=False, dump_options=None)
    if extra: a.__dict__.update(extra)
    buf = io.StringIO()
    fs = WORK + '/FOUND_SECRET.txt'
    if os.path.exists(fs): os.remove(fs)
    with contextlib.redirect_stdout(buf):
        try: hits = h.cmd_solvefile(a)
        except SystemExit as e: buf.write('SYSEXIT %s\n' % e); hits = None
    out = buf.getvalue()
    matched = os.path.exists(fs)
    if matched:
        ok = open(fs).read().strip() == plant.mn
        os.remove(fs); matched = ok
    total = None
    for l in out.splitlines():
        if l.startswith('total combinations:'): total = int(l.split(':')[1])
    return dict(hits=None if hits is None else len(hits), matched=matched, total=total, out=out)
def tpl(plant, blocks):
    """blocks: dict start-> (end, kind, words list of idx) ; positions not mentioned are fixed from the prefix."""
    lines = []; p = 1
    while p <= 23:
        if p in blocks:
            end, kind, words, *rest = blocks[p]
            if kind == 'seq':
                toks = ' | '.join(' '.join(tok(p, i) for i in g) for g in words)
                lines.append('%d-%d: seq %s' % (p, end, toks))
            elif kind in ('alt',):
                lines.append('%d: %s' % (p, ' '.join(tok(p, i) for i in words)))
            else:
                lines.append('%d-%d: %s %s' % (p, end, kind, ' '.join(tok(p, i) for i in words)))
            p = end + 1
        else:
            lines.append('%d: %s' % (p, tok(p, plant.prefix[p - 1]))); p += 1
    lines.append('24: win')
    return '\n'.join(lines) + '\n'
def rand_prefix(rng): return [rng.randrange(2048) for _ in range(23)]
