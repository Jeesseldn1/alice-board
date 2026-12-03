import json,sys,re,glob
s=open(sys.argv[1]).read()
m=re.search(r'Full text: (\S+?\.txt)',s)
if m: s=open(m.group(1)).read()
i=s.index('{"'); d,_=json.JSONDecoder().raw_decode(s[i:])
users={u['id']:u.get('username') for u in d.get('includes',{}).get('users',[])}
for p in d.get('data',[]):
  if p['text'].startswith('RT @'): continue
  print(p['created_at'],p.get('url'),'@'+str(users.get(p.get('author_id'))),'refs=',[(r['type'],r['id']) for r in p.get('referenced_tweets',[])]); print(p.get('note_tweet',{}).get('text',p['text'])); print('---')
print('META',d.get('meta'))
