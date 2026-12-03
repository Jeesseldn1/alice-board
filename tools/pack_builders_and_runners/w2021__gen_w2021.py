#!/usr/bin/env python3
# Alice word-20/21 reassessment pack (recon 2026-12-03). Builds template files; runs nothing.
import itertools, os, json
HERE=os.path.dirname(os.path.abspath(__file__))
# Held strong frame (SETTLED 2 Dec). 1-12 = classic loose-12 (held). Accent-free (hunt.py folds).
CLASSIC12=["echelle","libre","fossile","manuel","bilan","indice","baguette","acheter","pluie","soleil","joindre","metier"]
# For the 20-21 reassessment we KEEP the held 12 fixed and only vary 20-21.
SOMMAIRE5=["amour","bonheur","economie","progres","science"]
# Central-theme chapter-opening BIP39 candidates for 20-21 (clue 13 "au debut d'un chapitre ... theme central")
#  ch4 Energie opening: "...l'energie ? ... realite physique..."  -> energie, physique
#  ch4 once-only survivors if energie repeat-filtered out: physique, source
#  other central-theme openings: monnaie(ch Monnaie), chaleur/travail (energy vocab)
W2021_POOL=["energie","physique","source","travail","chaleur"]
pairs=list(itertools.combinations(W2021_POOL,2))  # unordered; perm in template expands both orders
TESTED_2021={("energie","physique")}  # both orders already covered (forka/G-runs)
os.makedirs(os.path.join(HERE,"tpl"),exist_ok=True)
manifest={"name":"w2021","built":"2026-12-03","frame":{
    "1-12":"classic loose-12 (held) inorder "+ " ".join(CLASSIC12),
    "13-14":"perm monnaie pierre","15-16":"perm vision vitesse","17":"accepter",
    "18-19":"pick "+ " ".join(SOMMAIRE5),"22-24":"open always win"},
    "vary":"20-21 ordered pairs from "+ " ".join(W2021_POOL),
    "note":"KEEPS the exhausted classic 1-12 prefix; value only if 1-12 is right. --fast gate trusts clue-9 eight.",
    "slices":[]}
per_pair = 2*2*1*len(list(itertools.permutations(SOMMAIRE5,2)))*2  # 13-14*15-16*17*18-19(20)*20-21 both orders(2)
total=0; new=0
for a,b in pairs:
    lbl=f"W2021_{a}_{b}"
    fresh = (a,b) not in TESTED_2021 and (b,a) not in TESTED_2021
    fn=os.path.join(HERE,"tpl",f"{a}_{b}.txt")
    with open(fn,"w",encoding="utf-8") as f:
        f.write(f"# {lbl} ({'NEW' if fresh else 'RETOUCH already-tested 20-21'})\n")
        f.write("1-12: inorder "+ " ".join(CLASSIC12)+"\n")
        f.write("13-14: perm monnaie pierre\n")
        f.write("15-16: perm vision vitesse\n")
        f.write("17: accepter\n")
        f.write("18-19: pick "+ " ".join(SOMMAIRE5)+"\n")
        f.write(f"20-21: perm {a} {b}\n")
        f.write("22: en:open\n23: en:always\n24: win\n")
    total+=per_pair; new+= per_pair if fresh else 0
    manifest["slices"].append({"label":lbl,"file":f"tpl/{a}_{b}.txt","phrases":per_pair,"new":fresh})
manifest["phrases_total"]=total; manifest["phrases_new"]=new; manifest["pairs"]=len(pairs)
json.dump(manifest,open(os.path.join(HERE,"manifest.json"),"w"),indent=2,ensure_ascii=False)
print("pairs",len(pairs),"per_pair",per_pair,"total",total,"new",new)
