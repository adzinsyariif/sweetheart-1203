import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug nap safe vent hype alone game'.split()))
I=os.environ.get('MAKEFUN_INPUT_DIR','/input')
O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
for f in sorted(os.listdir(I)):
 if not f.endswith('.in'):continue
 c=json.load(open(os.path.join(I,f),encoding='utf-8'))
 g={w.lower()for w in W(c['message'])if len(w)>2}
 u=[h[6:]for h in c['history']if h.startswith('user: ')]
 b=[l for l in u if any(len(w)>2 and w.lower()in g for w in W(l))]
 r=c['name']+', '+M[c['mood']]
 v=set(W(r))
 for l in b:
  for x in N(l):
   if x not in v:r+=' '+x;v.add(x)
 p=[h[11:]for h in c['history']if h.startswith('companion: ')]
 if p and[w.lower()for w in W(r)]==[w.lower()for w in W(p[-1])]:r+=' again'
 e=[];s=''
 for x in dict.fromkeys(N(c['message'])):
  t=(s+' '+x).strip()
  if len(t)>100 and s:e.append(s);s=x
  else:s=t
 if s:e.append(s)
 open(os.path.join(O,f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps({'reply':r,'remember':e[:10]},ensure_ascii=False)+'\n')
