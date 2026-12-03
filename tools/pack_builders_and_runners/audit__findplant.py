import sys, json, random, hunt
L=hunt.Lists()
tmpl=sys.argv[1]; seed=int(sys.argv[2]) if len(sys.argv)>2 else 1
blocks,_=hunt.parse_template(L,tmpl)
random.seed(seed)
blocks=sorted(blocks,key=lambda b:b[0])
staff=L.enmap['staff']
for _ in range(200000):
    idx=[]
    for p0,p1,kind,opts,contribs in blocks:
        if opts is None:  # lazy seq
            groups=contribs; k=p1-p0+1
            vecs=hunt.seq_count_vectors([len(g) for g in groups],k)
            vec=random.choice(vecs); import itertools
            seq=[]
            for g,ki in zip(groups,vec):
                seq+=list(random.choice(list(itertools.permutations(g,ki))))
            idx+=seq
        else:
            idx+=list(random.choice(opts))
    if staff in hunt.valid_last(idx):
        print(" ".join((L.fr if p<21 else L.en)[i] for p,i in enumerate(idx))); break
