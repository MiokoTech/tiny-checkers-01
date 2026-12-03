import json,os,urllib.request
MATE=100000;NB=16000
STEP=[-1]*128;JUMP=[-1]*128;NM=['']*32;PM=[0]*32;PK=[0]*32
ADV=(0,0,2,4,7,11,16,0);DR=((1,-1),(1,1),(-1,-1),(-1,1))
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);NM[q]='abcdefgh'[f]+str(r+1)
 for d in range(4):
  a=r+DR[d][0];b=f+DR[d][1]
  if 0<=a<8 and 0<=b<8:
   STEP[q*4+d]=a*4+(b>>1);a+=DR[d][0];b+=DR[d][1]
   if 0<=a<8 and 0<=b<8:JUMP[q*4+d]=a*4+(b>>1)
 PM[q]=ADV[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f==0 or f==7)+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0)
 PK[q]=3*(min(f,7-f)+min(r,7-r))-6
class Ab(Exception):pass
TT={};NOD=0;LIM=0;HS=[0]*2048
def jumps(st,sq,kg,f0,f1,oc,th,tk,ph,mv,s):
 an=False
 for d in range(f0,f1+1):
  ln=JUMP[sq*4+d]
  if ln<0 or oc>>ln&1:continue
  md=STEP[sq*4+d]
  if not th>>md&1:continue
  an=True;nt=tk|1<<md;np=ph+(ln,)
  if not kg and (ln>=28 if s==0 else ln<4):mv.append((st|ln<<5|1024,nt,np))
  else:jumps(st,ln,kg,f0,f1,oc&~(1<<md),th&~(1<<md),nt,np,mv,s)
 if not an and tk:mv.append((st|sq<<5,tk,ph))
def gen(B,W,K,s):
 us=(B,W)[s];th=(W,B)[s];oc=B|W;mv=[];qm=[]
 m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;kg=K>>q&1
  f0=0 if kg or s==0 else 2;f1=3 if kg or s==1 else 1
  jumps(q,q,kg,f0,f1,oc^l,th,0,(q,),mv,s)
  for d in range(f0,f1+1):
   t=STEP[q*4+d]
   if t>=0 and not oc>>t&1:
    cr=1024 if not kg and (t>=28 if s==0 else t<4) else 0
    qm.append((q|t<<5|cr,0,(q,t)))
 return (mv,1) if mv else (qm,0)
def domv(B,W,K,s,mv):
 p,c,_=mv;f=p&31;t=p>>5&31;bf=1<<f;bt=1<<t
 if s==0:B=(B^bf)|bt;W&=~c
 else:W=(W^bf)|bt;B&=~c
 K&=~c
 if K>>f&1:K=(K^bf)|bt
 elif p&1024:K|=bt
 return B,W,K,s^1
def evl(B,W,K,s):
 mt=0;ps=0
 for m,sg in ((B,1),(W,-1)):
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l;qq=q if sg>0 else 31-q
   if K>>q&1:mt+=sg*130;ps+=sg*PK[qq]
   else:mt+=sg*100;ps+=sg*PM[qq]
 sc=mt+ps+int(mt*(24-(B|W).bit_count())/96)
 return sc if s==0 else -sc
def neg(B,W,K,s,qu,dp,al,be,pl):
 global NOD
 NOD+=1
 if LIM and NOD>=LIM:raise Ab
 if qu>=40:return 0
 mv,cap=gen(B,W,K,s)
 if not mv:return -MATE+pl
 if dp<=0 and not cap:return evl(B,W,K,s)
 key=(B,W,K,s,qu);e=TT.get(key);tm=-1;tc=0
 if e:
  tm=e[3];tc=e[4]
  if e[0]>=dp:
   sc=e[1]-pl*(e[1]>MATE-200)+pl*(e[1]<-MATE+200)
   if e[2]==0 or e[2]==1 and sc>=be or e[2]==2 and sc<=al:return sc
 mv.sort(key=lambda x:(x[0]==tm and x[1]==tc,x[1]>0,x[1].bit_count(),x[0]&1024>0,HS[s*1024+(x[0]&1023)]),reverse=True)
 a0=al;a=al;best=-MATE-1;bm=mv[0]
 for x in mv:
  B2,W2,K2,s2=domv(B,W,K,s,x)
  q2=0 if x[1] else qu+1
  v=-neg(B2,W2,K2,s2,q2,dp-1,-be,-a,pl+1)
  if v>best:best=v;bm=x
  if v>a:a=v
  if a>=be:
   if not x[1] and not x[0]&1024:HS[s*1024+(x[0]&1023)]+=dp*dp+1
   break
 fl=2*(best<=a0)+(best>=be)
 TT[key]=(dp,best+pl*(best>MATE-200)-pl*(best<-MATE+200),fl,bm[0],bm[1])
 return best
def root(B,W,K,s,qu,rm):
 global NOD,LIM,TT
 TT={};HS[:]=[0]*2048;NOD=0;best=rm[0];d=1
 while d<=48:
  LIM=0 if d==1 else NB
  try:
   al=-MATE-1;bv=-MATE-1;nb=best
   for x in rm:
    B2,W2,K2,s2=domv(B,W,K,s,x)
    q2=0 if x[1] else qu+1
    v=-neg(B2,W2,K2,s2,q2,d-1,-MATE-1,-al,1)
    if v>bv:bv=v;nb=x
    if v>al:al=v
   best=nb
   if bv>=MATE-100:break
   d+=1
  except Ab:
   break
 return best
def choose(g):
 a=g['position'].split();s=0 if a[1]=='b' else 1;qu=int(a[2]);B=W=K=0
 for i,ch in enumerate(a[0]):
  if ch!='.':
   v=1<<i
   if ch in'bB':B|=v
   else:W|=v
   if ch.isupper():K|=v
 mv,cap=gen(B,W,K,s)
 if not mv:return g['legal_moves'][0]
 bm=mv[0] if len(mv)==1 else root(B,W,K,s,qu,mv)
 return ''.join(NM[q] for q in bm[2])
ENV=os.environ['MAKEFUN_ENV_URL']
def post(path,body):
 req=urllib.request.Request(ENV+path,data=json.dumps(body).encode(),headers={'Content-Type':'application/json'})
 for _ in range(2):
  try:
   with urllib.request.urlopen(req,timeout=15) as r:return json.load(r)
  except Exception:
   if _==1:raise
while True:
 g=post('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  try:
   mv=choose(g)
   g=post('/move',{'game':g['game'],'move':mv})
  except Exception:
   g=post('/move',{'game':g['game'],'move':max(g['legal_moves'],key=len)})
