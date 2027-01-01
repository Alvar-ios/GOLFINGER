# Banff Springs (Stanley Thompson 18): tarjeta y geometría de OpenStreetMap. Yardas pasadas a metros.
import json,numpy as np
from cfg import *
from shapely.geometry import Polygon,Point,LineString
Y=.9144
PAR=dict(zip(range(1,19),[4,3,5,3,4,4,5,3,5,3,4,4,3,4,4,4,4,5]))
HCP=dict(zip(range(1,19),[9,15,3,13,5,11,1,17,7,10,12,8,16,2,4,14,18,6]))
YN=[414,171,528,192,424,373,602,150,501,218,417,442,225,440,475,414,374,578]
YW=[383,147,501,165,391,344,540,125,458,197,389,414,191,411,405,385,337,552]
YY=[353,127,465,79,359,307,517,91,407,128,357,390,149,354,405,348,314,457]
YR=[291,80,399,79,293,240,438,91,350,83,302,323,101,300,329,280,252,396]
assert (sum(YN),sum(YW),sum(YY),sum(YR),sum(PAR.values()))==(6938,6335,5607,4627,71)
FE=json.load(open('feat.json'));A_=lambda f:np.array(f['pts'],float)
K=lambda *k:[f for f in FE if f['kind'] in k]
COURSE=A_(K('course')[0]);CP=Polygon(COURSE).buffer(0)
HOLE={int(f['tags']['ref'].split('/')[0]):A_(f) for f in K('hole') if f['tags']['ref'].endswith('/18')}
HO9={int(f['tags']['ref'].split('/')[0]):A_(f) for f in K('hole') if f['tags']['ref'].endswith('/9')}
inC=lambda p,m=0:CP.buffer(m).contains(Point(np.array(p).mean(0)))
L18=[LineString(q) for q in HOLE.values()];L9=[LineString(q) for q in HO9.values()];mio=lambda p:(lambda P:min(P.distance(q) for q in L18)<min(P.distance(q) for q in L9)+.5)(Polygon(p).buffer(0) if len(p)>3 else LineString(p))   # el recorrido de 9 hoyos queda bajo la nieve
GREENS=[A_(f) for f in K('green') if inC(f['pts'],30) and mio(f['pts'])];TEES=[A_(f) for f in K('tee') if inC(f['pts'],60) and mio(f['pts'])]
FWS=[A_(f) for f in K('fairway') if len(f['pts'])>20 and mio(f['pts'])];FWI=[A_(f) for f in K('isla:fairway')];BKS=[A_(f) for f in K('bunker') if inC(f['pts'],30) and mio(f['pts'])]
def gof(n):
    e=HOLE[n][-1];return min(GREENS,key=lambda g:Polygon(g).distance(Point(e))+.01*np.hypot(*(g.mean(0)-e)))
GREEN={n:gof(n) for n in HOLE};GC={n:np.array(Polygon(g).centroid.coords[0]) for n,g in GREEN.items()}
Lp=lambda p:float(np.hypot(*np.diff(np.array(p),axis=0).T).sum())
if __name__=='__main__':
    print(len(GREENS),len(TEES),len(FWS),len(BKS))
    for n in range(1,19):
        p=HOLE[n].copy();p[-1]=GC[n];b=np.vstack([p,GREEN[n]]);print(n,PAR[n],'línea',round(Lp(p)),'N/B/A/R',[round(q[n-1]*Y) for q in(YN,YW,YY,YR)],'green',round(Polygon(GREEN[n]).area),'caja',b.min(0).round().astype(int),b.max(0).round().astype(int))
