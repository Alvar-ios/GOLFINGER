# ---------- abetos: el bosque de la foto de satélite, con árboles altos. Se ejecuta desde build_bf.py
OX,OF=ORI[t_];rn=np.random.RandomState(ord(t_)*17);from collections import Counter
MG=70;gx0,gx1,gf0,gf1=x0-MG,x1+MG,f0-MG,f1+MG
bo=PN['bosque'];dj=PN['dj'];q2=lambda a,x,y:float(a[int(np.clip((y-BX[2])/2,0,a.shape[0]-1)),int(np.clip((x-BX[0])/2,0,a.shape[1]-1))])
q_=lambda k,x,y:float(D[k][int(np.clip(y-f0,0,f1-f0-1)),int(np.clip(x-x0,0,x1-x0-1))])
den=lambda x,y,m=0:x0+m<x<x1-m and f0+m<y<f1-m
cell={};KP=[]
def free(x,y,q,k):
    for i in(-1,0,1):
        for j in(-1,0,1):
            for a_,c_,e in cell.get((int(x//9)+i,int(y//9)+j),()):
                if (x-a_)**2+(y-c_)**2<(k*(q+e))**2:return False
    return True
def clear(x,y,q):
    for n in MI:
        for a_ in TEEP[n]:
            v=HOLE[n][1 if PAR[n]>3 else -1]-a_;L_=np.hypot(*v);s=((x-a_[0])*v[0]+(y-a_[1])*v[1])/L_;w=abs((x-a_[0])*v[1]-(y-a_[1])*v[0])/L_
            if -12<s<min(L_,70 if PAR[n]>3 else L_) and w<q+5.5+.05*max(s,0):return False
        if np.hypot(x-GC[n][0],y-GC[n][1])<q+15:return False
    return True
def ok(x,y,q):return not den(x,y) or max(q_('fairway',x,y)+q+3.5,q_('green',x,y)+q+6,q_('tee',x,y)+q+2.5,q_('bunker',x,y)+q*.7+1,q_('path',x,y)+1.6,q_('water',x,y)+2)<0
mg=3
def add(x,y,q,k,cl,fr):KP.append((x,y,q,k,fr,cl));cell.setdefault((int(x//9),int(y//9)),[]).append((x,y,q))
iy0,iy1,ix0,ix1=[int(v) for v in((gf0-BX[2])/2,(gf1-BX[2])/2,(gx0-BX[0])/2,(gx1-BX[0])/2)];iy0,ix0=max(iy0,0),max(ix0,0)
B_=bo[iy0:iy1,ix0:ix1];yy,xx=np.where(B_>.35);X_,Y_=(xx+ix0)*2+BX[0]+1.,(yy+iy0)*2+BX[2]+1.;dd=dj[yy+iy0,xx+ix0]
# primero el borde del bosque, que es lo que se ve; dentro, más separados
o=np.argsort(dd+rn.rand(len(dd))*26)
for i in o:
    x,y=X_[i]+rn.rand()*2-1,Y_[i]+rn.rand()*2-1;d=dd[i]
    if d>115:continue
    fr=int(d>34 or not den(x,y,4));q=float(rn.uniform(1.9,2.9)+(.5 if fr else 0))*(1.1 if rn.rand()<.2 else 1);k=19 if rn.rand()<.86 else 20
    if free(x,y,q,.78 if not fr else .98) and ok(x,y,q) and clear(x,y,q):add(x,y,q,k,int(rn.choice([0,1,2,3],p=[.42,.16,.28,.14])),fr)
    if len(KP)>=(1500 if t_ in 'AEG' else 1250):break
# sueltos entre calles: los que marca el mapa y alguno más
ns=0
for p in [A_(f)[0] for f in K_('tree')]:
    q=float(rn.uniform(1.8,2.7))
    if den(*p,2) and free(*p,q,.8) and ok(*p,q) and clear(*p,q):add(*p,q,19,int(rn.choice([0,2,3])),0);ns+=1
for _ in range(9000):
    x,y=rn.uniform(x0+4,x1-4),rn.uniform(f0+4,f1-4);q=float(rn.uniform(1.5,2.5));f_=q_('fairway',x,y)
    if not(-34<f_<-9) or q2(bo,x,y)>.35 or not free(x,y,q,1.3) or not ok(x,y,q) or not clear(x,y,q):continue
    # en grupos de dos a cuatro
    for j in range(rn.randint(1,4)):
        u,v=x+rn.randn()*4,y+rn.randn()*4
        if den(u,v,3) and free(u,v,q,.8) and ok(u,v,q) and clear(u,v,q):add(u,v,q,19 if rn.rand()<.8 else 20,int(rn.choice([0,1,2],p=[.4,.35,.25])),0);ns+=1
    if ns>110:break
print('árboles',len(KP),'sueltos',ns,Counter(k[4] for k in KP))
def pack(L):
    o=np.zeros((len(L),3),'<i2')
    for i,(x,y,q,k,fr,cl) in enumerate(L):v=int(min(255,round(q*10)))|((k&15)<<8)|(fr<<12)|((k>>4)<<13)|(cl<<14);o[i]=(round((x-OX)*10),round((y-OF)*10),v if v<32768 else v-65536)
    return base64.b64encode(o.tobytes()).decode()
# matas: abetos pequeños con nieve (12) y piedras con nieve (13)
BU=[];cb={}
def okb(x,y,s):
    k=(int(x//3),int(y//3))
    for i in(-1,0,1):
        for j in(-1,0,1):
            for a_,b_,e in cb.get((k[0]+i,k[1]+j),()):
                if (x-a_)**2+(y-b_)**2<(.7*(s+e))**2:return False
    cb.setdefault(k,[]).append((x,y,s));return True
for _ in range(30000):
    x,y=rn.uniform(x0+2,x1-2),rn.uniform(f0+2,f1-2);f_=q_('fairway',x,y)
    if max(f_+5,q_('green',x,y)+9,q_('tee',x,y)+4,q_('bunker',x,y)+1.6,q_('path',x,y)+1.4,q_('water',x,y)+.8)>0:continue
    w=q_('water',x,y);b_=q2(bo,x,y);p=.5 if w>-7 else .16 if b_>.3 else .05
    if rn.rand()>p:continue
    k=13 if w>-7 and rn.rand()<.75 or rn.rand()<.18 else 12;s=float(rn.uniform(.5,1.35))
    if okb(x,y,s):BU.append((x,y,s,k,0,0))
    if len(BU)>620:break
print('matas',Counter(k[3] for k in BU))
WS,RS=[],[]
cs,_=cv2.findContours((cv2.resize(D['water'].astype('float32'),None,fx=2,fy=2)>-1.6).astype('uint8'),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
for c in cs:
    p=c[:,0,:]/2.;l=0
    for i in range(1,len(p)):
        l+=np.hypot(*(p[i]-p[i-1]))
        if l>15:
            x,y=p[i][0]+x0+.25,p[i][1]+f0+.25
            if den(x,y,4) and max(q_('green',x,y)+3,q_('tee',x,y)+1.5,q_('path',x,y)+.8,q_('fairway',x,y)+1)<0 and min(Polygon(FW).distance(Point(x,y)) for FW in FWS+GREENS)<70:RS.append([round(float(x-OX),1),round(float(y-OF),1)]);l=0
cs,_=cv2.findContours((cv2.resize(D['inb'].astype('float32'),None,fx=2,fy=2)>0).astype('uint8'),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
for c in cs:
    p=c[:,0,:]/2.;l=0
    for i in range(1,len(p)):
        l+=np.hypot(*(p[i]-p[i-1]))
        if l>14:
            x,y=p[i][0]+x0+.25,p[i][1]+f0+.25
            if den(x,y,4) and max(q_('water',x,y)+2,q_('path',x,y)+.6,q_('green',x,y)+3)<0 and free(x,y,.1,.7):WS.append([round(float(x-OX),1),round(float(y-OF),1)]);l=0
J=dict(id='N'+t_,x0=x0-OX,f0=f0-OF,w=x1-x0,h=f1-f0,o=[OX,OF],semi=1,va=1,pb=1,nv=1,z0=z0,agu=1,rm=-5,hz=0,waters=[[x0-OX,x1-OX,f0-OF,f1-OF,0]],lake=[],ponds=[],inb=[],hs=[],po=[],st=[],ob=WS,red=RS,tr=pack(KP),bu=pack(BU),data=base64.b64encode(z).decode())
json.dump(J,open(f'bf{t_}.json','w'),separators=(',',':'))
import os;print('tesela',os.path.getsize(f'bf{t_}.json')//1024,'KB; estacas',len(WS),len(RS))
np.savez_compressed(f'q{t_}.npz',h=h.astype('float32'),**{k:v.astype('float32') for k,v in D.items()});json.dump(dict(O=[OX,OF],TEEP={n:[q.tolist() for q in v] for n,v in TEEP.items()},CARDM=CARDM,GCEN=GCEN,SLP=SLP),open(f'meta{t_}.json','w'))
C=np.zeros((f1-f0,x1-x0,3),'float32')+(.98,.95,.92)
def put(m,c):C[m]=c
put(D['in16']>0,(.90,.93,.86));put(D['fairway']>0,(.72,.90,.74));put(D['inb']<0,(.80,.74,.70));put(D['path']>0,(.7,.7,.7));put(D['tee']>0,(.5,.85,.6));put(D['green']>0,(.35,.85,.45));put(D['bunker']>0,(.85,.72,.62));put(D['water']>0,(.65,.45,.15))
gy,gx=np.gradient(gf(h,.7));C*=np.clip(1-(gx*.6-gy*.6)*.9,.55,1.3)[...,None];V=cv2.resize((C*255).clip(0,255).astype('uint8')[::-1],None,fx=2,fy=2,interpolation=cv2.INTER_LINEAR)
for x,y,q,k,fr,cl in KP:cv2.circle(V,(int((x-x0)*2),int((f1-y)*2)),int(q*2),(50,90,30) if not fr else (110,130,90),1,cv2.LINE_AA)
for n in MI:
    for q,c in zip(TEEP[n],((0,0,255),(0,200,255),(255,255,255),(0,0,0))):cv2.circle(V,(int((q[0]-x0)*2),int((f1-q[1])*2)),5,c,-1)
cv2.imwrite(f'ov{t_}.jpg',V)
