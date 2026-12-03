import json, re, sys, itertools
sys.path.insert(0, '/workspace/noizat-hunt/espior')
from common import tokens, bip_exact, plain, MARKERS
F = {f['page']: f for f in json.load(open('/workspace/noizat-hunt/everand/figures/figures.json'))}
def words(p):
    t = F[p]['inside']; t = re.sub(r"\((no text|graphic|star logo)[^)]*\)", " ", t); t = re.sub(r"graphic:.*", " ", t)
    t = re.sub(r"\((a|b)\) no text", " ", t); t = re.sub(r"\(overprint[^)]*\)|\(vertical axis\)|axis [0-9 .]+and[0-9 .]+", " ", t)
    out = []
    for x in tokens(t):
        b = bip_exact(x)
        if b and b not in out and plain(b) not in MARKERS: out.append(b)
    return out
P = [2, 5, 17, 22, 24, 25, 37, 41, 50, 67, 74, 95, 116, 151, 154, 158, 165, 244, 291]
W = {p: words(p) for p in P}
# attribute matrix (by eye, see attribute_8pictures.md)
A = {
 'dual_explicit':  {2,22,24,74,291},
 'dual_any':       {2,17,22,24,37,50,74,95,116,154,158,165,244,291},
 'french_text':    {2,17,24,25,37,41,50,95,116,151,158,165,244,291},
 'any_text':       {2,17,24,25,37,41,50,95,116,151,154,158,165,244,291},
 'bip_inside':     {p for p in P if W[p]},
 'chart':          {17,25,95,151,158},
 'diagram':        {22,24,37,41,50,74,165,244},
 'table':          {116,291},
 'photo':          {67,154},
 'colour':         {2,22,24,25,41,95},
 'grey_bw':        {5,17,37,50,67,74,116,151,154,158,165,244,291},
 'caption_below':  {17,25,154,158,244},
 'source_credit':  {17,95,158},
 'borrowed':       {17,25,41,67,74,95,154,158},
 'author_drawn':   {2,22,24,37,50,116,165,244,291},
 'numbers':        {17,24,25,50,95,151,154,158,165},
 'years':          {95,151,158},
 'money':          {2,17,95,116,151,154,158},
 'energy_word':    {2,17,37,116},
 'arrows':         {50},
 'title_inside':   {2,17,95,151,158},
 'circle_shape':   {2,22,24,74},
 'hunters_2024':   {2,5,17,37,74,116,151,154,158,165,244},
 'part1_ch1_8':    {17,22,24,25,37,41,50,67,74},
 'part2_ch9_16':   {95,116,151,154,158,165},
 'part3_ch17_30':  {244,291},
 'top_of_page':    {24,116,165},
 'in_chapter_with_title_bip': {37,41,116,244},  # ch4 Énergie, ch11 Monnaie, ch28 Identité? (identité not BIP) fixed below
}
A['in_chapter_with_title_bip'] = {37,41,116}
A['everand_all'] = set(P)
for k in list(A):  # negations
    A['NOT_' + k] = set(P) - A[k]
def trinity(sel):
    cnt = {}
    for p in sel:
        for w in W[p]: cnt[w] = cnt.get(w, 0) + 1
    inner = [(p, [w for w in W[p] if cnt[w] == 1]) for p in sorted(sel) if p != 2]
    cov = [w for w in W[2] if cnt[w] == 1] if 2 in sel else []
    return inner, cov
res = []
names = sorted(A)
for k in names:
    if len(A[k]) == 8 and 2 in A[k]: res.append(((k,), A[k]))
for a, b in itertools.combinations(names, 2):
    if a.startswith('NOT_') and b.startswith('NOT_'): continue
    s = A[a] & A[b]
    if len(s) == 8 and 2 in s: res.append(((a, b), s))
seen = {}
for ks, s in res: seen.setdefault(frozenset(s), []).append(' AND '.join(ks))
out = []
for s, labels in seen.items():
    inner, cov = trinity(s)
    n = sum(len(w) for _, w in inner)
    out.append((n, len(cov), sorted(s), labels, inner, cov))
out.sort(key=lambda r: (abs(r[0] + r[1] - 14) + (0 if r[1] == 2 else 5), r[2]))
json.dump({'W': W, 'A': {k: sorted(v) for k, v in A.items() if not k.startswith('NOT_')},
           'sets': [dict(interior_words=r[0], cover_words=r[1], pages=r[2], attrs=r[3],
                         per_page=[(p, w) for p, w in r[4]], cover=r[5]) for r in out]},
          open('attr_results.json', 'w'), ensure_ascii=False, indent=1)
print('BIP per picture:', {p: W[p] for p in P})
print(len(out), 'distinct 8-picture sets (incl cover)')
for r in out:
    print(f"{r[0]:>2}+{r[1]} pages={r[2]}  via {r[3][:4]}{' +%d more'%(len(r[3])-4) if len(r[3])>4 else ''}")

print('\n=== any single / 2-AND selection (any size, cover included) giving EXACTLY 12 interior + 2 cover ===')
hits = {}
for k in names:
    s = A[k]
    if 2 in s: hits.setdefault(frozenset(s), set()).add(k)
for a, b in itertools.combinations(names, 2):
    if a.startswith('NOT_') and b.startswith('NOT_'): continue
    s = A[a] & A[b]
    if 2 in s: hits.setdefault(frozenset(s), set()).add(a + ' AND ' + b)
ex = []
for s, labels in hits.items():
    inner, cov = trinity(s)
    n = sum(len(w) for _, w in inner)
    if n == 12 and len(cov) == 2:
        ex.append((sorted(s), sorted(labels), inner, cov))
for pages, labels, inner, cov in ex:
    print('pages', pages, 'n_pictures', len(pages), '(interior with words:', sum(1 for _, w in inner if w), ')')
    print('   via', labels[:6])
    print('   words:', [w for _, ws in inner for w in ws], 'cover', cov)
json.dump([dict(pages=p, attrs=l, per_page=i, cover=c) for p, l, i, c in ex], open('exact14.json', 'w'), ensure_ascii=False, indent=1)
