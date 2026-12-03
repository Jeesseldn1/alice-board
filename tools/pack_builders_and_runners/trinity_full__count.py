import re,glob,json,unicodedata as u,collections
def f(w): return ''.join(c for c in u.normalize('NFD',w.lower()) if u.category(c)!='Mn')
fr=[u.normalize('NFC',l.strip()) for l in open('../fr.txt',encoding='utf8') if l.strip()]
en=[l.strip() for l in open('../en.txt') if l.strip()]
M={f(w):i for i,w in enumerate(fr)}
def classify(tok):
    t=f(tok)
    if t in M: return t,'sing'
    if t.endswith('aux') and t[:-3]+'al' in M: return t[:-3]+'al','plur'
    if t.endswith(('s','x')) and t[:-1] in M: return t[:-1],'plur'
    if t.endswith('es') and t[:-2] in M: return t[:-2],'fem-plur'
    if t.endswith('e') and t[:-1] in M: return t[:-1],'fem'
    return None,None
FIG={2:[(4,23)],17:[(35,50)],24:[(12,13)],25:[(27,30)],37:[(57,61)],41:[(26,27),(32,32)],50:[(41,48)],
     95:[(35,61)],116:[(4,19)],151:[(26,37)],158:[(11,38)],165:[(4,12)],244:[(26,51)],291:[(7,30)]}
CAP={17:[(51,51)],25:[(32,33)],154:[(18,20)],244:[(53,53)]}
def inr(n,rs): return any(a<=n<=b for a,b in rs)
pages=sorted(int(re.search(r'p(\d+)',x).group(1)) for x in glob.glob('../everand/text/p*.txt'))
zones=collections.defaultdict(list)  # zone -> list of (page,text)
for p in pages:
    L=open(f'../everand/text/p{p:03d}.txt',encoding='utf8').read().split('===== FIGURE')[0].split('\n')
    for i,l in enumerate(L,1):
        if l.startswith('#') or l.startswith('-----'): continue
        if inr(i,FIG.get(p,[])): continue   # figure OCR: replaced by eye-checked transcript
        if inr(i,CAP.get(p,[])): z='caption'
        elif p in (2,3,5): z='front'
        elif p>=281: z='back'
        else: z='body'
        zones[z].append((p,l))
def toks_from(lines):
    out=[];cur_p=None;buf=''
    # dehyphenate across lines (and across pages since continuity holds)
    txt=''
    for p,l in lines:
        txt+=f'\n\x00{p}\x00'+l
    txt=txt.replace('’',"'")
    txt=re.sub(r'(\w)-\s*\n\x00\d+\x00\s*(?=\w)',r'\1',txt)   # hyphen at line end incl page marker
    txt=re.sub(r'(\w)-\s*\n\s*(?=[a-zà-ÿ])',r'\1',txt)
    p=None
    for m in re.finditer(r"\x00(\d+)\x00|([A-Za-zÀ-ÿœŒ]+)",txt):
        if m.group(1): p=int(m.group(1)); continue
        out.append((p,m.group(2)))
    return out
figs=json.load(open('../everand/figures/figures.json'))
occ=[]  # (lemma, form, kind, zone, page, token)
for z in ('body','caption','front','back'):
    for p,t in toks_from(zones[z]):
        lem,k=classify(t)
        if lem: occ.append((lem,k,z,p,t))
for fg in figs:
    ins=fg['inside']
    for a in ['(star logo)','(vertical axis)','(under a brace)','(overprint on a 5000 mark stamp)','(tiny, partly illegible)','(no text)','(no text, black star)']: ins=ins.replace(a,''); ins=re.sub(r'graphic:[^|]*','',ins); ins=ins.replace('legend','').replace(': ...','')
    for t in re.findall(r"[A-Za-zÀ-ÿœŒ]+",ins.replace('’',"'")):
        lem,k=classify(t)
        if lem: occ.append((lem,k,'figure',fg['page'],t))
    if fg['caption'] and not fg['caption'].startswith('(none'):
        pass  # captions already counted from OCR zone 'caption' (p17,p25,p154,p244)
json.dump(occ,open('occ.json','w'),ensure_ascii=False)
lem=collections.defaultdict(lambda:collections.Counter())
for l,k,z,p,t in occ: lem[l][(z,k)]+=1
sing_any=[l for l in lem if any(k=='sing' for (z,k) in lem[l])]
print('distinct BIP39 lemmas (any form):',len(lem),' with exact singular form somewhere:',len(sing_any))
print('total tokens',sum(sum(c.values()) for c in lem.values()))
