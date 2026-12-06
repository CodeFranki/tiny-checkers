import os,json,sys
import urllib.request as U
R=[(i//4,2*(i%4)+1-(i//4)%2) for i in range(32)]
D={p:i for i,p in enumerate(R)}
N=[[(D[(r+a,c+b)],a,b) for a,b in((-1,-1),(-1,1),(1,-1),(1,1)) if (r+a,c+b) in D] for i,(r,c) in enumerate(R)]
I=[1]*12+[0]*8+[2]*12
L=25000
C=[0]
class X(Exception):pass
def nm(i):r,c=R[i];return chr(97+c)+str(8-r)
def sq(n):return D[(8-int(n[1]),ord(n[0])-97)]
def J(b,s,i,p,h,o):
 f=False
 for j,a,z in N[i]:
  if p<3 and a==2*s-1:continue
  q=b[j]
  if q and (q-1)%2!=s:
   k=D.get((R[i][0]+2*a,R[i][1]+2*z))
   if k is not None and not b[k]:
    b[i]=0;b[j]=0;w=p>2 or (s==0 and R[k][0]==7) or (s==1 and R[k][0]==0)
    b[k]=3+s if w else p
    if w:o.append(h+[k])
    else:J(b,s,k,b[k],h+[k],o)
    b[i]=p;b[j]=q;b[k]=0;f=True
 if not f and len(h)>1:o.append(h)
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and (p-1)%2==s:J(b,s,i,p,[i],c)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p and (p-1)%2==s:
   for j,a,z in N[i]:
    if not b[j] and (p>2 or (s==0 and a==1) or (s==1 and a==-1)):m.append((i,j))
 return m
def A(b,m,s):
 p=b[m[0]];b[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(R[z][0]-R[a][0])==2:b[D[((R[a][0]+R[z][0])//2,(R[a][1]+R[z][1])//2)]]=0
 z=m[-1];r,c=R[z];b[z]=3+s if p>2 or (s==0 and r==7) or (s==1 and r==0) else p
def E(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   v=175 if p>2 else 100+(R[i][0] if (p-1)%2==0 else 7-R[i][0])*6
   t+=v if (p-1)%2==s else -v
 return t
def F(b,s,d,a,e):
 if C[0]>L:raise X
 C[0]+=1
 m=G(b,s)
 if not m:return -10000-d
 if d<=0:
  v=m[0]
  if all(abs(R[z][0]-R[a][0])<2 for a,z in zip(v,v[1:])):return E(b,s)
 m.sort(key=lambda x:-len(x))
 for v in m:
  n=b[:];A(n,v,s);q=-F(n,1-s,d-1,-e,-a)
  if q>=e:return q
  if q>a:a=q
 return a
def best(b,s,ms=None):
 if ms is None:ms=G(b,s)
 if len(ms)==1:return ms[0]
 ms.sort(key=lambda x:-len(x));r=ms[0];C[0]=0
 for d in range(1,9):
  try:
   z=-10**9;w=r
   for v in ms:
    n=b[:];A(n,v,s);q=-F(n,1-s,d-1,-10**9,10**9)
    if q>z:z=q;w=v
   r=w;ms.remove(r);ms.insert(0,r)
  except X:break
 return r
V=os.environ.get('MAKEFUN_ENV_URL','')
def post(p,d):
 q=U.Request(V+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.loads(U.urlopen(q,timeout=60).read())
def main():
 if not V:sys.exit('MAKEFUN_ENV_URL is not set')
 while True:
  g=post('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   t=g['position'].split();s=1 if t[1]=='b' else 0
   b=[0]*32
   for i,ch in enumerate(t[0]):
    r=i//4;f=(i%4)*2+r%2;b[(7-r)*4+f//2]='.wbWB'.index(ch)
   ms=[tuple(sq(mv[i:i+2]) for i in range(0,len(mv),2)) for mv in g['legal_moves']]
   mv=''.join(map(nm,best(b,s,ms)))
   if mv not in g['legal_moves']:mv=g['legal_moves'][0]
   g=post('/move',{'game':g['game'],'move':mv})
  print(f"game {g['game']}: {g.get('outcome')} by {g.get('reason')}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
main()
