import json,re,sys
for f in sys.argv[1:]:
  s=open(f).read()
  m=re.search(r'Full text: (\S+?\.txt)',s)
  if m: s=open(m.group(1)).read()
  i=s.index('{"'); d,_=json.JSONDecoder(strict=False).raw_decode(s[i:])
  us={u['id']:u['username'] for u in d.get('includes',{}).get('users',[])}
  for p in d.get('data',[]) or []:
    print(p.get('created_at'),'https://x.com/'+us.get(p.get('author_id'),str(p.get('author_id')))+'/status/'+p['id'],'conv',p.get('conversation_id'),'reply_to',[r['id'] for r in p.get('referenced_tweets',[])])
    print(p.get('note_tweet',{}).get('text',p.get('text'))); print('---')
  print('META',d.get('meta'))
