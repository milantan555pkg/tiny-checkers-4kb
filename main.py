import json,os,sys,urllib.request,urllib.error
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
S=[];J=[]
for i in range(32):
 r=i//4;f=i%4*2+r%2
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b;S.append(x*4+y//2 if 0<=x<8 and 0<=y<8 and y&1==x&1 else -1)
  x,y=r+2*a,f+2*b;J.append(x*4+y//2 if 0<=x<8 and 0<=y<8 and y&1==x&1 else -1)
VB=[];VK=[]
for i in range(32):
 r=i//4;f=i%4*2+r%2;c=3-int(abs(f-3.5));VB.append(100+6*r+c);VK.append(140+2*c)
def V(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p=='b':s+=VB[i];n+=1
  elif p=='B':s+=VK[i];n+=1
  elif p=='w':s-=VB[31-i];n+=1
  elif p=='W':s-=VK[31-i];n+=1
 return s+s*(24-n)//96
def G(b,k):
 m='bB' if k else 'wW';o='wW' if k else 'bB';C=[]
 def j(i,p,h,c):
  x=0
  for d in range(4) if p.isupper() else((0,1) if k else(2,3)):
   q=S[i*4+d];t=J[i*4+d]
   if q>=0 and b[q] in o and t>=0 and b[t]=='.':
    x=1;v=b[q];b[q]='.';b[i]='.';b[t]=p
    if(k and t>27)or(not k and t<4):C.append((h+(t,),c+((q,v),)))
    else:j(t,p,h+(t,),c+((q,v),))
    b[q]=v;b[i]=p;b[t]='.'
  if not x and c:C.append((h,c))
 for i,p in enumerate(b):
  if p in m:j(i,p,(i,),())
 if C:return C
 Q=[]
 for i,p in enumerate(b):
  if p in m:
   for d in range(4) if p.isupper() else((0,1) if k else(2,3)):
    t=S[i*4+d]
    if t>=0 and b[t]=='.':Q.append(((i,t),()))
 return Q
T={};W=[0]
class X(Exception):pass
def A(b,k,d,a,e):
 W[0]+=1
 if W[0]>60000:raise X
 if d==0:return Q(b,k,a,e,6)
 s=G(b,k)
 if not s:return -10000-d
 y=''.join(b)+('b' if k else 'w');t=T.get(y);B=None
 if t and t[0]>=d:
  if t[2]==1:return t[1]
  if t[2]==2 and t[1]>=e:return t[1]
  if t[2]==3 and t[1]<=a:return t[1]
  B=t[3]
 s.sort(key=lambda m:(m[0]!=B,-len(m[1])));o=a;bs=-99999;bp=s[0][0]
 for h,c in s:
  p=b[h[0]];b[h[0]]='.'
  for q,v in c:b[q]='.'
  b[h[-1]]='B' if k and h[-1]>27 else 'W' if not k and h[-1]<4 else p
  x=-A(b,not k,d-1,-e,-a)
  b[h[-1]]='.';b[h[0]]=p
  for q,v in c:b[q]=v
  if x>bs:bs=x;bp=h
  if x>=e:T[y]=(d,e,2,bp);return e
  if x>a:a=x
 T[y]=(d,bs,1 if bs>o else 3,bp);return bs
def Q(b,k,a,e,q):
 W[0]+=1
 if W[0]>60000:raise X
 s=V(b) if k else -V(b)
 if s>=e:return e
 if s>a:a=s
 if q==0:return a
 m=G(b,k)
 if not m:return -10000
 if not m[0][1]:return a
 for h,c in m:
  p=b[h[0]];b[h[0]]='.'
  for w,v in c:b[w]='.'
  b[h[-1]]='B' if k and h[-1]>27 else 'W' if not k and h[-1]<4 else p
  x=-Q(b,not k,-e,-a,q-1)
  b[h[-1]]='.';b[h[0]]=p
  for w,v in c:b[w]=v
  if x>=e:return e
  if x>a:a=x
 return a
def P(p,y):
 q=urllib.request.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as x:sys.exit(f"{p}: HTTP {x.code} {x.read().decode(errors='replace')}")
def Y(i):return F[i%4*2+(i//4)%2]+str(i//4+1)
def C(z,l):
 b=list(z.split()[0]);k=z.split()[1]=='b';m=G(b,k)
 if len(m)==1:return ''.join(map(Y,m[0][0]))
 T.clear();W[0]=0;R=m[0][0]
 for d in range(1,9):
  try:
   bs=-99999;br=R
   for h,c in m:
    p=b[h[0]];b[h[0]]='.'
    for q,v in c:b[q]='.'
    b[h[-1]]='B' if k and h[-1]>27 else 'W' if not k and h[-1]<4 else p
    x=-A(b,not k,d-1,-99999,99999)
    b[h[-1]]='.';b[h[0]]=p
    for q,v in c:b[q]=v
    if x>bs:bs=x;br=h
   R=br;m.sort(key=lambda x:x[0]!=R)
  except X:break
 return ''.join(map(Y,R))
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
