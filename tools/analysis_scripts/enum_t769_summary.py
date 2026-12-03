import json, importlib.util
from itertools import combinations
spec = importlib.util.spec_from_file_location("e", "/workspace/noizat-hunt/analysis/enum_t769.py")
e = importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
g=json.load(open("/workspace/noizat-hunt/analysis/enum_t769_grids.json"))

print("==== ALL-CONTRIB and WB n=7/8 and CORE>=7, every grid ====\n")
for grid in g:
    print("#", grid["tag"])
    anyhit=False
    for vid in range(1,9):
        for rep,rec in grid["V"][str(vid)].items():
            ac=rec["all_contrib"]; wb=rec["wb_only"]
            c7=[c for c in rec["cores_ge6"] if c["n"]>=7]
            if not (ac or wb or c7):
                continue
            anyhit=True
            print(f"  V{vid} rep={rep} max_core={rec['max_core']} p291_any_core={rec['p291_in_any_exact14_core']}")
            seen=set()
            for it in ac:
                seen.add(tuple(it["pages"]))
                print(f"    ALL n={it['n']} {it['pages']}\n         {it['words']}")
            for it in wb:
                if tuple(it["pages"]) in seen:
                    continue
                seen.add(tuple(it["pages"]))
                print(f"    WB  n={it['n']} empty={it['empty']} {it['pages']}\n         {it['words']}")
            for c in c7:
                if tuple(c["core"]) in seen:
                    continue
                print(f"    CORE{c['n']} p291={c['has_p291']} {c['core']}\n         {c['words']}")
    if not anyhit:
        print("  no 7/8 all-contrib, no word-bearing 7/ ind8, no core>=7")
    print()

print("==== max contributing-core size (exact 14); letters = repeat mode a/c/w/n ====")
hdr="V1a V2a V3c/w/n V4c/w/n V5a V6a V7c/w/n V8c/w/n"
print(f"{'grid':42} {hdr}")
for grid in g:
    row=[]
    for vid in range(1,9):
        ms=[]
        for rep,rec in grid["V"][str(vid)].items():
            ms.append(str(rec["max_core"]))
        row.append("/".join(ms))
    print(f"{grid['tag'][:42]:42} " + "  ".join(row))

def p291_max(pics, drop_fem, reserved, credits_in=True, p154=False, label=""):
    print(f"\n== p291 exact-14 cores  {label}")
    variants=[(1,True,True,["allow"]),(2,False,True,["allow"]),
              (3,True,True,["cross","within","any"]),(4,False,True,["cross","within","any"]),
              (5,True,False,["allow"]),(6,False,False,["allow"]),
              (7,True,False,["cross","within","any"]),(8,False,False,["cross","within","any"])]
    for vid,cover_in,allow_pl,modes in variants:
        for rep in modes:
            uniq={}
            for n in range(1,14):
                for combo in combinations(e.ALL,n):
                    pages=list(combo)
                    if "p291" not in pages: continue
                    if cover_in != ("cover" in pages): continue
                    words,contrib,_=e.survivors(pages,pics,allow_pl,rep,drop_fem,reserved,credits_in,p154)
                    if len(words)!=14: continue
                    core=tuple(p for p in pages if contrib[p])
                    if "p291" not in core: continue
                    w2,c2,_=e.survivors(list(core),pics,allow_pl,rep,drop_fem,reserved,credits_in,p154)
                    if len(w2)!=14: continue
                    uniq[core]=(" ".join(e.acc(x) for x in w2), [e.acc(x) for x in c2["p291"]])
            if not uniq:
                print(f"  V{vid} rep={rep}: none")
                continue
            mx=max(len(c) for c in uniq)
            print(f"  V{vid} rep={rep}: {len(uniq)} cores, max size {mx}")
            for c,(r,p291w) in sorted(uniq.items(), key=lambda kv:-len(kv[0])):
                if len(c) >= max(4, mx):
                    print(f"     sz{len(c)} {list(c)}")
                    print(f"        {r}")
                    print(f"        p291 contributes {p291w}")

p291_max(e.PICS, False, set(), label="PRIMARY")
p291_max(e.PICS, True, set(), label="FEM DROP")
p291_max(e.PICS, False, e.RESERVED_2021, label="RESERVE")
p291_max(e.PICS, True, e.RESERVED_2021, label="FEM+RESERVE")
wrap=dict(e.PICS); wrap["cover"]=e.COVER_WRAP
p291_max(wrap, False, set(), label="WRAP")
p291_max(e.PICS, False, set(), credits_in=False, label="CREDITS OUT")
p291_max(e.PICS, False, set(), p154=True, label="P154 CAP")

print("\n==== reference set lemma counts ====")
sets = {
  "classic7": ["p17","p37","p116","p151","p158","p165","p244"],
  "classic7+cover": ["cover","p17","p37","p116","p151","p158","p165","p244"],
  "8 wb interiors (c7+p291)": ["p17","p37","p116","p151","p158","p165","p244","p291"],
  "c7+cover+p291": ["cover","p17","p37","p116","p151","p158","p165","p244","p291"],
  "cover+p291 only": ["cover","p291"],
  "p291 alone": ["p291"],
}
for name,pages in sets.items():
    print(f"\n{name}")
    for drop_fem, reserved, lab in [
        (False,set(),"prim"),
        (True,set(),"femdrop"),
        (False,e.RESERVED_2021,"reserve"),
        (True,e.RESERVED_2021,"fem+res"),
    ]:
        bits=[]
        for vid,allow_pl,modes in [
            (1,True,["allow"]),(3,True,["cross","within","any"]),
            (5,False,["allow"]),(7,False,["cross","within","any"])]:
            for rep in modes:
                words,contrib,_=e.survivors(pages,e.PICS,allow_pl,rep,drop_fem,reserved,True,False)
                empty=[p for p,v in contrib.items() if not v]
                flag="" if not empty else f" empty={','.join(empty)}"
                mark=" *" if len(words)==14 else ""
                bits.append(f"{lab}/{ 'P' if allow_pl else 'p' }{rep[0]}:{len(words)}{flag}{mark}")
        print("  "+" | ".join(bits))
