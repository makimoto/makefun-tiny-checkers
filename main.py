import json,os,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
post=lambda p,b:json.load(R.urlopen(R.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})))
ST=[];JU=[]
for s in range(32):
 r=s>>2;f=((s&3)<<1)|(r&1)
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r1,f1=r+dr,f+df;r2,f2=r+2*dr,f+2*df
  ST.append(r1*4+(f1>>1) if 0<=r1<8 and 0<=f1<8 else -1)
  JU.append(r2*4+(f2>>1) if 0<=r2<8 and 0<=f2<8 else -1)
SQ=[chr(97+(((s&3)<<1)|((s>>2)&1)))+str((s>>2)+1) for s in range(32)]
PM=[-2,9,5,9,0,0,0,-2,1,7,7,3,6,10,10,4,8,14,14,10,15,19,19,13,26,28,28,28,0,0,0,-2]
PK=[-8,0,4,-4,0,8,4,-4,0,8,12,4,8,16,12,4,4,12,16,8,4,12,8,0,-4,4,8,0,-4,4,0,-8]
KV=185;I=99999999
def ev(b,w,k,side):
 s=0
 for gn,m0 in(1,b),(-1,w):
  m=m0
  while m:
   l=m&-m;i=l.bit_length()-1;m^=l;j=i if gn>0 else 31-i
   s+=gn*((KV+PK[j]) if k&l else (100+PM[j]))
 s+=s*(24-(b|w).bit_count())//128
 return s if side==0 else -s
def caps(b,w,k,side):
 them=w if side==0 else b;out=[];rng=(0,1) if side==0 else (2,3);m=b if side==0 else w
 while m:
  l=m&-m;s0=l.bit_length()-1;m^=l;stack=[(b,w,k,s0,bool(k&l),(s0,),0)]
  while stack:
   cb,cw,ck,pos,ik,path,nc=stack.pop();co=cb|cw;any=0
   for d in((0,1,2,3) if ik else rng):
    mid=ST[pos*4+d];land=JU[pos*4+d]
    if land<0 or not(co>>mid&1 and them>>mid&1) or co>>land&1:continue
    any=1;mb=1<<mid;pb=1<<pos;lb=1<<land;nb,nw,nk=cb,cw,ck
    if side==0:nb=cb^pb|lb;nw=cw&~mb
    else:nw=cw^pb|lb;nb=cb&~mb
    nk=ck&~mb&~pb;cr=not ik and(land>=28 if side==0 else land<4)
    if ik:nk|=lb
    if cr:nk|=lb;out.append((nb,nw,nk,path+(land,),nc+1,1))
    else:stack.append((nb,nw,nk,land,ik,path+(land,),nc+1))
   if not any and nc:out.append((cb,cw,ck,path,nc,0))
 return out
def gen(b,w,k,side):
 c=caps(b,w,k,side)
 if c:return c,True
 occ=b|w;out=[];rng=(0,1) if side==0 else (2,3);m=b if side==0 else w
 while m:
  l=m&-m;s0=l.bit_length()-1;m^=l;king=bool(k&l)
  for d in((0,1,2,3) if king else rng):
   t=ST[s0*4+d]
   if t<0 or occ>>t&1:continue
   tb=1<<t;nb,nw,nk=b,w,k
   if side==0:nb=b^l|tb
   else:nw=w^l|tb
   nk=k&~l
   if king:nk|=tb
   elif(t>=28 if side==0 else t<4):nk|=tb
   out.append((nb,nw,nk,(s0,t),0,0))
 return out,False
TT={};ND=[0];LIM=[6000]
class Abort(Exception):pass
def search(b,w,k,side,depth,alpha,beta,quiet):
 ND[0]+=1
 if ND[0]>LIM[0]:raise Abort
 if quiet>=40:return 0
 mv,iscap=gen(b,w,k,side)
 if not mv:return -100000
 if depth<=0 and not iscap:return ev(b,w,k,side)
 key=(b,w,k,side,quiet);ent=TT.get(key);tt=None
 if ent:
  tt=ent[3]
  if ent[0]>=depth:
   sc,fl=ent[1],ent[2]
   if fl==0:return sc
   if fl==1:alpha=max(alpha,sc)
   else:beta=min(beta,sc)
   if alpha>=beta:return sc
 mv.sort(key=lambda m:(0 if m[3]==tt else 1,-m[4],-m[5]))
 a0=alpha;best=-I;bm=None
 for m in mv:
  sc=-search(m[0],m[1],m[2],side^1,depth-1,-beta,-alpha,0 if iscap else quiet+1)
  if sc>best:best=sc;bm=m[3]
  if sc>alpha:alpha=sc
  if alpha>=beta:break
 TT[key]=(depth,best,2 if best<=a0 else 1 if best>=beta else 0,bm)
 return best
def choose(pos):
 f=pos.split();side=0 if f[1]=="b" else 1;quiet=int(f[2]);b=w=k=0
 for i,ch in enumerate(f[0]):
  if ch==".":continue
  bit=1<<i
  if ch in"bB":b|=bit
  else:w|=bit
  if ch.isupper():k|=bit
 mv,iscap=gen(b,w,k,side)
 if len(mv)==1:return "".join(SQ[x] for x in mv[0][3])
 pc=(b|w).bit_count()
 LIM[0]=1200 if pc>=20 else 1800 if pc>=16 else 3000 if pc>=12 else 5000 if pc>=8 else 9000
 if len(TT)>150000:TT.clear()
 best=mv[0]
 try:
  for d in range(1,40):
   ND[0]=0;scored=[];alpha=-I
   for m in mv:
    sc=-search(m[0],m[1],m[2],side^1,d-1,-I,-alpha,0 if iscap else quiet+1)
    if sc>alpha and alpha>-I:sc=-search(m[0],m[1],m[2],side^1,d-1,-I,I,0 if iscap else quiet+1)
    scored.append((sc,m))
    if sc>alpha:alpha=sc
   scored.sort(key=lambda x:-x[0]);mv=[m for _,m in scored];best=mv[0]
   if scored[0][0]>99900:break
 except Abort:pass
 return "".join(SQ[x] for x in best[3])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":choose(g["position"])})
