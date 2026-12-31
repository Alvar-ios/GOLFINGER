# relieve lejano (teselas de alturas de Mapzen/Tilezen en AWS): rejilla de 40 m hasta 8 km y perfil del horizonte
import io,math,urllib.request,numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
from geo import *
import functools
@functools.lru_cache(None)
def tile(z,x,y):
    a=np.asarray(Image.open(io.BytesIO(urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png',timeout=40).read())).convert('RGB')).astype(float);return a[...,0]*256+a[...,1]+a[...,2]/256-32768
def alt(lo,la,z):
    n=2**z*256;px=(np.asarray(lo)+180)/360*n;r=np.radians(la);py=(1-np.log(np.tan(r)+1/np.cos(r))/math.pi)/2*n;x0,y0,x1,y1=int(px.min()//256),int(py.min()//256),int(px.max()//256),int(py.max()//256)
    M=np.vstack([np.hstack([tile(z,i,j) for i in range(x0,x1+1)]) for j in range(y0,y1+1)]);return map_coordinates(M,[py-y0*256-.5,px-x0*256-.5],order=1,mode='nearest')
if __name__=='__main__':
    for h in HO:
        k,fw,inv,L,a,w=marco(h);q=np.arange(-8000,8001,50.);X,F=np.meshgrid(q,q);Z=alt(*inv(X,F+L/2),12)
        c=np.arange(-300,300,10)+.5;C,D=np.meshgrid(c,np.arange(-240,L+340,10));N=alt(*inv(C,D),14)
        t=np.arange(0,2*np.pi,np.pi/90);R=np.r_[np.arange(400,3000,60),np.arange(3000,40000,400)];A=alt(*inv(np.sin(t)[:,None]*R,np.cos(t)[:,None]*R+L/2),10 if h!=4 else 11);z0=N[24+int(L//20),30];E=np.degrees(np.arctan2(A-z0-2-R**2/1.49e7,R));np.savez_compressed(f'l{h}.npz',z=Z.astype('float32'),n=N.astype('float32'),hz=E.max(1).astype('float32'),rm=R[E.argmax(1)]);print(h,k,'cota',round(z0,1),'cerca',N.min().round(1),N.max().round(1),'8km',Z.min().round(),Z.max().round(),'horizonte máx',E.max().round(1),'hacia',int(np.degrees(t[E.max(1).argmax()])))
