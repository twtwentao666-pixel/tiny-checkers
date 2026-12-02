import json,os,urllib.request as u
U=os.getenv("MAKEFUN_ENV_URL")
post=lambda p,b:json.load(u.urlopen(u.Request(U+p,data=json.dumps(b).encode())))
ix=lambda r,f:r*4+(f-r%2)//2 if not (r|f)>>3 else -1
S=[];J=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  S+=[ix(r+a,f+b)];J+=[ix(r+2*a,f+2*b)]
R=[range(2),range(2,4),range(4)];CR=[15<<28,15,0]
JP=[[(S[i*4+q],l) for q in R[c] if (l:=J[i*4+q])>=0] for i in range(32) for c in(0,1,2)]
PM=[ord(c)-48 for c in "/848000/155247736::7;>>:?@@@000/"]
PK=[ord(c)-48 for c in "*03-063-06936<9339<63960-360-30*"]
PV=PM+PK+[-x for x in PM[::-1]+PK[::-1]]
MA=10**5;ND=[0];LM=[0];T=[0]*2**18
KL=[(0,0)]*96
class A(Exception):pass
def jp(sq,st,kg,s,oc,th,tk,cr,ms):
 a=False
 for m,l in JP[sq*3+(2 if kg else s)]:
  if oc>>l&1 or not th>>m&1:continue
  a=True;t=tk|1<<m
  if not kg and cr>>l&1:ms.append(st|l<<5|1024|t<<11)
  else:jp(l,st,kg,s,oc&~(1<<m),th&~(1<<m),t,cr,ms)
 if not a and tk:ms.append(st|sq<<5|tk<<11)
def gn(b,w,k,s,d=1):
 us,th=(w,b) if s else (b,w);oc=b|w;cr=CR[s];ms=[];x=us
 while x:q=(x&-x).bit_length()-1;x&=x-1;jp(q,q,(k>>q)&1,s,oc&~(1<<q),th,0,cr,ms)
 if ms:return ms
 x=us;c=0
 while x:
  q=(x&-x).bit_length()-1;x&=x-1;kg=(k>>q)&1
  for z in R[2 if kg else s]:
   t=S[q*4+z]
   if t>=0 and not oc>>t&1:
    c+=1
    if d>0:ms.append(q|t<<5|1024*(cr>>t&1>kg))
 return ms if d>0 else c
def ev(b,w,k,s):
 p=0;x=b|w
 while x:q=(x&-x).bit_length()-1;x&=x-1;p+=PV[q|(k>>q&1)<<5|(w>>q&1)<<6]
 m=100*(b.bit_count()-w.bit_count())+180*((b&k).bit_count()-(w&k).bit_count())
 v=m+p+m*(24-(b|w).bit_count())//96
 return -v if s else v
def mk(B,W,K,s,m):
 f=m&31;t=(m>>5)&31;cp=m>>11;v=1<<f|1<<t
 if s:W^=v;B&=~cp
 else:B^=v;W&=~cp
 K=K&~cp^v if K>>f&1 else K&~cp|((m>>10&1)<<t)
 return B,W,K,cp
def ab(B,W,K,s,q,d,a,be,p,g):
 ND[0]+=1
 if ND[0]>=LM[0]>0:raise A
 if q>=40:return 0
 key=B|W<<32|K<<64|(s|q<<1)<<96;i=(key^key>>23^key>>46^key>>69^key>>92)&262143
 e=T[i];tt=e[4] if e and e[0]==key else -1
 if tt>=0 and e[2]>=d:
  x=e[1];sc=x-p*(x>99872)+p*(x<-99872)
  if e[3]==1 or e[3]==2 and sc>=be or e[3]==3 and sc<=a:return sc
 ms=gn(B,W,K,s,d)
 if not ms:return -MA+p
 if g>=400:return 0
 if type(ms)==int:return ev(B,W,K,s)+3*ms
 ms.sort(key=lambda m:(m==tt,(c:=m>>11).bit_count()+16*(c&K).bit_count()+2*(m>>10&1)+(5*(m>>10&1)+4*(m in KL[p]))*(not c)),reverse=1)
 a0=a;best=-MA-1
 for m in ms:
  B2,W2,K2,cp=mk(B,W,K,s,m);q2=0 if cp else q+1
  if best<-MA:sc=-ab(B2,W2,K2,1-s,q2,d-1,-be,-a,p+1,g+1)
  else:
   sc=-ab(B2,W2,K2,1-s,q2,d-1,-a-1,-a,p+1,g+1)
   if a<sc<be:sc=-ab(B2,W2,K2,1-s,q2,d-1,-be,-a,p+1,g+1)
  if sc>best:best=sc;bm=m
  if sc>a:a=sc
  if a>=be:
   if not cp and not m>>10&1:
    if KL[p][0]!=m:KL[p]=(m,KL[p][0])
   break
 sv=best+p*(best>99872)-p*(best<-99872)
 T[i]=(key,sv,d,2 if best>=be else 3 if best<=a0 else 1,bm)
 return best
def ps(mv,B,W,K,s):
 sq=[(r:=int(mv[i+1])-1)*4+((ord(mv[i])-97)-(r&1))//2 for i in range(0,len(mv),2)]
 f=sq[0];t=sq[-1];cp=0
 for a,b in zip(sq,sq[1:]):
  if abs(b//4-a//4)==2:cp|=1<<((a+b)//2+(a//4&1))
 cr=1024*(CR[s]>>t&1>K>>f&1)
 return f|t<<5|cr|cp<<11
def rt(B,W,K,s,q,g,legal):
 mp={ps(mv,B,W,K,s):mv for mv in legal};ms=list(mp)
 n=(B|W).bit_count();bd=27200 if n<12 else 13200 if n<18 else 6600;ND[0]=0;order=ms[:]
 for d in range(1,64):
  LM[0]=bd*(d>1)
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
