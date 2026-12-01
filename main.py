import json as j,os,sys,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 try:return j.load(u.urlopen(u.Request(U+p,j.dumps(b).encode())))
 except:sys.exit(1)
def _i(r,f):
 return r*4+(f-r%2)//2 if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else-1
S1=[];S2=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;s=[];q=[]
 for a in(1,-1):
  for b in(-1,1):
   m=_i(r+a,f+b);s.append(m);l=_i(r+2*a,f+2*b);q.append((m,l)if m>=0 and l>=0 else(-1,-1))
 S1.append(tuple(s));S2.append(tuple(q))
NM=[chr(97+f)+str(r+1)for r in range(8)for f in range(r%2,8,2)]
PM=tuple(5*(i//4)+(1<=i%4<3)*2 for i in range(32))
PK=tuple(8-abs(i//4-3)-abs(i%4*2+(i//4&1)-3)for i in range(32))
TT={};HI={};C=[0];L=[6e4];T=[0]
X=Exception
def J(i,k,o,t,p,c,z,s):
 d=S2[i] if k else(S2[i][:2] if s else S2[i][2:])
 e=False
 for m,l in d:
  if m>=0 and(t>>m)&1 and not(o>>l)&1:
   e=True;w=(not k)and l//4==(7 if s else 0)
   if w:z.append((p+(l,),c|(1<<m),1))
   else:J(l,k,o^(1<<i)^(1<<l)^(1<<m),t^(1<<m),p+(l,),c|(1<<m),z,s)
 if not e and len(p)>1:z.append((p,c,0))
def G(a,b,c,d,s):
 m,n,o,p=(a,b,c,d)if s else(c,d,a,b)
 t=a|b|c|d;u=o|p;z=[];v=m|n
 while v:
  y=v&-v;v^=y;i=y.bit_length()-1;J(i,(n>>i)&1,t,u,(i,),0,z,s)
 if z:return z
 v=m
 while v:
  y=v&-v;v^=y;i=y.bit_length()-1
  for w in(S1[i][:2] if s else S1[i][2:]):
   if w>=0 and not(t>>w)&1:z.append(((i,w),0,w//4==(7 if s else 0)))
 v=n
 while v:
  y=v&-v;v^=y;i=y.bit_length()-1
  for w in S1[i]:
   if w>=0 and not(t>>w)&1:z.append(((i,w),0,0))
 return z
def Y(a,b,c,d,s,m):
 f,q=m[0][0],m[0][-1];w=m[1]
 if s:
  if(b>>f)&1:b=b^(1<<f)|(1<<q)
  elif m[2]:a^=1<<f;b|=1<<q
  else:a=a^(1<<f)|(1<<q)
  c&=~w;d&=~w
 else:
  if(d>>f)&1:d=d^(1<<f)|(1<<q)
  elif m[2]:c^=1<<f;d|=1<<q
  else:c=c^(1<<f)|(1<<q)
  a&=~w;b&=~w
 return a,b,c,d
def E(a,b,c,d,s):
 v=u=o=0
 for p,t,B,w in((a,PM,100,1),(b,PK,300,1),(c,PM,100,-1),(d,PK,300,-1)):
  while p:
   y=p&-p;p^=y;i=y.bit_length()-1;v+=w*(B+t[i if w>0 else 31-i]);u+=w*(B//100);o+=1
 v+=u*(24-o)*2+5
 return v if s else-v
def F(a,b,c,d,s,dep,al,be):
 C[0]+=1
 if C[0]>L[0]:raise X
 if dep<=0:return Q(a,b,c,d,s,al,be)
 k=(a,b,c,d,s);z=TT.get(k);bv=None
 if z and z[0]>=dep:
  if z[2]==0:return z[1]
  if z[2]==1 and z[1]>=be:return z[1]
  if z[2]==2 and z[1]<=al:return z[1]
  bv=z[3]
 v=G(a,b,c,d,s)
 if not v:return-1e5-dep
 v.sort(key=lambda m:-(m[1].bit_count()*200+m[2]*80+(1000 if m[0]==bv else 0)+HI.get(m[0],0)))
 bs=-1e9;bp=v[0][0];ao=al
 for m in v:
  n=Y(a,b,c,d,s,m);w=-F(n[0],n[1],n[2],n[3],not s,dep-1,-be,-al)
  if w>bs:bs=w;bp=m[0]
  if bs>al:al=bs
  if al>=be:
   HI[m[0]]=HI.get(m[0],0)+dep;break
 TT[k]=(dep,bs,2 if bs<=ao else 1 if bs>=be else 0,bp)
 return bs
def Q(a,b,c,d,s,al,be):
 C[0]+=1
 if C[0]>L[0]:raise X
 w=E(a,b,c,d,s)
 if w>=be:return be
 if w>al:al=w
 v=G(a,b,c,d,s)
 if not v:return-1e5
 if not v[0][1]:return al
 for m in v:
  if not m[1]:continue
  n=Y(a,b,c,d,s,m);z=-Q(n[0],n[1],n[2],n[3],not s,-be,-al)
  if z>al:al=z
  if al>=be:break
 return al
def R(a,b,c,d,s,lg):
 v=G(a,b,c,d,s)
 if not v:return None
 if len(v)==1:return v[0]
 ls=set(lg);w=[m for m in v if "".join(NM[x] for x in m[0]) in ls]
 if w:v=w
 C[0]=0;bm=v[0]
 for dep in range(1,14):
  try:
   nb=bm;nw=-1e9
   for m in v:
    n=Y(a,b,c,d,s,m);z=-F(n[0],n[1],n[2],n[3],not s,dep-1,-1e9,1e9)
    if z>nw:nw=z;nb=m
   bm=nb
  except X:break
 T[0]+=C[0]
 return bm
def D(t):
 u=t.split();a=b=c=d=0
 for i,ch in enumerate(u[0]):
  if ch=='b':a|=1<<i
  elif ch=='B':b|=1<<i
  elif ch=='w':c|=1<<i
  elif ch=='W':d|=1<<i
 return a,b,c,d,u[1]=='b'
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 TT.clear();HI.clear()
 while g["status"]=="your_move":
  a,b,c,d,s=D(g["position"]);m=R(a,b,c,d,s,g["legal_moves"])
  mv="".join(NM[x] for x in m[0]) if m else g["legal_moves"][0]
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
