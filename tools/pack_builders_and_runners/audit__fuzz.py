import random, itertools, sys, io, contextlib, hunt_t as hunt
L=hunt.Lists(); staff=L.enmap['staff']
FR=[hunt.fold(w) for w in L.fr]
def make_template(rng):
    lines=[]; p=1
    while p<=21:
        k=rng.choice([1,1,1,2,3]) ; k=min(k,22-p)
        kind=rng.choice(['pick','inorder','perm','seq']) if k>1 else 'alt'
        if kind=='perm': ws=rng.sample(FR,k)
        elif kind=='seq':
            gs=[rng.sample(FR,rng.randint(1,3)) for _ in range(rng.randint(2,3))]
            while sum(map(len,gs))<k: gs.append(rng.sample(FR,2))
            lines.append("%d-%d: seq %s"%(p,p+k-1," | ".join(" ".join(g) for g in gs))); p+=k; continue
        else: ws=rng.sample(FR,rng.randint(k,k+2) if kind!='alt' else rng.randint(1,4))
        pos="%d"%p if k==1 else "%d-%d"%(p,p+k-1)
        lines.append("%s: %s %s"%(pos,kind,' '.join(ws))); p+=k
    lines += ["22: en:open","23: en:always","24: win"]
    return "\n".join(lines)+"\n"
def run(tf, eight, fast, extra=()):
    hunt.AUTHOR_EIGHT.clear(); hunt.AUTHOR_EIGHT.update(eight)
    sys.argv=['h','solvefile',tf,'--gap','1','--path',"m/84'/0'/0'/0/0",'--force']+(['--fast'] if fast else [])+list(extra)
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf):
        a=hunt.main.__wrapped__() if hasattr(hunt.main,'__wrapped__') else None
    return buf.getvalue()
fails=0
for seed in range(int(sys.argv[1]),int(sys.argv[2])):
    rng=random.Random(seed)
    t=make_template(rng); open('fz.txt','w').write(t)
    blocks,_=hunt.parse_template(L,'fz.txt'); blocks.sort(key=lambda b:b[0])
    total=1
    for b in blocks:
        total*= len(b[3]) if b[3] is not None else hunt.seq_count(b[4],b[1]-b[0]+1)
    if total>600_000 or total<2: continue
    # plant: random option per block until staff valid
    for _ in range(20000):
        idx=[]
        for p0,p1,kind,opts,contribs in blocks:
            if opts is None:
                vec=rng.choice(hunt.seq_count_vectors([len(g) for g in contribs],p1-p0+1))
                for g,ki in zip(contribs,vec): idx+=list(rng.choice(list(itertools.permutations(g,ki))))
            else: idx+=list(rng.choice(opts))
        vl=hunt.valid_last(idx)
        if staff in vl: break
    else: continue
    eight={L.en[i] for i in vl}
    res={}
    for fast in (True,False):
        hunt.AUTHOR_EIGHT.clear(); hunt.AUTHOR_EIGHT.update(eight)
        sys.argv=['h','solvefile','fz.txt','--gap','1','--force','--target','x']+(['--fast'] if fast else [])
        buf=io.StringIO()
        with contextlib.redirect_stdout(buf):
            hits=hunt.ap_run() if False else None
            a=hunt._parse()
            hits=hunt.cmd_solvefile(a)
        res[fast]=sorted(map(tuple,hits))
    ok = tuple(idx) in res[True] and res[True]==res[False]
    print(seed,total,'OK' if ok else 'FAIL',len(res[True]),len(res[False]),flush=True)
    if not ok: fails+=1; print(t)
print('fails',fails)
