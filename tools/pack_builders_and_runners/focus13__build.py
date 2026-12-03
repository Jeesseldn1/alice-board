import json,os
from hunt import fold
seq=['echelle','libre','fossile','manuel','physique','bilan','indice','baguette','acheter','pluie','soleil','joindre','metier']
P=json.load(open('pools.json'))
def uni(*ks):
    out=[]
    for k in ks:
        for w in P[k]:
            if fold(w) not in out: out.append(fold(w))
    return out
pools={'w300':uni('ch4_300','ch11_300'),'page':uni('ch4_page','ch11_page')}
os.makedirs('t',exist_ok=True)
for pn,pool in pools.items():
    print(pn,len(pool),' '.join(pool))
    for d in range(13):
        ws=[w for i,w in enumerate(seq) if i!=d]
        lines=['%d: %s'%(i+1,w) for i,w in enumerate(ws)]
        lines+=['13-14: perm monnaie pierre','15-16: perm utopie vitrine','17: accepter',
                '18-19: pick energie economie monnaie progres amour bonheur science',
                '20-21: pick '+' '.join(pool),'22: en:open','23: en:always','24: win']
        open('t/%s_drop%02d_%s.txt'%(pn,d+1,seq[d]),'w').write('# focus13: drop %s; 20-21 pool %s\n'%(seq[d],pn)+'\n'.join(lines)+'\n')
