# Árboles de Pedreña desde el LiDAR del IGN (copas reales, sin sombras), con especie. Uso: trees_pd.py P|Q|R -> ../../trP.json
import sys,json,cv2,base64,collections,numpy as np
from get2 import TILES
t=sys.argv[1];x0,x1,f0,f1=TILES[t];OX,OF=dict(P=(280,440),Q=(670,350),R=(610,480))[t];MG=100;L2=2;K=4;W,H=x1-x0,f1-f0
S=np.load(f'sd{t}.npz');rn=np.random.RandomState(ord(t)*7)
L=cv2.GaussianBlur(cv2.imread(f'li{t}.png'),(3,3),0).astype(int);B,G,R=L[...,0],L[...,1],L[...,2];s=L.sum(2);bl=((R>G+45)&(R>B+35)).astype('uint8')
wat_=((B>R+30)&(B>G+8)).astype('uint8');hi=((s<455)&(B<=G+6)).astype('uint8')&(1-bl);hi=cv2.morphologyEx(hi,cv2.MORPH_OPEN,np.ones((2,2),'uint8'));hi=cv2.morphologyEx(hi,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(7,7)))&(1-bl)&(1-wat_);hi=cv2.morphologyEx(hi,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(5,5)));CA=hi[::-1].copy();BL=bl[::-1]
img=cv2.imread(f'p{t}.jpg')[::-1];J=cv2.resize(cv2.GaussianBlur(img,(0,0),2),(W*L2,H*L2),interpolation=cv2.INTER_AREA).astype(int);sm=J.sum(2);turf=((J[...,1]>=J[...,2]-2)&(J[...,1]>J[...,0]+2)&(sm>235)).astype('uint8')
o=MG*L2;core=(slice(o,o+H*L2),slice(o,o+W*L2));up=lambda a:cv2.resize(a.astype('float32'),(W*L2,H*L2))
CA[core]&=1-cv2.erode(turf,np.ones((7,7),'uint8'));lit=((sm>300)|(J[...,2]>J[...,1]+14)).astype('uint8');CA[core]&=1-cv2.morphologyEx(lit,cv2.MORPH_OPEN,np.ones((5,5),'uint8'))
mow=np.maximum.reduce([S['fairway']+2.2,S['green']+6,S['tee']+3.5,S['bunker']+1.6,S['path']+1.6,S['water']+1]);CA[core]&=(up(mow)<0).astype('uint8')
CA&=1-cv2.dilate(BL,np.ones((5,5),'uint8'));CA=cv2.morphologyEx(CA,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(5,5)))
op=np.zeros(CA.shape,'uint8');op[core]=(up(np.maximum.reduce([S['fairway']+14,S['green']+16,S['tee']+8]))>0);od=cv2.distanceTransform(1-op,cv2.DIST_L2,5)/L2
dd=cv2.distanceTransform(CA,cv2.DIST_L2,5)/L2;TR=[];cell={}
def free(x,y,q,k):
    for i in range(-2,3):
        for j in range(-2,3):
            for a,c,e in cell.get((int(x//9)+i,int(y//9)+j),()):
                if (x-a)**2+(y-c)**2<(k*(q+e))**2:return False
    return True
def add(x,y,q):TR.append([x,y,q]);cell.setdefault((int(x//9),int(y//9)),[]).append((x,y,q))
yy,xx=np.where((dd==cv2.dilate(dd,np.ones((9,9))))&(dd>1.0)&(dd<7))
for i in np.argsort(-dd[yy,xx]):
    x,y,q=xx[i]/L2+x0-MG,yy[i]/L2+f0-MG,float(np.clip(dd[yy[i],xx[i]]*1.1+.6,1.8,5.6))
    if od[yy[i],xx[i]]<78 and free(x,y,q,.78):add(x,y,q)
yy,xx=np.where((dd>1.5)&(od<78));ord_=rn.permutation(len(yy))
for a,b,sp in((0,10,(3.8,5.0)),(10,30,(5,6)),(30,78,(7.5,9))):
    for i in ord_:
        q0=od[yy[i],xx[i]]
        if not a<=q0<b:continue
        x,y=xx[i]/L2+x0-MG,yy[i]/L2+f0-MG;q=min(rn.uniform(*sp),dd[yy[i],xx[i]]*1.1+1.4)
        if free(x,y,q,.84 if b<70 else .92):add(x,y,q)
at=lambda k,x,f:S[k][int(np.clip(f-f0,0,H-1)),int(np.clip(x-x0,0,W-1))]
z=np.load(f'q{t}.npz');h=z['h'];Hq=lambda x,y:float(h[int(np.clip(y-f0,0,H-1)),int(np.clip(x-x0,0,W-1))])
M=json.load(open(f'meta{t}.json'));HL={}
for f in json.load(open('feat2.json')):
    r=f['tags'].get('ref','')
    if f['kind']=='hole' and r.isdigit() and r in M['TEEP']:
        p=np.array(f['pts'],float)
        if np.hypot(*(p[0]-np.array(M['TEEP'][r][3])))<90:HL[r]=p
print(t,'hoyos',sorted(HL,key=int))
ns=lambda x,y,s,p:np.sin(x/s+p)*np.sin(y/s*1.13+p*2.1)+.6*np.sin(x/s*2.3+y/s*1.7+p)
nb=cv2.distanceTransform((BL==0).astype('uint8'),cv2.DIST_L2,5)/L2
HT={9:4.3,10:5.2,11:2.5,3:2.3,5:6}   # alto / radio
def species(x,y,q,j,i):
    r=rn.rand();ins=x0<x<x1 and f0<y<f1 and at('inb',x,y)>0
    if nb[j,i]<22 and not ins:return [11,5,9,3,8][rn.choice(5,p=[.34,.16,.2,.12,.18])]
    p=ns(x,y,55,ord(t))
    if p>.85 and r<.75:return 10
    if p<-.95 and r<.5:return 11
    return 9 if r<.70 else 10 if r<.78 else 11 if r<.88 else 3 if r<.95 else 5
KP=[];cut=0
for x,y,q in TR:
    j,i=int((y-f0+MG)*L2),int((x-x0+MG)*L2);k=species(x,y,q,j,i);q=min(q,{9:5.4,10:4.0,11:5.0,3:5.6,5:1.5,8:3.4}[k]);q=max(q,1.7 if k!=5 else 1.2)
    if x0<x<x1 and f0<y<f1:
        lim=min(-at('fairway',x,y)-.6,-at('green',x,y)-3,-at('tee',x,y)-1.5)   # la copa no invade la calle, el green ni la salida
        if lim<1.5:cut+=1;continue
        q=min(q,lim)
    keep=1
    for r,p in HL.items():
        p3=len(p)<3;end=p[-1] if p3 else p[1]
        for a in M['TEEP'][r]:
            a=np.array(a);v=end-a;Ln=np.hypot(*v);m=1 if p3 else min(1,140/Ln);tt=((np.array([x,y])-a)@v)/(v@v)
            if 0<tt<m and abs((x-a[0])*v[1]-(y-a[1])*v[0])/Ln<6+q+.02*tt*Ln:
                if Hq(x,y)+q*HT.get(k,3)>(Hq(*a)+1.4)*(1-tt)+Hq(*end)*tt:keep=0
    if not keep:cut+=1;continue
    KP.append((x,y,q,k,0 if od[j,i]<9 else 1))
if t=='R' and '17' in HL:   # la única encina que queda, en el hoyo 17
    g=np.array(HL['17'][-1]);c=min((k for k in KP if k[3]!=5 and k[2]>2.5),key=lambda k:abs(np.hypot(k[0]-g[0],k[1]-g[1])-32));KP[KP.index(c)]=(*c[:2],max(c[2],4.4),12,0)
print('árboles',len(KP),'quitados',cut,'cerca',sum(1-k[4] for k in KP),collections.Counter(k[3] for k in KP))
json.dump(base64.b64encode(np.array([[round((q[0]-OX)*10),round((q[1]-OF)*10),round(q[2]*10)|(q[3]|q[4]<<4)<<8] for q in KP],'int32').astype('<i2').tobytes()).decode(),open(f'../../tr{t}.json','w'))
V=img[::-1].copy();C={9:(60,200,0),10:(255,200,0),11:(0,230,255),3:(0,90,255),5:(255,255,255),8:(200,80,255),12:(0,0,255)}
for k,cc in dict(fairway=(0,255,255),green=(0,0,255),tee=(0,140,255)).items():
    q=cv2.resize(S[k][::-1].astype('float32'),(V.shape[1],V.shape[0]));cs,_=cv2.findContours((q>0).astype('uint8'),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);cv2.drawContours(V,cs,-1,cc,3)
for x,y,q,k,l in KP:cv2.circle(V,(int((x-x0)*K),int((f1-y)*K)),int(q*K),C[k],4)
cv2.imwrite(f'new{t}.jpg',cv2.resize(V,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA))
