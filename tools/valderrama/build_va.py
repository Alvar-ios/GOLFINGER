# Valderrama: contornos de OpenStreetMap comprobados sobre la ortofoto (PNOA), relieve MDT05 y vegetación LiDAR
import sys,json,zlib,base64,numpy as np,cv2
from scipy.ndimage import gaussian_filter as gf
sys.path.insert(0,'../g19')
from get import grid
from get_va import TILES,MINE as MINES,MG,E0,N0
t_=sys.argv[1];x0,x1,f0,f1=TILES[t_];K=4;W=(x1-x0)*K;Hh=(f1-f0)*K
I=cv2.imread(f'p{t_}.jpg');assert I.shape[:2]==(Hh,W),I.shape
FE=json.load(open('feat2.json'))
def inT(p,m=0):p=np.array(p);return ((p[:,0]>x0-m)&(p[:,0]<x1+m)&(p[:,1]>f0-m)&(p[:,1]<f1+m)).any()
feat=lambda k:[np.array(f['pts']) for f in FE if f['kind']==k and len(f['pts'])>2 and inT(f['pts'],5)]
# ---------- utilidades (como en el Nacional)
P=lambda p:np.round(np.array([[(a-x0)*K-.5,(b-f0)*K-.5] for a,b in p])*8).astype('int32')
def cr(q,n):
    o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        for t in np.arange(n)/n:o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return o
def spl(p):p=np.array(p,float);p=p[:-1] if np.allclose(p[0],p[-1]) else p;return cr(np.vstack([p[-1],p,p[0],p[1]]),6)
def fill(ps,smooth=True):
    m=np.zeros((Hh,W),'uint8')
    for p in ps:cv2.fillPoly(m,[P(spl(p) if smooth else p)],255,cv2.LINE_AA,3)
    return m
def line(ps,w):
    m=np.zeros((Hh,W),'uint8')
    for p in ps:cv2.polylines(m,[P(p)],False,255,int(w*K),cv2.LINE_AA,3)
    return m
fd=lambda m:cv2.distanceTransform(m,cv2.DIST_L2,5)/K
def sfull(m):b=(m>127).astype('uint8');return fd(b)-fd(1-b)
def down(d):return cv2.GaussianBlur(d.astype('float32'),(0,0),1.2).reshape((f1-f0),K,(x1-x0),K).mean((1,3))
sdf=lambda m:down(sfull(m))
def ell(x,y,a,b,t=0):return [(x+a*np.cos(k)*np.cos(t)+b*np.sin(k)*np.sin(t),y-a*np.cos(k)*np.sin(t)+b*np.sin(k)*np.cos(t)) for k in np.linspace(0,6.283,17)[:-1]]
smo=lambda m,s:(cv2.GaussianBlur((m>127).astype('float32'),(0,0),s)>.5).astype('uint8')*255
ys,xs=np.mgrid[0:Hh,0:W];Xf,Ff=xs/K+x0,ys/K+f0
img=I[::-1].copy()   # misma orientación que las máscaras (fila = avance)
# ---------- hoyos
MINE=MINES[t_];CO=[np.array(f['pts']) for f in FE if f['kind']=='course' and 'Valderrama' in f['tags'].get('name','')][0]
from shapely.geometry import Polygon,Point
CP=Polygon(CO).buffer(12)
HL={}
for f in FE:
    r=f['tags'].get('ref','')
    if f['kind']=='hole' and r.isdigit() and CP.contains(Point(f['pts'][0])) and CP.contains(Point(f['pts'][-1])):HL[int(r)]=np.array(f['pts'],float)
assert len(HL)==18,sorted(HL)
yd=lambda *a:[round(v*.9144) for v in a]
CB=[365,385,171,516,348,149,448,321,403,356,509,194,382,338,206,396,490,415]   # Professional, 6392 m
CW=yd(371,377,167,534,363,151,448,324,422,364,521,197,373,344,200,387,498,434);CY=yd(349,352,147,503,343,133,427,295,398,331,491,180,344,327,200,358,443,414);CR_=yd(313,311,119,456,282,126,374,253,361,285,434,145,313,299,160,316,409,375)
CARD={n:[CR_[n-1],CY[n-1],CW[n-1],CB[n-1]] for n in range(1,19)}
PAR=dict(zip(range(1,19),[4,4,3,5,4,3,4,4,4,4,5,3,4,4,3,4,5,4]))
Lp=lambda p:sum(np.hypot(*(p[i+1]-p[i])) for i in range(len(p)-1))
def along(p,s):
    if s<=0:u=p[0]-p[1];return p[0]+u/np.hypot(*u)*(-s)
    for i in range(len(p)-1):
        L=np.hypot(*(p[i+1]-p[i]))
        if s<=L:return p[i]+(p[i+1]-p[i])*s/L
        s-=L
    return p[-1]
# ---------- superficies
greens=feat('green');GK={}
for n in MINE:
    e=HL[n][-1];GK[n]=min(range(len(greens)),key=lambda i:np.hypot(*(greens[i][:-1].mean(0)-e)))
G={}
for i,g in enumerate(greens):G[next((n for n,k in GK.items() if k==i),f'o{i}')]=fill([g])
GA=np.maximum.reduce(list(G.values()))
FW=fill(feat('fairway'));BS=[fill([b]) for b in feat('bunker')];BUN=np.maximum.reduce(BS)
CM=fill([CO],False);bld=fill([np.array(f['pts']) for f in FE if f['kind']=='building' and inT(f['pts'],5)],False)
INB=cv2.subtract(CM,cv2.dilate(bld,np.ones((9,9),'uint8')))
def loadz(f):
    L=open(f,errors='ignore').read().split('\n');i=[q for q,l in enumerate(L) if l.startswith('ncols')][0];h={l.split()[0]:float(l.split()[1]) for l in L[i:i+5]};n=int(h['ncols']);m=int(h['nrows']);v=[]
    for l in L[i+5:]:
        if l.startswith('--'):break
        try:v+=[float(q) for q in l.split()]
        except ValueError:continue
    return np.array(v[:n*m]).reshape(m,n),h
Z,HD=loadz('z.asc');BASE=60
def height(X,F):return cv2.remap(Z.astype('float32'),((E0+X-HD['xllcorner'])/5-.5).astype('float32'),((HD['yllcorner']+HD['nrows']*5-N0-F)/5-.5).astype('float32'),cv2.INTER_CUBIC)
# vegetación: LiDAR (2 px/m, con margen) y foto
V_=np.load(f'veg{t_}.npz');L2=2;o_=MG*L2;gw,gh=(x1-x0)*L2,(f1-f0)*L2;core=(slice(o_,o_+gh),slice(o_,o_+gw))
half=lambda m,i=cv2.INTER_AREA:cv2.resize(m,(gw,gh),interpolation=i);fulls=lambda m:cv2.resize(m,(W,Hh),interpolation=cv2.INTER_NEAREST)
J=cv2.GaussianBlur(img,(0,0),2).astype(int);sm_=J.sum(2);gr=(J[...,1]>=J[...,2]-2)&(J[...,1]>J[...,0]+2)
dark=((sm_<215)&(J[...,1]>=J[...,2]-6)).astype('uint8');turf=(gr&(sm_>205)).astype('uint8')
hiF=fulls(V_['hi'][core]);loF=fulls(V_['lo'][core])
can=((hiF>0)&(turf==0)&(sm_<330)|(dark>0)&((hiF|loF)>0)|((dark>0)&(sm_<175))).astype('uint8')
hard=np.maximum.reduce([bld]);can[hard>100]=0
can=cv2.morphologyEx(can,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(9,9)))
# ---------- salidas: la zona de salida real (OSM) que toca a cada distancia de la tarjeta
teeO=feat('tee');TEEP={};CARDM={};sB,sG=sfull(BUN),sfull(GA)
for n in MINE:
    p=HL[n].copy();L=Lp(p);u=(p[1]-p[0])/np.hypot(*(p[1]-p[0]));nn=np.array([-u[1],u[0]]);bx=[]
    for q in teeO:
        c=q[:-1].mean(0);r=c-p[0];s,w=r@u,r@nn
        if -22<s<L*.5 and abs(w)<(46 if n==15 else 24):
            hl=max(abs((v-c)@u) for v in q);bx.append((s,w,max(0,hl-2.2),c))
    tt=[];cm=[]
    for d in CARD[n]:
        st=L-d;b=min(bx,key=lambda b:max(0,abs(st-b[0])-b[2])+.12*abs(b[1])) if bx else None
        if b is not None and abs(st-b[0])<34:s=np.clip(st,b[0]-b[2],b[0]+b[2]);q=b[3]+u*(s-b[0])
        else:q=along(p,max(0,st))
        tt.append(q);real=np.hypot(*(p[1]-q))+Lp(p[1:]) if len(p)>2 else np.hypot(*(p[-1]-q));cm.append(real)
    TEEP[n]=tt;off=[round(a-b) for a,b in zip(cm,CARD[n])];CARDM[n]=[d if abs(o)<=9 else round(a) for d,o,a in zip(CARD[n],off,cm)]
    print('salidas',n,'tarjeta',CARD[n],'medido-tarjeta',off)
TE=np.maximum(fill(teeO,False),fill([ell(*q,3.0,5.0,np.arctan2(*(HL[n][1]-HL[n][0])[::-1])) for n in MINE for q in TEEP[n]],False))
# ---------- agua: lagos (planos) y arroyos (solo decorado)
water=[];stream=[];casc=[]
for f in FE:
    if f['kind'] not in('water','water_hazard') or len(f['pts'])<4 or not inT(f['pts']):continue
    pg=Polygon(f['pts']).buffer(0)
    if not pg.intersects(CP.buffer(130)) or pg.area<60:continue
    r=2*pg.area/pg.length
    if pg.area<450 and not CP.contains(pg.centroid):continue
    if pg.centroid.distance(Point(-172,300))<8 and pg.area<400:casc.append(np.array(f['pts']));continue
    (water if r>3.6 and pg.area>330 else stream).append(np.array(f['pts']))
WM=fill(water) if water else np.zeros((Hh,W),'uint8')
SM=fill(stream,False) if stream else np.zeros((Hh,W),'uint8')
print('lagos',[round(Polygon(w).area) for w in water],'arroyos',[round(Polygon(w).area) for w in stream],'cascada',len(casc))
paths=[np.array(f['pts']) for f in FE if f['kind'] in('cartpath','path') and len(f['pts'])>1 and inT(f['pts'])]
PA=line(paths,2.6)
roads=[np.array(f['pts']) for f in FE if f['kind']=='road' and f['tags'].get('highway') not in('footway','path','track','steps') and len(f['pts'])>1 and inT(f['pts'],60)]
RD=line(roads,6)
ds=lambda m,lo:np.where(sfull(m)>lo,255,0).astype('uint8')
semi=np.maximum.reduce([((turf>0)&(CM>127)).astype('uint8')*255,line([np.vstack([TEEP[n][3],HL[n][1:]]) for n in MINE if PAR[n]>3],16),ds(FW,-6),ds(GA,-7),ds(TE,-4),ds(BUN,-2.5)])
semi[(can>0)&(sfull(FW)<-2.5)&(sfull(GA)<-6)&(sfull(TE)<-3)]=0
semi=cv2.morphologyEx(smo(semi,6),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(13,13)))
n_,l_,s_t,_=cv2.connectedComponentsWithStats((semi<128).astype('uint8'))
for k in range(1,n_):
    if s_t[k,4]/K/K<46:semi[l_==k]=255
D=dict(fairway=sdf(FW),green=np.maximum.reduce([sdf(m) for m in G.values()]),water=sdf(WM),bunker=sdf(BUN),path=sdf(PA),inb=sdf(INB),tee=sdf(TE),in16=sdf(semi))
# ---------- relieve
X,F=np.meshgrid(np.arange(x0,x1)+.5,np.arange(f0,f1)+.5);raw=height(X.astype('float32'),F.astype('float32')).astype(float)-BASE
h=gf(raw,2.6);raw=h.copy();lo=gf(h,16);sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));bmp=lambda x,y,s:np.exp(-((X-x)**2+(F-y)**2)/s)
h=lo+(h-lo)*(1+.35*sm(0,14,-D['green'])*sm(1,8,-D['water'])*sm(-6,2,D['inb']))
def flat(h,d,val,r):k=sm(-r,0,d);return h*(1-k)+val*k
for n in MINE:
    for q in TEEP[n]:
        d=sdf(fill([ell(*q,3.2,5.4,np.arctan2(*(HL[n][1]-HL[n][0])[::-1]))],False));A=np.c_[X[d>0],F[d>0],np.ones((d>0).sum())];c,*_=np.linalg.lstsq(A,h[d>0],rcond=None);sl=min(1,.012/max(1e-6,np.hypot(*c[:2])));cx,cf=X[d>0].mean(),F[d>0].mean();h=flat(h,d,h[d>0].mean()+.12+sl*(c[0]*(X-cx)+c[1]*(F-cf)),4.5)
GCEN={}
def shape(k,m,lim,kk=.6):
    global h
    g=sdf(m)
    if (g>0).sum()<30:return
    A=np.c_[X[g>0],F[g>0],np.ones((g>0).sum())];c,*_=np.linalg.lstsq(A,raw[g>0],rcond=None);mm=(A@c).mean()+.45;n=np.hypot(*c[:2]);q=min(kk,lim/max(n,1e-6));cx,cf=X[g>0].mean(),F[g>0].mean();GCEN[k]=(round(cx,1),round(cf,1))
    if isinstance(k,int):print('green',k,GCEN[k],round((g>0).sum()),'m2; pendiente real %',(c[:2]*100).round(1),'-> x',round(q,2),'cota',round(mm+BASE,1))
    v=mm+q*c[0]*(X-cx)+q*c[1]*(F-cf);rn=np.random.RandomState(sum(map(ord,str(k)))*7%999)
    if isinstance(k,int):
        ax=np.linalg.svd(A[:,:2]-A[:,:2].mean(0),full_matrices=False)[2][0]
        for s_,a in ((-7,.10),(1,-.08),(7.5,.09)):p=rn.uniform(-3.5,3.5);v=v+a*bmp(cx+ax[0]*s_-ax[1]*p,cf+ax[1]*s_+ax[0]*p,rn.uniform(34,50))
        if k==4:   # La Cascada: green de dos plataformas
            sd=(X-cx)*ax[0]+(F-cf)*ax[1];sg=1 if c[0]*ax[0]+c[1]*ax[1]>0 else -1;v=v+.34*sm(-3,3,sd*sg)-.17
    h=flat(h,g,v-(v[g>0].mean()-mm),7)
for k,m in G.items():shape(k,m,.021)
WL=[]
for wp in water:
    dp=sdf(fill([wp]))
    if (dp>0).sum()<30:continue
    LV=float(np.percentile(raw[dp>1.5],25)) if (dp>1.5).sum()>5 else float(raw[dp>0].min());gk=1-sm(-2.2,-.4,D['green']);wk=(1-sm(0,4,-dp))*gk
    h=np.where(dp>0,LV-.2-1.2*sm(0,3,dp),h*(1-wk)+wk*np.maximum(h*0+LV+.35*sm(-.2,.8,-dp),np.minimum(h,LV+2.5)));WL.append((wp,LV));print('agua cota',round(LV+BASE,2))
if stream:
    ds_=sdf(SM);h=h-.45*sm(-1.2,.6,ds_)
for m in BS:
    d=sdf(m)
    if (d>0).sum()<4:continue
    dep=.75+.5*min(1,(d>0).sum()/180);h=h+.16*np.exp(-((d+.8)/.7)**2)-dep*sm(-.25,1.9,d)
w_=sm(-4,-1,D['bunker'])*(1-sm(-1,1.5,D['green']));h=h*(1-w_)+gf(h,1.6)*w_
h=gf(h,.55)
# fino (2 mm) donde se juega; lejos basta menos: pesa mucho menos
fine=np.maximum.reduce([D['green'],D['bunker'],D['tee']])>-3;med=np.maximum(D['fairway'],D['in16'])>-1
h16=np.round(h/.002).astype('int32');h16=np.where(fine,h16,np.where(med,(np.round(h/.008)*4).astype('int32'),(np.round(gf(h,1.6)/.048)*24).astype('int32')))
print('alturas',h.min().round(1),h.max().round(1))
out=[]
clp=dict(fairway=(-6,4),green=(-8,6),water=(-7,12.6),bunker=(-4,2.5),path=(-5,1.6),inb=(-12.6,3),tee=(-5,2),in16=(-12.6,2))
for k_ in ['fairway','green','water','bunker','path','inb','tee','in16']:
    q=np.clip(np.round(np.clip(D[k_],*clp[k_])*10)+128,0,255);far=np.abs(D[k_])>(3.6 if k_!='in16' else .8);st_=8 if k_ in('in16','inb') else 4;q=np.where(far,128+np.round((q-128)/st_)*st_,q).clip(0,255).astype('uint8');out.append(np.diff(q.astype('int16'),axis=1,prepend=0).astype('uint8').tobytes())
dh=np.diff(h16,axis=1,prepend=0);dh=np.diff(dh,axis=0,prepend=0);dh=(dh&0xffff).astype('uint16');out+=[(dh>>8).astype('uint8').tobytes(),(dh&255).astype('uint8').tobytes()]
z=zlib.compress(b''.join(out),9);print('bytes',len(z),'->',len(z)*4//3)
# ---------- árboles: cada copa del LiDAR y de la foto, con su especie
rn=np.random.RandomState(ord(t_)*13)
CA=np.zeros(V_['hi'].shape,'uint8');CA[:]=V_['hi'];CA[core]=half(can,cv2.INTER_NEAREST)
mow=np.maximum.reduce([D['green']+3,D['tee']+3.2,D['bunker']+1.2,D['path']+2.2,D['water']+1,np.where(D['fairway']>-1,-1,-9)]);mow=cv2.resize(mow.astype('float32'),(gw,gh))
CA[core]&=(mow<0).astype('uint8');rdM=half(np.maximum(RD,cv2.dilate(bld,np.ones((13,13),'uint8'))),cv2.INTER_AREA);CA[core]&=(rdM<60).astype('uint8')
CA=cv2.morphologyEx(CA,cv2.MORPH_OPEN,np.ones((3,3),'uint8'))
open_=np.full(CA.shape,-60.,'float32');open_[core]=cv2.resize(np.maximum(D['in16'],D['fairway']).astype('float32'),(gw,gh))
od=np.zeros(CA.shape,'uint8');od[core]=(cv2.resize(np.maximum(D['in16'],D['fairway']).astype('float32'),(gw,gh))>0);od=cv2.distanceTransform(1-od,cv2.DIST_L2,5)/L2  # m hasta lo abierto
inC=np.zeros(CA.shape,'uint8');inC[core]=half(CM,cv2.INTER_NEAREST)>0
dd=cv2.distanceTransform(CA,cv2.DIST_L2,5)/L2;TR=[];cell={}
def free(x,y,q,k):
    for i in range(-2,3):
        for j in range(-2,3):
            for a,c,e in cell.get((int(x//9)+i,int(y//9)+j),()):
                if (x-a)**2+(y-c)**2<(k*(q+e))**2:return False
    return True
def add(x,y,q):TR.append([x,y,q]);cell.setdefault((int(x//9),int(y//9)),[]).append((x,y,q))
pk=(dd==cv2.dilate(dd,np.ones((7,7))))&(dd>1.3)&(dd<7);yy,xx=np.where(pk)
for i in np.argsort(-dd[yy,xx]):
    x,y,q=xx[i]/L2+x0-MG,yy[i]/L2+f0-MG,float(np.clip(dd[yy[i],xx[i]]*1.12+.5,2.2,6.8))
    if od[yy[i],xx[i]]<70 and free(x,y,q,.60):add(x,y,q)
yy,xx=np.where((dd>1.6)&(od<95));o=rn.permutation(len(yy))
for band,(a,b,sp) in enumerate(((0,13,(4.2,6.6)),(13,32,(5.6,7.4)),(32,85,(7.5,10)))):
    for i in o:
        d_=od[yy[i],xx[i]]
        if not a<=d_<b:continue
        x,y=xx[i]/L2+x0-MG,yy[i]/L2+f0-MG;q=rn.uniform(*sp);q=min(q,dd[yy[i],xx[i]]*1.1+1.4)
        if free(x,y,q,.70 if band<2 else .80):add(x,y,q)
near_b=cv2.distanceTransform((cv2.copyMakeBorder((half(bld,cv2.INTER_AREA)>60).astype('uint8'),o_,o_,o_,o_,cv2.BORDER_CONSTANT)==0).astype('uint8'),cv2.DIST_L2,5)/L2
wd_=np.minimum(cv2.distanceTransform((cv2.copyMakeBorder((half(np.maximum(WM,SM),cv2.INTER_AREA)>60).astype('uint8'),o_,o_,o_,o_,cv2.BORDER_CONSTANT)==0).astype('uint8'),cv2.DIST_L2,5)/L2,99)
ns=lambda x,y,s,p:np.sin(x/s+p)*np.sin(y/s*1.13+p*2.1)+.6*np.sin(x/s*2.3+y/s*1.7+p)
# 0 alcornoque 1 acebuche 2 quejigo 3 pino piñonero 4 higuera 5 ciprés 6 palmera 7 jacaranda 8 morera
def species(x,y,q):
    i,j=int((y-f0+MG)*L2),int((x-x0+MG)*L2);r=rn.rand();inc=inC[i,j]>0;w=wd_[i,j];nb=near_b[i,j]
    if not inc and nb<16:return [6,5,7,3,1,7,0][rn.choice(7,p=[.20,.18,.16,.14,.16,.0,.16])]
    if inc and nb<22 and t_ in 'XW' and r<.5:return [6,5,7][int(r*6)]
    if t_=='V' and 150<x<330 and 340<y<560:return 0 if r<.12 else 1 if r<.80 else 2 if r<.9 else 3   # santuarios 3, 4 y 6: suelo calizo, acebuche y lentisco
    if t_=='V' and x<-120:return 1 if r<.55 else 0 if r<.85 else 3
    if w<16 and r<.30:return 4 if r<.17 else 8
    if t_=='Z' and 1290<x<1420 and 90<y<190 and r<.16:return 8 if r<.09 else 4
    p=ns(x,y,46,ord(t_))
    if p>.95 and r<.62:return 3
    if p<-.9 and r<.55:return 1
    return 0 if r<.66 else 1 if r<.80 else 2 if r<.92 else 3
KP=[]
for x,y,q in TR:
    i,j=int((y-f0+MG)*L2),int((x-x0+MG)*L2);k=species(x,y,q);far=od[i,j]
    KP.append((x,y,{4:min(q,3.6),5:1.5+.3*rn.rand(),6:2.6+.6*rn.rand(),7:min(q,4.6),1:min(q,4.8)}.get(k,q),k,0 if far<11 or k in(5,6,7) and far<26 else 1))
# la línea de vista de cada salida queda libre: los árboles de la vaguada, por debajo
Hq=lambda x,y:float(h[int(np.clip(y-f0,0,h.shape[0]-1)),int(np.clip(x-x0,0,h.shape[1]-1))]);KP2=[]
for k in KP:
    x,y,q=k[:3];keep=q
    for n in MINE:
        end=HL[n][-1] if PAR[n]==3 else HL[n][1]
        for a in TEEP[n]:
            v=end-a;L=np.hypot(*v);m=min(1,(L if PAR[n]==3 else 130)/L);t=((np.array([x,y])-a)@v)/(v@v)
            if not 0<t<m:continue
            w=abs((x-a[0])*v[1]-(y-a[1])*v[0])/L
            if w<9+.45*q+.03*t*L:
                sight=(Hq(*a)+1.4)*(1-t)+(Hq(*end)-.5)*t;keep=min(keep,(sight-Hq(x,y))/(2.45 if k[3]==3 else 2.1))
    if keep>=1.7:KP2.append((x,y,keep,*k[3:]))
print('árboles quitados o bajados por la línea de salida',len(KP)-len(KP2));KP=KP2
import collections;print('árboles',len(KP),'de cerca',sum(1-k[4] for k in KP),collections.Counter(k[3] for k in KP))
# ---------- matorral y flores
# 0 lentisco 1 jara 2 retama 3 lavanda 4 adelfa 5 buganvilla 6 camelia 7 agapanto 8 junco 9 romero
BU=[];bc={}
def addb(x,y,q,k,gap=.8):
    c=(int(x//4),int(y//4))
    for i in range(-1,2):
        for j in range(-1,2):
            for a,b,e in bc.get((c[0]+i,c[1]+j),()):
                if (x-a)**2+(y-b)**2<(gap*(q+e))**2:return 0
    BU.append((x,y,q,k));bc.setdefault(c,[]).append((x,y,q));return 1
at=lambda k,x,f:D[k][int(np.clip(f-f0,0,D[k].shape[0]-1)),int(np.clip(x-x0,0,D[k].shape[1]-1))]
clear=lambda x,y,m=1.2:max(at('in16',x,y)+m,at('path',x,y)+1.6,at('green',x,y)+6,at('tee',x,y)+3,at('bunker',x,y)+2,at('fairway',x,y)+4,at('water',x,y)+.8)<0
inb_=lambda x,y,m=1:x0+m<x<x1-m and f0+m<y<f1-m
def bed(cx,cy,rad,n,ks,qr,free_=lambda x,y:True):
    for _ in range(n*8):
        a,r=rn.rand()*6.283,rad*rn.rand()**.5;x,y=cx+r*np.cos(a),cy+r*np.sin(a)
        if inb_(x,y) and free_(x,y) and addb(x,y,rn.uniform(*qr),ks[rn.randint(len(ks))],.72):
            n-=1
            if n<=0:break
def lane(x,y,m=7.5):   # pasillo de salida: nada delante de quien juega
    for n in MINE:
        p1=HL[n][1]
        for q in TEEP[n]:
            e=q+(p1-q)*min(1,130/np.hypot(*(p1-q)));v=e-q;t=((np.array([x,y])-q)@v)/(v@v)
            if 0<t<1 and abs((x-q[0])*v[1]-(y-q[1])*v[0])/np.hypot(*v)<m:return False
    return True
nogo=lambda x,y:lane(x,y) and max(at('path',x,y)+1.5,at('green',x,y)+4,at('tee',x,y)+1.6,at('bunker',x,y)+1.6,at('fairway',x,y)+3.5,at('water',x,y)+.8)<0
# macizos de flores junto a las salidas, a los lados y siempre por detrás de la línea de tiro
for n in MINE:
    p=HL[n];u=(p[1]-p[0])/np.hypot(*(p[1]-p[0]));nn=np.array([-u[1],u[0]])
    for j,q in enumerate(TEEP[n]):
        for s_ in(-1,1):
            c=q-u*(5+rn.rand()*3)+nn*s_*(6.5+rn.rand()*1.5);bed(*c,2.4,7,[[7,7,3],[3,3,9],[7,3,7],[6,6,9]][(n+j)%4] if n!=12 else [6],(.38,.62),nogo)
# hoyo 12, Las Camelias: camelias detrás y a los lados del green
if t_=='Z':
    g=np.array(GCEN[12]);u=HL[12][-1]-HL[12][0];a0=np.arctan2(u[1],u[0])
    for a in np.linspace(-1.75,1.75,19):
        for r in(23,27,31):bed(g[0]+r*np.cos(a0+a),g[1]+r*np.sin(a0+a),1.9,2,[6],(.8,1.3),nogo)
# orillas: juncos y adelfas
for wp in water+stream:
    pg=Polygon(wp).buffer(0);L=pg.exterior.length if pg.geom_type=='Polygon' else 0
    if not CP.contains(pg.centroid):continue
    for s_ in np.arange(0,L,1.7):
        q=pg.exterior.interpolate(s_);x,y=q.x+rn.uniform(-.5,.5),q.y+rn.uniform(-.5,.5)
        if not inb_(x,y):continue
        g=max(at('green',x,y)+7,at('fairway',x,y)+3)
        if g<0 and ns(x,y,9,1)>-.15:addb(x,y,rn.uniform(.5,.95),8,.42)
        if rn.rand()<.42:
            c=np.array(pg.centroid.coords[0]);v=np.array([x,y])-c;v/=np.hypot(*v)+1e-6;e=np.array([x,y])+v*rn.uniform(2,5.5)
            if inb_(*e) and nogo(*e) and at('water',*e)<-1.5:addb(*e,rn.uniform(.8,1.5),4,.7)
# buganvillas, adelfas y romero junto a las casas
yy,xx=np.where((near_b>1.2)&(near_b<4)&(od<60))
for i in rn.permutation(len(yy))[:6000]:
    x,y=xx[i]/L2+x0-MG,yy[i]/L2+f0-MG
    if len(BU)>10**6 or not inb_(x,y) or not nogo(x,y):continue
    if rn.rand()<.10:addb(x,y,rn.uniform(.9,1.7),[5,5,4,9][rn.randint(4)],1.0)
nb0=len(BU)
# sotobosque: al borde de los árboles, por manchas
yy,xx=np.where((od>1.0)&(od<11));cnt=0
for i in rn.permutation(len(yy)):
    x,y=xx[i]/L2+x0-MG,yy[i]/L2+f0-MG
    if cnt>=1150:break
    if not inb_(x,y) or not clear(x,y) or not lane(x,y,4) or inC[yy[i],xx[i]]==0 and rn.rand()<.7:continue
    p,p2=ns(x,y,13,2),ns(x,y,21,5)
    if p<-.55:continue
    k=0 if p2<-.35 else 1 if p2<.1 else 2 if p2<.55 else 3 if p2<.9 else 9
    if rn.rand()<.25:k=0
    q=rn.uniform(*{0:(.8,1.6),1:(.6,1.1),2:(.8,1.4),3:(.4,.7),9:(.45,.8)}[k])
    cnt+=addb(x,y,q,k,.78)
print('matas',len(BU),collections.Counter(b[3] for b in BU))
hz=round(float(np.percentile(np.r_[h[0],h[-1],h[:,0],h[:,-1]],30)),1);print('horizonte',hz)
OX,OF=dict(V=(60,400),W=(550,35),X=(900,110),Y=(1160,150),Z=(1500,75))[t_]
sh=lambda p:[[round(float(q[0])-OX,1),round(float(q[1])-OF,1),*[round(float(z),1) if isinstance(z,float) else int(z) for z in q[2:]]] for q in p]
pack=lambda p:base64.b64encode(np.array([[round((q[0]-OX)*10),round((q[1]-OF)*10),round(q[2]*10)|(q[3]|(q[4] if len(q)>4 else 0)<<4)<<8] for q in p],'int32').astype('<i2').tobytes()).decode()
simp=lambda p,t=.35:np.array(Polygon(p).simplify(t).exterior.coords)[:-1]
wat=[[round(float(wp[:,0].min())-OX-2,1),round(float(wp[:,0].max())-OX+2,1),round(float(wp[:,1].min())-OF-2,1),round(float(wp[:,1].max())-OF+2,1),round(LV,2)] for wp,LV in WL]
# casas y piscinas
HS=[]
for f in FE:
    if f['kind']!='building' or len(f['pts'])<4:continue
    p=np.array(f['pts'],'float32');c=p.mean(0)
    if not(x0-70<c[0]<x1+70 and f0-70<c[1]<f1+70):continue
    (cx,cy),(a,b),an=cv2.minAreaRect(p);an=np.radians(an)
    if b>a:a,b,an=b,a,an+np.pi/2
    if b<4.5 or a*b<45:continue
    if CP.contains(Point(cx,cy)) and max(at('in16',cx,cy),at('fairway',cx,cy))>3 and a*b<150:continue
    HS.append([round(cx-OX,1),round(cy-OF,1),round(a,1),round(b,1),round(3.4+min(5,a*b/130),1),round(float(np.arctan2(np.sin(an),np.cos(an))),2)])
HS.sort(key=lambda q:np.hypot(q[0],q[1]));HS=HS[:70]
hv=cv2.cvtColor(cv2.GaussianBlur(img,(0,0),1.2),cv2.COLOR_BGR2HSV);po=((hv[...,0]>84)&(hv[...,0]<106)&(hv[...,1]>70)&(hv[...,2]>125)).astype('uint8');po=cv2.morphologyEx(po,cv2.MORPH_OPEN,np.ones((5,5),'uint8'))
n_,l_,s_t,_=cv2.connectedComponentsWithStats(po);PO=[]
for k in range(1,n_):
    a=s_t[k,4]/K/K
    if not 14<a<260:continue
    cs,_=cv2.findContours(((l_==k)*1).astype('uint8'),0,1);(cx,cy),(w,l),an=cv2.minAreaRect(cs[0]);x,y=cx/K+x0,cy/K+f0
    if not CP.contains(Point(x,y)):PO.append([round(x-OX,1),round(y-OF,1),round(w/K,1),round(l/K,1),round(float(np.radians(an)),2)])
print('casas',len(HS),'piscinas',len(PO))
st=[[[round(float(a)-OX,1),round(float(b)-OF,1)] for a,b in simp(s,.5)] for s in stream if CP.intersects(Polygon(s).buffer(0))]
cour=np.array(Polygon(CO).simplify(1).exterior.coords)[:-1]
json.dump(dict(id=t_,va=1,semi=1,hz=hz,tr=pack(KP),bu=pack(BU),x0=x0-OX,f0=f0-OF,w=x1-x0,h=f1-f0,waters=wat,lake=sh(simp(WL[0][0])) if WL else [],ponds=[sh(simp(w)) for w,_ in WL[1:]],st=st,hs=HS,po=PO,inb=sh(cour),data=base64.b64encode(z).decode()),open(f'../../va{t_}.json','w'),separators=(',',':'))
import os;print('json',os.path.getsize(f'../../va{t_}.json'))
np.savez_compressed(f'q{t_}.npz',h=h,**{k:v.astype('float32') for k,v in D.items()})
json.dump(dict(CARDM=CARDM,TEEP={n:[list(map(float,q)) for q in v] for n,v in TEEP.items()},GCEN={str(k):v for k,v in GCEN.items() if isinstance(k,int)},O=[OX,OF]),open(f'meta{t_}.json','w'))
V=I.copy();cols=dict(fairway=(0,255,255),green=(0,0,255),water=(255,170,0),bunker=(255,0,255),path=(200,255,200),inb=(255,255,255),tee=(0,140,255),in16=(120,220,60))
for k_,cc in cols.items():
    q=cv2.resize(D[k_][::-1].astype('float32'),(W,Hh));cs,_=cv2.findContours((q>0).astype('uint8'),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);cv2.drawContours(V,cs,-1,cc,3,cv2.LINE_AA)
SC=[(40,90,255),(210,220,160),(80,230,200),(0,200,60),(0,255,160),(255,120,40),(255,255,0),(255,60,200),(0,0,0)];BC=[(60,140,60),(255,255,255),(0,230,255),(230,90,170),(200,120,255),(200,0,255),(60,60,255),(255,120,60),(120,200,190),(200,120,120)]
for a,c,q,k,l in KP:cv2.circle(V,(int((a-x0)*K),int((f1-c)*K)),int(q*K),SC[k],3 if not l else 1)
for a,c,q,k in BU:cv2.circle(V,(int((a-x0)*K),int((f1-c)*K)),max(3,int(q*K)),BC[k],-1)
for n in MINE:
    for q,cc in zip(TEEP[n],[(0,0,255),(0,220,255),(255,255,255),(0,0,0)]):cv2.circle(V,(int((q[0]-x0)*K),int((f1-q[1])*K)),9,cc,-1)
cv2.imwrite(f'ov{t_}.jpg',cv2.resize(grid(V,x0,f1,4,50),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
