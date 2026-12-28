from pieza import *
def talon(x,a=-37,b=-16):return S(a,b,x)
def FO(ky,q=None,e=9.6,kx=1,**k):return dict(p=[(x*kx,y) for x,y in PX(q or FOTO,e,571,862,ky)],**k)
def f420(lie=64,xg=-33,ky=.91,j=(3.2,3.2),h1=13.5,h2=17,off=2,so=15.6,L=33.5,**k):
    def pan(x,v):  # panel plano, escalón que se estrecha hacia el talón y hoja fina (líneas calcadas de la foto)
        a=17.2+.215*(x+33);b=18.6+.245*(x+36);t=np.clip((v-a)/np.maximum(b-a,2.4),0,1);t=.45*t+.55*t*t*(3-2*t);o=lerp(12.7-.10*(v-8),9.4,S(-12,-40,x));return lerp(o,5.3-.03*np.maximum(v-25,0),t)
    def fn(x,v,b):return lerp(12.6-6*S(8,34,v),pan(x,v),talon(x,-41,-25))
    zona=lambda x,v,b,w:np.maximum.reduce([S(2.6,1.7,b),S(.9,1.5,pan(x,v)-w),S(-26,-31,x),S(.9,.3,w)*0])
    return pieza('420',L,FO(ky,j=j,h=(h1,h2)),perfil(fn),lie=lie,xg=xg,off=off,rf=.85,rt=1.5,cono=.2,rz=(8,40),zona=zona,**k)
sm=lambda a,b,k:-smax(-a,-b,k)
FOTO_GI=[(720,527),(600,480),(480,433),(385,396),(312,377),(244,400),(188,468),(155,552),(147,632),(158,708),(190,780),(240,832),(305,858),(420,866),(560,867),(700,861),(790,855)]
def fp67(lie=63,xg=-33.6,ky=.94,kx=1.01,j=(3.4,3.4),h1=12.5,h2=15.5,off=3.2,L=29.5,so=17,up=6.3,va=27,cono=.07,r=6.65,**k):
    A=lambda x:sm(25.1+.155*x,24.2+.57*(x+5.8),1.2);B=lambda x:sm(28.7+.18*x,27.4+.68*(x+6.5),1.2)
    rim=lambda x,b:3.4+.95*np.maximum(b,0)+6*S(-4,-36,x)
    def pan(x,v,b=99):
        a=A(x);t=np.clip((v-a)/np.maximum(B(x)-a,1.6),0,1);t=.35*t+.65*t*t*(3-2*t);o=lerp(so-.13*np.maximum(v-9,0),up+2.2,S(-12,-34,x));return lerp(o,sm(up,rim(x,b),.7),t)
    def fn(x,v,b):return lerp(lerp(so-1,7,S(8,36,v)),pan(x,v,b),talon(x,-41,-27))
    def mas(f,X,V,W):  # canal del P·67
        c=20.4+.155*X;q=np.maximum(np.abs(V-c)-2.3,np.maximum(X-35.5,(-7.5-X+.9*(V-c))*.75));return rmax(f,-rmax(q,(so-.13*np.maximum(V-9,0))-.9-W,.25),.3)
    zona=lambda x,v,b,w:np.maximum.reduce([S(4.0,2.6,b),S(1.6,2.6,pan(x,v)-w),S(-26,-31,x)])
    return pieza('p67',L,FO(ky,kx=kx,j=j,h=(h1,h2)),perfil(fn),lie=lie,xg=xg,off=off,r=r,rf=.9,rt=1.6,cono=cono,rz=(9,42),yr=(-5,64),mas=mas,zona=zona,**k)
HX=[(35.0,37.2),(33.2,40.0),(26.8,43.4),(16.6,43.6),(-8.6,32.0),(-25.6,22.6),(7.4,23.6)]
def fnail(lie=63.5,xg=-34,ky=.95,kx=1.04,j=(3.8,3.8),h1=12.5,h2=13.5,off=4.4,L=28,so=23.4,up=8.2,cono=.05,r=6.9,**k):
    E=lambda x:21.0+.44*np.logaddexp(0,(x-7)/1.6)*1.6
    rim=lambda x,b:4.2+1.0*np.maximum(b,0)+8*S(-4,-36,x)
    def pan(x,v,b=99):
        o=lerp(so-.40*np.maximum(v-12,0),up+1.5,S(-10,-37,x));e=E(x)
        return lerp(o,sm(up,rim(x,b),.9),np.clip((v-e)/1.7,0,1))
    def fn(x,v,b):return lerp(lerp(so-4,9,S(8,36,v)),pan(x,v,b),talon(x,-41,-29))
    def mas(f,X,V,W):
        q=rec3(HX,X,V);return rmax(f,-rmax(q-.9,4.6-W,.6),.4)
    marco=lambda X,V,W:rmax(rmax(rec3(HX,X,V)-.55,np.abs(W-6.4)-3.0,.7),-(rec3(HX,X,V)+2.2),.6)
    chapa=lambda X,V,W:np.maximum(rmax(rec3(HX,X,V)+2.0,W-(7.3+1.0*S(-3.4,-4.6,rec3(HX,X,V))),.35),4-W)
    zona=lambda x,v,b,w:np.maximum.reduce([S(.5,2.5,w-up),S(3.6,2.4,b),S(-26,-31,x)])
    return pieza('nail',L,FO(ky,q=FOTO_GI,kx=kx,j=j,h=(h1,h2)),perfil(fn),lie=lie,xg=xg,off=off,r=r,rf=1.0,rt=3.0,cono=cono,rz=(12,45),yr=(-5,68),zr=(-9,46),mas=mas,zona=zona,partes=dict(placa=marco,chapa=chapa),**k)
def rec3(P,X,V):  # polígono en la cara (x, v) evaluado en 3D por interpolación
    g=.25;xs=np.arange(-50,60,g);vs=np.arange(-25,95,g);k=str(P)
    if k not in _R:
        q=curva([(*p,0) for p in redondea(P,2.0)],2) if 0 else np.array(redondea(P,2.2));_R[k]=poli(q,*np.meshgrid(xs,vs,indexing='ij')).astype(F)
    X,V=np.broadcast_arrays(X,V);return map_coordinates(_R[k],[((X+50)/g).ravel(),((V+25)/g).ravel()],order=1,mode='nearest').reshape(X.shape).astype(F)
_R={}
def redondea(P,r,n=8):  # esquinas redondeadas con arco
    P=[np.array(p,float) for p in P];o=[]
    for i in range(len(P)):
        a,b,c=P[i-1],P[i],P[(i+1)%len(P)];u=(a-b)/np.linalg.norm(a-b);w=(c-b)/np.linalg.norm(c-b);k=min(r,.45*np.linalg.norm(a-b),.45*np.linalg.norm(c-b))
        for t in np.linspace(0,1,n):o.append((1-t)**2*(b+u*k)+2*t*(1-t)*b+t*t*(b+w*k))
    return o
WV=[(690,316),(600,258),(500,205),(400,172),(318,163),(245,185),(185,240),(145,320),(129,410),(138,500),(172,580),(225,638),(290,668),(400,683),(520,688),(640,684),(740,672)]
WT=[(222,67),(172,32),(122,7),(82,0),(47,17),(22,57),(11,107),(17,157),(37,192),(72,217),(122,223),(172,223),(222,219),(262,212)]
def fw(nom,q=None,lie=64,xg=-33,ky=.62,kx=1,h1=16,h2=22,j=(4,5),off=0,L=56,so=12.5,up=5.4,va=27,an=9,ktop=.8,cono=.05,rt=1.3,fin=None,kw={},**k):
    P=(dict(p=PX(WV,10,535,690,ky)) if q is None else dict(p=PX(q,3.55,147,224,ky)));P=dict(p=[(x*kx,y) for x,y in P['p']],j=j,h=(h1,h2))
    fn=(fin and fin(so,up,va,an)) or (lambda x,v,b:lerp(lerp(so-1,7.5,S(12,40,v)),lerp(so-.05*(v-14),up,S(va-an,va+an,v)),talon(x,-41,-25)))
    return pieza(nom,L,P,perfil(fn),lie=lie,xg=xg,off=off,rf=.8,rt=rt,cono=cono,rz=(13,64),ktop=ktop,yr=(-5,64),zr=(-8,64),**{**kw,**k})
escal=lambda v,a,b,k=.6:(lambda t:k*t+(1-k)*t*t*(3-2*t))(np.clip((v-a)/np.maximum(b-a,1.2),0,1))
tapa=lambda x:S(-41,-25,x)
def fnokey(**k):
    def fin(so,up,va,an):
        def fn(x,v,b):
            a=29.5+.13*x;o=lerp(so-.30*np.maximum(v-17,0),up+1.4,S(-8,-34,x));q=lerp(o,sm(up,3.3+.9*np.maximum(b,0)*1.5,.7),escal(v,a,a+6.4));return lerp(lerp(so-1,7.5,S(12,40,v)),q,tapa(x))
        return fn
    zona=lambda x,v,b,w:np.maximum(S(20,17.5,v),S(-24,-30,x))
    return fw('nokey',fin=fin,zona=zona,**{**dict(lie=64,xg=-32,ky=.65,kx=.98,h1=14.5,h2=18,off=-2,L=54,so=12.8,up=5.5,j=(5,7),kw=dict(wc=7,qk=.25,q0=-6,q1=9.5,t0=12,t1=48)),**k})
def fpulgar(**k):
    arc=lambda x:31+.10*x-.004*(x-8)**2
    def fin(so,up,va,an):
        def fn(x,v,b):
            a=arc(x);t=np.clip((v-17)/np.maximum(a-17,3),0,1);o=lerp(lerp(so,up+1.7,t**.75),up+1.0,S(-8,-34,x));q=lerp(o,sm(up,3.2+.9*np.maximum(b,0)*1.5,.7),escal(v,a,a+1.6));return lerp(lerp(so-1,7.5,S(12,44,v)),q,tapa(x))
        return fn
    def mas(f,X,V,W):  # surco que separa la zona de la punta
        g=np.abs((X-21)*.96+(V-46)*.28)-.75;return rmax(f,-np.maximum(np.maximum(g,arc(X)+2.2-V),4.6-W),.35)
    zona=lambda x,v,b,w:np.maximum(S(3.2,2.0,b),np.maximum(S(arc(x)+1.5,arc(x)-.5,v),S(-24,-30,x)))*1.0
    return fw('pulgar',q=WT,fin=fin,zona=zona,mas=mas,**{**dict(lie=63.5,xg=-34,ky=.63,h1=17,h2=21.6,off=-.5,L=54,so=14.4,up=5.6,j=(5,7),kw=dict(wc=7,qk=.25,q0=-6,q1=9.5,t0=14,t1=52)),**k})
PF=[(-20,28.6),(-4,39.5),(8,47.0),(19,47.6),(26.5,40.5),(29.5,34.6),(8,31.0)]
def ff69(**k):
    arc=lambda x:26.6+.13*x
    def fin(so,up,va,an):
        def fn(x,v,b):
            a=arc(x);o=lerp(so-.26*np.maximum(v-17,0),up+1.8,S(-8,-34,x));q=lerp(o,sm(up,3.8+.9*np.maximum(b,0)*1.5,.8),escal(v,a,a+2.4));return lerp(lerp(so-1,8,S(12,40,v)),q,tapa(x))
        return fn
    mas=lambda f,X,V,W:rmax(f,-rmax(rec3(PF,X,V),5.7-W,1.2),.5)
    zona=lambda x,v,b,w:np.maximum(S(20,17.5,v),S(-24,-30,x))
    return fw('f69',fin=fin,zona=zona,mas=mas,**{**dict(lie=64,xg=-32.5,ky=.66,kx=1.0,h1=14.5,h2=18,off=-1,L=54,so=14.6,up=8.0,j=(5,7),rt=2.4,kw=dict(wc=7,qk=.25,q0=-6,q1=9.5,t0=12,t1=48)),**k})
FN={'420':f420,'p67':fp67,'nail':fnail,'nokey':fnokey,'pulgar':fpulgar,'f69':ff69}
if __name__=='__main__':
    for k in sys.argv[1:] or FN:FN[k](h=.24)
