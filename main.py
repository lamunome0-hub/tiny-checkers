import json as j,os,sys,urllib.request as r
U=os.getenv("MAKEFUN_ENV_URL")
A=0x101010101010101;H=A<<7;D=0xAA55AA55AA55AA55;c=60*A;J=255<<56
y=(2,2,5,10,18,30,50,0);T={};K={};N=[0];I=1e9;X=1e6;AB=Exception;Hs={}
def S(a,b):return a<<b if b>0 else a>>-b
def P(p,b):
 q=r.Request(U+p,data=j.dumps(b).encode())
 try:
  with r.urlopen(q)as z:return j.load(z),0
 except Exception:return 0,0
def W(s):
 q=[0]*4
 for i,ch in enumerate(s[:32]):
  z="bBwW".find(ch)
  if z>=0:q[z]|=1<<(i*2+(i//4)%2)
 return*q,0 if s[33]=="b" else 1,int(s[35:])
def V(bm,bk,wm,wk,t):
 s=(bm.bit_count()-wm.bit_count())*100+(bk.bit_count()-wk.bit_count())*300
 for i in range(7):s+=(bm>>i*8&255).bit_count()*y[i]-(wm>>i*8&255).bit_count()*y[7-i]
 s+=((bm&c).bit_count()-(wm&c).bit_count())*4+((bk&c).bit_count()-(wk&c).bit_count())*8
 if(bm|bk|wm|wk).bit_count()<=10:s+=s//5
 return s if t==0 else -s
def Y(B,t,m):
 p,v,r,w=m;f=p[0];o=p[-1];b=list(B);k=bool(f&B[2*t+1])
 b[2*t+k]^=f;b[2*t+(1 if r else k)]|=o;b[2-2*t]&=~v;b[3-2*t]&=~v;return tuple(b)
def Z(b):
 i=b.bit_length()-1;return chr(97+i%8)+str(i//8+1)
def C(B,t,s,k,p,v,w,o):
 e=B[2-2*t]|B[3-2*t];z=~(B[0]|B[1]|B[2]|B[3])&D;f=0
 for d in(7,9,-7,-9)if k else(7,9)if t==0 else(-7,-9):
  if s&(A*3 if d in(7,-9)else 3*(H//2)):continue
  m=S(s,d)
  if m&e:
   l=S(m,d)
   if l&z:
    q=300 if m&(B[1]|B[3]) else 100
    if not k and l&(J if t==0 else 255):o.append((p+(l,),v|m,1,w+q));f=1
    else:C(Y(B,t,((s,l),m,0,0)),t,l,k,p+(l,),v|m,w+q,o);f=1
 if not f and v:o.append((p,v,0,w))
def E(B,t):
 o=[];p=B[2*t]|B[2*t+1];k=B[2*t+1]
 while p:
  s=p&-p;p^=s;C(B,t,s,s&k,(s,),0,0,o)
 return o
def L(B,t):
 m=B[2*t];k=B[2*t+1];z=~(B[0]|B[1]|B[2]|B[3])&D;f=(7,9)if t==0 else(-7,-9);v=J if t==0 else 255;o=[]
 for p,q,u in((m,f,v),(k,(7,9,-7,-9),0)):
  for w in q:
   d=S(p&~(A if w in(7,-9)else H),w)&z
   while d:
    l=d&-d;d^=l;o.append(((S(l,-w),l),0,l&u,0))
 return o
def G(B,t):m=E(B,t);return(m,1)if m else(L(B,t),0)
def O(m,u,p):
 k=K.get(p,(0,0))
 m.sort(key=lambda x:-(x[3]+(10000+len(x[0])if x[1]else 5000 if x[2]else 0)+(1000000 if x==u else 8000 if x==k[0]or x==k[1]else 0)+Hs.get(x[0],0)))
def Q(B,t,a,b,n,p):
 N[0]+=1
 if N[0]>48000:raise AB
 if n>=40:return 0
 s=V(*B,t)
 if s>=b:return b
 if s>a:a=s
 m=E(B,t)
 if not m:return -X+p if not L(B,t)else a
 m.sort(key=lambda x:-x[3])
 for x in m:
  v=-Q(Y(B,t,x),1-t,-b,-a,0,p+1)
  if v>a:a=v
  if a>=b:return b
 return a
def R(B,t,d,a,b,n,p):
 N[0]+=1
 if N[0]>48000:raise AB
 y=B+(t,);e=T.get(y);u=e[3]if e else None
 if e and e[0]>=d and(e[2]==0 or e[1]>=b if e[2]==1 else e[2]==2 and e[1]<=a):return e[1]
 if d<=0:return Q(B,t,a,b,n,p)
 if n>=40:return 0
 m,v=G(B,t)
 if not m:return -X+p
 O(m,u,p);z=a;w=-I;h=None;f=2
 for j,x in enumerate(m):
  nb=Y(B,t,x);nc=0 if x[1] else n+1
  if j>2 and d>2 and not x[1]:
   s=-R(nb,1-t,d-2,-a-1,-a,nc,p+1)
   if s>a:s=-R(nb,1-t,d-1,-b,-a,nc,p+1)
  else:s=-R(nb,1-t,d-1,-b,-a,nc,p+1)
  if s>w:w=s;h=x
  if w>a:a=w
  if a>=b:
   if not v:
    q=K.setdefault(p,[0,0])
    if x!=q[0]:q[1]=q[0];q[0]=x
    Hs[x[0]]=Hs.get(x[0],0)+d*d
   f=1;break
 else:f=0 if w>z else 2
 if len(T)>200000:T.clear()
 T[y]=(d,w,f,h);return w
def Rt(B,t,d,n):
 m,v=G(B,t);e=T.get(B+(t,));O(m,e[3]if e else None,0);w=-I;h=None;a=-I
 for x in m:
  s=-R(Y(B,t,x),1-t,d-1,-I,-a,0 if x[1] else n+1,1)
  if s>w:w=s;h=x
  if w>a:a=w
 return w,h
def Ch(B,t,n,p,g):
 u=6500
 if(B[0]|B[1]|B[2]|B[3]).bit_count()<=8:u*=2
 if p>=150 or g>=16:u//=2
 h=None;d=0
 while d<40:
  d+=1;N[0]=0
  try:v,m=Rt(B,t,d,n)
  except AB:break
  h=m
  if N[0]>u:break
  if v>X-1000:break
 return h
def M():
 while 1:
  g=P("/game",{})[0]or sys.exit()
  if g["status"]=="done":break
  while g["status"]=="your_move":
   B=W(g["position"]);m=None;l=g["legal_moves"]
   if len(l)>1:m=Ch(B[:4],B[4],B[5],g["plies"],g["game"])
   s="".join(map(Z,m[0]))if m else l[0]
   if s not in l:s=l[0]
   g=P("/move",{"game":g["game"],"move":s})[0]or P("/move",{"game":g["game"],"move":l[0]})[0]or sys.exit()
M()
