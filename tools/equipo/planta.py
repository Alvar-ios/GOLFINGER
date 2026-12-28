# planta de cada madera: contorno real visto desde arriba, sin el cuello, suavizado con pocos armónicos (sin ondas)
import cv2,numpy as np,json
def planta(n,W,corte,arm=6,gira=0,talon=None):
    m=cv2.imread(f'mk/{n}.png',0);m=cv2.resize(m,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC);m=(cv2.GaussianBlur(m,(0,0),3)>127).astype('u1');h,w=m.shape
    if gira:M=cv2.getRotationMatrix2D((w/2,h/2),gira,1);m=cv2.warpAffine(m*255,M,(w,h))>127;m=m.astype('u1')
    # ancho por filas: el cuello es la zona estrecha de abajo
    an=m.sum(1);ys=np.where(an>0)[0];mx=an.max();y1=[y for y in ys if y>an.argmax() and an[y]<corte*mx][0];c,_=cv2.findContours(m[:y1].copy(),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(c,key=cv2.contourArea)[:,0,:].astype(float);c=c[c[:,1]<y1-3]
    e=W/(c[:,0].max()-c[:,0].min());z=(c[:,0]-c[:,0].min())*e;x=-(c[:,1])*e;ym=x.max()-.0;x=x-(x.max()+x.min())/2;P=np.stack([x,z],1)
    return P
def suave(P,arm=7,extra=[]):  # radio(ángulo) alrededor del centro, por mínimos cuadrados con pocos armónicos
    P=np.concatenate([P[::6],np.repeat(np.array(extra,float).reshape(-1,2),14,0)]) if len(extra) else P[::6];c=np.array([(P[:,0].max()+P[:,0].min())/2,np.median(P[:,1])*.0+(P[:,1].max()+P[:,1].min())/2]);d=P-c;t=np.arctan2(d[:,1],d[:,0]);r=np.hypot(d[:,0],d[:,1]);A=np.concatenate([[np.ones_like(t)],*[[np.cos(k*t),np.sin(k*t)] for k in range(1,arm+1)]]).T;R=np.diag([0]+[.02*k**3 for k in range(1,arm+1) for _ in(0,1)]);q=np.linalg.solve(A.T@A+R,A.T@r);u=np.linspace(-np.pi,np.pi,240,endpoint=False);B=np.concatenate([[np.ones_like(u)],*[[np.cos(k*u),np.sin(k*u)] for k in range(1,arm+1)]]).T;s=B@q;return np.stack([c[0]+s*np.cos(u),c[1]+s*np.sin(u)],1),c
if __name__=='__main__':
    I=np.full((620,2000,3),255,'u1')
    for i,(n,W,co) in enumerate([('rd_arriba',118,.30),('fd_arriba',118,.30),('bd_arriba',112,.30),('rm_arriba',92,.30)]):
        P=planta(n,W,co);x0=P[:,0].min();print(n,'talón',P[P[:,0]<x0+1].round(1)[[0,-1]].tolist(),'punta',round(P[:,0].max(),1),'frente z en x=0',P[np.abs(P[:,0])<1][:,1].round(1).tolist()[:3])
        Q,c=suave(P,8);f=lambda A:np.stack([60+i*500+A[:,1]*3.6,290-A[:,0]*3.6],1)
        cv2.polylines(I,[(f(P)*8).astype(int)],False,(160,160,160),3,cv2.LINE_AA,3);cv2.polylines(I,[(f(Q)*8).astype(int)],True,(0,0,255),1,cv2.LINE_AA,3);json.dump(Q.round(2).tolist(),open(f'bl/pl_{n[:2]}.json','w'))
    cv2.imwrite('/tmp/pl.png',I)
