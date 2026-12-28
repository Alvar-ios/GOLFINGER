import numpy as np, json, os
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates
F=np.float32
def S(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def lerp(a,b,t):return a+(b-a)*t
def rmax(a,b,r):
    if np.isscalar(r) and r<=0:return np.maximum(a,b)
    return np.minimum(np.maximum(a,b),-r)+np.sqrt(np.maximum(a+r,0)**2+np.maximum(b+r,0)**2)
def rmin(a,b,r):return -rmax(-a,-b,r)
def smin(a,b,k):h=np.maximum(k-np.abs(a-b),0)/k;return np.minimum(a,b)-h*h*k*.25
def smax(a,b,k):return -smin(-a,-b,k)
# curva cerrada suave por puntos (Catmull-Rom centrípeta); un punto [x,y,1] es esquina viva
def curva(P,n=14):
    P=[(*p,0) if len(p)==2 else p for p in P];N=len(P);o=[]
    for i in range(N):
        p0,p1,p2,p3=[np.array(P[(i+k)%N][:2],float) for k in(-1,0,1,2)]
        if P[i][2]:p0=2*p1-p2
        if P[(i+1)%N][2]:p3=2*p2-p1
        t0=0;t1=t0+np.linalg.norm(p1-p0)**.5;t2=t1+np.linalg.norm(p2-p1)**.5;t3=t2+np.linalg.norm(p3-p2)**.5
        for t in np.linspace(t1,t2,n,endpoint=False):
            A1=(t1-t)/(t1-t0)*p0+(t-t0)/(t1-t0)*p1;A2=(t2-t)/(t2-t1)*p1+(t-t1)/(t2-t1)*p2;A3=(t3-t)/(t3-t2)*p2+(t-t2)/(t3-t2)*p3
            B1=(t2-t)/(t2-t0)*A1+(t-t0)/(t2-t0)*A2;B2=(t3-t)/(t3-t1)*A2+(t-t1)/(t3-t1)*A3;o.append((t2-t)/(t2-t1)*B1+(t-t1)/(t2-t1)*B2)
    return np.array(o)
def poli(Q,X,Y):  # distancia con signo a un polígono, negativa dentro
    X=np.asarray(X,float);Y=np.asarray(Y,float);d=np.full(X.shape,1e9);s=np.zeros(X.shape,bool);n=len(Q)
    for i in range(n):
        a=Q[i];b=Q[(i+1)%n];e=b-a;L=e@e
        if L<1e-12:continue
        wx=X-a[0];wy=Y-a[1];t=np.clip((wx*e[0]+wy*e[1])/L,0,1);d=np.minimum(d,(wx-e[0]*t)**2+(wy-e[1]*t)**2)
        if a[1]!=b[1]:c=((a[1]>Y)!=(b[1]>Y))&(X<(b[0]-a[0])*(Y-a[1])/(b[1]-a[1])+a[0]);s^=c
    return np.where(s,-1,1)*np.sqrt(d)
forma=lambda P,X,Y,n=14:poli(curva(P,n),X,Y)
recta=lambda P,X,Y:poli(np.array(P,float),X,Y)
def capsula(X,Y,Z,a,b,ra,rb=None):
    rb=ra if rb is None else rb;a=np.array(a,float);b=np.array(b,float);e=b-a;L=e@e;t=np.clip(((X-a[0])*e[0]+(Y-a[1])*e[1]+(Z-a[2])*e[2])/L,0,1)
    return np.sqrt((X-a[0]-e[0]*t)**2+(Y-a[1]-e[1]*t)**2+(Z-a[2]-e[2]*t)**2)-lerp(ra,rb,t)
def cilindro(X,Y,Z,a,d,r,t0,t1,fil=1):  # eje a+t·d
    a=np.array(a,float);d=np.array(d,float);d/=np.linalg.norm(d);t=(X-a[0])*d[0]+(Y-a[1])*d[1]+(Z-a[2])*d[2]
    q=np.sqrt(np.maximum((X-a[0]-d[0]*t)**2+(Y-a[1]-d[1]*t)**2+(Z-a[2]-d[2]*t)**2,0));return rmax(q-r,np.maximum(t0-t,t-t1),fil)
def caja(X,Y,Z,c,U,h,r=1):  # U: 3 ejes unitarios, h: semilados
    q=[]
    for u,k in zip(U,h):q.append(np.abs((X-c[0])*u[0]+(Y-c[1])*u[1]+(Z-c[2])*u[2])-k+r)
    m=np.maximum;return np.sqrt(m(q[0],0)**2+m(q[1],0)**2+m(q[2],0)**2)+np.minimum(m(q[0],m(q[1],q[2])),0)-r
def norma(g,h):
    a,b,c=np.gradient(g,h);return g/np.maximum(np.sqrt(a*a+b*b+c*c),1e-3)
class Malla:
    def __init__(s,x,y,z,h):
        s.h=h;s.o=(x[0],y[0],z[0]);ax=[np.arange(a,b+h,h,dtype=F) for a,b in(x,y,z)];s.ax=ax
        s.X=ax[0][:,None,None];s.Y=ax[1][None,:,None];s.Z=ax[2][None,None,:]
    def saca(s,f,T=None):
        f=np.broadcast_to(f,[len(a) for a in s.ax]).astype(F);v,t,_,_=marching_cubes(f,0,gradient_direction='ascent')
        # normales suaves sobre el campo filtrado con ventana de ±0.8 pasos
        g=[(map_coordinates(f,(v+d).T,order=1,mode='nearest')-map_coordinates(f,(v-d).T,order=1,mode='nearest')) for d in np.eye(3)*.8]
        n=np.stack(g,1);n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);p=v*s.h+np.array(s.o)
        if T is not None:p=p@T.T;n=n@T.T
        a,b,c=p[t[:,0]],p[t[:,1]],p[t[:,2]]
        if (np.einsum('ij,ij->i',np.cross(b-a,c-a),n[t[:,0]])).mean()<0:t=t[:,::-1]
        return p.astype(F),n.astype(F),t.astype(np.uint32)
def guarda(nom,partes,meta):
    B=bytearray();J=[]
    for k,(p,n,t) in partes.items():
        J.append(dict(n=k,o=len(B),v=len(p),t=len(t)));B+=p.tobytes()+n.tobytes()+t.tobytes()
    open(f'm/{nom}.bin','wb').write(B);json.dump(dict(p=J,**meta),open(f'm/{nom}.json','w'));print(nom,[(q['n'],q['v'],q['t']) for q in J],flush=True)

def lija(p,t,n=8,l=.5,m=-.53,fijo=None):  # suavizado de Taubin: quita el escalón de la rejilla sin encoger
    from scipy.sparse import coo_matrix
    N=len(p);i=np.concatenate([t[:,0],t[:,1],t[:,2]]);j=np.concatenate([t[:,1],t[:,2],t[:,0]]);A=coo_matrix((np.ones(len(i)*2,F),(np.concatenate([i,j]),np.concatenate([j,i]))),shape=(N,N)).tocsr();A.data[:]=1;g=np.asarray(A.sum(1)).ravel();q=p.astype(np.float64)
    for _ in range(n):
        for k in(l,m):
            d=(A@q)/g[:,None]-q
            if fijo is not None:d*=fijo[:,None]
            q=q+k*d
    a,b,c=q[t[:,0]],q[t[:,1]],q[t[:,2]];f=np.cross(b-a,c-a);n=np.zeros_like(q)
    for k in range(3):np.add.at(n,t[:,k],f)
    n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12);return q.astype(F),n.astype(F)
