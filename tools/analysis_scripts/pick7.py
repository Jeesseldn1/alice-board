from itertools import combinations
from collections import Counter
# counts inside each picture (singular list forms); reserved énergie/physique excluded from 1-12 but counted for repeats
P={
'p17':{'échelle':1,'énergie':1,'source':1},
'p24':{'mesure':1},
'p37':{'énergie':6,'libre':1},
'p41':{'séquence':1},
'p50':{'nombreux':1,'outil':1},
'p95':{'ampleur':1,'mesure':1,'source':1},
'p116':{'source':1,'énergie':5,'fossile':1,'travail':1,'manuel':1,'physique':1},
'p151':{'bilan':2},
'p158':{'indice':1,'baguette':3,'travail':2,'acheter':2,'source':1},
'p165':{'pluie':1,'soleil':1},
'p244':{'joindre':1,'métier':1},
'p291':{'automne':1,'hiver':1,'élève':1,'silence':1,'parole':1,'recevoir':1,'donner':1},
}
PLURAL={'outil'}  # outils printed inside p50
RES={'énergie','physique'}
LATER={'p24','p41','p50','p95','p291'}  # later-edition / disputed (p291 typographic)
order=list(P)
res=[]
for c in combinations(order,7):
    tot=Counter()
    for p in c: tot.update(P[p])
    raw=[w for w in tot if w not in RES]
    tight=[w for p in c for w in P[p] if w not in RES and w not in PLURAL and tot[w]==1]
    if len(raw)>12 and len(tight)==12:
        res.append((c,len(raw),tight))
print(len(res))
for c,r,t in res:
    lat=[p for p in c if p in LATER]
    print(' '.join(c),'| raw',r,'| later:',','.join(lat) or '-','|',' '.join(t))
print('--- every picture gives >=1 word ---')
k=0
for c,r,t in res:
    ok=all(any(w in t for w in P[p]) for p in c)
    if ok:
        k+=1; print(' '.join(c),'| raw',r,'|',' '.join(t))
print(k)
