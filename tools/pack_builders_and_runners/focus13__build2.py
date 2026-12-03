import json,os
from hunt import fold
seq=['echelle','libre','fossile','manuel','physique','bilan','indice','baguette','acheter','pluie','soleil','joindre','metier']
P=json.load(open('pools.json')); P2=json.load(open('pools2.json'))
def uni(*ks):
    out=[]
    for k in ks:
        for w in P[k]:
            if fold(w) not in out: out.append(fold(w))
    return out
page=uni('ch4_page','ch11_page')
SEVEN='energie economie monnaie progres amour bonheur science'
def tmpl(drop,p1516,p1819,p2021):
    ws=[w for i,w in enumerate(seq) if i!=drop]
    L=['%d: %s'%(i+1,w) for i,w in enumerate(ws)]
    L+=['13-14: perm monnaie pierre','15-16: '+p1516,'17: accepter','18-19: pick '+p1819,
        '20-21: pick '+' '.join(p2021),'22: en:open','23: en:always','24: win']
    return '\n'.join(L)+'\n'
for d in ('tA','tC'): os.makedirs(d,exist_ok=True)
for partner in ('vipere','vedette','veston','verser'):
    for d in range(13):
        open('tA/A_%s_drop%02d_%s.txt'%(partner,d+1,seq[d]),'w').write(
          '# focus13 A: 15-16 vitrine+%s; drop %s; 20-21 page pool\n'%(partner,seq[d])+tmpl(d,'perm vitrine '+partner,SEVEN,page))
for d in range(13):
    open('tC/C_drop%02d_%s.txt'%(d+1,seq[d]),'w').write(
      '# focus13 C: 20-21 first-3-available-pages pool; drop %s\n'%seq[d]+tmpl(d,'perm utopie vitrine',SEVEN,P2['c3']))
