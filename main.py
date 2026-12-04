import json,os,urllib.request as u
post=lambda p,b:json.load(u.urlopen(u.Request(os.getenv("MAKEFUN_ENV_URL")+p,data=json.dumps(b).encode())))
ix=lambda r,f:r*4+(f-r%2)//2 if 0<=r<8>f>=0 else-1
S=[];J=[]
for i in range(32):
 r=i//4;f=i%4*2+r%2
 for a,b in(1,1),(1,-1),(-1,1),(-1,-1):
  S+=ix(r+a,f+b),;J+=ix(r+2*a,f+2*b),
JP=[[p for p in zip(S[i*4:i*4+4],J[i*4:i*4+4])if p[1]+1]for i in range(32)]
Z=[c-77 for c in b"=L[SCGJAGEN>GJ?KSUSDOsWg`z~kW`[RTKRR[MSPwNNK>OAZF4aJ8pD`E_7^AEXV"]
PV=Z+[-x for x in Z[31::-1]+Z[63:31:-1]]
MA=10**5;ND,LM=[0],[0];T=[0]*2**19
KL=[(0,0)]*96;E1,E2=252645135,235802126;bc=int.bit_count
class A(Exception):pass
def jp(sq,st,c,oc,th,tk,ms):
 a=0
 for m,l in JP[sq]:
  if oc>>l&1 or~th>>m&1 or(m>sq)==c:continue
  a=1;t=tk|1<<m
  if c<2 and l>>2==7-7*c:ms.append(st|l<<5|1024|t<<11)
  else:jp(l,st,c,oc&~(1<<m),th&~(1<<m),t,ms)
 if not a and tk:ms.append(st|sq<<5|tk<<11)
def gn(b,w,k,s,d=1):
 us,th=(b,w)[::1-2*s];em=~(b|w)&4294967295;ms=[];A=(us,us&k)[s];B=us+(us&k)-A
 t0=(A&E1)<<4|(A>>3&E2)<<8;t1=(A&E2)<<3|(A&E1<<4)<<4;t2=(B&E1)>>4|B>>3&E2;t3=(B&E2)>>5|B>>4&E1
 if(t0|t1|t2|t3)&th:
  x=us
  while x:q=(x&-x).bit_length()-1;x&=x-1;jp(q,q,(k>>q&1)*2 or s,(b|w)^1<<q,th,0,ms)
  if ms:return ms
 if d<1:return bc(t0&em)+bc(t1&em)+bc(t2&em)+bc(t3&em)
 for tt,z in(t0&em,0),(t1&em,1),(t2&em,2),(t3&em,3):
  while tt:t=(tt&-tt).bit_length()-1;tt&=tt-1;q=t-(4,3,-4,-5)[z]-(~t>>2&1);ms.append(q|t<<5|1024*((t>>2==7-7*s)>k>>q&1))
 return ms
def ev(b,w,k,s,p):
 md=bc(b&~k)-bc(w&~k);kd=bc(b)-bc(w)-md
 return(78*md+272*kd+p+(64*md-91*kd)*(24-bc(b|w))//24)*(1-2*s)
def mk(B,W,K,s,m):
 f=m&31;t=m>>5&31;cp=m>>11;v=1<<f|1<<t;kg=K>>f&1
 dl=PV[t|kg<<5|m>>5&32|s<<6]-PV[f|kg<<5|s<<6]
 x=cp
 while x:q=(x&-x).bit_length()-1;x&=x-1;dl-=PV[q|K>>q<<5&32|64-64*s]
 B,W=(B&~cp,W^v)if s else(B^v,W&~cp)
 K&=~cp;K^=v if kg else(m>>10&1)<<t
 return B,W,K,cp,dl
def ab(B,W,K,s,q,d,a,be,p,g,pv):
 ND[0]+=1
 if ND[0]>=LM[0]>0:raise A
 if q>=40 or g>=400:return 0
 key=B|W<<32|K<<64|s<<96|q<<97;i=(key^key>>23^key>>46^key>>69^key>>92)&524287
 e=T[i];tt=e[4]if e and e[0]==key else-1
 if tt>=0 and e[2]>=d:
  x=e[1];sc=x-p*((x>99872)-(x<-99872))
  if e[3]==1 or e[3]==2 and sc>=be or e[3]==3 and sc<=a:return sc
 ms=gn(B,W,K,s,d)
 if not ms:return-MA+p
 if type(ms)==int:return ev(B,W,K,s,pv)+3*ms
 ms.sort(key=lambda m:(m==tt,bc(c:=m>>11)+16*bc(c&K)+((m>>10&1)*7+4*(m in KL[p]))*(c<1)),reverse=1)
 a0=a;best=-MA-1
 for m in ms:
  B2,W2,K2,cp,dl=mk(B,W,K,s,m);q2=0 if cp else q+1
  sc=-ab(B2,W2,K2,1-s,q2,d-1,-be if best<-MA else-a-1,-a,p+1,g+1,pv+dl)
  if best>=-MA and a<sc<be:sc=-ab(B2,W2,K2,1-s,q2,d-1,-be,-a,p+1,g+1,pv+dl)
  if sc>best:best=sc;bm=m
  if sc>a:a=sc
  if a>=be:
   if cp==0==m>>10&1:
    if KL[p][0]!=m:KL[p]=(m,KL[p][0])
   break
 sv=best+p*((best>99872)-(best<-99872))
 T[i]=(key,sv,d,2 if best>=be else 3 if best<=a0 else 1,bm)
 return best
def ps(mv,B,W,K,s):
 sq=[(r:=int(d)-1)*4+(ord(c)-97-r%2)//2 for c,d in zip(mv[::2],mv[1::2])]
 f,*_,t=sq;cp=0
 for a,b in zip(sq,sq[1:]):
  if abs(b-a)>5:cp|=1<<((a+b)//2+(a>>2&1))
 return f|t<<5|1024*((t>>2==7-7*s)>K>>f&1)|cp<<11
def rt(B,W,K,s,q,g,legal):
 ms=list(mp:={ps(mv,B,W,K,s):mv for mv in legal})
 n=bc(B|W);bd=6500<<((n<18)+(n<12));ND[0]=0;order=ms
 pv=sum(PV[q|K>>q<<5&32|W>>q<<6&64]for q in range(32)if(B|W)>>q&1)
 for d in range(1,64):
  LM[0]=bd*(d>1)
  try:
   a=-MA-1;sc=[]
   for m in order:
    B2,W2,K2,cp,dl=mk(B,W,K,s,m)
    v=-ab(B2,W2,K2,1-s,0 if cp else q+1,d-1,-MA-1,-min(a,99872),1,g+1,pv+dl);sc.append((v,m))
    if v>a:a=v
   sc.sort(key=lambda x:-x[0]);order=[m for _,m in sc]
   if a>=MA-128:break
  except A:break
 return [(m,mp[m]) for m in order]
def pa(po):
 x,y,z=po.split();B=W=K=0
 for i,ch in enumerate(x):
  v='bBwW'.find(ch)
  if v+1:B|=(v<2)<<i;W|=(v>1)<<i;K|=v%2<<i
 return B,W,K,y=='w',int(z)
while (g:=post("/game",{}))["status"]!="done":
 while g["status"]=="your_move":
  B,W,K,s,q=pa(g["position"]);ms=rt(B,W,K,s,q,g["plies"],g["legal_moves"])
  for m,st in ms:
   try:g=post("/move",{"game":g["game"],"move":st});break
   except:pass
  else:g=post("/resign",{"game":g["game"]})
