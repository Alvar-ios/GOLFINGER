# ambiente: rocas mar adentro, sitios donde rompe la ola, gente en la playa de Carmel, ciervos, focas y cormoranes. Se añade a alrededor.json
import json,numpy as np,cv2
from scipy.ndimage import gaussian_filter as gf
from cfg import *
from pbdata import *
from util import *
M=np.load('mar.npz');T=np.load('terr.npz');PN=np.load('pinta.npz');sea=M['sea']>0;ds=M['dsea'];z=T['z']-SL;h=T['h'];J=json.load(open('alrededor.json'));rn=np.random.RandomState(5)
wx=lambda j,i:(round(i/2-100,1),round(j/2-150,1))
# rocas sueltas en el mar
n,l,s,c=cv2.connectedComponentsWithStats((~sea).astype('uint8'));IS=[]
for k in range(1,n):
    a=s[k,4]/4
    if a<4000 and a>3:
        m=l==k;j,i=int(c[k][1]),int(c[k][0]);IS.append([*wx(j,i),round(float(np.sqrt(a/3.14)),1),round(float(z[m].max()),1)])
IS=[q for q in IS if q[1]>330];print('rocas',len(IS),IS[:12])
# mar abierto: cuánta agua hay hacia el suroeste y el oeste
def expo(X,F):
    t=0
    for a in np.radians((200,225,250,275)):
        d=0
        while d<900:
            x,f=X+np.sin(a)*(d+8),F+np.cos(a)*(d+8)
            if x<-95 or f<-145:d=900;break
            if not sea[int((f+150)*2),int((x+100)*2)]:break
            d+=8
        t+=d
    return t/3600
yy,xx=np.where((ds>-1.5)&(ds<0)&(M['EXC']==0));o=rn.permutation(len(yy));SP=[]
for k in o:
    X,F=wx(yy[k],xx[k])
    if not(150<X<1850 and 330<F<1260) or PN['play'][yy[k]//2,xx[k]//2]:continue
    if cv2.countNonZero(PN['play'][yy[k]//2-6:yy[k]//2+7,xx[k]//2-6:xx[k]//2+7].astype('uint8'))>8:continue
    if min([9e9]+[(X-q[0])**2+(F-q[1])**2 for q in SP])<20**2:continue
    e=expo(X,F)
    if e>.22:SP.append([X,F,round(e,2)])
print('rompientes',len(SP))
# playa de Carmel: sombrillas y gente en lo ancho, lejos del agua
yy,xx=np.where(PN['play']&(ds.reshape(2050,2,2500,2).mean((1,3))>11));PE=[]
for k in rn.permutation(len(yy)):
    X,F=xx[k]-100.,yy[k]-150.
    if F>470 or F<-60:continue
    if min([9e9]+[(X-q[0])**2+(F-q[1])**2 for q in PE])<15**2:continue
    PE.append([float(X),float(F),int(rn.choice([0,1,2],p=[.35,.45,.2]))])
    if len(PE)>=34:break
print('playa',len(PE))
# ciervos: en el rough, cerca de los árboles y lejos de las calles
CM=M['CM']>127;own=fill(FWS+GREENS+TEES+BKS)>127;do=cv2.distanceTransform((~own).astype('uint8'),2,5)/2;dt=cv2.distanceTransform((h<3).astype('uint8'),2,5)/2;enc=fill([np.array(f['pts']) for f in FE if f['kind']=='isla:course'])>60
rd=PN['rd'].repeat(2,0).repeat(2,1)>60;ok=CM&~enc&(do>12)&(dt>4)&(dt<14)&~rd&(ds>60);yy,xx=np.where(ok);CI=[]
for k in rn.permutation(len(yy)):
    X,F=wx(yy[k],xx[k])
    if min([9e9]+[(X-q[0])**2+(F-q[1])**2 for q in CI])<115**2:continue
    CI.append([X,F]);
    if len(CI)>=9:break
print('ciervos',CI)
J.update(ir=IS,sp=SP,pe=PE,ci=CI);json.dump(J,open('alrededor.json','w'),separators=(',',':'))
