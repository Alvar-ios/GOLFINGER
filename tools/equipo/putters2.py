# Putters de paleta: contorno de la cara calcado de la foto y cuello de fontanero con sus medidas reales
from putters import *;from pieza import bsp
_P=[(1085,993),(1240,994),(1400,997),(1545,1001),(1640,1008),(1700,1019),(1742,1041),(1758,1070),(1744,1097),(1690,1113),(1560,1131),(1400,1137),(1230,1132),(1090,1113),(1050,1095),(1042,1070),(1054,1030),(1066,1003)]
def sil(e=5.8,q=.0):
    P=np.array([((1400-x)/e,(1137-y)/e) for x,y in _P]);N=len(P);o=[]
    for i in range(N):o.append(P[i]);o.append((P[i]+P[(i+1)%N])/2)
    o=o+o[:3];return bsp(o,8)
def pala2(nom,r,top,rn,h=.36,fondo=29.5,rz=5.5,extra=None,LJ=6):
    lie=71*np.pi/180;d=np.array([-np.cos(lie),np.sin(lie),0]);e=np.array([np.sin(lie),np.cos(lie),0]);z=np.array([0,0,1.]);ux=np.array([1.,0,0]);uy=np.array([0,1.,0]);Q=sil()
    M=Malla((Q[:,0].min()-3,Q[:,0].max()+3),(-2,92),(-15,fondo+3),h);X,Y,Z=M.X,M.Y,M.Z;x2,y2=np.broadcast_arrays(X[:,:,0],Y[:,:,0]);xz,zz=np.broadcast_arrays(X[:,0,:],Z[:,0,:])
    a=poli(Q,x2,y2)[:,:,None].astype(F);x0,x1=Q[:,0].min(),Q[:,0].max();cx=(x0+x1)/2;m=(x1-x0)/2;qx=np.abs(xz-cx)-m+rz;qz=zz-fondo+rz;b=(np.hypot(np.maximum(qx,0),np.maximum(qz,0))+np.minimum(np.maximum(qx,qz),0)-rz)[:,None,:].astype(F);b=rmax(b,-Z,.6)
    t=top(xz,zz).astype(F);gx,gz=np.gradient(t,h);k=np.minimum(np.sqrt(1+gx**2+gz**2),3.2);f=rmax(rmax(a,b,r),(Y-t[:,None,:])/k[:,None,:],r);f=rmax(f,(Z-16)**2/(2*110)-Y,r)
    if extra:f=extra(f,X,Y,Z)
    n=caja(X,Y,Z,(-36.3,42,7.6),(ux,uy,z),(4.1-.0,23,4.7),rn);n=smin(n,caja(X,Y,Z,(-37.6,63.4,.6),(e,d,z),(4.5,5.4,12.0),rn),2.5)
    A=np.array([-17.3,0,-6.6]);n=smin(n,cilindro(X,Y,Z,A,d,6.4,62.5,90,.6),1.6);f=smin(f,n.astype(F),5.5);p,nn,t_=M.saca(f);guarda(nom,dict(cuerpo=(*lija(p,t_,LJ),t_)),dict(A=A.tolist(),d=d.tolist(),r=6.4,hz=90))
def answer2():  # fundición: todo redondeado, hombros que caen hacia atrás
    def top(x,z):
        a=np.abs(x+1.5);fl=8.4-1.4*S(28,25,a)*S(10.5,12.5,z)*S(24.5,22.5,z);bu=lerp(20.2,11.4,S(10,30,z)**.85)-1.2*S(40,58,a);y=lerp(fl,bu,S(28.0,33.5,a));return lerp(27-0*a,y,S(8.4,10.8,z))
    pala2('answer',1.7,top,1.8,LJ=10)
def camaron2():  # fresado: escalones con arista
    def top(x,z):
        a=np.abs(x+1.5);y1=lerp(19.4,17.8,S(9.5,17.2,z));y2=lerp(13.2,11.6,S(17.8,29,z));bu=lerp(y1,y2,S(17.0,18.0,z));fl=lerp(7.4,9.4,S(20.6,21.6,z));y=lerp(fl,bu,S(30.6,32.2,a));return lerp(27-0*a,y,S(9.0,9.8,z))
    pala2('camaron',.7,top,.9,fondo=30,rz=4.5,LJ=5)
FN.update(answer=answer2,camaron=camaron2)
if __name__=='__main__':
    for k in sys.argv[1:] or ('answer','camaron','hormiga'):FN[k]()
