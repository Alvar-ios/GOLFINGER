import cv2,json,numpy as np,sys;sys.path.insert(0,'../g19')
from get import grid
from get2 import TILES,E0,N0
F=json.load(open('feat.json'));K=4
col=dict(hole=(0,0,255),green=(0,255,0),tee=(0,140,255),bunker=(255,0,255),fairway=(0,255,255),water=(255,170,0),pin=(255,255,255),rough=(120,120,120))
for t,(a,b,c,d) in TILES.items():
    I=cv2.imread(f'p{t}.jpg')
    for f in F:
        k=f['tags'].get('golf') or f['tags'].get('natural')
        if k not in col:continue
        P=np.array([[(x-E0-a)*K,(d-(y-N0))*K] for x,y in f['pts']],'int32')
        if len(P)==1:cv2.circle(I,tuple(P[0]),8,col[k],3);continue
        cv2.polylines(I,[P],k!='hole',col[k],3 if k!='hole' else 4,cv2.LINE_AA)
        if k=='hole':cv2.putText(I,f['tags'].get('ref','?'),tuple(P[0]),0,2.2,(0,0,255),5)
    cv2.imwrite(f'o{t}.jpg',cv2.resize(grid(I,a,d,K,50),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
