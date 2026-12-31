# del LiDAR: terreno (0,5 m), copas y edificios. Rejilla: X de -100 a 2400, F de -150 a 1900
import numpy as np,cv2
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf,median_filter
L=np.load('l18.npz');p=L['p'];c=L['c'];R=2
X0,F0=0,0   # el origen de los puntos es la esquina de BOX
W,H=2500*R,2050*R
i=np.floor(p[:,0]*R).astype(int);j=np.floor(p[:,1]*R).astype(int);ok=(i>=0)&(i<W)&(j>=0)&(j<H)&(c!=7)&(c!=18)
i,j,z,c,r,n=i[ok],j[ok],p[ok,2],c[ok],L['r'][ok],L['n'][ok];k=j*W+i
def grid(m,op):
    g=np.full(W*H,np.nan,'float32')
    if op=='mean':s=np.bincount(k[m],z[m],W*H);q=np.bincount(k[m],minlength=W*H);g=np.where(q>0,s/np.maximum(q,1),np.nan)
    elif op=='max':g=np.full(W*H,-1e9,'float32');np.maximum.at(g,k[m],z[m]);g[g<-1e8]=np.nan
    elif op=='min':g=np.full(W*H,1e9,'float32');np.minimum.at(g,k[m],z[m]);g[g>1e8]=np.nan
    return g.reshape(H,W)
gr=grid(c==2,'mean');wa=grid(c==9,'mean')
print('suelo',np.isfinite(gr).mean(),'agua',np.isfinite(wa).mean(),'z agua',np.nanpercentile(wa,[1,10,50,90,99]))
g=np.where(np.isfinite(gr),gr,wa)
# rellenar huecos: vecino más cercano y suavizado progresivo solo en el hueco
m=np.isfinite(g);ii=edt(~m,return_distances=False,return_indices=True);f=g[tuple(ii)].astype('float32')
d=edt(~m);fs=f.copy()
for s in(24,12,6,3,1.5):
    a=gf(np.where(m,g,0).astype('float32'),s);b=gf(m.astype('float32'),s);v=a/np.maximum(b,1e-6);fs=np.where((~m)&(b>.02)&(d>s*.3),v,fs)
f=np.where(m,g,gf(np.where(m,g,fs),1.0)).astype('float32')
top=grid(np.ones(len(z),bool),'max');h=np.where(np.isfinite(top),top-f,0);h=np.clip(h,0,60).astype('float32')
np.savez_compressed('terr.npz',z=f,h=h,sea=np.isfinite(wa)&~np.isfinite(gr),dg=d.astype('float32'));print(f.shape,f.min(),f.max(),h.max())
sh=cv2.Sobel(gf(f,1.5),cv2.CV_32F,1,1);hs=np.clip(128+ (cv2.Sobel(gf(f,1.),cv2.CV_32F,1,0,ksize=3)*-.6+cv2.Sobel(gf(f,1.),cv2.CV_32F,0,1,ksize=3)*.6)*60,0,255).astype('uint8')
o=cv2.applyColorMap(np.clip(f*3.2,0,255).astype('uint8'),cv2.COLORMAP_VIRIDIS);o=(o*(hs[...,None]/160.)).clip(0,255).astype('uint8');cv2.imwrite('sombra.jpg',o[::-1][::2,::2]);cv2.imwrite('copas.jpg',np.clip(h*8,0,255).astype('uint8')[::-1][::2,::2])
