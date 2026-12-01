import json,os,base64,urllib.request as u
F="acegbdfh"
A=0x1010101;E=15*A;O=E<<4;H=A<<7;G=2**32-1
T=base64.b64decode("AgQFAgYJCQYMDxAMFBgYFB4iJB4qMDAqQEhKQFBQUFDEyMjEyM7OyMrQ0MrM0tTMzNTUzMrQ0MrIzs7IxMjIxA==")
MP=T[:32];KP=T[32:]
CR=(15<<28,15)
sl=lambda b:((b&~A&E)<<3|(b&O)<<4)&G
sr=lambda b:((b&E)<<4|(b&~H&O)<<5)&G
Sl=lambda b:((b&~A&E)>>5|(b&O)>>4)&G
Sr=lambda b:((b&E)>>4|(b&~H&O)>>3)&G
UF=((sl,sr),(Sl,Sr))
KF=(UF[0]+UF[1],UF[1]+UF[0])
JM=(((sl,7),(sr,9)),((Sl,-9),(Sr,-7)))
JK=(JM[0]+JM[1],JM[1]+JM[0])
IV=(((sl,Sr),(sr,Sl)),((Sl,sr),(Sr,sl)))
L=int.bit_length
def ps(b,t):
 v=0
 while b:
  y=b&-b;v+=t[L(y)-1]+100;b^=y
 return v
def ev(a,b,c,d,s,q):
 v=ps(a,MP)+ps(b,KP)-ps(c,MP[::-1])-ps(d,KP[::-1])
 return(v-2*q*((v>0)-(v<0)))*(1-2*s)
def hz(a,b,c,d,s):
 e=c|d;f=~(a|b|e)&G
 w=((a,UF[s]),(b,KF[s]))
 for x,t in w:
  for g in t:
   if g(g(x)&e)&f:return 2
 for x,t in w:
  for g in t:
   if g(x)&f:return 1
 return 0
def jp(a,b,c,d,s,q,t,n,v,k):
 o=[];e=c|d;f=~(a|b|e)&G
 for g in (KF[s] if k else UF[s]):
  m=g(q)&e
  while m:
   x=m&-m;m^=x;l=g(x)&f
   while l:
    y=l&-l;l^=y;z=L(y)-1;nc=c-(x&c);nd=d-(x&d);v2=v+(300 if x&d else 100);cr=y&CR[s]
    na=a if k else a&~q|y^cr;nb=b&~q|y if k else b|cr
    w=1000*(n+1)+v2
    if cr*(1-k):o.append((w+100,na,nb,nc,nd,t+(z,),n+1))
    else:
     r=jp(na,nb,nc,nd,s,y,t+(z,),n+1,v2,k)
     o+=r if r else [(w,na,nb,nc,nd,t+(z,),n+1)]
 return o
def gen(a,b,c,d,s):
 if s:a,b,c,d=c,d,a,b
 o=[];e=c|d;f=~(a|b|e)&G
 if hz(a,b,c,d,s)>1:
  D=[0,0]
  for j,(J,B) in enumerate(((JM[s],a),(JK[s],b))):
   for g,dl in J:
    l=g(g(B)&e)&f
    while l:
     y=l&-l;l^=y;D[j]|=1<<L(y)-1-dl
  for j in 0,1:
   while D[j]:
    q=D[j]&-D[j];D[j]^=q;o+=jp(a,b,c,d,s,q,(L(q)-1,),0,0,j)
 else:
  for g,h in IV[s]:
   l=g(a)&f
   while l:
    y=l&-l;l^=y;x=h(y);p=L(x)-1;z=L(y)-1;cr=y&CR[s]
    o.append((100*(cr>0),a&~x|y^cr,b|cr,c,d,(p,z),0))
  for g,h in IV[s]+IV[1-s]:
   l=g(b)&f
   while l:
    y=l&-l;l^=y;x=h(y);p=L(x)-1;z=L(y)-1
    o.append((0,a,b&~x|y,c,d,(p,z),0))
 if s:return[(w,c,d,a,b,t,n)for w,a,b,c,d,t,n in o]
 return o
M=10**5;TT={};BG=[0]
class X(Exception):pass
def S(a,b,c,d,s,D,x,y,q,p):
 BG[0]-=1
 if BG[0]<0:raise X
 if q>39:return 0
 k=(a,b,c,d,s,q);e=TT.get(k)
 if e and e[0]>=D:
  f=e[1];x=max(x,e[2])if f==1 else x;y=min(y,e[2])if f==2 else y
  if x>=y or f==0:return e[2]
 ms=gen(a,b,c,d,s)
 if not ms:return -M+p
 if D<=0:
  if ms[0][6]:D=1
  else:
   v=ev(a,b,c,d,s,q);TT[k]=(0,0,v,0);return v
 ms.sort(reverse=True)
 if e and e[3]:ms.sort(key=lambda m:m[5]!=e[3])
 ao=x;bo=y;bv=-M;bp=0
 for m in ms:
  v=-S(*m[1:5],1-s,D-1,-y,-x,(q+1,0)[m[6]>0],p+1)
  if v>bv:bv=v;bp=m[5]
  x=max(x,v)
  if x>=y:break
 if abs(bv)<99900:TT[k]=(D,(bv>=bo)+2*(bv<=ao),bv,bp)
 return bv
n=lambda t:"".join(F[x%8]+str(x//4+1)for x in t)
def C(a,b,c,d,s,q):
 ms=gen(a,b,c,d,s)
 if len(ms)==1:return n(ms[0][5])
 ms.sort(reverse=True);BG[0]=27000-720*(a|b|c|d).bit_count()
 best=ms[0]
 if len(TT)>2e5:TT.clear()
 try:
  for D in range(1,17):
   al=-M-1;sc=[]
   for m in ms:
    v=-S(*m[1:5],1-s,D-1,-M-1,-al,(q+1,0)[m[6]>0],1)
    if v>=al:v=-S(*m[1:5],1-s,D-1,-M-1,M+1,(q+1,0)[m[6]>0],1)
    sc.append((v,m));al=max(al,v)
   ms=[m for v,m in sorted(sc,reverse=1)];best=ms[0]
   if abs(al)>99900:break
 except X:pass
 return n(best[5])
def P(p,b):
 try:return json.load(u.urlopen(os.environ["MAKEFUN_ENV_URL"]+p,json.dumps(b).encode()))
 except:return{"status":"err"}
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 if g["status"]!="your_move":os._exit(1)
 while g["status"]=="your_move":
  t=g["position"].split();B=[sum(1<<i for i,ch in enumerate(t[0])if ch==L)for L in "bBwW"]
  s=t[1]!="b";qq=int(t[2]);e=g["game"]
  h=P("/move",{"game":e,"move":C(*B,s,qq)})
  if h["status"]=="err":
   h=P("/move",{"game":e,"move":g["legal_moves"][0]})
   if h["status"]=="err":os._exit(1)
  g=h
