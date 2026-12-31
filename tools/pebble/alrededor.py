# lo que rodea al campo, común a las seis teselas: relieve cercano (12 m) y lejano (60 m), perfil del horizonte, casas y bosque de lejos
import json,base64,zlib,numpy as np,cv2,os,shutil
from scipy.ndimage import gaussian_filter as gf
from cfg import *
from pbdata import FE,Polygon
import util
T=np.load('terr.npz');M=np.load('mar.npz');z=T['z']-SL;hh=T['h'];Q=np.load('fot.npz')
b64=lambda a:base64.b64encode(a).decode()
def z16(a,q):   # alturas en pasos de q metros, por diferencias
    v=np.round(a/q).astype('int32');d=np.diff(np.diff(v,axis=1,prepend=0),axis=0,prepend=0);d=(d&0xffff).astype('uint16');return b64(zlib.compress((d>>8).astype('uint8').tobytes()+(d&255).astype('uint8').tobytes(),9))
sea=M['sea']>0;zz=np.where(sea,np.maximum(-3,-.3-.12*np.clip(-M['dsea'],0,40)),np.maximum(z,.35));s=gf(zz,8);q=12
xs=np.arange(-100,2400+.1,q);fs=np.arange(-150,1900+.1,q);n1,n2=len(xs),len(fs);j=np.clip(((fs+150)*2).astype(int),0,4099);i=np.clip(((xs+100)*2).astype(int),0,4999);Z1=s[np.ix_(j,i)]
# lejano
L=np.load('lejos.npy');lx0,lf0=-5200,-9000;a,b,c,d=(-3400+5200)//60,(6200+5200)//60,(-7400+9000)//60,(4400+9000)//60;Z2=L[c:d,a:b]-SL;Z2=np.where(Z2<.4,-6,Z2);Z2=np.where(Z2>-5,np.maximum(gf(np.where(Z2<-5,0,Z2),.6),1),Z2)
FX,FF=lx0+a*60+30,lf0+c*60+30
# horizonte real: ángulo de cada cordal desde el centro del campo, en tres distancias
W=np.load('lejos2.npy');wx0,wf0=-20000,-60000;C=(1150,880,22);az=np.arange(0,360,1.5);H=[]
from scipy.ndimage import map_coordinates as mc
for r0,r1,st in((2600,8000,40),(8000,17000,100),(17000,62000,250)):
    row=[]
    for t in np.radians(az):
        r=np.arange(r0,r1,st);X=C[0]+np.sin(t)*r;F=C[1]+np.cos(t)*r
        v=mc(L,[(F-lf0)/60-.5,(X-lx0)/60-.5],order=1,cval=0) if r1<8001 else mc(W,[(F-wf0)/300-.5,(X-wx0)/300-.5],order=1,cval=0)
        row.append(max(0,float(np.degrees(np.arctan((v-C[2]-SL-r*r/2/7.4e6)/r)).max())))
    H.append([round(v,2) for v in row]);print('cordal',r0,'máx',max(row),'rumbo',az[int(np.argmax(row))])
# casas
E=[];rng=np.random.RandomState(4);PAL=np.array([(125,130,135),(186,120,95),(132,115,102),(226,226,222),(120,170,185)],float)
def boxes(p,dp=0):
    r=cv2.minAreaRect(np.array(p,'float32'));P=Polygon(p).buffer(0)
    if P.is_empty or P.area<18:return []
    bx=cv2.boxPoints(r);e0,e1=bx[1]-bx[0],bx[2]-bx[1];l0,l1=np.hypot(*e0),np.hypot(*e1);u=(e0/l0 if l0>=l1 else e1/l1);A,B=max(l0,l1),min(l0,l1);c=bx.mean(0)
    if P.area/(A*B)>.72 or dp>2:
        return [(c[0],c[1],A,min(B,P.area/A*1.12),np.arctan2(u[1],u[0]))]
    from shapely.ops import split;from shapely.geometry import LineString
    n=np.array([-u[1],u[0]]);best=None
    for o in(-.25,-.12,0,.12,.25):
        for v,w,l in((u,n,A),(n,u,B)):
            q=c+v*o*l;g=[x for x in split(P,LineString([q-w*200,q+w*200])).geoms if x.area>12]
            if len(g)<2:continue
            f=sum(x.area for x in g)/sum(x.minimum_rotated_rectangle.area for x in g)
            if best is None or f>best[0]:best=(f,g)
    if not best:return [(c[0],c[1],A,B*.7,np.arctan2(u[1],u[0]))]
    return [b for g in best[1] for b in boxes(list(g.exterior.coords),dp+1)]
nb=0
for f in FE:
    if f['kind']!='building' or len(f['pts'])<4:continue
    p=np.array(f['pts']);ce=p.mean(0)
    if not(-90<ce[0]<2390 and -140<ce[1]<1890):continue
    if M['dsea'][int((ce[1]+150)*2),int((ce[0]+100)*2)]<6:continue   # rocas marcadas como edificio
    m=util.fill([p],2)>127;v=hh[m];v=v[v>1.8]
    if m.sum()<60:continue
    ht=float(np.clip(np.percentile(v,60),3,13)) if len(v)>20 else 4.;col=np.median(Q['I'][m][:,:3],0);k=int(np.argmin(((PAL-col)**2).sum(1)));nb+=1
    for x,y,a_,b_,r in boxes(p):E.append([round(float(x),1),round(float(y),1),round(float(a_),1),round(float(b_),1),round(ht*float(rng.uniform(.93,1.05)),1),round(float(r),2),k])
import collections;print('casas',nb,'cajas',len(E),collections.Counter(e[6] for e in E))
# bosque de lejos: copas grandes cada 15 m
bl=util.fill([f['pts'] for f in FE if f['kind']=='building' and len(f['pts'])>3])>60;hm=np.where(bl,0,cv2.dilate(hh,np.ones((3,3))));hs=gf(hm,3);sub=np.zeros(hh.shape,bool);sub[::7,::7]=1;yy,xx=np.where(sub&(hs>3)&(gf((hm>2.5).astype('float32'),6)>.42));o=np.random.RandomState(9).permutation(len(yy));cell={};B=[]
for k in o:
    X,F=xx[k]/2-100,yy[k]/2-150;r=float(np.clip(4.2+hs[yy[k],xx[k]]*.22,4.5,9));g=(int(X//18),int(F//18))
    if any((X-a_)**2+(F-b_)**2<(.86*(r+e))**2 for i_ in(-1,0,1) for j_ in(-1,0,1) for a_,b_,e in cell.get((g[0]+i_,g[1]+j_),())):continue
    cell.setdefault(g,[]).append((X,F,r));B.append((X,F,r,float(hs[yy[k],xx[k]])))
A=np.zeros((len(B),3),'<i2');A[:]=[(round(x*10),round(f*10),int(min(255,r*20))|int(min(127,h_*4))<<8) for x,f,r,h_ in B];print('copas de lejos',len(B))
J=dict(n=dict(x=-100,f=-150,q=q,w=n1,h=n2,z=z16(Z1,.1)),l=dict(x=FX,f=FF,q=60,w=Z2.shape[1],h=Z2.shape[0],z=z16(Z2,1)),hz=H,ca=E,bo=b64(A.tobytes()))
json.dump(J,open('alrededor.json','w'),separators=(',',':'));print('alrededor',os.path.getsize('alrededor.json')//1024,'KB',Z1.shape,Z2.shape,'max',Z1.max(),Z2.max())
