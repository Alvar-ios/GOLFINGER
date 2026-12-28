# La cabeza de una sola pieza: un contorno continuo (hoja + cuello) y dos superficies, delantera y trasera, que giran poco a poco de la cara al cilindro del cuello.
from sdf import *
import cv2,sys
def spl(P,n=30):  # spline cúbica por puntos: curvatura continua, sin tramos
    from scipy.interpolate import make_interp_spline,splprep,splev
    P=np.array(P,float);L=np.linalg.norm(np.diff(P,axis=0),axis=1);w=np.ones(len(P));w[:3]=w[-3:]=30
    tck,u=splprep(P.T,s=.012*len(P),k=3,w=w);return np.array(splev(np.linspace(0,1,n*len(P)),tck)).T
def bsp(Q,n=12):  # B-spline cúbica: nunca ondula más que sus puntos de control
    Q=np.array(Q,float);t=np.linspace(0,1,n,endpoint=False)[:,None];o=[]
    for a,b,c,d in zip(Q[:-3],Q[1:-2],Q[2:-1],Q[3:]):o.append((a*(1-t)**3+b*(3*t**3-6*t**2+4)+c*(-3*t**3+3*t**2+3*t+1)+d*t**3)/6)
    return np.concatenate(o)
def contorno(P,lie,xg,r,hz):  # hoja calcada de la foto; línea superior y suela se unen al cuello con una sola curva
    l=np.radians(lie);d=np.array([-np.cos(l),np.sin(l)]);n=np.array([np.sin(l),np.cos(l)]);A=np.array([xg,0.]);H=spl(P['p']);a,b=H[0],H[-1];ta=H[0]-H[12];ta/=np.linalg.norm(ta);tb=H[-1]-H[-13];tb/=np.linalg.norm(tb)
    def cruce(p,u,q,v):M_=np.array([u,-v]).T;return p+u*np.linalg.solve(M_,q-p)[0]
    c1=cruce(a,ta,A+n*r,d);c2=cruce(b,tb,A-n*r,d);j1,j2=P.get('j',(3.2,3.2));h1,h2=P.get('h',(12,13));top=(hz+16-(0))
    t1=(c1-A)@d;t2=(c2-A)@d;D1=np.linalg.norm(c1-a);D2=np.linalg.norm(c2-b)
    L1=[A+n*r+d*t for t in(top+8,top,top-10,t1+16,t1+10,t1+j2)]+[c1-ta*j1]+[c1-ta*q for q in np.linspace(j1+5,max(D1-1.2,j1+6),4)]
    L2=[c2-tb*q for q in np.linspace(max(D2-1.2,h1+4),h1+3,3)]+[(1-u)**2*(c2-tb*h1)+2*u*(1-u)*c2+u*u*(A-n*r+d*(t2+h2)) for u in(0,.2,.4,.6,.8,1)]+[A-n*r+d*t for t in(t2+h2+3,t2+h2+7,t2+h2+14,top-10,top,top+8)]
    return bsp(L1+list(H[::4])+L2)
LIJA=24
def pieza(nom,L,P,D,h=.4,lie=62,xg=-31.5,r=6.65,off=2.4,hz=62,t0=15,t1=37,q0=-1.5,q1=10,qk=1,tarr=0,wc=None,rf=.8,rt=1.2,rz=(8,42),ktop=.8,cono=.0,bis=None,mas=None,partes=None,zona=None,yr=(-5,60),zr=(-6,40),guardar=True):
    a=np.radians(L);c,s=np.cos(a),np.sin(a);l=np.radians(lie);d=np.array([-np.cos(l),np.sin(l),0]);C=contorno(P,lie,xg,r,hz)
    M=Malla((xg-hz*np.cos(l)-r*1.4,C[:,0].max()+2),yr,zr,h);ax,ay,az=M.ax;nx,ny,nz=len(ax),len(ay),len(az)
    # distancia con signo al contorno, en 2D y suavizada
    gx,gy=np.meshgrid(ax,np.arange(yr[0]-14,yr[1]+22,h,dtype=F),indexing='ij');d2=poli(C,gx,gy).astype(F);y0=gy[0,0]
    X,Y=np.meshgrid(ax,ay,indexing='ij');t=(X-xg)*d[0]+Y*d[1];q=(X-xg)*d[1]-Y*d[0]*qk
    T=1-S(q0,q1,q);T=1-(1-T)*(1-S(t0,t1,t)*S(xg+9,xg-3,X));zh=r-off;A=np.array([xg,0,zh])
    ro_f=rf+(r-rf)*T;ro_b=rt+(r-rt)*T;f=np.empty((nx,ny,nz),F);mx=((X-ax[0])/h).astype(F);dd=cv2.GaussianBlur(-d2,(0,0),.8)
    for k,z in enumerate(az):
        w=-Y*s+z*c;v=Y*c+z*s;arr=S(9,30,Y)*(1-S(tarr,1,T));ab=(1-S(5,24,Y))*(1-T)
        ye=Y+(w if wc is None else np.clip(w,0,wc))*s*ktop*arr-np.clip(z-rz[0],-14,26)**2/(2*rz[1])*ab;d_=cv2.remap(d2,((ye-y0)/h).astype(F),mx,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);d_=d_+cono*np.maximum(w-3,0)*S(0,30,X)
        G,kk=D(X,v,-d_);bk=lerp((w-G)/kk,z-zh-r,T);fr=lerp(-w,zh-r-z,T)
        g=rmax(d_,fr,ro_f);f[:,:,k]=rmax(g,bk,ro_b)
    if mas:f=mas(f,M.X,M.Y*c+M.Z*s,-M.Y*s+M.Z*c)
    tt=(M.X-xg)*d[0]+M.Y*d[1];f=rmax(f,tt-hz,.3);R=dict(cuerpo=M.saca(f));p_,n_,t_=R['cuerpo'];R['cuerpo']=(*lija(p_,t_,LIJA),t_)
    for n,g in (partes or {}).items():p_,n_,t_=M.saca(g(M.X,M.Y*c+M.Z*s,-M.Y*s+M.Z*c));R[n]=(*lija(p_,t_,LIJA//2),t_)
    me=dict(L=L,A=A.tolist(),d=d.tolist(),r=r,hz=hz,c=float(c),s=float(s))
    if guardar:
        guarda(nom,R,me)
        if zona:  # 1 = pulido espejo, 0 = satinado
            p=R['cuerpo'][0];q=np.clip(((p[:,0]-ax[0])/h).astype(int),0,nx-1);v=p[:,1]*c+p[:,2]*s;ye=p[:,1]+np.maximum(-p[:,1]*s+p[:,2]*c,0)*s*ktop*S(9,30,p[:,1]);b=-map_coordinates(d2,[(p[:,0]-ax[0])/h,(ye-y0)/h],order=1,mode='nearest');Tn=T[q,np.clip(((p[:,1]-ay[0])/h).astype(int),0,ny-1)];np.save(f'm/{nom}_z.npy',np.maximum(zona(p[:,0],v,b,-p[:,1]*s+p[:,2]*c)*S(.6,2.2,-p[:,1]*s+p[:,2]*c),S(.02,.2,Tn)).astype(F))
    return R,me
def perfil(fn,e=.2):  # añade la corrección de pendiente para que los redondeos midan lo que dicen
    def D(x,v,b):
        g=fn(x,v,b);gx=(fn(x+e,v,b)-g)/e;gv=(fn(x,v+e,b)-g)/e;return g,np.sqrt(1+np.minimum(gx**2+gv**2,4))
    return D
# contornos vistos de frente, calcados de la foto (mm; x hacia la punta, y desde el suelo)
PX=lambda P,e=9.6,cx=571,cy=862,ky=1:[((cx-x)/e,(cy-y)/e*ky) for x,y in P]
FOTO=[(720,527),(600,480),(480,433),(385,396),(317,378),(250,404),(196,472),(163,556),(156,630),(170,702),(208,772),(258,822),(318,852),(420,864),(560,867),(700,861),(790,855)]
if __name__=='__main__':
    P=dict(p=PX(FOTO));C=contorno(P,62,-31.5,6.65,62);a=cv2.imread('/tmp/a20.png');q=np.stack([571-C[:,0]*9.6,862-C[:,1]*9.6],1);cv2.polylines(a,[(q*8).astype(int)],True,(0,0,255),2,cv2.LINE_AA,3);cv2.imwrite('/tmp/cal.png',a)
