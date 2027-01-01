# Banff Springs: una tesela. Calles, greens, salidas y búnkeres de OpenStreetMap; relieve de MRDEM con los detalles de relieve.py. Uso: build_bf.py <A..H>
import sys,json,zlib,base64,numpy as np,cv2
from scipy.ndimage import gaussian_filter as gf
from cfg import *
from dat import *
from tees import place
t_=sys.argv[1];x0,x1,f0,f1=TILES[t_];K=4;WW=(x1-x0)*K;Hh=(f1-f0)*K;MI=MINE[t_];K_=lambda *k:[f for f in FE if f['kind'] in k]
def inT(p,m=0):p=np.array(p);return p[:,0].max()>x0-m and p[:,0].min()<x1+m and p[:,1].max()>f0-m and p[:,1].min()<f1+m
P=lambda p:np.round(np.array([[(a-x0)*K-.5,(b-f0)*K-.5] for a,b in p])*8).astype('int32')
def cr(q,n):
    o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        for t in np.arange(n)/n:o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return o
def spl(p):p=np.array(p,float);p=p[:-1] if np.allclose(p[0],p[-1]) else p;return cr(np.vstack([p[-1],p,p[0],p[1]]),4)
def fill(ps,smooth=True):
    m=np.zeros((Hh,WW),'uint8')
    for p in ps:cv2.fillPoly(m,[P(spl(p) if smooth else p)],255,cv2.LINE_AA,3)
    return m
def line(ps,w):
    m=np.zeros((Hh,WW),'uint8')
    for p in ps:cv2.polylines(m,[P(p)],False,255,int(round(w*K)),cv2.LINE_AA,3)
    return m
fd=lambda m:cv2.distanceTransform(m,cv2.DIST_L2,5)/K
def sfull(m):b=(m>127).astype('uint8');return fd(b)-fd(1-b)
def down(d):return cv2.GaussianBlur(d.astype('float32'),(0,0),1.2).reshape((f1-f0),K,(x1-x0),K).mean((1,3))
sdf=lambda m:down(sfull(m))
def ell(x,y,a,b,t=0):return [(x+a*np.cos(k)*np.cos(t)+b*np.sin(k)*np.sin(t),y-a*np.cos(k)*np.sin(t)+b*np.sin(k)*np.cos(t)) for k in np.linspace(0,6.283,17)[:-1]]
smo=lambda m,s:(cv2.GaussianBlur((m>127).astype('float32'),(0,0),s)>.5).astype('uint8')*255
cut=lambda a,r=2:cv2.resize(a[int((f0-BX[2])/r):int((f1-BX[2])/r)+1,int((x0-BX[0])/r):int((x1-BX[0])/r)+1].astype('float32'),None,fx=r*K,fy=r*K,interpolation=cv2.INTER_LINEAR)[int((f0-BX[2])%r*K):int((f0-BX[2])%r*K)+Hh,int((x0-BX[0])%r*K):int((x0-BX[0])%r*K)+WW]
import suelo0
Z1=np.load('z1.npz');PN=np.load('pinta.npz')
bldP=[A_(f) for f in K_('building') if len(f['pts'])>3 and inT(f['pts'],5)];bld=fill(bldP,False) if bldP else np.zeros((Hh,WW),'uint8')
WM=smo((cut(suelo0.agua/255.)>.5).astype('uint8')*255,3)
CM=fill([COURSE],False)
G={n:fill([GREEN[n]]) for n in GREEN if inT(GREEN[n])};GA=np.maximum.reduce(list(G.values()))
FW_=fill([p for p in FWS if inT(p,5)])
fi=[p for p in FWI if inT(p,3)]
if fi:FW_=cv2.subtract(FW_,fill(fi))
# dentro: el campo, el río y lo que juega el hoyo hasta 26 m de la calle o de la línea
jl=line([HOLE[n] for n in MI],44);ca_=cv2.dilate(cv2.resize(np.maximum(FW_,GA),None,fx=.25,fy=.25),cv2.getStructuringElement(2,(53,53)));ca_=cv2.resize(ca_,(WW,Hh))
INB=np.maximum.reduce([CM,cv2.dilate(WM,np.ones((9,9),'uint8')),jl,ca_]);INB=cv2.morphologyEx(INB,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(41,41)));INB=cv2.subtract(smo(INB,10),cv2.dilate(bld,np.ones((7,7),'uint8')))
BL=[p for p in BKS if inT(p,3)];BS=[fill([b]) for b in BL]
nog=sfull(GA)>-1.1
BUN=np.maximum.reduce(BS) if BS else np.zeros_like(CM);BUN[nog|(sfull(WM)>-1)]=0
for m in BS:m[nog]=0
FW_=cv2.subtract(FW_,cv2.dilate(BUN,cv2.getStructuringElement(2,(7,7))))
# ---------- salidas
PL=place();TEEP={n:[np.array(o[1],float) for o in PL[n]] for n in MI};CARDM={n:[round(q[n-1]*Y) for q in(YR,YY,YW,YN)] for n in MI}
if 15 in MI:TEEP[15][3]=TEEP[15][2].copy();CARDM[15][3]=CARDM[15][2]   # las negras del 15 quedarían dentro del hotel
dirT=lambda n,q:np.arctan2(*(HOLE[n][1]-q)[::-1])
TE=np.maximum(fill([p for p in TEES if inT(p,3)],False) if any(inT(p,3) for p in TEES) else np.zeros_like(CM),fill([ell(*q,3.2,5.4,dirT(n,q)) for n in MI for q in TEEP[n]],False));TE[sfull(GA)>-3]=0;TE[sfull(BUN)>-1.5]=0
PA=line([A_(f) for f in FE if f['kind']=='path' and len(f['pts'])>1 and inT(f['pts'],10)],2.4)
RD=line([np.array(f['pts']) for f in FE if f['kind']=='road' and f['tags'].get('highway') in('primary','secondary','tertiary','residential','unclassified','service') and inT(f['pts'],20)],6);PA=np.maximum(PA,RD)
PA[(sfull(GA)>-2)|(sfull(TE)>-.8)|(sfull(BUN)>-.8)|(sfull(FW_)>-.6)|(sfull(WM)>-3)]=0
ds=lambda m,lo:np.where(sfull(m)>lo,255,0).astype('uint8')
can=cut(PN['bosque'])>.5
semi=np.maximum.reduce([ds(FW_,-5.5),ds(GA,-7),ds(TE,-4),ds(BUN,-1.8)]);semi[(sfull(CM)<.5)&(sfull(GA)<-6)]=0;semi=smo(semi,6);semi[can&(sfull(FW_)<-2)&(sfull(GA)<-3)&(sfull(TE)<-2)]=0
D=dict(fairway=sdf(FW_),green=sdf(GA),water=sdf(WM),bunker=sdf(BUN),path=sdf(PA),inb=sdf(INB),tee=sdf(TE),in16=sdf(semi),mar=np.full((f1-f0,x1-x0),-3.,'float32'))   # mar: aquí no hay
dB=sdf(BUN)
# ---------- relieve
X,F=np.meshgrid(np.arange(x0,x1)+.5,np.arange(f0,f1)+.5)
BZ=0
z5=cv2.resize(Z1['z'][int(f0-BX[2]):int(f1-BX[2]),int(x0-BX[0]):int(x1-BX[0])],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
f1m=lambda a:a.reshape(f1-f0,2,x1-x0,2).mean((1,3));sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
raw=f1m(gf(z5,2.4)).astype(float);h=f1m(gf(z5,1.5)).astype(float);big=f1m(gf(z5,7)).astype(float)
k=sm(-1,1.5,D['fairway']);h=h*(1-k)+f1m(gf(z5,3.4))*k           # calles: suaves, con sus ondulaciones
w=D['water']                                                 # fondo del mar y orilla limpia
bed=np.where(w>0,-.12-.20*np.clip(w,0,12.6)-.02*np.clip(w,0,3)**2,np.maximum(h,.12+.05*np.minimum(-w,6)));k=sm(-1.2,.4,w);h=np.where(w>-1.2,np.maximum(h,.1)*(1-k)+bed*k,np.maximum(h,.15));h=np.where(w>.4,bed,h)
# peralte contenido: en las calles que no paran la bola (rueda con 0,17) se gira el terreno alrededor de la línea de juego. hoyo:(peralte máximo, m hasta volver al terreno real)
PER={3:(.095,45)} if 'peralte' in sys.argv else {}
for n,(mx_,an_) in PER.items():
    if n not in MI:continue
    q=np.array(HOLE[n],float);q[-1]=GC[n];l=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];tt_=np.arange(0,l[-1],1.);Lx=gf(np.interp(tt_,l,q[:,0]),8,mode='nearest');Lf=gf(np.interp(tt_,l,q[:,1]),8,mode='nearest')
    from scipy.spatial import cKDTree
    from scipy.ndimage import map_coordinates as mc
    ux,uf=np.gradient(Lx),np.gradient(Lf);m_=np.hypot(ux,uf);ux/=m_;uf/=m_;at_=lambda x,y:mc(h,[np.asarray(y)-f0-.5,np.asarray(x)-x0-.5],order=1,mode='nearest')
    c0=gf(at_(Lx,Lf),7,mode='nearest');W_=np.arange(-20,21,2.);cr_=np.array([np.polyfit(W_,at_(Lx[i]-uf[i]*W_,Lf[i]+ux[i]*W_),1)[0] for i in range(len(Lx))]);cr_=gf(cr_,10,mode='nearest');giro=np.sign(cr_)*np.maximum(0,np.abs(cr_)-mx_*np.tanh(np.abs(cr_)/mx_))   # lo que sobra de peralte en cada metro de la línea
    d_,j_=cKDTree(np.c_[Lx,Lf]).query(np.c_[X.ravel(),F.ravel()]);d_=d_.reshape(X.shape);j_=j_.reshape(X.shape);w_l=-(X-Lx[j_])*uf[j_]+(F-Lf[j_])*ux[j_]
    ca=sm(-an_,0,D['fairway'])*sm(0,25,np.minimum.reduce([X-x0,x1-X,F-f0,f1-F]))*(1-sm(20,45,-D['inb']))*sm(0,30,j_)*sm(0,45,len(Lx)-1-j_)
    for m_n,g_m in G.items():
        if m_n!=n:ca=ca*(1-sm(-14,-5,sdf(g_m)))
    LS={k_:LineString(v) for k_,v in HOLE.items()};ot=[p for p in FWS if inT(p,3) and min(LS,key=lambda k_:LS[k_].distance(Polygon(p).buffer(0).centroid))!=n]   # las calles de los demás hoyos no se tocan
    if ot:ca=ca*(1-sm(-20,-4,sdf(fill(ot))))
    dz=-gf(np.clip(w_l,-45,45)*giro[j_]*ca,3);h=h+dz;print('peralte',n,'antes máx %.2f'%np.abs(cr_).max(),'terreno movido %.1f a %.1f m'%(dz.min(),dz.max()))
def flat(h,d,val,r):k=sm(-r,0,d);return h*(1-k)+val*k
for n in MI:
    for q in TEEP[n]:
        d=sdf(fill([ell(*q,3.4,5.8,dirT(n,q))],False))
        if (d>0).sum()<8:print('!! salida fuera',n,q);continue
        A=np.c_[X[d>0],F[d>0],np.ones((d>0).sum())];c,*_=np.linalg.lstsq(A,h[d>0],rcond=None);sl=min(1,.012/max(1e-6,np.hypot(*c[:2])));h=flat(h,d,np.median(h[d>0])+.15+sl*(c[0]*(X-X[d>0].mean())+c[1]*(F-F[d>0].mean())),4.5)
GCEN={};SLP={}
# por hoyo: inclinación hacia la entrada (%, negativa si cae hacia atrás), de izquierda a derecha, cuenco (+) o lomo (-) en m, lomas en m
CAI={1:(2.0,.6,0,.16),2:(2.4,-.8,0,.18),3:(2.2,.4,0,.17),4:(1.7,0,.62,.08),5:(1.9,1.0,0,.18),6:(2.6,0,-.10,.12),7:(-1.1,.3,0,.24),8:(.9,0,-.30,.12),9:(1.2,2.6,0,.16),10:(1.2,0,-.42,.10),11:(2.0,-.6,0,.17),12:(2.0,.6,0,.20),13:(2.5,0,0,.16),14:(1.9,-.9,0,.18),15:(1.9,.8,0,.17),16:(2.8,0,0,.14),17:(-1.3,-.6,0,.20),18:(2.3,.5,0,.18)}
def forma(n,g,k):
    c=GC[n];u=c-HOLE[n][-2] if PAR[n]>3 else c-HOLE[n][0];u=u/np.hypot(*u);a=(X-c[0])*u[0]+(F-c[1])*u[1];l=(X-c[0])*u[1]-(F-c[1])*u[0];i,d,cu,lo=CAI[n];r=np.sqrt((g>0).sum()/3.1416);rn_=gf(np.random.RandomState(n*7).rand(*X.shape),5);rn_=(rn_-rn_.mean())/rn_.std()
    return i/100*a-d/100*l+cu*np.clip((a*a+l*l)/r**2,0,1.3)+lo*rn_*.8
for n,m in G.items():
    g=sdf(m);k=g>.4
    if k.sum()<60:continue
    if n in CAI:raw_=forma(n,g,k);raw_=raw_-raw_[k].mean()+np.median(h[k])+.25
    A=np.c_[X[k]-X[k].mean(),F[k]-F[k].mean(),np.ones(k.sum())];c,*_=np.linalg.lstsq(A,raw_[k],rcond=None);t=np.hypot(*c[:2])*100;tt=min(t,1.4+.30*t) if t>1.4 else t;tt=max(tt,.8);u=c[:2]/max(np.hypot(*c[:2]),1e-6)*tt/100   # inclinación real, contenida: el juego rueda con 0,066
    pl=c[0]*(X-X[k].mean())+c[1]*(F-F[k].mean())+c[2];res=gf(raw_-pl,.8);qp=u[0]*(X-X[k].mean())+u[1]*(F-F[k].mean())+c[2]
    for sc,sg in((.95,.8),(.9,1.1),(.85,1.4),(.8,1.7),(.76,2),(.72,2.3),(.68,2.6),(.64,3),(.58,3.2),(.52,3.4),(.45,3.6),(.38,3.6),(.3,3.6)):   # se alargan las rampas antes que quitarlas
        v=qp+sc*gf(res,sg);gy,gx=np.gradient(gf(v,.6));s_=np.hypot(gx,gy)[g>.8];p98=np.percentile(s_,98)
        if p98<.053:break
    v=gf(v,.6);GCEN[n]=[round(float(q),1) for q in GC[n]];SLP[n]=(round(t,1),round(tt,1),round(sc,2),round(float(p98*100),1));h=flat(h,g,v+.05,6)
    if n in MI:print('green',n,GCEN[n],'m2',int((g>0).sum()),'inclinación real %',SLP[n][0],'->',SLP[n][1],'relieve x',SLP[n][2],'máx %',SLP[n][3],'cota',round(c[2],1))
for m in BS:
    d=sdf(m)
    if (d>0).sum()<4:continue
    ar=(d>0).sum();dep=.75+.60*min(1,ar/160);gk=1-sm(-2.2,-.5,D['green']);rim=(d>-1.6)&(d<.2);lip=np.median(h[rim]) if rim.any() else 0;cur=np.median(h[d>max(.6,np.percentile(d[d>0],60))])
    dep=max(.25,dep-max(0,lip-cur)*.8)       # lo que ya está hundido en el LiDAR no se vuelve a hundir
    h=h+(.16*np.exp(-((d+.7)/.6)**2)-dep*sm(-.25,1.7,d))*np.where(d>0,1,gk)
w_=sm(-4,-1,dB)*(1-sm(-1.7,-.2,D['green']));h=h*(1-w_)+gf(h,1.4)*w_
h=np.where(D['green']>-.5,h,gf(h,.45))
fine=np.maximum.reduce([D['green'],D['bunker'],D['tee']])>-3;med=np.maximum(D['fairway'],D['in16'])>-1;cliff=(D['mar']>9)
h=h-BZ;h16=np.round(h/.002).astype('int32');h16=np.where(fine,h16,np.where(med,(np.round(h/.008)*4).astype('int32'),np.where(cliff,(np.round(h/.03)*15).astype('int32'),(np.round(gf(h,1.4)/.048)*24).astype('int32'))))
h16=np.where(D['water']>2,(np.round(h/.2)*100).astype('int32'),h16);z0=round(float(h[0,0]));h16=h16-int(round(z0/.002))
print(t_,'alturas',h.min().round(1),h.max().round(1))
out=[];clp=dict(fairway=(-6,4),green=(-8,6),water=(-7,12.6),bunker=(-4,2.5),path=(-5,1.6),inb=(-12.6,3),tee=(-5,2),in16=(-12.6,2),mar=(-3,2))
for k_ in ['fairway','green','water','bunker','path','inb','tee','in16','mar']:
    q=np.clip(np.round(np.clip(D[k_],*clp[k_])*10)+128,0,255);far=np.abs(D[k_])>(3.6 if k_ not in('in16','mar') else .8);st_=8 if k_ in('in16','inb','water','mar') else 4;q=np.where(far,128+np.round((q-128)/st_)*st_,q).clip(0,255).astype('uint8');out.append(np.diff(q.astype('int16'),axis=1,prepend=0).astype('uint8').tobytes())
# orden de Golf.course: 8 capas, alturas (alto y bajo) y, al final, la de la roca
L9=out.pop();dh=np.diff(h16,axis=1,prepend=0);dh=np.diff(dh,axis=0,prepend=0);assert np.abs(dh).max()<32767,np.abs(dh).max();dh=(dh&0xffff).astype('uint16');out+=[(dh>>8).astype('uint8').tobytes(),(dh&255).astype('uint8').tobytes(),L9]
z=zlib.compress(b''.join(out),9);print('bytes',len(z),'->',len(z)*4//3)
exec(open('veg_bf.py').read())
