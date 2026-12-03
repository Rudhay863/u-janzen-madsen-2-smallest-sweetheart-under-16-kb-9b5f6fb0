import json,os,re,glob
w=re.compile(r'[^\W_]+').findall
def n(s):return[x for x in w(s)if x!='I'and x[0].isupper()]
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
I=os.getenv('MAKEFUN_INPUT_DIR')or'/input';O=os.getenv('MAKEFUN_OUTPUT_DIR')or'/output'
i=glob.glob(I+'/*.in')[0]
d=json.load(open(i,encoding='utf-8'))
m={x.lower()for x in w(d['message'])if len(x)>=3}
u=[h[6:]for h in d['history']if h[0]=='u']
r=[]
for l in u:
 if m&{x.lower()for x in w(l)if len(x)>=3}:[r.append(x)for x in n(l)if x not in r]
s=d['name']+', '+M[d['mood']]+', tell me more'
if r:s+=', thinking of '+' and '.join(r)
c=[h[11:]for h in d['history']if h[0]=='c']
if c and[x.lower()for x in w(s)]==[x.lower()for x in w(c[-1])]:s+=' again'
s+='.'
q=[]
for x in n(d['message']):
 if x not in q:q.append(x)
e=[]
for x in q:
 if e and len(e[-1])+len(x)<100:e[-1]+=' '+x
 else:e.append(x)
open(O+'/'+i.split('/')[-1][:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':s,'remember':e})+'\n')
