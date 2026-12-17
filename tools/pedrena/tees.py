import json,numpy as np,cv2,sys;sys.path.insert(0,'../g19')
from get import grid
from get2 import TILES
F=json.load(open('feat2.json'))
H={int(f['tags']['ref']):np.array(f['pts']) for f in F if f['kind']=='hole' and f['tags'].get('ref','').isdigit()}
card={1:[266,298,331,331],2:[155,181,190,190],3:[267,350,357,357],4:[324,357,394,394],5:[261,274,287,287],6:[299,373,380,380],7:[126,146,154,154],8:[289,328,349,349],9:[366,434,434,434]}
def L(p):return sum(np.hypot(*(p[i+1]-p[i])) for i in range(len(p)-1))
def place(p,d):
    rest=L(p[1:]);u=p[0]-p[1];u/=np.hypot(*u);need=d-rest  # distance from point to p[1]
    return p[1]+u*need
out={}
for n in range(1,10):
    p=H[n];out[n]=[place(p,d).round(1).tolist() for d in card[n][:3]]
    print(n,out[n],'ext white',round(card[n][2]-L(p),1))
json.dump(out,open('tee_ext.json','w'))
for t,(a,b,c,d) in TILES.items():
    I=cv2.imread(f'p{t}.jpg');K=4
    for n,ps in out.items():
        for q,cc in zip(ps,[(0,0,255),(0,220,255),(255,255,255)]):
            x,y=int((q[0]-a)*K),int((d-q[1])*K)
            if 0<=x<I.shape[1] and 0<=y<I.shape[0]:cv2.circle(I,(x,y),10,cc,4);cv2.putText(I,str(n),(x+12,y),0,1.6,cc,4)
        P=np.array([[(x-a)*K,(d-y)*K] for x,y in H[n]],'int32');cv2.polylines(I,[P],False,(0,0,255),3)
    cv2.imwrite(f'te{t}.jpg',cv2.resize(grid(I,a,d,K,50),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
