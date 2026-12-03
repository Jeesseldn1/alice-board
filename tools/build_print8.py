import os,re,glob,hashlib,subprocess,sys
B='/workspace/noizat-hunt'; os.chdir(B)
def norm(t):
    L=[]
    for l in t.splitlines():
        l=l.split('#')[0].strip()
        if l: L.append(re.sub(r'\s+',' ',l))
    return '\n'.join(L)
done=set()
for f in glob.glob('print7/*.txt')+['template_print7.txt','audit/template_print7.txt']:
    done.add(norm(open(f).read()))
sets=[('print8v',sorted(glob.glob('print7v/t*.txt')),''),
      ('print8n',sorted(glob.glob('print7n/t*.txt')),''),
      ('print8n',sorted(glob.glob('audit/print7n_gap/g*.txt')),''),
      ('print8s',sorted(glob.glob('print7s/*.txt')),''),
      ('print8p',sorted(glob.glob('print7p/p*.txt')),'')]
seen={}; skipped=[]; made=[]
for out,files,_ in sets:
    os.makedirs(out,exist_ok=True)
    for f in files:
        t=open(f).read()
        n=len(re.findall(r'(?m)^17: accepter\s*$',t)); assert n==1,(f,n)
        t2=re.sub(r'(?m)^17: accepter\s*$','17: pierre',t)
        assert len(re.findall(r'(?m)^17\b',t2))==1
        k=norm(t2)
        if k in done: skipped.append((f,'already run in print7')); continue
        if k in seen: skipped.append((f,'duplicate of '+seen[k])); continue
        name=os.path.basename(f)
        dst=os.path.join(out,name)
        assert not os.path.exists(dst),dst
        open(dst,'w').write(t2); seen[k]=dst; made.append(dst)
print('made',len(made)); print('skipped',len(skipped))
for s in skipped: print(' SKIP',*s)
