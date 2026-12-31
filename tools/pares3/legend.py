# el «hoyo 19» de Legend (Hanglip, Sudáfrica): la montaña de verdad, con la pared y el green de África dibujados
import numpy as np,math
from cfg import sm,gs
LO,LA=28.6905,-24.1955;L=361.
kx,ky=111320*math.cos(math.radians(LA)),110600
fw=lambda q:np.array([(-(x-LO)*kx,-(y-LA)*ky) for x,y in q])       # se juega hacia el sur
inv=lambda X,F:(LO-X/kx,LA-F/ky)
# contorno de África, a mano, en metros (vista desde la salida, con el norte arriba)
AF=[(-13,22),(-6,24.5),(2,25),(6,22.5),(12,22),(17,20.5),(19,14),(22.5,8),(27,6.5),(24.5,1),(19.5,-5),(18.5,-10),(18,-15),(13.5,-20),(9.5,-26),(5,-28),(2.2,-25),(.5,-17),(-1.5,-10),(-.5,-4),(-4,0),(-6,2.2),(-13,1.6),(-18.5,4),(-23,9.5),(-22.5,14),(-18,19.5)]
def datos():
    from lejos import alt
    X,F=np.meshgrid(np.arange(-300,300)+.5,np.arange(-240,int(L)+340)+.5);Z=alt(*inv(X,F),14)
    q=np.array([(a*1.09,L+b*1.09) for a,b in AF]);top=float(alt(np.array([LO]),np.array([LA]),14)[0])
    r=np.array([(a*1.42+(-2.5 if a<0 else 2.5)*0,L+b*1.38) for a,b in AF])   # el gran búnker que lo rodea
    def z(Zr,X,F,w,gc):
        # pared: meseta, corte a plomo, talud y llano que lleva hacia el green
        n=lambda s,k:__import__('build_mu').ruido(X.shape,s,k)-.5
        bor=9+5*np.sin(X*.05)+9*n(16,1)+4*n(5,2);d=F-bor;p=np.interp(d,[-60,-14,0,3,14,20,34,40,70,120,200,300,430,530,650],[404,401,400,372,262,254,150,143,92,46,15,1.5,-1,-46,-98])
        p=p+(6*n(9,3)+3*n(3,4))*sm(2,10,d)*sm(120,50,d)+(1.6*n(18,5))*sm(110,150,d)+.0016*X*X*sm(120,260,d)*sm(420,330,d)
        k=sm(285,92,np.abs(X))*sm(-150,-60,F)*sm(L+335,L+190,F);zr=Zr-(top-400);return zr*(1-k)+p*k
    x=dict(base=0.,z=z,green=q,gc=(0.,L),tees=[(11,-1),(5,-4),(-3,-6),(-10,-9)],bunker=[r],calle=[[(-34,L-120),(32,L-122),(44,L-60),(46,L+6),(34,L+48),(-32,L+48),(-46,L+6),(-42,L-60)]],gz=lambda r,X,F,c:.0+.012*(c[1]-F)+.006*(X-c[0])+.22*gs(X,F,c[0]+6,c[1]-6,8,8)+.6,talud=2.6,hondo=lambda a,b,ar:.65,valla=1,teeup=0)
    x['campo']=[(-90,-41),(-90,L+82),(90,L+82),(90,-41)]
    return L,fw,[],Z,q,x
