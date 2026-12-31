# coloca cada barra en la salida real que mejor cuadra con la tarjeta
from pbdata import *
import cv2
def place():
    OUT={}
    for n in range(1,19):
        p=HOLE[n].copy();p[-1]=GC[n];u=(p[1]-p[0])/np.hypot(*(p[1]-p[0]));nr=np.array([u[1],-u[0]]);O=[]
        for lab,q in(('R',YR),('A',YY),('B',YW),('N',YN)):
            D=q[n-1]*Y;best=None
            for t in TEES:
                P=Polygon(t);r=cv2.minAreaRect(t[:-1].astype('float32'));bx=cv2.boxPoints(r);e0,e1=bx[1]-bx[0],bx[2]-bx[1];a=(e0 if np.hypot(*e0)>np.hypot(*e1) else e1);L=np.hypot(*a);a=a/L;c=np.array(P.centroid.coords[0])
                for s in np.arange(-max(0,L/2-3),max(0,L/2-3)+.1,1.5):
                    x=c+a*s
                    if not P.contains(Point(x)):continue
                    # tramo del hoyo en el que cae
                    for k in range(1,len(p)):
                        w=(p[k]-p[k-1])/np.hypot(*(p[k]-p[k-1]));al=(x-p[k-1])@w;lat=abs((x-p[k-1])@np.array([w[1],-w[0]]))
                        if al<-45 and k==1 or al<-1 and k>1 or al>np.hypot(*(p[k]-p[k-1])) or lat>30:continue
                        l=Lp(np.vstack([x,p[k:]]));sc=abs(l-D)+.22*max(0,lat-6)
                        if best is None or sc<best[0]:best=(sc,x,l-D,lat)
            if best and abs(best[2])<9:O.append((lab,best[1],round(best[2]),round(best[3]),'osm'))
            else:
                # sin salida ahí: sobre la línea, a la distancia de la tarjeta
                r=D
                for k in range(len(p)-1,0,-1):
                    l=np.hypot(*(p[k]-p[k-1]))
                    if r<=l or k==1:x=p[k]+(p[k-1]-p[k])/l*r;break
                    r-=l
                O.append((lab,x,0,0,'LINEA (osm más cercana %s)'%(None if best is None else round(best[2]))))
        OUT[n]=O
    return OUT
if __name__=='__main__':
    for n,o in place().items():print(n,[(a,tuple(b.round().astype(int).tolist()),d,l,k) for a,b,d,l,k in o])
