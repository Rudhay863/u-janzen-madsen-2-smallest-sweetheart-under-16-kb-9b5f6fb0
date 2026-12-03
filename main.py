import json,os,re
W=re.compile(r'[^\W_]+')
def w(s):return W.findall(s)
def n(s):return[x for x in w(s)if x!='I'and x[0].isupper()]
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
i=[f for f in os.listdir('/input')if f.endswith('.in')][0]
d=json.load(open('/input/'+i,encoding='utf-8'))
m={x.lower()for x in w(d['message'])if len(x)>=3}
u=[h[6:]for h in d['history']if h[:6]=='user: ']
b=[l for l in u if any(x.lower()in m for x in w(l)if len(x)>=3)]
r=[]
for l in b:
 for x in n(l):
  if x not in r:r.append(x)
s=d['name']+', '+M[d['mood']]+', tell me more'
if r:s+=', thinking of '+' and '.join(r)
c=[h[11:]for h in d['history']if h[:11]=='companion: ']
if c and[x.lower()for x in w(s)]==[x.lower()for x in w(c[-1])]:s+=' again'
s+='.'
q=[]
for x in n(d['message']):
 if x not in q:q.append(x)
e=[]
for x in q:
 if e and len(e[-1])+1+len(x)<=100:e[-1]+=' '+x
 else:e.append(x)
open('/output/'+i[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':s,'remember':e})+'\n')
