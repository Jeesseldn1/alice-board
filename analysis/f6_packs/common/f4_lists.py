#!/usr/bin/env python3
"""F4 'yield sequence' list enumerator (words 1-12). COUNT / STREAM only; never writes phrases.

F4 = classic 7 pictures (p17 p37 p116 p151 p158 p165 p244), each picture yields 1..3 words,
sum = 12 (266 compositions), words keep reading order, pool per picture:
  near   = Sentence-before + Text inside + Caption + Sentence after (first occurrence order; clue-10 out)
  inside = Text inside only
Rules (SETTLED 6 Dec 2026): a word printed twice inside one picture stays in that pool once;
no word may be picked from two different pictures (so no BIP39 word twice in 1-12).
Distinct ordered lists: a list that can be parsed in several ways (a word sitting in two
pictures' pools) is emitted ONCE, under its lexicographically smallest composition (k1..k7).
No big in-memory 'seen' set is needed (important on a phone).

Exposed variant: f4_inside = Text-inside-only pools (1,834 distinct lists).
(The inside+nearby 'near' pool builder stays in pools_for/Enum for analysis only; not a pack variant.)
"""
from __future__ import annotations
import itertools
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "analysis" / "f4_f5_f6"))
import generate_f4_f5_f6 as g  # pools only (reads everand/text + book_bip39_exact_558.tsv)

nf = g.nf
CL = g.CLASSIC7

def pools_for(kind):
    if kind == "inside":
        return [g.pool_inside(p) for p in CL]
    return [g.pool_near(p) for p in CL]

class Enum:
    def __init__(self, pools):
        self.pools = pools
        self.names = []
        self.ids = {}
        for pool in pools:
            for w in pool:
                if w not in self.ids:
                    self.ids[w] = len(self.names)
                    self.names.append(w)
        self.pid = [[self.ids[w] for w in pool] for pool in pools]
        self.pos = [{self.ids[w]: j for j, w in enumerate(pool)} for pool in pools]
        # words that sit in >= 2 pools (only these can make a list parse more than one way)
        cnt = {}
        for pl in self.pid:
            for i in pl:
                cnt[i] = cnt.get(i, 0) + 1
        self.multi = 0
        for i, c in cnt.items():
            if c > 1:
                self.multi |= 1 << i
        # options[picture][k] = list of (word-id tuple, mask)
        self.opts = []
        for pl in self.pid:
            d = {}
            for k in (1, 2, 3):
                d[k] = [(c, sum(1 << i for i in c)) for c in itertools.combinations(pl, k)]
            self.opts.append(d)

    def _seg_ok(self, pic, words):
        pos = self.pos[pic]
        last = -1
        for w in words:
            j = pos.get(w)
            if j is None or j <= last:
                return False
            last = j
        return True

    def _min_comp(self, ws):
        """Lexicographically smallest valid composition for 12 distinct word ids, or None."""
        n = 12
        # feas[i][p]: pictures i..6 can cover words p..11
        feas = [[False] * (n + 1) for _ in range(8)]
        feas[7][n] = True
        for i in range(6, -1, -1):
            for p in range(n):
                for k in (1, 2, 3):
                    if p + k <= n and feas[i + 1][p + k] and self._seg_ok(i, ws[p:p + k]):
                        feas[i][p] = True
                        break
        comp = []
        p = 0
        for i in range(7):
            for k in (1, 2, 3):
                if p + k <= n and feas[i + 1][p + k] and self._seg_ok(i, ws[p:p + k]):
                    comp.append(k)
                    p += k
                    break
            else:
                return None
        return tuple(comp)

    def iter_ids(self):
        """Yield tuples of 12 word ids (distinct lists)."""
        opts = self.opts
        multi = self.multi
        comps = [c for c in itertools.product((1, 2, 3), repeat=7) if sum(c) == 12]

        def rec(i, used, acc, ks):
            if i == 7:
                if used & multi:
                    if self._min_comp(acc) != tuple(ks):
                        return
                yield tuple(acc)
                return
            for k in (1, 2, 3):
                for c, m in opts[i][k]:
                    if used & m:
                        continue
                    # prune: remaining pictures need 1..3 each
                    s = len(acc) + k
                    rest = 6 - i
                    if s + rest > 12 or s + 3 * rest < 12:
                        continue
                    yield from rec(i + 1, used | m, acc + list(c), ks + [k])
        yield from rec(0, 0, [], [])

    def iter_words(self):
        names = self.names
        for t in self.iter_ids():
            yield [names[i] for i in t]

_CACHE = {}
def _enum(kind):
    if kind not in _CACHE:
        _CACHE[kind] = Enum(pools_for(kind))
    return _CACHE[kind]

def iter_f4(variant):
    if variant != "f4_inside":
        raise ValueError("only f4_inside is exposed (user decision 6 Dec 2026: inside-only)")
    yield from _enum("inside").iter_words()

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 3
    for i, ws in enumerate(iter_f4("f4_inside")):
        print(i, " ".join(ws))
        if i + 1 >= n:
            break
