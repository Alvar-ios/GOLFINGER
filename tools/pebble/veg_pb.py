# ---------- árboles del LiDAR: cada copa con su altura de verdad. Se ejecuta desde build_pb.py
OX,OF=ORI[t_];rn=np.random.RandomState(ord(t_)*13);R=2
a,b,c_,d_=max(0,(x0-MG+100)*R),min(5000,(x1+MG+100)*R),max(0,(f0-MG+150)*R),min(4100,(f1+MG+150)*R);AX,AF=a/R-100,c_/R-150
hh=T['h'][c_:d_,a:b].copy();ds_=M['dsea'][c_:d_,a:b]
import util
bl_=util.fill([f['pts'] for f in FE if f['kind']=='building' and len(f['pts'])>3])[c_:d_,a:b];hh[cv2.dilate(bl_,np.ones((5,5),'uint8'))>60]=0
hm=cv2.dilate(hh,np.ones((3,3)));hs_=gf(hm,1.5);CA=(cv2.morphologyEx((hm>2.4).astype('uint8'),cv2.MORPH_OPEN,np.ones((5,5),'uint8')))
def lay(m,v=0):
    o=np.full(hh.shape,v,'float32');q=m if m.shape==(f1-f0,x1-x0) else None;q=cv2.resize(q.astype('float32'),((x1-x0)*R,(f1-f0)*R));i,j=int((f0-AF)*R),int((x0-AX)*R);o[i:i+q.shape[0],j:j+q.shape[1]]=q;return o
no=np.maximum.reduce([D['green']+3,D['tee']+2.6,D['bunker']+.8,D['path']+1.2,D['water']+1,np.where(D['fairway']>-1,1,-9)]);CA[lay(no,-9)>0]=0
op=lay(np.maximum(D['in16'],D['fairway']),-9)>0;od=cv2.distanceTransform(1-op.astype('uint8'),cv2.DIST_L2,5)/R
hs_[CA==0]=0;TR=[];cell={}
def free(x,y,q,k):
    for i in range(-2,3):
        for j in range(-2,3):
            for a_,c2,e in cell.get((int(x//9)+i,int(y//9)+j),()):
                if (x-a_)**2+(y-c2)**2<(k*(q+e))**2:return False
    return True
def add(x,y,q,H_):TR.append([x,y,q,H_]);cell.setdefault((int(x//9),int(y//9)),[]).append((x,y,q))
pk=(hs_==cv2.dilate(hs_,cv2.getStructuringElement(2,(9,9))))&(hs_>2.6);yy,xx=np.where(pk)
for i in np.argsort(-hs_[yy,xx]):
    if od[yy[i],xx[i]]>105:continue
    H_=float(hm[max(0,yy[i]-2):yy[i]+3,max(0,xx[i]-2):xx[i]+3].max());q=float(np.clip(1.0+.24*H_,1.5,5.8));x,y=xx[i]/R+AX,yy[i]/R+AF;far=od[yy[i],xx[i]]>40
    if far:q*=1.25
    if free(x,y,q,.62 if not far else .74):add(x,y,q,H_)
yy,xx=np.where((CA>0)&(od<100));o=rn.permutation(len(yy))[:60000]
for i in o:
    H_=float(hs_[yy[i],xx[i]]);far=od[yy[i],xx[i]]>40;q=float(np.clip(1.2+.24*H_,1.6,5.8))*(1.3 if far else 1);x,y=xx[i]/R+AX,yy[i]/R+AF
    if H_>2.6 and free(x,y,q,.72 if not far else .84):add(x,y,q,H_*1.05)
# especies: 9 pino de Monterey, 12 encina de costa, 16 ciprés de Monterey. Altura de cada una en radios de copa
RT={9:4.55,12:2.18,16:2.25};KP=[];ARB_=[]
for x,y,q,H_ in TR:
    if H_<4.3 or (H_<5.4 and ds_[min(hh.shape[0]-1,int((y-AF)*R)),min(hh.shape[1]-1,int((x-AX)*R))]<40):ARB_.append((x,y,min(2.1,H_*.46)));continue   # lo bajo es monte, no árbol
    i,j=min(hh.shape[0]-1,int((y-AF)*R)),min(hh.shape[1]-1,int((x-AX)*R));d=ds_[i,j];r=rn.rand();pc=.92 if d<120 else .70 if d<280 else .42 if d<480 else .22
    k=16 if r<pc else (9 if H_>11 else 12)
    if k==16 and H_>21 and rn.rand()<.6:k=9
    if k==9:q=float(np.clip(H_/4.55/1.08,1.9,5.4))
    e=H_/(q*1.08*RT[k]);cl=1 if e<.86 else 0 if e<1.18 else 2 if e<1.5 else 3
    if cl==1 and e<.62 and k!=9:q=min(q*1.12,6)
    KP.append((x,y,q,k,int(od[i,j]>42),cl))
# la línea de vista de las salidas y los greens, despejada
def clear(x,y,q):
    for n in MI:
        for a_ in TEEP[n]:
            v=HOLE[n][1 if PAR[n]>3 else -1]-a_;L_=np.hypot(*v);s=((x-a_[0])*v[0]+(y-a_[1])*v[1])/L_;w=abs((x-a_[0])*v[1]-(y-a_[1])*v[0])/L_
            if -9<s<30 and w<q+3.2:return False
        if np.hypot(x-GC[n][0],y-GC[n][1])<q+10:return False
    return True
n0=len(KP);KP=[k for k in KP if clear(*k[:3])];from collections import Counter
print('árboles',n0,'->',len(KP),Counter(k[3] for k in KP),'altura media',np.mean([k[3] for k in TR]).round(1),'clases',Counter(k[5] for k in KP))
def pack(L):
    o=np.zeros((len(L),3),'<i2')
    for i,(x,y,q,k,fr,cl) in enumerate(L):v=int(min(255,round(q*10)))|((k&15)<<8)|(fr<<12)|((k>>4)<<13)|(cl<<14);o[i]=(round((x-OX)*10),round((y-OF)*10),v if v<32768 else v-65536)
    return base64.b64encode(o.tobytes()).decode()
# ---------- matas: monte bajo del LiDAR (0,5 a 2,4 m) y uña de gato en lo alto del acantilado
BU=[];cb={}
def okb(x,y,s):
    k=(int(x//3),int(y//3))
    for i in(-1,0,1):
        for j in(-1,0,1):
            for a_,b_,e in cb.get((k[0]+i,k[1]+j),()):
                if (x-a_)**2+(y-b_)**2<(.62*(s+e))**2:return False
    cb.setdefault(k,[]).append((x,y,s));return True
q_=lambda k,x,y:float(D[k][int(np.clip(y-f0,0,f1-f0-1)),int(np.clip(x-x0,0,x1-x0-1))])
for x,y,s in ARB_:
    if x0+1<x<x1-1 and f0+1<y<f1-1 and okb(x,y,s):BU.append((x,y,s,int(rn.choice([0,9],p=[.7,.3])),0,0))
low=(hm>.55)&(hm<2.6)&(CA==0)&(cv2.dilate(bl_,np.ones((7,7),'uint8'))<60);yy,xx=np.where(low);o=rn.permutation(len(yy))[:26000]
for i in o:
    x,y=xx[i]/R+AX,yy[i]/R+AF
    if not(x0+1<x<x1-1 and y0+1<y<y1-1) if 0 else not(x0+1<x<x1-1 and f0+1<y<f1-1):continue
    if max(q_('fairway',x,y)+3,q_('green',x,y)+6,q_('tee',x,y)+3,q_('bunker',x,y)+1.4,q_('path',x,y)+1.4,q_('water',x,y)+1.5)>0 or q_('in16',x,y)>-1 and q_('mar',x,y)<0:continue
    s=float(np.clip(hm[yy[i],xx[i]]*.62,.45,1.4));co=q_('mar',x,y)>-1
    if okb(x,y,s):BU.append((x,y,s,int(rn.choice([0,9,2],p=[.55,.35,.10])) if not co else int(rn.choice([0,9,10],p=[.35,.25,.40])),0,0))
    if len(BU)>1200:break
gx_=np.gradient(h);SLh=np.hypot(*gx_);yy,xx=np.where((D['mar']>.2)&(D['bunker']<-1.2)&(SLh<.75)&(h>3.2-BZ));o=rn.permutation(len(yy));n1=0
for i in o:
    x,y=xx[i]+x0+rn.rand(),yy[i]+f0+rn.rand();s=float(rn.uniform(.8,1.7))
    if okb(x,y,s):BU.append((x,y,s,10 if rn.rand()<.72 else 11,0,0));n1+=1
    if n1>560:break
yy,xx=np.where((D['inb']<14)&(D['inb']>-3)&(D['mar']>-5)&(D['mar']<.2)&(D['fairway']<-3)&(D['green']<-6)&(D['tee']<-3)&(D['bunker']<-1.5)&(D['in16']<0)&(h>3-BZ));o=rn.permutation(len(yy));n2=0
for i in o:
    x,y=xx[i]+x0+rn.rand(),yy[i]+f0+rn.rand();s=float(rn.uniform(.5,1.0))
    if okb(x,y,s):BU.append((x,y,s,11 if rn.rand()<.65 else 10,0,0));n2+=1
    if n2>380:break
print('matas',Counter(k[3] for k in BU))
# ---------- estacas: blancas donde acaba el campo por tierra; rojas en el borde del acantilado
WS,RS=[],[]
for p in [COURSE]+ENC:
  acc=0
  for i in range(len(p)-1):
      a_,b_=p[i],p[i+1];l=np.hypot(*(b_-a_))
      while acc<l:
          q=a_+(b_-a_)*acc/l
          if x0+4<q[0]<x1-4 and f0+4<q[1]<f1-4 and q_('path',*q)<-.6 and q_('green',*q)<-3 and q_('fairway',*q)<-1:
              nb=max(q_('mar',q[0]+u*4,q[1]+v*4) for u in(-1,0,1) for v in(-1,0,1));wt=max(q_('water',q[0]+u*8,q[1]+v*8) for u in(-1,0,1) for v in(-1,0,1));bh=max(q_('bunker',q[0]+u*5,q[1]+v*5) for u in(-1,0,1) for v in(-1,0,1))
              (RS if nb>0 or wt>0 or (bh>0 and dB[int(q[1]-f0),int(q[0]-x0)]<-4) else WS).append([round(float(q[0]-OX),1),round(float(q[1]-OF),1)])
          acc+=13
      acc-=l
lo=[round(v,1) for v in(0,)]
J=dict(id='M'+t_,x0=x0-OX,f0=f0-OF,w=x1-x0,h=f1-f0,o=[OX,OF],semi=1,va=1,pb=1,rm=-5,hz=-BZ,waters=[[x0-OX,x1-OX,f0-OF,f1-OF,-BZ]],lake=[],ponds=[],inb=[],hs=[],po=[],st=[],ob=WS,red=RS,tr=pack(KP),bu=pack(BU),data=base64.b64encode(z).decode())
json.dump(J,open(f'pb{t_}.json','w'),separators=(',',':'))
import os;print('tesela',os.path.getsize(f'pb{t_}.json')//1024,'KB; estacas',len(WS),len(RS))
np.savez_compressed(f'q{t_}.npz',h=h.astype('float32'),**{k:v.astype('float32') for k,v in D.items()});json.dump(dict(O=[OX,OF],TEEP={n:[q.tolist() for q in v] for n,v in TEEP.items()},CARDM=CARDM,GCEN=GCEN,SLP=SLP),open(f'meta{t_}.json','w'))
# vista de control
C=np.zeros((f1-f0,x1-x0,3),'float32')+(.55,.72,.42);C[...]*=1
def put(m,c):C[m]=c
put(D['in16']>0,(.40,.68,.35));put(D['fairway']>0,(.45,.86,.45));put(D['inb']<0,(.45,.55,.50));put(D['mar']>0,(.45,.62,.75));put(D['path']>0,(.7,.7,.7));put(D['tee']>0,(.5,.95,.7));put(D['green']>0,(.5,1,.75));put(D['bunker']>0,(.75,.95,1));put(D['water']>0,(.75,.50,.15))
gy,gx=np.gradient(gf(h,.7));C*=np.clip(1-(gx*.6-gy*.6)*.9,.55,1.4)[...,None];V=cv2.resize((C*255).clip(0,255).astype('uint8')[::-1],None,fx=2,fy=2,interpolation=cv2.INTER_LINEAR)
for x,y,q,k,fr,cl in KP:
    cv2.circle(V,(int((x-x0)*2),int((f1-y)*2)),int(q*2),{9:(40,90,40),12:(60,130,90),16:(70,70,20)}[k],1,cv2.LINE_AA)
for n in MI:
    for q,c in zip(TEEP[n],((0,0,255),(0,200,255),(255,255,255),(0,0,0))):cv2.circle(V,(int((q[0]-x0)*2),int((f1-q[1])*2)),4,c,-1)
cv2.imwrite(f'ov{t_}.jpg',V)
