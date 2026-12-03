import sys, os, unicodedata
sys.path.insert(0, "/workspace/noizat-hunt/espior/work/hand_solve_2026-11-19")
import run_G18_user_rule as U
def fold(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")
PIC = {"échelle":{"p17"},"source":{"p17","p95","p116"},"libre":{"p37"},"séquence":{"p41"},"nombreux":{"p50"},"outil":{"p50"},
"ampleur":{"p95"},"mesure":{"p24","p25","p95"},"fossile":{"p116"},"travail":{"p116","p158"},"manuel":{"p116"},"physique":{"p116"},
"bilan":{"p151"},"indice":{"p158"},"baguette":{"p158"},"acheter":{"p158"},"pluie":{"p165"},"soleil":{"p165"},"joindre":{"p244"},"métier":{"p244"}}
for w in "automne hiver élève silence parole recevoir donner".split(): PIC[w]={"p291"}
def runs(pref):
    out=[]; cur=[]; inter=None
    for w in pref:
        s=PIC[w]
        if cur and (inter & s): cur.append(w); inter = inter & s
        else:
            if cur: out.append(cur)
            cur=[w]; inter=set(s)
    out.append(cur); return out
unique, *_ = U.build_prefixes()
seen=set(); tpls=[]
loose_key = tuple(tuple(r) for r in runs(U.LOOSE12))
for name, pref in unique:
    rs = runs(pref)
    key = tuple(tuple(sorted(r)) for r in rs)
    if key in seen: continue
    seen.add(key); tpls.append((name, rs))
os.makedirs("/workspace/noizat-hunt/g24/g24", exist_ok=True)
for i,(name,rs) in enumerate(tpls,1):
    lines=["# G24 %s"%name]; pos=1
    for r in rs:
        a=pos; b=pos+len(r)-1; pos=b+1
        ws=" ".join(fold(w) for w in r)
        lines.append(("%d: %s"%(a,ws)) if a==b else ("%d-%d: perm %s"%(a,b,ws)))
    assert pos==13
    lines += ["13-14: pick energie monnaie pierre","15-16: perm vision vitesse","17: accepter",
              "18-19: pick energie economie monnaie progres amour bonheur science","20-21: inorder energie physique",
              "22: en:open","23: en:always","24: win"]
    open("/workspace/noizat-hunt/g24/g24/t%03d.txt"%i,"w").write("\n".join(lines)+"\n")
print(len(unique), "prefixes ->", len(tpls), "templates")
