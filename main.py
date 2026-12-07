# v5
import json as J,os,sys
import urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
N=25000
M=100000
F="abcdefgh"
# tables
S=[];P=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 s=[];p=[]
 for a,b in((1,1),(-1,1),(1,-1),(-1,-1)):
  x,y=f+a,r+b
  if 0<=x<8 and 0<=y<8:s.append(y*4+(x-y%2)//2)
  x,y=f+2*a,r+2*b
  if 0<=x<8 and 0<=y<8:p.append(((r+b)*4+((f+a)-(r+b)%2)//2,y*4+(x-y%2)//2))
 S.append(s);P.append(p)
A=[0,0,2,4,7,11,16,0]
Q=[];K=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 m=A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(1 if f in(0,7)else 0)+(8 if r==0 and f in(2,6)else 4 if r==0 and f==4 else 0)
 Q.append(m);K.append(3*(min(f,7-f)+min(r,7-r))-6)
def n(i):
 r=i//4
 return F[(i%4)*2+r%2]+str(r+1)
def jf(b,i,s,p,t,o):
 c=b[i];r=i//4
 for m,l in P[i]:
  if b[m]==0 or b[m]*s>=0 or b[l]:continue
  if abs(c)==1:
   if s==1 and l//4<=r:continue
   if s==-1 and l//4>=r:continue
  v=b[m];b[l],b[i],b[m]=c,0,0
  d=7 if s==1 else 0
  if abs(c)==1 and l//4==d:
   b[l]=2*s;o.append((p+(l,),t+(m,),1))
  else:
   z=len(o);jf(b,l,s,p+(l,),t+(m,),o)
   if len(o)==z:o.append((p+(l,),t+(m,),0))
  b[i],b[m],b[l]=c,v,0
def gm(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and p*s>0:jf(b,i,s,(i,),(),c)
 if c:return c
 v=[]
 for i,p in enumerate(b):
  if not p or p*s<=0:continue
  r=i//4
  for j in S[i]:
   if abs(p)==1:
    if s==1 and j//4<=r:continue
    if s==-1 and j//4>=r:continue
   if not b[j]:v.append(((i,j),(),1 if abs(p)==1 and j//4==(7 if s==1 else 0)else 0))
 return v
def ev(b,s):
 a=0;g=0;z=0
 for i,p in enumerate(b):
  if not p:continue
  z+=1;v=100 if abs(p)==1 else 130
  t=Q[i] if abs(p)==1 else K[i]
  if p>0:a+=v;g+=t
  else:a-=v;g-=Q[31-i] if abs(p)==1 else K[31-i]
 d=a+g+int(a*(24-z)/96)
 return d if s==1 else-d
def ap(b,x):
 q=x[0];pc=b[q[0]];sv=[b[u] for u in x[1]]
 b[q[0]]=0
 for u in x[1]:b[u]=0
 b[q[-1]]=(2 if x[2] else abs(pc))*(1 if pc>0 else-1)
 return pc,sv
def un(b,x,pc,sv):
 q=x[0];b[q[-1]]=0
 for u,v in zip(x[1],sv):b[u]=v
 b[q[0]]=pc
class A(Exception):pass
d=0;T={};L={};H=[[0]*1024,[0]*1024]
def nx(b,p,a,B,s,y):
 global d
 d+=1
 if d>N:raise A
 a0=a;k=(tuple(b),s);e=T.get(k)
 if e and e[1]>=p:
  v,_,f,_=e
  if f==0:return v
  if f==1 and v>a:a=v
  elif f==2 and v<B:B=v
  if a>=B:return v
 m=gm(b,s)
 if not m:return-M+y
 c=m[0][1]!=()
 if p<=0 and not c:return ev(b,s)
 t=e[3] if e else None;w=L.get(y,())
 def o(x):
  if x==t:return(0,0,0)
  if x[1]:return(1,-sum(300 if abs(b[u])==2 else 100 for u in x[1]),not x[2])
  if x in w:return(2,0,not x[2])
  return(3,-H[0 if s==1 else 1][x[0][0]*32+x[0][-1]],not x[2])
 m.sort(key=o);b0=-M;bm=m[0]
 for x in m:
  pc,sv=ap(b,x)
  try:z=-nx(b,p-1,-B,-a,-s,y+1)
  finally:un(b,x,pc,sv)
  if z>b0:b0=z;bm=x
  if b0>a:a=b0
  if a>=B:break
 f=2 if b0<=a0 else 1 if b0>=B else 0
 if len(T)>=200000:T.clear() # refresh
 T[k]=(b0,p,f,bm)
 if f==1 and not bm[1] and not bm[2]:
  g=L.setdefault(y,[])
  if bm not in g:g.insert(0,bm);del g[2:]
  H[0 if s==1 else 1][bm[0][0]*32+bm[0][-1]]+=p*p+1
 return b0
def ch(b,s,ls):
 global d
 m=gm(b,s)
 if not m:return ls[0]
 if len(m)==1:return"".join(n(i)for i in m[0][0])
 m.sort(key=lambda x:(-sum(300 if abs(b[u])==2 else 100 for u in x[1]),not x[2]))
 w=m[0];d=0
 for p in range(1,30):
  try:
   cb,cs=None,-M;al=-M
   for x in m:
    pc,sv=ap(b,x)
    try:z=-nx(b,p-1,-M,-al,-s,1)
    finally:un(b,x,pc,sv)
    if z>cs:cs,cb=z,x
    if cs>al:al=cs
   if cb is not None:w=cb;m.remove(w);m.insert(0,w)
  except A:break
 r="".join(n(i)for i in w[0])
 return r if r in ls else ls[0]
def po(p,y):
 q=U.Request(E+p,data=J.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with U.urlopen(q)as r:return J.load(r)
 except U.HTTPError as e:sys.exit(f"{p}: HTTP {e.code} {e.read().decode(errors='replace')}")
def bo(t):
 v={".":0,"b":1,"B":2,"w":-1,"W":-2};a=t.split()
 return [v[c]for c in a[0]],1 if a[1]=="b" else-1
while 1:
 g=po("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s=bo(g["position"]);g=po("/move",{"game":g["game"],"move":ch(b,s,g["legal_moves"])})
 pass
