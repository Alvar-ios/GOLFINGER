# capas a 2 m del recuadro de trabajo: agua, bosque, roca y altura detallada
import numpy as np,cv2
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
from cfg import *
from dat import *
R=.5;H,W=int((BX[3]-BX[2])*R),int((BX[1]-BX[0])*R)
P=lambda p:np.round(np.array([((a-BX[0])*R-.5,(b-BX[2])*R-.5) for a,b in p])*8).astype('int32')
def fill(ps):
    m=np.zeros((H,W),'uint8')
    for p in ps:cv2.fillPoly(m,[P(p)],255,cv2.LINE_AA,3)
    return m
def line(ps,w):
    m=np.zeros((H,W),'uint8')
    for p in ps:cv2.polylines(m,[P(p)],False,255,max(1,int(round(w*R))),cv2.LINE_AA,3)
    return m
S=np.load('sat.npz')['m'].astype('float32');r,g,b,n=[S[...,i] for i in range(4)];nd=(n-r)/(n+r+1);br=(r+g+b)/3
agua=fill([A_(f) for f in K('water') if f['tags'].get('name') in('Bow River','Spray River') or (len(f['pts'])==243 and not f['tags'].get('name')) or 2100<f['pts'][0][0]<2400 and 950<f['pts'][0][1]<1150]+[A_(f) for f in K('lateral_water_hazard') if not f['tags'].get('name')]);isl=fill([A_(f) for f in K('isla:water')]);agua=cv2.subtract(agua,isl)
if __name__=='__main__':
    print('ndvi',np.percentile(nd,[5,25,50,75,95]).round(2),'nir',np.percentile(n,[5,25,50,75,95]))
    for k,m in dict(bosque=fill([A_(f) for f in K('bosque')]),calle=fill(FWS),agua=agua,roca=fill([A_(f) for f in K('bare_rock')])).items():
        q=m>200;print(k,q.mean().round(3),'nd',np.percentile(nd[q],[10,50,90]).round(2),'nir',np.percentile(n[q],[10,50,90]).round(),'g',np.percentile(g[q],[10,50,90]).round(),'br',np.percentile(br[q],[10,50,90]).round())
