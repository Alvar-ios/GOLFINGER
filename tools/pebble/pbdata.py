# Pebble Beach Golf Links: tarjeta (golfpass / PGA Tour 2026) y geometría de OpenStreetMap. Yardas pasadas a metros.
import json,numpy as np
from cfg import *
Y=.9144
PAR=dict(zip(range(1,19),[4,5,4,4,3,5,3,4,4,4,4,3,4,5,4,4,3,5]))
HCP=dict(zip(range(1,19),[6,10,12,16,14,2,18,4,8,3,9,17,7,1,13,11,15,5]))
YN=[381,516,404,331,195,540,106,428,504,446,390,202,445,580,397,403,178,543]   # torneo (PGA Tour 2026), 6.989 yd: negras
YW=[378,509,397,333,189,498,107,416,483,444,370,202,401,559,393,400,182,541]   # Blue, 6.802 yd: blancas
YY=[349,491,381,308,145,490,98,388,463,428,349,187,390,545,375,378,176,531]    # Gold, 6.472 yd: amarillas
YR=[310,358,285,197,111,420,87,349,350,338,298,126,295,446,247,312,142,454]    # Red, 5.125 yd: rojas
assert (sum(YN),sum(YW),sum(YY),sum(YR),sum(PAR.values()))==(6989,6802,6472,5125,72)
FE=json.load(open('feat2.json'))
from shapely.geometry import Polygon,Point,LineString
COURSE=np.array([f['pts'] for f in FE if f['kind']=='course' and 'Pebble' in f['tags'].get('name','')][0]);CP=Polygon(COURSE).buffer(0)
HOLE={int(f['tags']['ref']):np.array(f['pts'],float) for f in FE if f['kind']=='hole' and 'name' not in f['tags']}
inC=lambda p,m=0:CP.buffer(m).contains(Point(np.array(p)[:-1].mean(0)))
GREENS=[np.array(f['pts'],float) for f in FE if 'green' in f['kind'] and len(f['pts'])>3 and inC(f['pts'],5)]
TEES=[np.array(f['pts'],float) for f in FE if f['kind']=='tee' and len(f['pts'])>3 and inC(f['pts'],8)]
FWS=[np.array(f['pts'],float) for f in FE if 'fairway' in f['kind'] and len(f['pts'])>3 and inC(f['pts'],5)]
BKS=[np.array(f['pts'],float) for f in FE if f['kind']=='bunker' and len(f['pts'])>3 and inC(f['pts'],12)]
def gof(n):
    e=HOLE[n][-1];return min(GREENS,key=lambda g:Polygon(g).distance(Point(e))+.01*np.hypot(*(g.mean(0)-e)))
GREEN={n:gof(n) for n in HOLE};GC={n:np.array(Polygon(g).centroid.coords[0]) for n,g in GREEN.items()}
Lp=lambda p:float(np.hypot(*np.diff(np.array(p),axis=0).T).sum())
if __name__=='__main__':
    print(len(GREENS),len(TEES),len(FWS),len(BKS),sorted(HOLE))
    import collections
    print(collections.Counter(json.dumps(f['tags']) for f in FE if f['kind']=='tee').most_common(12))
    for n in range(1,19):
        p=HOLE[n].copy();p[-1]=GC[n];print(n,'línea',round(Lp(p)),'tarjeta N/B/A/R',[round(q[n-1]*Y) for q in(YN,YW,YY,YR)],'green m2',round(Polygon(GREEN[n]).area),'nº tees cerca',sum(1 for t in TEES if LineString(np.vstack([p[0]+(p[0]-p[1])/np.hypot(*(p[0]-p[1]))*40,p[0],p[1]])).distance(Point(t.mean(0)))<16))
