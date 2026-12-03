import re,glob,json,unicodedata as u,collections
def f(w): return ''.join(c for c in u.normalize('NFD',w.lower()) if u.category(c)!='Mn')
fr=[u.normalize('NFC',l.strip()) for l in open('fr.txt',encoding='utf8') if l.strip()]
en=[l.strip() for l in open('en.txt') if l.strip()]
M={f(w):i for i,w in enumerate(fr)}
def bip(tok):
    t=f(tok)
    for cand in (t, t[:-1] if t.endswith(('s','x')) else None, t[:-1] if t.endswith('e') else None, t[:-2] if t.endswith('es') else None, t[:-3]+'al' if t.endswith('aux') else None):
        if cand and cand in M: return cand
    return None
TERMS={'million':re.compile(r'^millions?$'),'minute':re.compile(r'^minutes?$'),'opinion':re.compile(r'^opinions?$'),
       'energie':re.compile(r'^energies?$'),'monnaie':re.compile(r'^monnaies?$'),'pierre':re.compile(r'^pierres?$')}
STOP=set('de des du la le les l d en un une et a au aux sur par pour que qui est sont se sa son ses ce cette il elle nous on ne pas plus'.split())
out=collections.defaultdict(list)
pages=sorted(glob.glob('everand/text/p*.txt'))
for p in pages:
    pg=int(re.findall(r'p(\d+)',p)[-1])
    t=open(p,encoding='utf8').read()
    body=t.split('===== FIGURE')[0]
    body=re.sub(r'-\s*\n\s*','',body)  # de-hyphenate
    toks=re.findall(r"[A-Za-zÀ-ÿœŒ]+",body.replace("’","'"))
    ft=[f(x) for x in toks]
    for i,x in enumerate(ft):
        for term,rx in TERMS.items():
            if rx.match(x):
                L=[(toks[j],fr[M[bip(toks[j])]],M[bip(toks[j])]+1) for j in range(max(0,i-5),i) if bip(toks[j]) and ft[j] not in STOP]
                R=[(toks[j],fr[M[bip(toks[j])]],M[bip(toks[j])]+1) for j in range(i+1,min(len(toks),i+6)) if bip(toks[j]) and ft[j] not in STOP]
                ctx=' '.join(toks[max(0,i-6):i+7])
                out[term].append(dict(page=pg,where='body',form=toks[i],tokidx=i,ntok=len(toks),left=L,right=R,ctx=ctx))
figs=json.load(open('everand/figures/figures.json'))
for fg in figs:
    for part in ('inside','caption'):
        txt=fg[part]
        toks=re.findall(r"[A-Za-zÀ-ÿœŒ]+",txt); ft=[f(x) for x in toks]
        for i,x in enumerate(ft):
            for term,rx in TERMS.items():
                if rx.match(x):
                    out[term].append(dict(page=fg['page'],where='figure-'+part,form=toks[i],ctx=txt[:300]))
json.dump(out,open('analysis/trinity140.json','w'),ensure_ascii=False,indent=1)
for term in TERMS:
    occ=out[term]; b=[o for o in occ if o['where']=='body']; g=[o for o in occ if o['where']!='body']
    forms=collections.Counter(f(o['form']) for o in occ)
    print(f"== {term}: body {len(b)} on {len(set(o['page'] for o in b))} pages; figure {len(g)} {[ (o['page'],o['where'],o['form']) for o in g]}; forms {dict(forms)}")
    if term in('million','minute','opinion'):
        for o in b: print('  p%d [%s] tok %d/%d | L:%s | R:%s | %s'%(o['page'],o['form'],o['tokidx'],o['ntok'],[x[1] for x in o['left']],[x[1] for x in o['right']],o['ctx']))
