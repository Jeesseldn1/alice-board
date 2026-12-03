import re,glob,os
pages=sorted(int(re.search(r'p(\d+)',f).group(1)) for f in glob.glob('../everand/text/p*.txt'))
def body(n):
    s=open(f'../everand/text/p{n:03d}.txt').read()
    s=s.split('===== FIGURE')[0]
    lines=[l for l in s.split('\n') if not l.startswith('#') and not l.startswith('-----')]
    return '\n'.join(lines).strip()
out=[]
for a,b in zip(pages,pages[1:]):
    ea=re.sub(r'\s+',' ',body(a))[-90:]; sb=re.sub(r'\s+',' ',body(b))[:90]
    last=ea.rstrip()[-1:] if ea else ''
    first=sb.lstrip()[:1]
    if last=='-' : cls='CONT-hyphen'
    elif last not in '.!?»:)"”' and first.islower(): cls='CONT-midsentence'
    elif last not in '.!?»:)"”': cls='CHECK-noPunct-nextUpper'
    elif first.islower(): cls='CHECK-punct-nextLower'
    else: cls='CHECK-sentenceBoundary'
    out.append((a,b,b-a,cls,ea,sb))
import collections
print(collections.Counter(o[3] for o in out))
with open('continuity_raw.tsv','w') as f:
    for o in out: f.write('\t'.join(map(str,o))+'\n')
for o in out:
    if not o[3].startswith('CONT'): print(o[0],'->',o[1],o[3],'|',o[4][-60:],'||',o[5][:60])
