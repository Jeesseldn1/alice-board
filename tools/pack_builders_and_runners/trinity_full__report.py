import json,collections,unicodedata as u
def f(w): return ''.join(c for c in u.normalize('NFD',w.lower()) if u.category(c)!='Mn')
occ=json.load(open('occ.json'))
C=collections.defaultdict(collections.Counter); P=collections.defaultdict(lambda:collections.defaultdict(set))
for l,k,z,p,t in occ:
    kk='sing' if k=='sing' else ('plur' if k=='plur' else 'other')
    C[l][(z,kk)]+=1; P[l][z].add(p)
def row(w):
    l=f(w); c=C.get(l,collections.Counter())
    g=lambda z,k:c[(z,k)]
    tot_s=sum(v for (z,k),v in c.items() if k=='sing'); tot_p=sum(v for (z,k),v in c.items() if k=='plur')
    figp=sorted(P[l]['figure']) if l in P else []
    return dict(w=w,fig_s=g('figure','sing'),fig_p=g('figure','plur'),figpages=figp,cap=g('caption','sing')+g('caption','plur'),
      body_s=g('body','sing'),body_p=g('body','plur'),front=g('front','sing')+g('front','plur'),back=g('back','sing')+g('back','plur'),
      tot_s=tot_s,tot_p=tot_p,other=sum(v for (z,k),v in c.items() if k=='other'))
groups={'survivors':'échelle libre fossile manuel physique bilan indice baguette acheter pluie soleil joindre métier'.split(),
'dropped/other picture':'énergie travail source mesure mondial futur achat passion million minute opinion outil nombreux ampleur séquence animal automne hiver élève silence parole recevoir donner noble'.split(),
'cover':'énergie monnaie pierre sphère'.split(),
'years':'utopie vague vaillant valable vaseux vedette véloce venimeux vernir verser veston vilain vipère vision vitesse vitrine'.split(),
'w17':'accepter pierre querelle noisette alchimie agacer amiral'.split(),
'sommaire':'énergie économie monnaie progrès amour bonheur science'.split(),
'openings':'énergie physique monnaie pièce métal mesure épargne argent cuivre légal papier'.split()}
out={}
for g,ws in groups.items():
    out[g]=[row(w) for w in ws]
    print('==',g)
    for r in out[g]: print(' ',r)
json.dump(out,open('rows.json','w'),ensure_ascii=False,indent=0)
# whole-book singles
singles=[l for l in C if sum(v for (z,k),v in C[l].items() if k=='sing')==1]
print('lemmas with exactly one singular occurrence in whole book:',len(singles))
