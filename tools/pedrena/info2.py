import json,numpy as np
from get2 import TILES
FE=json.load(open('feat2.json'))
HL={int(f['tags']['ref']):np.array(f['pts'],float) for f in FE if f['kind']=='hole' and f['tags'].get('ref','').isdigit()}
t='R';Q=dict(np.load(f'q{t}.npz'));M=json.load(open(f'meta{t}.json'));x0,x1,f0,f1=TILES[t]
at=lambda k,x,f:float(Q[k][int(np.clip(f-f0,0,Q[k].shape[0]-1)),int(np.clip(x-x0,0,Q[k].shape[1]-1))])
for n in range(10,19):
    T=np.array(M['TEEP'][str(n)][2]);g=np.array(M['GCEN'][str(n)]);p=HL[n];d=(g-p[-2]);d/=np.hypot(*d);nr=np.array([d[1],-d[0]])
    bs={'der':0,'izq':0,'delante':0}
    for X in range(int(g[0])-26,int(g[0])+27,2):
        for F in range(int(g[1])-26,int(g[1])+27,2):
            v=np.array([X-g[0],F-g[1]])
            if at('bunker',X,F)>.5 and np.hypot(*v)<24:
                if np.dot(v,d)<-8:bs['delante']+=1
                else:bs['der' if np.dot(v,nr)>0 else 'izq']+=1
    L=np.hypot(*(g-T));fb={'der':0,'izq':0};wt={'der':0,'izq':0}
    for s in np.arange(30,L-30,4):
        c=T+(g-T)*s/L
        for o in range(-35,36,3):
            q=c+nr*o
            if at('bunker',*q)>.5:fb['der' if o>0 else 'izq']+=1
            if at('water',*q)>.5:wt['der' if o>0 else 'izq']+=1
    v1=p[1]-p[0];v2=p[-1]-p[-2];turn=np.degrees(np.arctan2(v1[0]*v2[1]-v1[1]*v2[0],v1@v2))
    print(n,'desnivel %.1f'%(at('h',*g)-at('h',*T)),'giro %.0f'%turn,'green',bs,'calle',fb,'agua',wt,'rumbo',np.degrees(np.arctan2(*(g-T))).round())
