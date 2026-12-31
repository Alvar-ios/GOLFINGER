# baja del LiDAR público del USGS (EPT en S3) los puntos de un recuadro y los guarda en UTM 10N. Uso: ept.py <proyecto> <salida.npz> [profundidad máxima]
import sys,json,os,io,numpy as np,urllib.request,concurrent.futures as cf,time
import laspy
from pyproj import Transformer
P,OUT=sys.argv[1],sys.argv[2];MAXD=int(sys.argv[3]) if len(sys.argv)>3 else 99
B=f'https://s3-us-west-2.amazonaws.com/usgs-lidar-public/{P}/'
def get(u,n=4):
    for i in range(n):
        try:
            with urllib.request.urlopen(u,timeout=60) as r:return r.read()
        except Exception as e:
            if i==n-1:raise
            time.sleep(1.5*(i+1))
E=json.loads(get(B+'ept.json'));b=E['bounds']
# recuadro en UTM 10N (E, N)
from cfg import BOX
T=Transformer.from_crs(26910,3857,always_xy=True);TI=Transformer.from_crs(3857,26910,always_xy=True)
xs,ys=T.transform([BOX[0],BOX[1],BOX[0],BOX[1]],[BOX[2],BOX[2],BOX[3],BOX[3]]);Q=(min(xs),max(xs),min(ys),max(ys))
S=b[3]-b[0]
def hit(k):
    d,x,y,z=map(int,k.split('-'));s=S/2**d;x0=b[0]+x*s;y0=b[1]+y*s;return x0<Q[1] and x0+s>Q[0] and y0<Q[3] and y0+s>Q[2]
nodes={}
def walk(k):
    h=json.loads(get(B+f'ept-hierarchy/{k}.json'));sub=[]
    for q,c in h.items():
        if not hit(q):continue
        if c==-1:sub.append(q)
        elif c>0 and int(q.split('-')[0])<=MAXD:nodes[q]=c
    for q in sub:
        if q!=k:walk(q)
walk('0-0-0-0');print(P,'nodos',len(nodes),'puntos',sum(nodes.values()),'prof',max(int(k.split('-')[0]) for k in nodes),flush=True)
def one(k):
    L=laspy.read(io.BytesIO(get(B+f'ept-data/{k}.laz')));x=np.asarray(L.x);y=np.asarray(L.y);m=(x>=Q[0])&(x<=Q[1])&(y>=Q[2])&(y<=Q[3])
    if not m.any():return None
    e,n=TI.transform(x[m],y[m]);return np.c_[np.asarray(e)-BOX[0],np.asarray(n)-BOX[2],np.asarray(L.z)[m]].astype('float32'),np.asarray(L.classification)[m].astype('uint8'),np.asarray(L.return_number)[m].astype('uint8'),np.asarray(L.number_of_returns)[m].astype('uint8'),np.asarray(L.intensity)[m].astype('uint16')
R=[]
with cf.ThreadPoolExecutor(16) as ex:
    for i,r in enumerate(ex.map(one,sorted(nodes))):
        if r:R.append(r)
        if i%200==0:print(i,flush=True)
A=[np.concatenate([r[j] for r in R]) for j in range(5)];np.savez(OUT,p=A[0],c=A[1],r=A[2],n=A[3],i=A[4]);print('guardados',len(A[0]),np.unique(A[1],return_counts=True),A[0].min(0),A[0].max(0))
