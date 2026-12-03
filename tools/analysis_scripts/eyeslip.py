from itertools import combinations
from collections import Counter
# main-text prints only (credit lines "Source:" removed); p116 'source' is a table header (kept as main)
P={
'p17':{'échelle':1,'énergie':1},
'p24':{'mesure':1},
'p37':{'énergie':6,'libre':1},
'p41':{'séquence':1},
'p50':{'nombreux':1,'outil':1},
'p95':{'ampleur':1,'mesure':1},
'p116':{'source':1,'énergie':5,'fossile':1,'travail':1,'manuel':1,'physique':1},
'p151':{'bilan':2},
'p158':{'indice':1,'baguette':3,'travail':2,'acheter':2},
'p165':{'pluie':1,'soleil':1},
'p244':{'joindre':1,'métier':1},
'p291':{'automne':1,'hiver':1,'élève':1,'silence':1,'parole':1,'recevoir':1,'donner':1},
}
RES={'énergie','physique'};PL={'outil'}
tot=Counter()
for p in P:
    for w in P[p]: tot[w]+=1   # picture-count (eye: within-picture repeats missed)
print('Survivors (no credits, cross-picture repeats only):')
for p in P:
    print(p,[w for w in P[p] if w not in RES|PL and tot[w]==1])
CLASSIC=['p17','p37','p116','p151','p158','p165','p244']
res=[]
for c in combinations(P,7):
    t=[w for p in c for w in P[p] if w not in RES|PL and tot[w]==1]
    if len(t)==12 and all(any(w in t for w in P[p]) for p in c):
        res.append((c,t))
print(len(res))
for c,t in res: print(' '.join(c),'|',' '.join(t),'| classic' if list(c)==CLASSIC else '')
