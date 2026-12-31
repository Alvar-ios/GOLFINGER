# lo propio de cada hoyo: agua, relieve retocado, roca, búnkeres y límites
import numpy as np,cv2
from cfg import sm,gs
A=np.array
def costa(dmax,borde=14):
    def f(g,sf,WM,GA,FW,TM,BUN,semi):
        d=-sf(WM);m=(d<dmax)&(d>-.2)&(sf(GA)<-borde*.35)&(sf(TM)<-2.2)&(sf(FW)<-1.5)&(sf(BUN)<-1.5);return np.where(m,255,0).astype('uint8')
    return f
def monte(F,m):   # bosque donde no hay golf, agua ni casas
    def f(w,a):
        g=a.fill(F([('golf',None),('natural',('water',))],None));g=np.maximum(g,a.fill(F([('building',None)],None)));g=np.maximum(g,a.line(F([('golf',('hole',))],None,False),16));d=cv2.distanceTransform(255-(g>60).astype('uint8')*255,cv2.DIST_L2,5)/a.k;return np.where(d>m,255,0).astype('uint8')
    return f
def toca(h,FT,x,L,F):
    n=lambda X,Ff,s,k:__import__('build_mu').ruido(X.shape,s,k)-.5
    if h==1:
        x['campo']=[(-31,-13),(-34,30),(-37,90),(-45,L-24),(-45,L+8),(-34,L+28),(-14,L+39),(10,L+40),(31,L+30),(44,L+8),(44,L-24),(37,90),(34,30),(31,-13)]
        x['tri']=x['campo'];x['tope']=.05
    if h==2:   # Calamity: barranco a la derecha, de la salida al green; a la izquierda, la hondonada de Bobby Locke
        x['base']=0.
        def z(Z,X,Ff,w,gc):
            t=np.clip(Ff/(L),-.2,1.25);bor=sm(29,-9,X-(2+10*np.sin(t*2.6)-6*sm(.75,1,t)*(Ff<L-30)+(gc[0]+15)*sm(L-44,L-22,Ff)));al=sm(16,48,Ff)*(1-sm(L-20,L-3,Ff)*sm(30,2,X-gc[0]))   # hacia la derecha baja
            pl=Z+13;der=1-bor;hon=15*der*sm(4,42,Ff)*(1-sm(L+6,L+60,Ff)*.6)*sm(150,90,X)+5.5*al*gs(X,Ff,0,L*.55,60,60)
            q=pl-hon-3.0*gs(X,Ff,gc[0]-24,gc[1]-10,9,11)+2.2*gs(X,Ff,-44,L*.62,20,42)+1.6*n(X,Ff,9,3)*sm(10,26,np.hypot(X-gc[0],Ff-gc[1]))*sm(6,16,np.hypot(X,Ff))
            bd=sm(0,70,np.minimum.reduce([X+300,300-X,Ff+240,L+340-Ff]));return Z*(1-bd)+q*bd
        x['z']=z;x['gz']=lambda r,X,Ff,c:.018*(Ff-c[1])-.008*(X-c[0])+.30*gs(X,Ff,c[0]-5,c[1]+8,9,7)+r[int(c[1]-Ff[0,0]),int(c[0]-X[0,0])]
        x['calle']=[[(-14,L-26),(14,L-24),(20,L-6),(16,L+20),(-12,L+22),(-22,L)]]
    if h==3:
        x['mar']=[(-60,90),(-100,150)];x['base']=0.
        def z(Z,X,Ff,w,gc):
            d=-w;q=np.where(d>0,1.0+6.2*sm(0,15,d)+np.clip(Z-4,0,8)*.55*sm(6,60,d)+1.5*n(X,Ff,4,5)*(1-sm(10,30,d))*sm(0,3,d)+.9*n(X,Ff,14,6)*sm(20,40,d),-1.);return q
        x['z']=z;x['roca']=costa(15);x['gz']=lambda r,X,Ff,c:r+.012*(Ff-c[1]);x['calle']=[[(-6,L-46),(12,L-48),(20,L-20),(14,L-8),(-8,L-10)]]
        x['faro']=[-49,262];x['ruina']=[[-86,288],[-70,299],[-96,268]]
    if h==4:
        x['campo']=None;x.pop('campo');x['talud']=5.
        x['tees']=[(0,18.),(-3,12.),(-2,6.),(0,0.)]
        def z(Z,X,Ff,w,gc):
            Z=Z+5.5*gs(X,Ff,0,4,26,17);r=np.hypot((X-gc[0])/1.0,(Ff-gc[1])/1.35);k=sm(46,17,r)*.92;Z=Z*(1-k)+6.4*k+2.6*sm(13,24,r)*sm(48,30,r)*sm(-20,8,Ff-gc[1]+14);return Z+1.4*n(X,Ff,6,2)*sm(20,45,r)
        x['z']=z;x['gz']=lambda r,X,Ff,c:np.median(r[int(c[1]-Ff[0,0])-6:int(c[1]-Ff[0,0])+6,int(c[0]-X[0,0])-6:int(c[0]-X[0,0])+6])+.02*(Ff-c[1])+.55*(((X-c[0])/9)**2)+.45*np.clip((Ff-c[1])/14,0,2)**2;x['tope']=.06
    if h==5:   # The Dell: el green, en una vaguada entre dos dunas
        x['base']=0.
        def z(Z,X,Ff,w,gc):
            q=5+.35*(Z-5)+3.2*sm(12,-12,Ff);q=q+(9.6+1.6*np.sin(X*.13+1))*gs(X,Ff,gc[0]+1,0,38,1e9)*np.exp(-((Ff-gc[1]+27+2.6*np.sin(X*.085))/(13.5+1.5*np.sin(X*.16)))**2)+(12.5+2.5*np.sin(X*.11+2))*gs(X,Ff,gc[0]-2,0,46,1e9)*np.exp(-((Ff-gc[1]-23+3*np.sin(X*.07+1))/12)**2)+4*gs(X,Ff,gc[0]+46,gc[1]-4,18,26)+3.6*gs(X,Ff,gc[0]-50,gc[1]-2,17,24)
            lejos_=sm(26,48,np.abs(Ff-gc[1]))*sm(12,30,np.hypot(X,Ff))
            q=q+5.2*n(X,Ff,13,4)*lejos_+2.0*n(X,Ff,5,8)*np.maximum(lejos_,.45*sm(12,20,np.abs(Ff-gc[1])));q=q-3.2*sm(14,40,Ff)*sm(gc[1]-34,gc[1]-60,Ff)*np.exp(-(X/34)**2)
            bd=sm(0,60,np.minimum.reduce([X+300,300-X,Ff+240,L+340-Ff]));return Z*(1-bd)+q*bd
        x['z']=z;x['gz']=lambda r,X,Ff,c:5.6+.010*(X-c[0])+.012*(Ff-c[1])+.22*gs(X,Ff,c[0]+9,c[1],7,6)
        x['talud']=5.5;x['piedra']=1;x['sinb']=lambda r:np.hypot(*(r.mean(0)-A([0,L])))<26
    if h==6:x['bosque']=monte(F,19);x['gin']=[r for r in F([('golf',('bunker',))],(-6,5,176,186))];x['hondo']=lambda a,b,ar:.42 if abs(a+1)<4 and abs(b-181)<4 else None
    if h==8:   # salida en alto, vaguada y green al pie de una duna grande
        def z(Z,X,Ff,w,gc):
            t=gc[1]-108;q=Z+5.6*gs(X,Ff,0,t-6,24,1e9)*sm(t+34,t+8,Ff)*sm(t-70,t-34,Ff);q=q-1.6*gs(X,Ff,0,gc[1]-46,30,20)+6.4*gs(X,Ff,gc[0]-25,gc[1]+3,11,24)*(1+.5*n(X,Ff,5,3))+3.0*gs(X,Ff,gc[0]+3,gc[1]+34,30,10);r=np.hypot((X-gc[0])/10,(Ff-gc[1])/19);return q+1.1*sm(1.7,1.0,r)-1.0*gs(X,Ff,gc[0]+17,gc[1]-2,7,18)
        x['z']=z
        x['hondo']=lambda a,b,ar:1.75 if np.hypot(a,b-L)<26 else None;x['tope']=.05;x['talud']=3.2
    if h==9:
        x['agua']=lambda w,a:w
        def g(v,X,Ff,c):
            p=(Ff-c[1])/1.0;return v-1.45*np.exp(-(p/4.6)**4)+.12*np.sign(p)
        x['gmas']=g;x['tope']=.04;x['bosque']=monte(F,15)
    if h==10:
        x['diablo']=[4.5,L-17.0];x['bunker']=[[(4.5+2.7*np.cos(t),L-17.0+2.9*np.sin(t)) for t in np.linspace(0,6.283,13)]]
        x['hondo']=lambda a,b,ar:2.7 if np.hypot(a-4.5,b-L+17)<2.5 and ar<60 else (1.0 if ar<600 else .55);x['talud']=3.4
    if h==11:
        x['teeup']=1.4
        x['mar']=[(-100,250)];x['hondo']=lambda a,b,ar:2.3 if np.hypot(a+23,b-135)<5 else 1.9 if np.hypot(a-8,b-139)<4 else 1.2;x['incl']=5.4;x['tope']=.064
        x['gc']=(1.5,L+1.5)
    if h==17:x['bosque']=monte(F,17)
    if h==12:x['incl']=3.6;x['puentes']=[[-27.5,95,2.23,27],[51.5,159,2.46,22]]
    if h==13:x['incl']=5.6;x['tope']=.062
    if h==14:
        isl=[r for r in F([('golf',('rough',))],(-10,15,150,172)) if len(r)==58];x['mar']=[(0,110)];x['tees']=[(-48,83),None,None,None];x['tierra']=isl+[r for r in F([('golf',('rough',))],(-55,-40,74,90)) if len(r)==15];x['isla']=isl[0].tolist()
        x['agua']=lambda w,a:w
        def z(Z,X,Ff,w,gc):
            r=np.hypot(X-gc[0]-1,Ff-gc[1]);i=r<40;q=1.35+.55*sm(14,19,r);Z=np.where(i&(w<1),q,Z);return np.where((np.hypot(X+48,Ff-82)<14)&(w<1),1.5,Z)
        x['z']=z;x['gz']=lambda r,X,Ff,c:1.55+.016*(Ff-c[1])+.010*(X-c[0])+.10*gs(X,Ff,c[0]-6,c[1]+3,6,5);x['talud']=2.5
    if h==15:x['incl']=4.6;x['tope']=.058;x['hondo']=lambda a,b,ar:1.7 if np.hypot(a,b-L)<34 else 1.0
    if h==16:x['tees']=[(-52,104),(-60,62),(8,13),(0,0)]
    if h==16:x['mar']=[(40,90)];x['roca']=costa(13);x['incl']=3.6
    if h==17:
        def z(Z,X,Ff,w,gc):
            r=np.hypot(X-gc[0],Ff-gc[1]);return np.where(r<26,1.25,np.clip(Z,.5,4.5))
        x['z']=z;x['base']=0.;x['gz']=lambda r,X,Ff,c:1.35+.017*(Ff-c[1])+.30*sm(-2,5,Ff-c[1]+.35*(X-c[0]))-.006*(X-c[0]);x['talud']=2.0;x['tope']=.055;x['hondo']=lambda a,b,ar:.5
    if h==18:pass
