import json,re,sys
s=open(sys.argv[1]).read()
m=re.search(r'Full text: (\S+?\.txt)',s)
if m: s=open(m.group(1)).read()
i=s.index('{"'); d,_=json.JSONDecoder().raw_decode(s[i:])
us={u['id']:u['username'] for u in d.get('includes',{}).get('users',[])}
for p in d.get('data',[])+d.get('includes',{}).get('tweets',[]):
  urls=[u.get('expanded_url') for u in p.get('entities',{}).get('urls',[])]
  print(p['created_at'],'https://x.com/'+us.get(p.get('author_id'),str(p.get('author_id')))+'/status/'+p['id'],'conv',p.get('conversation_id'),urls)
  if 'article' in p: print('ARTICLE',json.dumps(p['article'],ensure_ascii=False)[:6000])
  print(p.get('note_tweet',{}).get('text',p['text'])); print('---')
print(d.get('errors'))
