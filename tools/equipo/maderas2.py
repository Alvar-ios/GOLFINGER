# Maderas de una pieza: planta real (calcada), corona y suela como dos superficies continuas y cuello fundido al talón
from maderas import corta,recta as _r
from sdf import *
import json,sys,cv2
def planta(n,sx=1,sz=1):return np.array(json.load(open(f'bl/pl_{n}.json')))*[sx,sz]
class Mad:  # secciones de talón a punta que cambian de forma continua de la cara a la cola: cuerda de la planta, perfil de la corona y perfil de la suela
    def __init__(s,plan,L=10.5,yc=31,b0=37,b1=26,kx=.09,T0=61,Tb=33,Lb=10,pT=1.7,a=2.1,b=2.0,c=2.2,e=1.4,hx=-28,hz=15,lie=57,r=6.4,hh=88,k=16,t0=52,bul=290,rol=290,rf=2.6,zf=20,kf=.72,wf=8,cT=.012,rp=3.5,Rc=13,ins=2.6):
        s.__dict__.update({k_:v for k_,v in locals().items() if k_!='s'});l=lie*np.pi/180;s.d=np.array([-np.cos(l),np.sin(l),0]);s.A=np.array([hx,0,hz]);s.t=np.tan(L*np.pi/180);x,z=plan.T;s.zl=z.max()
        from scipy.ndimage import gaussian_filter1d as gf
        zs=np.linspace(0,1,400);zs=s.zl*(1-(1-zs)**2)  # más muestras hacia la cola
        P=np.concatenate([plan,plan[:1]]);lo=[];hi=[]
        for q in zs:
            c_=[]
            for (x0,z0),(x1,z1) in zip(P[:-1],P[1:]):
                if (z0-q)*(z1-q)<=0 and z0!=z1:c_.append(x0+(x1-x0)*(q-z0)/(z1-z0))
            lo.append(min(c_) if c_ else np.nan);hi.append(max(c_) if c_ else np.nan)
        lo,hi=np.array(lo),np.array(hi);ok=~np.isnan(lo);s.zs=zs[ok];s.xm=(lo+hi)[ok]/2;s.hw=np.maximum((hi-lo)[ok]/2,.4)
    def zz(s,z):u=np.maximum(s.zf-z,0);q=np.where(z<s.zf,s.zf-u*(1-(1-s.kf)*u/(u+s.wf)),z);return 3.2+1.6*np.logaddexp(0,(q-3.2)/1.6)
    def cint(s,x,z):return lerp(s.b0,s.b1,S(-10,s.zl,z))+s.kx*x*(1-.55*S(20,s.zl,z))
    def alto(s,z):u=np.clip((z-s.zl*.17)/(s.zl*.83),0,1.1);return s.T0-(s.T0-s.Tb)*u**s.pT-s.cT*np.maximum(s.zl*.19-z,0)**2
    def bajo(s,z):u=np.clip((z-s.zl*.3)/(s.zl*.7),0,1.1);return s.Lb*u**1.6+.012*np.maximum(9-z,0)**2
    def cara(s,x,y):return (y-s.yc)*s.t+x**2/(2*s.bul)+(y-s.yc)**2/(2*s.rol)
    def malla(s,h=.55,bump=None,extra=None,solo=False,LJ=14):
        xs=s.plan[:,0];zs=s.plan[:,1];tip=s.A+s.d*s.hh;M=Malla((min(xs.min(),tip[0]-9)-3,xs.max()+4),(-3,max(tip[1]+7,s.T0+5)),(-10,zs.max()+4),h);X,Y,Z=M.X,M.Y,M.Z;x2,z2=np.broadcast_arrays(X[:,0,:],Z[:,0,:])
        q=s.zz(z2);r=(np.abs(x2-np.interp(q,s.zs,s.xm))/np.interp(q,s.zs,s.hw))[:,None,:].astype(F);dp=poli(s.plan,x2,q)[:,None,:].astype(F);B=s.cint(x2,z2)[:,None,:].astype(F);T=s.alto(z2)[:,None,:].astype(F);W=s.bajo(z2)[:,None,:].astype(F)
        we=S(s.zl*.45,s.zl*.85,z2)[:,None,:];fs=(1-we*(1-np.sqrt(1-(1-np.clip(-dp/s.Rc,0,1))**2))).astype(F);up=np.maximum(Y-B,0)/np.maximum((T-B)*fs,.5);dn=np.maximum(B-Y,0)/np.maximum((B-W)*fs,.5);f=norma(np.where(Y>=B,r**s.a+up**s.b,r**s.c+dn**s.e)-1,h).astype(F);f=rmax(np.clip(f,-60,60),dp-.3,1.4);G=f
        f=rmax(f,(s.cara(X,Y)-Z)*np.cos(np.arctan(s.t)),s.rf);H=capsula(X,Y,Z,s.A+s.d*s.t0,s.A+s.d*(s.hh+20),s.r,s.r);f=smin(f,H.astype(F),s.k)
        q=(X-s.A[0])*s.d[0]+(Y-s.A[1])*s.d[1]+(Z-s.A[2])*s.d[2];f=rmax(f,q-s.hh,.3)
        if bump is not None:f=f-bump(x2,z2)[:,None,:].astype(F)*S(0,-4,Y-B)
        if extra:f=extra(f,X,Y,Z)
        p,n,t=M.saca(f)
        if solo:return p
        p,n=lija(p,t,LJ);return p,n,t,map_coordinates(G,((p-np.array(M.o))/h).T,order=1,mode='nearest')
# ---- ajuste a las fotos
def vista(P,x,N0,U0):  # acimut, altura, giro, escala, dx, dy, perspectiva
    N0=np.array(N0,float);U0=np.array(U0,float);X=np.cross(U0,N0);N=N0+np.tan(x[0])*X+np.tan(x[1])*U0;N/=np.linalg.norm(N);U=U0-U0@N*N;U/=np.linalg.norm(U);X=np.cross(U,N);c,s=np.cos(x[2]),np.sin(x[2]);B=np.stack([c*X+s*U,-s*X+c*U,N]);q=P@B.T;k=x[3]/(1-x[6]*.001*q[:,2]);return np.stack([q[:,0]*k+x[4],-q[:,1]*k+x[5]],1)
def masc(P,x,N0,U0,sh,K=2):
    q=(vista(P,x,N0,U0)*K).astype(int);h,w=sh[0]*K,sh[1]*K;ok=(q[:,0]>=0)&(q[:,0]<w)&(q[:,1]>=0)&(q[:,1]<h);m=np.zeros((h,w),'u1');m[q[ok,1],q[ok,0]]=255;return cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((11,11),'u1'))
VI=dict(arriba=((0,1,0),(1,0,0)),cara=((0,0,-1),(0,1,0)),lado=((1,0,0),(0,1,0)))
# ---- los seis palos
def hace(nom,m,corte=0,bump=None,extra=None,h=.42):
    p,n,t,g=m.malla(h,bump,extra);co,su=corta(p,n,t,p[:,1]-m.cint(p[:,0],p[:,2])-(corte(p[:,2]) if callable(corte) else corte));zv=m.cara(p[:,0],p[:,1]);bg=m.yc>25
    e=.5;q=p[np.abs(zv-p[:,2])<.35];G=np.zeros((400,220),'u1');G[((q[:,0]+100)/e).astype(int),((q[:,1]+10)/e).astype(int)]=255;G=cv2.morphologyEx(G,cv2.MORPH_CLOSE,np.ones((7,7),'u1'));k_=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(13 if bg else 8)+1,)*2)
    G=cv2.erode(G,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(2*m.ins/e)+1,)*2));G=cv2.morphologyEx(G,cv2.MORPH_OPEN,k_);D_=cv2.distanceTransform(G,cv2.DIST_L2,5)-cv2.distanceTransform(255-G,cv2.DIST_L2,5);D_=cv2.GaussianBlur(D_,(0,0),3)
    sd=map_coordinates(D_*e,[(p[:,0]+100)/e,(p[:,1]+10)/e],order=1,mode='nearest');ca,_=corta(p,n,t,np.minimum(sd,1.0-np.abs(zv-p[:,2])));q=ca[0].copy();q[:,2]-=.06;ca=(q,ca[1],ca[2])
    guarda(nom,dict(cuerpo=(p,n,t),corona=co,suela=su,cara=ca),dict(A=m.A.tolist(),d=m.d.tolist(),r=m.r,hz=m.hh,L=float(np.degrees(np.arctan(m.t))),yc=m.yc,bul=m.bul))
DR=dict(L=10.5,yc=31,hz=14,hh=92);CA=dict(ins=1.8,Rc=9,zf=15,wf=7,rp=2.6,L=15,yc=18.5,hz=12.5,hh=80,t0=42,r=6.2)
TB=[(-27,23,.42,22),(-16,20.5,.30,22),(-6,19.5,.16,20),(24,19.5,-.16,20),(35,21,-.30,22),(46,25,-.42,22)]
def turb(f,X,Y,Z,LT,k=1,y0=30):  # aletas alargadas en la corona, junto a la cara
    for (x,z,a,l) in LT:
        x,z,l=x*k,z*k,l*k;ca,sa=np.cos(a),np.sin(a);u=(X-x)*ca+(Z-z)*sa;v=-(X-x)*sa+(Z-z)*ca;w=S(-l*.30,-l*.30+2.5,v)*(1-S(-l*.1,l*.72,v))*np.exp(-(np.where(u>0,u/1.1,u/3.6))**2);f=f-1.5*w.astype(F)*(Y>y0)
    return f
rnd=lambda P,r:np.array(__import__('hierros3').redondea(P,r))
def b410(x,z,s=1):q=poli(rnd([(-19*s,21*s),(27*s,21*s),(17*s,104*s),(-9*s,104*s)],5*s),x,z);return .8*S(.5,-.5,q)
def bgt(x,z):
    q=np.minimum(poli(rnd([(-11,27),(-45,33),(-42,54),(-15,82),(-11,74)],2.5),x,z),poli(rnd([(19,27),(52,33),(50,58),(23,86),(19,76)],2.5),x,z));r=poli(rnd([(-36,16.8),(44,16.8),(41,20.6),(-33,20.6)],1.6),x,z);return -1.1*S(.7,-.7,q)-1.7*S(.5,-.5,r)
FN2=dict(
 f410=lambda:hace('f410',Mad(planta('rd'),**DR,b0=35.5,b1=21.5,kx=.03,T0=64.5,Tb=27.5,Lb=13,pT=1.15,b=2.0,e=1.42,c=2.2,hx=-34.5,k=18,lie=58.5),-7,b410,lambda f,X,Y,Z:turb(f,X,Y,Z,TB)),
 gta6=lambda:hace('gta6',Mad(planta('fd'),**DR,b0=37.5,b1=25,kx=.07,T0=61.5,Tb=30,Lb=11,pT=1.3,b=1.65,e=1.5,c=2.45,hx=-35.5,k=16,lie=58.5),0,bgt),
 freezer=lambda:hace('freezer',Mad(planta('bd'),**DR,b0=36.5,b1=27,kx=.05,T0=64,Tb=33,Lb=9.5,pT=1.3,b=1.7,e=1.3,c=2.2,hx=-35,k=16,lie=57.5)),
 f410m=lambda:hace('f410m',Mad(planta('rm'),**CA,b0=24.8,b1=14.4,kx=.05,T0=40.8,Tb=18.5,Lb=3.7,pT=1.28,b=2.2,e=1.4,c=2.55,hx=-33,k=17,lie=56),-5,lambda x,z:b410(x,z,.80),lambda f,X,Y,Z:turb(f,X,Y,Z,TB,.86,18)),
 gta6m=lambda:hace('gta6m',Mad(planta('fd',.87,.78),**CA,b0=24.5,b1=14.5,kx=.05,T0=39.5,Tb=18.5,Lb=4.5,pT=1.3,b=1.9,e=1.45,c=2.5,hx=-33,k=16,lie=56.5),0,lambda x,z:bgt(x*1.16,z*1.26)),
 freezerm=lambda:hace('freezerm',Mad(planta('bd',.90,.82),**CA,b0=24.5,b1=14.8,kx=.04,T0=39.5,Tb=19,Lb=4.2,pT=1.35,b=1.9,e=1.42,c=2.3,hx=-33,k=16,lie=56.5),lambda z:1+13*(1-S(-2,12,z))))
if __name__=='__main__':
    for k in sys.argv[1:] or FN2:FN2[k]()
