# Pebble Beach: una tesela. Calles, greens, salidas y búnkeres de OpenStreetMap; relieve del LiDAR del USGS (2018); mar, playa y roca de mar.py. Uso: build_pb.py <A..F>
import sys,json,zlib,base64,numpy as np,cv2
from scipy.ndimage import gaussian_filter as gf
from cfg import *
from pbdata import *
from tees import place
t_=sys.argv[1];x0,x1,f0,f1=TILES[t_];K=4;WW=(x1-x0)*K;Hh=(f1-f0)*K;MI=MINE[t_]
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
# recorte de una rejilla de 0,5 m del recuadro grande a la resolución de las máscaras
def cut(a,interp=cv2.INTER_LINEAR):
    s=a[(f0+150)*2:(f1+150)*2,(x0+100)*2:(x1+100)*2];return cv2.resize(s.astype('float32'),(WW,Hh),interpolation=interp)
M=np.load('mar.npz');T=np.load('terr.npz');PN=np.load('pinta.npz')
bldP=[np.array(f['pts']) for f in FE if f['kind']=='building' and len(f['pts'])>3 and inT(f['pts'],5)];bld=fill(bldP,False) if bldP else np.zeros((Hh,WW),'uint8')
PIER=[(779,1028),(800,1028),(800,1104),(779,1104)]
sea=cut(M['sea'])
if t_=='B':sea=np.maximum(sea,fill([PIER],False)/255.)
WM=smo((cv2.GaussianBlur(sea,(0,0),2)>.5).astype('uint8')*255,3)
ENC=[np.array(f['pts']) for f in FE if f['kind']=='isla:course'];CM=cv2.subtract(fill([COURSE],False),fill(ENC,False));cos=(cut(M['cos'])>.5)
INB=np.maximum(CM,(cos*255).astype('uint8'));INB=np.maximum(INB,cv2.dilate(WM,np.ones((9,9),'uint8')))
INB=cv2.morphologyEx(INB,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(13,13)));INB[cut(M['EXC'])>.5]=0;INB=np.maximum(INB,CM);INB=np.maximum(INB,WM);INB=cv2.subtract(INB,cv2.dilate(bld,np.ones((7,7),'uint8')))
# el mar siempre es zona de agua, nunca fuera de límites; la playa de detrás del green del 10 acaba en la calle
G={n:fill([GREEN[n]]) for n in GREEN if inT(GREEN[n])};GA=np.maximum.reduce(list(G.values()))
FW_=fill([p for p in FWS if inT(p,5)])
fi=[np.array(f['pts']) for f in FE if f['kind']=='isla:fairway' and inT(f['pts'],3) and inC(f['pts'],5)]
if fi:FW_=cv2.subtract(FW_,fill(fi))
BL=[p for p in BKS if inT(p,3)];BS=[fill([b]) for b in BL]
nog=sfull(GA)>-1.1
BUN=np.maximum.reduce(BS) if BS else np.zeros_like(CM);BUN[nog]=0
# islas de hierba dentro de los búnkeres (iglesia del 13 y el del 16)
isl=[np.array(f['pts']) for f in FE if f['kind']=='isla:bunker' and inT(f['pts'],3)]
if isl:
    q=fill(isl);BUN[q>127]=0
for m in BS:
    m[nog]=0
    if isl:m[q>127]=0
play=(cut(PN['play'].astype('uint8').repeat(2,0).repeat(2,1))>.5).astype('uint8')*255   # playa: arena fina, se juega
play=cv2.morphologyEx(smo(play,6),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(17,17)));play[(sfull(CM)>-.5)|(sfull(WM)>-1.0)]=0
FW_=cv2.subtract(FW_,cv2.dilate(BUN,cv2.getStructuringElement(2,(7,7))))
# ---------- salidas
PL=place();TEEP={n:[np.array(o[1],float) for o in PL[n]] for n in MI};CARDM={n:[round(q[n-1]*Y) for q in(YR,YY,YW,YN)] for n in MI}
for n in MI:   # negras del 6: el tee nuevo de 2025, detrás del de siempre
    for i in(2,3):
        if np.hypot(*(TEEP[n][i]-TEEP[n][i-1]))<1.6:TEEP[n][i]=TEEP[n][i-1].copy()
dirT=lambda n,q:np.arctan2(*(HOLE[n][1]-q)[::-1])
TE=np.maximum(fill([p for p in TEES if inT(p,3)],False),fill([ell(*q,3.2,5.4,dirT(n,q)) for n in MI for q in TEEP[n]],False));TE[sfull(GA)>-3]=0;TE[sfull(BUN)>-1.5]=0
PA=line([np.array(f['pts']) for f in FE if f['kind']=='cartpath' and len(f['pts'])>1 and inT(f['pts'],10)],2.6)
RD=line([np.array(f['pts']) for f in FE if f['kind']=='road' and f['tags'].get('highway') in('primary','secondary','tertiary','residential','unclassified','service') and inT(f['pts'],20)],6);RD[sfull(CM)<-8]=0;PA=np.maximum(PA,RD)
PA[(sfull(GA)>-2)|(sfull(TE)>-.8)|(sfull(BUN)>-.8)|(sfull(FW_)>-.6)|(sfull(WM)>-3)]=0
ds=lambda m,lo:np.where(sfull(m)>lo,255,0).astype('uint8')
can=cut(PN['can'].repeat(2,0).repeat(2,1))>.5
semi=np.maximum.reduce([ds(FW_,-5.5),ds(GA,-7),ds(TE,-4),ds(BUN,-1.8)]);semi[(sfull(CM)<.5)&(sfull(GA)<-6)]=0;semi=smo(semi,6);semi[can&(sfull(FW_)<-2)&(sfull(GA)<-3)&(sfull(TE)<-2)]=0
ROC=np.where(cos&(play<128)&(WM<128)&(CM<128),255,0).astype('uint8');ROC=smo(ROC,4)
D=dict(fairway=sdf(FW_),green=np.maximum.reduce([sdf(m) for m in G.values()]),water=sdf(WM),bunker=sdf(np.maximum(BUN,play)),path=sdf(PA),inb=sdf(INB),tee=sdf(TE),in16=sdf(semi),mar=sdf(np.maximum(ROC,play)))   # mar: zona roja; donde además hay arena, es la playa
dB=sdf(BUN)
# ---------- relieve
X,F=np.meshgrid(np.arange(x0,x1)+.5,np.arange(f0,f1)+.5)
BZ=dict(D=31,F=33).get(t_,0)   # la altura cabe en 16 bits: las teselas con ladera bajan su cero
z5=T['z'][(f0+150)*2:(f1+150)*2,(x0+100)*2:(x1+100)*2]-SL
if t_=='B':
    q=cv2.resize(fill([PIER],False),(z5.shape[1],z5.shape[0]))>10;z5=np.where(q,-.5,z5)
f1m=lambda a:a.reshape(f1-f0,2,x1-x0,2).mean((1,3));sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
raw=f1m(gf(z5,2.4)).astype(float);h=f1m(gf(z5,1.5)).astype(float);big=f1m(gf(z5,7)).astype(float)
k=sm(-1,1.5,D['fairway']);h=h*(1-k)+f1m(gf(z5,3.4))*k           # calles: suaves, con sus ondulaciones
w=D['water']                                                 # fondo del mar y orilla limpia
bed=np.where(w>0,-.12-.20*np.clip(w,0,12.6)-.02*np.clip(w,0,3)**2,np.maximum(h,.12+.05*np.minimum(-w,6)));k=sm(-1.2,.4,w);h=np.where(w>-1.2,np.maximum(h,.1)*(1-k)+bed*k,np.maximum(h,.15));h=np.where(w>.4,bed,h)
def flat(h,d,val,r):k=sm(-r,0,d);return h*(1-k)+val*k
for n in MI:
    for q in TEEP[n]:
        d=sdf(fill([ell(*q,3.4,5.8,dirT(n,q))],False))
        if (d>0).sum()<8:print('!! salida fuera',n,q);continue
        A=np.c_[X[d>0],F[d>0],np.ones((d>0).sum())];c,*_=np.linalg.lstsq(A,h[d>0],rcond=None);sl=min(1,.012/max(1e-6,np.hypot(*c[:2])));h=flat(h,d,np.median(h[d>0])+.15+sl*(c[0]*(X-X[d>0].mean())+c[1]*(F-F[d>0].mean())),4.5)
GCEN={};SLP={}
for n,m in G.items():
    g=sdf(m);k=g>.4
    if k.sum()<60:continue
    A=np.c_[X[k]-X[k].mean(),F[k]-F[k].mean(),np.ones(k.sum())];c,*_=np.linalg.lstsq(A,raw[k],rcond=None);t=np.hypot(*c[:2])*100;tt=min(t,1.4+.30*t) if t>1.4 else t;tt=max(tt,.8);u=c[:2]/max(np.hypot(*c[:2]),1e-6)*tt/100   # inclinación real, contenida: el juego rueda con 0,066
    pl=c[0]*(X-X[k].mean())+c[1]*(F-F[k].mean())+c[2];res=gf(raw-pl,.8);qp=u[0]*(X-X[k].mean())+u[1]*(F-F[k].mean())+c[2]
    for sc,sg in((.95,.8),(.9,1.1),(.85,1.4),(.8,1.7),(.76,2),(.72,2.3),(.68,2.6),(.64,3),(.58,3.2),(.52,3.4),(.45,3.6),(.38,3.6),(.3,3.6)):   # se alargan las rampas antes que quitarlas
        v=qp+sc*gf(res,sg);gy,gx=np.gradient(gf(v,.6));s_=np.hypot(gx,gy)[g>.8];p98=np.percentile(s_,98)
        if p98<.053:break
    v=gf(v,.6);GCEN[n]=[round(float(q),1) for q in GC[n]];SLP[n]=(round(t,1),round(tt,1),round(sc,2),round(float(p98*100),1));h=flat(h,g,v+.05,4.5)
    if n in MI:print('green',n,GCEN[n],'m2',int((g>0).sum()),'inclinación real %',SLP[n][0],'->',SLP[n][1],'relieve x',SLP[n][2],'máx %',SLP[n][3],'cota',round(c[2],1))
for m in BS:
    d=sdf(m)
    if (d>0).sum()<4:continue
    ar=(d>0).sum();dep=.55+.45*min(1,ar/160);gk=1-sm(-2.2,-.5,D['green']);rim=(d>-1.6)&(d<.2);lip=np.median(h[rim]) if rim.any() else 0;cur=np.median(h[d>max(.6,np.percentile(d[d>0],60))])
    dep=max(.25,dep-max(0,lip-cur)*.8)       # lo que ya está hundido en el LiDAR no se vuelve a hundir
    h=h+(.16*np.exp(-((d+.7)/.6)**2)-dep*sm(-.25,1.7,d))*np.where(d>0,1,gk)
w_=sm(-4,-1,dB)*(1-sm(-1.7,-.2,D['green']));h=h*(1-w_)+gf(h,1.4)*w_
h=np.where(D['green']>-.5,h,gf(h,.45))
fine=np.maximum.reduce([D['green'],D['bunker'],D['tee']])>-3;med=np.maximum(D['fairway'],D['in16'])>-1;cliff=(D['mar']>-4)
h=h-BZ;h16=np.round(h/.002).astype('int32');h16=np.where(fine,h16,np.where(med,(np.round(h/.008)*4).astype('int32'),np.where(cliff,(np.round(h/.03)*15).astype('int32'),(np.round(gf(h,1.4)/.048)*24).astype('int32'))))
h16=np.where(D['water']>2,(np.round(h/.2)*100).astype('int32'),h16);h16=np.clip(h16,-32000,32000)
print(t_,'alturas',h.min().round(1),h.max().round(1),'fuera de rango',int((h>64).sum()))
out=[];clp=dict(fairway=(-6,4),green=(-8,6),water=(-7,12.6),bunker=(-4,2.5),path=(-5,1.6),inb=(-12.6,3),tee=(-5,2),in16=(-12.6,2),mar=(-3,2))
for k_ in ['fairway','green','water','bunker','path','inb','tee','in16','mar']:
    q=np.clip(np.round(np.clip(D[k_],*clp[k_])*10)+128,0,255);far=np.abs(D[k_])>(3.6 if k_ not in('in16','mar') else .8);st_=8 if k_ in('in16','inb','water','mar') else 4;q=np.where(far,128+np.round((q-128)/st_)*st_,q).clip(0,255).astype('uint8');out.append(np.diff(q.astype('int16'),axis=1,prepend=0).astype('uint8').tobytes())
# orden de Golf.course: 8 capas, alturas (alto y bajo) y, al final, la de la roca
L9=out.pop();dh=np.diff(h16,axis=1,prepend=0);dh=np.diff(dh,axis=0,prepend=0);dh=(dh&0xffff).astype('uint16');out+=[(dh>>8).astype('uint8').tobytes(),(dh&255).astype('uint8').tobytes(),L9]
z=zlib.compress(b''.join(out),9);print('bytes',len(z),'->',len(z)*4//3)
exec(open('veg_pb.py').read())
