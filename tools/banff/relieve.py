# relieve del campo: MRDEM sin la pendiente del río (todo el Bow queda a cota 0), con las alturas que el dato de 30 m se come, y las montañas
import os,rasterio,numpy as np,cv2
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif',GDAL_HTTP_MAX_RETRY='4')
from rasterio.windows import from_bounds
from rasterio.enums import Resampling
from pyproj import Transformer
from scipy.ndimage import map_coordinates,gaussian_filter as gf,distance_transform_edt as edt
from cfg import *
from dat import *
from suelo0 import agua,BX as _B
U='https://canelevation-dem.s3.ca-central-1.amazonaws.com/mrdem-30/mrdem-30-dtm.tif'
def mr(X,F,f=1):
    with rasterio.open(U) as r:
        x,y=Transformer.from_crs(32611,r.crs,always_xy=True).transform(X+E0,F+N0);w=from_bounds(x.min()-300*f,y.min()-300*f,x.max()+300*f,y.max()+300*f,r.transform).round_offsets().round_lengths();sh=(int(w.height//f),int(w.width//f));d=r.read(1,window=w,out_shape=sh,resampling=Resampling.average).astype('float64');t=r.window_transform(w);a,e=t.a*w.width/sh[1],t.e*w.height/sh[0];return map_coordinates(d,[(y-t.f)/e-.5,(x-t.c)/a-.5],order=3 if f==1 else 1,mode='nearest')
if not os.path.exists('crudo.npz'):
    X,F=np.meshgrid(np.arange(BX[0],BX[1],10)+5.,np.arange(BX[2],BX[3],10)+5.);a=mr(X,F)
    lx=np.arange(-4200,7201,40.);lf=np.arange(-5400,6601,40.);b=mr(*np.meshgrid(lx,lf));qx=np.arange(-18000,20001,200.);qf=np.arange(-19000,19001,200.);c=mr(*np.meshgrid(qx,qf),5)
    np.savez('crudo.npz',a=a,b=b,c=c,lx=lx,lf=lf,qx=qx,qf=qf)
C=np.load('crudo.npz');a=C['a']
X,F=np.meshgrid(np.arange(BX[0],BX[1],10)+5.,np.arange(BX[2],BX[3],10)+5.);ag=cv2.resize(agua,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA)>150
u=X*.86+F*.5;m=ag&(X>60)&(X<3000)&(F>450);k=np.polyfit(u[m],a[m],1);print('río: pendiente',k[0]*1000,'m/km, cota',np.polyval(k,0),'resto',np.std(a[m]-np.polyval(k,u[m])))
sm=lambda p,q,x:(lambda t:t*t*(3-2*t))(np.clip((x-p)/(q-p),0,1));EX=1.25
def sube(z):return z+np.maximum(0,z-90)*(EX-1)*sm(90,260,z)
def base(X,F,z):   # z: cota del dato; resta la pendiente del río solo cerca del valle
    w=np.clip(X*.86+F*.5,0,3400);return sube(z-np.polyval(k,w)-.6)
def a_mano(X,F):
    d=lambda p,r:np.exp(-((X-p[0])**2+(F-p[1])**2)/r**2);t4=HOLE[4][0];o=0*X
    o+=15*(1-sm(-22,16,X))*sm(120,260,F)*(1-sm(560,700,F))           # el cortado del hotel: salida del 15 por encima del Spray
    a=np.array([2250.,1130.]);b=np.array([2279.,1104.]);v=b-a;t=np.clip(((X-a[0])*v[0]+(F-a[1])*v[1])/(v@v),0,1);o+=15*sm(48,9,np.hypot(X-a[0]-t*v[0],F-a[1]-t*v[1]))   # salida alta del Caldero
    o+=2.6*d(GC[6],24)+1.8*d(GC[18],26)+1.5*d(GC[3],26);return o
if __name__=='__main__':
    bl=lambda s,sd:cv2.resize(gf(np.random.RandomState(sd).rand(int(2900/s)+4,int(3600/s)+4),1.0),(3600,2900),interpolation=cv2.INTER_CUBIC)
    X1,F1=np.meshgrid(np.arange(BX[0],BX[1])+.5,np.arange(BX[2],BX[3])+.5);z=cv2.resize(base(X,F,a).astype('float32'),(3600,2900),interpolation=cv2.INTER_CUBIC);z=gf(z,6)
    def ru(s,sd):q=bl(s,sd);return (q-q.mean())/q.std()
    fw=cv2.resize(cv2.GaussianBlur(__import__('suelo0').fill(FWS+GREENS+TEES),(0,0),5),(3600,2900))/255.
    n=ru(26,1)*.75+ru(9,2)*.28;n2=ru(30,3)*.34+ru(12,4)*.10;z=z+a_mano(X1,F1)
    A1=cv2.resize(agua,(3600,2900),interpolation=cv2.INTER_LINEAR)>127;dw=edt(~A1)-edt(A1);z=np.maximum(z,.35+.10*np.minimum(dw,16)+.02*np.clip(dw,0,60));z=z+(n*(1-fw)+n2*fw)*sm(0,14,dw);z=np.where(dw>0,np.maximum(z,.3+.05*np.minimum(dw,10)),z);cer=sm(70,8,dw) if 0 else 1-sm(6,90,dw)
    z=z*(1-cer*.35)+np.minimum(z,1.2+.07*np.clip(dw,0,90))*cer*.35
    np.savez('z1.npz',z=z.astype('float32'),dw=dw.astype('float32'));B=base(*np.meshgrid(C['lx'],C['lf']),C['b']);Q=base(*np.meshgrid(C['qx'],C['qf']),C['c']);np.savez('zl.npz',b=B.astype('float32'),c=Q.astype('float32'),lx=C['lx'],lf=C['lf'],qx=C['qx'],qf=C['qf']);print('cerca',z.min(),z.max(),'medio',B.min(),B.max(),'lejos',Q.min(),Q.max())
    h=lambda p:round(float(z[int(p[1]-BX[2]),int(p[0]-BX[0])]),1)
    for n_ in range(1,19):print(n_,'salida',h(HOLE[n_][0]),'green',h(GC[n_]),end=' · ')
    gy,gx=np.gradient(gf(z,1));V=np.clip(150+(gx*-.6+gy*.6)*220,0,255).astype('uint8')[::-1];cv2.imwrite('z1.jpg',cv2.resize(V,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    gy,gx=np.gradient(B/40);V=np.clip(150+(gx+-gy)*-90,0,255).astype('uint8')[::-1];cv2.imwrite('zl.jpg',cv2.resize(V,None,fx=3,fy=3))
