import os,json,urllib.request as U,urllib.error as E
D=[(-1,-1),(-1,1),(1,-1),(1,1)];MD=((2,3),(0,1))
def sq(r,c):return r*4+c//2 if 0<=r<8 and 0<=c<8 and(r+c)%2 else -1
NB=[];JP=[];NM=[];MP=[];KP=[]
for s in range(32):
 r=s//4;k=s%4;c=2*k+1 if r%2==0 else 2*k
 NB.append([sq(r+a,c+b)for a,b in D]);JP.append([sq(r+2*a,c+2*b)for a,b in D])
 NM.append(chr(97+c)+str(8-r))
 MP.append(r*6+(c in(3,4))*4+(r==0)*3-(c in(0,7))*2)
 KP.append((2<=r<=5 and 2<=c<=5)*6-(c in(0,7)or r in(0,7))*3)
PV=[[0]*32,[100+x for x in MP],[300+x for x in KP],[-100-x for x in MP[::-1]],[-300-x for x in KP[::-1]]]
V=[0,100,300,100,300];PR=(range(28,32),range(4))
def caps(b,s,sd):
 p=b[s];ds=MD[sd]if p in(1,3)else(0,1,2,3);o=[]
 def f(bd,cu,pa,cp):
  ex=0
  for d in ds:
   m=NB[cu][d];l=JP[cu][d]
   if m<0 or l<0:continue
   mp=bd[m]
   if mp and(mp<3)!=(sd==0)and not bd[l]:
    ex=1;nb=bd[:];nb[cu]=0;nb[m]=0;nb[l]=p
    if p in(1,3)and l in PR[sd]:o.append((pa+(l,),cp+(m,)))
    else:f(nb,l,pa+(l,),cp+(m,))
  if not ex and cp:o.append((pa,cp))
 f(b,s,(s,),());return o
def gen(b,sd):
 cs=[];q=[]
 for s,p in enumerate(b):
  if not p or(p<3)!=(sd==0):continue
  c=caps(b,s,sd)
  if c:cs+=c;continue
  for d in(MD[sd]if p in(1,3)else(0,1,2,3)):
   t=NB[s][d]
   if t>=0 and not b[t]:q.append(((s,t),()))
 return cs or q
def app(b,mv,sd):
 pa,cp=mv;nb=b[:];p=nb[pa[0]];nb[pa[0]]=0
 for m in cp:nb[m]=0
 if p in(1,3)and pa[-1]in PR[sd]:p=2 if sd==0 else 4
 nb[pa[-1]]=p;return nb
def ev(b,sd):
 s=sum(PV[p][i]for i,p in enumerate(b))
 return s if sd==0 else -s
MT=100000;N=0;TT={};BM=None
def sc(b,sd,dp,a,be,pl):
 global N,BM;N+=1
 if N>BG:return ev(b,sd)
 ms=gen(b,sd)
 if not ms:return -MT+pl
 if dp<=0 and not ms[0][1]:return ev(b,sd)
 tm=None;ky=(bytes(b),sd)
 if dp>0:
  e=TT.get(ky)
  if e:
   if e[0]>=dp:return e[1]
   tm=e[2]
 ms=sorted(ms,key=lambda mv:(mv==tm)*10**9+(100000+sum(V[b[m]]for m in mv[1])*10 if mv[1]else 0),reverse=1)
 bst=-MT-1;bm=ms[0]
 for mv in ms:
  v=-sc(app(b,mv,sd),1-sd,dp-1,-be,-a,pl+1)
  if v>bst:
   bst=v;bm=mv
   if pl==0:BM=mv
  if bst>a:a=bst
  if a>=be:break
 if dp>0:TT[ky]=(dp,bst,bm)
 return bst
def best(b,sd,bg=8000):
 global N,TT,BG,BM
 BG=bg;N=0;TT={}
 ms=gen(b,sd)
 if not ms:return None
 if len(ms)==1:return ms[0]
 BM=bst=ms[0];dp=1
 while N<=BG:
  sc(b,sd,dp,-MT-1,MT+1,0)
  if N<=BG or dp==1:bst=BM
  dp+=1
 return bst
def ms(mv):return"".join(NM[s]for s in mv[0])
URL=os.environ.get("MAKEFUN_ENV_URL","").rstrip("/")
LT={".":0,"w":1,"W":2,"b":3,"B":4}
def post(p,d):
 r=U.Request(URL+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"})
 try:
  with U.urlopen(r,timeout=30)as f:return json.loads(f.read())
 except E.HTTPError as e:return{"_e":e.code}
def parse(t):
 q=t.split();b=[0]*32
 for i,ch in enumerate(q[0]):
  if ch!=".":b[sq(7-i//4,(i%4)*2+(i//4)%2)]=LT[ch]
 return b,0 if q[1]=="w"else 1
def main():
 if not URL:return
 while 1:
  g=post("/game",{})
  if g.get("status")=="done":return
  tr=set()
  while g.get("status")=="your_move":
   b,sd=parse(g["position"]);lg=[s for s in g["legal_moves"]if s not in tr]or g["legal_moves"]
   mv=best(b,sd);s=ms(mv)if mv else lg[0]
   if s not in lg:s=lg[0]
   r=post("/move",{"game":g["game"],"move":s})
   if"_e"in r:
    tr.add(s);g=post("/game",{})
    if g.get("status")=="done":return
   else:tr=set();g=r
if __name__=="__main__":main()
