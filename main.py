import json,os,urllib.request as u
U=os.getenv("MAKEFUN_ENV_URL")
post=lambda p,b:json.load(u.urlopen(u.Request(U+p,data=json.dumps(b).encode())))
ix=lambda r,f:r*4+(f-r%2)//2 if 0<=r<8 and 0<=f<8 else -1
S=[];J=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  S+=[ix(r+a,f+b)];J+=[ix(r+2*a,f+2*b)]
PM=[ord(c)-48 for c in "/848000/155247736::7;>>:?@@@000/"]
PK=[ord(c)-48 for c in "*03-063-06936<9339<63960-360-30*"]
MA=10**5;ND=[0];LM=[0];T=[0]*262144
KL=[[0,0] for _ in range(96)]
class A(Exception):pass
def jp(sq,st,kg,s,oc,th,tk,cr,ms):
 a=False
 for q in range(4) if kg else range(2*s,2*s+2):
  l=J[sq*4+q]
  if l<0 or oc>>l&1:continue
  m=S[sq*4+q]
  if not th>>m&1:continue
  a=True;t=tk|1<<m
  if not kg and cr>>l&1:ms.append(st|l<<5|1024|t<<11)
  else:jp(l,st,kg,s,oc&~(1<<m),th&~(1<<m),t,cr,ms)
 if not a and tk:ms.append(st|sq<<5|tk<<11)
def gn(b,w,k,s):
 us,th=(b,w) if s==0 else (w,b);oc=b|w;cr=15<<28*(1-s);ms=[];x=us
 while x:q=(x&-x).bit_length()-1;x&=x-1;jp(q,q,(k>>q)&1,s,oc&~(1<<q),th,0,cr,ms)
 if ms:return ms
 x=us
 while x:
  q=(x&-x).bit_length()-1;x&=x-1;kg=(k>>q)&1
  for z in range(4) if kg else range(2*s,2*s+2):
   t=S[q*4+z]
   if t>=0 and not oc>>t&1:ms.append(q|t<<5|1024*(not kg and cr>>t&1))
 return ms
def ev(b,w,k,s):
 m=0;p=0;x=b|w
 while x:
  q=(x&-x).bit_length()-1;x&=x-1;sg=1 if b>>q&1 else -1;z=q if sg>0 else 31-q
  if k>>q&1:m+=sg*280;p+=sg*PK[z]
  else:m+=sg*100;p+=sg*PM[z]
 n=(b|w).bit_count();v=m+p+m*(24-n)//96
 return v if s==0 else -v
def mk(B,W,K,s,m):
 f=m&31;t=(m>>5)&31;cr=(m>>10)&1;cp=m>>11;wk=(K>>f)&1;v=1<<f|1<<t
 if s:W^=v;B&=~cp
 else:B^=v;W&=~cp
 K&=~cp
 if wk:K^=v
 elif cr:K|=1<<t
 return B,W,K,cp
def ab(B,W,K,s,q,d,a,be,p,g):
 ND[0]+=1
 if LM[0] and ND[0]>=LM[0]:raise A
 if q>=40:return 0
 key=hash((B,W,K,s,q,g))
 e=T[key&262143];tt=e[4] if e and e[0]==key else -1
 if e and e[0]==key and e[2]>=d:
  sc=e[1]-p*(e[1]>99872)+p*(e[1]<-99872)
  if e[3]==1 or e[3]==2 and sc>=be or e[3]==3 and sc<=a:return sc
 ms=gn(B,W,K,s)
 if not ms:return -MA+p
 if g>=400:return 0
 if d<=0 and not ms[0]>>11:return ev(B,W,K,s)+3*len(ms)
 def kk(m):
  if m==tt:return 999999
  c=m>>11
  if c:return 10000+c.bit_count()*100+(c&K).bit_count()*200+((m>>10)&1)*30
  if m>>10&1:return 5000
  return 4000 if m==KL[p][0] else 3000 if m==KL[p][1] else 0
 ms.sort(key=kk,reverse=True)
 a0=a;best=-MA-1;bm=ms[0]
 for m in ms:
  B2,W2,K2,cp=mk(B,W,K,s,m)
  sc=-ab(B2,W2,K2,1-s,0 if cp else q+1,d-1,-be,-a,p+1,g+1)
  if sc>best:best=sc;bm=m
  if sc>a:a=sc
  if a>=be:
   if not cp and not (m>>10)&1:
    if KL[p][0]!=m:KL[p][1]=KL[p][0];KL[p][0]=m
   break
 sv=best+p*(best>99872)-p*(best<-99872)
 T[key&262143]=(key,sv,d,2 if best>=be else 3 if best<=a0 else 1,bm)
 return best
def ps(mv,B,W,K,s):
 sq=[(r:=int(mv[i+1])-1)*4+((ord(mv[i])-97)-(r%2))//2 for i in range(0,len(mv),2)]
 f=sq[0];t=sq[-1];cp=0
 for a,b in zip(sq,sq[1:]):
  if abs(b//4-a//4)==2:cp|=1<<((a+b)//2+(a//4&1))
 cr=1024*(not (K>>f)&1 and (t>=28 if s==0 else t<4))
 return f|t<<5|cr|cp<<11
def rt(B,W,K,s,q,g,legal):
 mp={ps(mv,B,W,K,s):mv for mv in legal};ms=list(mp)
 n=(B|W).bit_count();bd=6000*2**(2-(n>=18)-(n>=12));ND[0]=0;order=ms[:]
 for d in range(1,64):
  LM[0]=0 if d==1 else bd
  try:
   a=-MA-1;sc=[]
   for m in order:
    B2,W2,K2,cp=mk(B,W,K,s,m)
    v=-ab(B2,W2,K2,1-s,0 if cp else q+1,d-1,-MA-1,-min(a,99872),1,g+1);sc.append((v,m))
    if v>a:a=v
   sc.sort(key=lambda x:-x[0]);order=[m for _,m in sc]
   if a>=MA-128:break
  except A:break
 return [(m,mp[m]) for m in order]
def pa(po):
 x,y,z=po.split();B=W=K=0
 for i,ch in enumerate(x):
  v='bBwW'.find(ch)
  if v+1:
   if v<2:B|=1<<i
   else:W|=1<<i
   if v%2:K|=1<<i
 return B,W,K,y=='w',int(z)
while (g:=post("/game",{}))["status"]!="done":
 while g["status"]=="your_move":
  B,W,K,s,q=pa(g["position"]);ms=rt(B,W,K,s,q,g["plies"],g["legal_moves"])
  for m,st in ms:
   try:g=post("/move",{"game":g["game"],"move":st});break
   except Exception:pass
  else:g=post("/resign",{"game":g["game"]})
