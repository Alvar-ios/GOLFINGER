import json,numpy as np
from get2 import TILES
FE=json.load(open('feat2.json'))
HL={int(f['tags']['ref']):np.array(f['pts']) for f in FE if f['kind']=='hole' and f['tags'].get('ref','').isdigit()}
for t,ns in (('P',range(1,8)),('Q',(8,9))):
    Q=dict(np.load(f'q{t}.npz'));M=json.load(open(f'meta{t}.json'));x0,x1,f0,f1=TILES[t]
    at=lambda k,x,f:float(Q[k][int(np.clip(f-f0,0,Q[k].shape[0]-1)),int(np.clip(x-x0,0,Q[k].shape[1]-1))])
    for n in ns:
        T=np.array(M['TEEP'][str(n)][2]);g=np.array(M['GCEN'][str(n)]);p=HL[n];d=(g-p[-2]);d/=np.hypot(*d);nrm=np.array([d[1],-d[0]]) # derecha
        # búnkeres cerca del green
        bs=[];ws=[]
        for X in range(int(g[0])-30,int(g[0])+31,2):
            for F in range(int(g[1])-30,int(g[1])+31,2):
                if at('bunker',X,F)>.5 and np.hypot(X-g[0],F-g[1])<26:bs.append('der' if np.dot([X-g[0],F-g[1]],nrm)>0 else 'izq')
                if at('water',X,F)>.5 and np.hypot(X-g[0],F-g[1])<40:ws.append('der' if np.dot([X-g[0],F-g[1]],nrm)>0 else 'izq')
        fb=[];L=np.hypot(*(g-T))
        for s in np.arange(150,L-50,4):
            c=T+(g-T)*s/L
            for o in range(-30,31,3):
                q=c+nrm*o
                if at('bunker',*q)>.5:fb.append(('der' if o>0 else 'izq',int(s)))
        # giro
        v1=p[1]-p[0];v2=p[-1]-p[-2];turn=np.degrees(np.arctan2(v1[0]*v2[1]-v1[1]*v2[0],v1@v2))
        print(n,'desnivel salida->green %.1f m'%(at('h',*g)-at('h',*T)),'giro %.0f (+izq)'%turn,'búnk green',dict(zip(*np.unique(bs,return_counts=True))) if bs else {},'agua',set(ws),'calle',sorted(set(fb))[:6])
