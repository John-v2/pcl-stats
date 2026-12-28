import json,glob,re,hashlib,os,collections as C
from datetime import datetime,timezone
SALT=open('.salt').read() if os.path.exists('.salt') else os.urandom(16).hex()
open('.salt','w').write(SALT)
R=[]
for f in glob.glob('raw/p*.json'): R+=json.load(open(f))['data']
R=[r for r in R if r['time'] and r['game']=='POLYGON Ranked' and r['winner'] in(0,1)];R.sort(key=lambda r:r['time'])
LK=json.load(open('links.json'))
for r in R:
  for t in r['teams']:
    for p in t:p['alt']=p['id'] in LK;p['id']=LK.get(p['id'],p['id'])
ALL=C.Counter()
def raw(n):
  m=re.search(r'[\[\(\{|]\s*([A-Za-z0-9]{2,8})\s*[\]\)\}|]',n)
  if m: k=m[1].upper()
  elif re.match(r'MOP\b',n): k='MOP'
  else: return ''
  return {'LANCER':'LANCR','VGSRG':'SURGE'}.get(k,k)
who=C.defaultdict(set)
for r in R:
  for t in r['teams']:
    for p in t: who[raw(p['name'])].add(p['id']);ALL[raw(p['name'])]+=1
clans=['']+[k for k,n in ALL.most_common() if k and (k=='SOL' or len(who[k])>=3 and n>=20)]
P={};names=[];keys=[];M=[];maps=[];regs=[];bans=[]
def ix(l,v):
  if v is None:return -1
  if v not in l:l.append(v)
  return l.index(v)
for r in R:
  md={m[0]:m[1] for m in r['matchdata'] or []}
  mp=md.get('Map');mp=mp[0].split(' (')[0] if mp else None
  seen=set();T=[]
  for t in r['teams']:
    row=[]
    for p in t:
      if p['id'] in seen: continue
      seen.add(p['id'])
      if p['id'] not in P:
        P[p['id']]=len(names);names.append('');keys.append(hashlib.sha256((SALT+p['id']).encode()).hexdigest()[:7])
      i=P[p['id']];names[i]=names[i] if p['alt'] else p['name'].replace('\\','').strip()
      c=raw(p['name'])
      row+=[i,round(p['mmr']),round(p['mmr_change'] or 0),clans.index(c) if c in clans else 0]
    T.append(row)
  ts=int(datetime.strptime(r['time'][:19],'%Y-%m-%d %H:%M:%S').replace(tzinfo=timezone.utc).timestamp()/60)
  dur=((int(r['winner_message'])>>22)+1420070400000)/60000-ts;dur=round(dur) if 5<dur<=75 else 0
  M.append([ts,ix(maps,mp),ix(regs,md.get('Region')),ix(bans,md.get('Weapon Ban')),r['winner'],T[0],T[1],dur])
assert len(set(keys))==len(keys)
with open('site/ranked.json','w') as f:
  f.write('[\n'+json.dumps({'names':names,'keys':keys,'clans':clans,'maps':maps,'regions':regs,'bans':bans},ensure_ascii=False)+',\n'+',\n'.join(json.dumps(m,separators=(',',':')) for m in M)+'\n]')
print(len(M),len(names),clans,maps,regs,bans,os.path.getsize('site/ranked.json'))
