# Club de Campo Villa de Madrid, Recorrido Negro: calles, greens y salidas calcados de la ortofoto (ccdata.py), búnkeres recortados de la foto (sand.json),
# relieve MDT05, arroyo Pozuelo y caminos de OpenStreetMap, vegetación de la foto y del LiDAR. Uso: python3 build_cc.py <K|L|M|N>
import sys,json,zlib,base64,os,numpy as np,cv2,collections
from scipy.ndimage import gaussian_filter as gf,gaussian_filter1d as gf1
from shapely.geometry import Polygon,Point,LineString
from get_ccv import *
from ccdata import *
from zz import loadz
t_=sys.argv[1];x0,x1,f0,f1=TILES[t_];K=4;WW=(x1-x0)*K;Hh=(f1-f0)*K;MI=MINE[t_]
I=cv2.imread(f'p{t_}.jpg');assert I.shape[:2]==(Hh,WW),I.shape
FE=json.load(open('feat2.json'));SA=json.load(open('sand.json'))
def inT(p,m=0):p=np.array(p);return ((p[:,0]>x0-m)&(p[:,0]<x1+m)&(p[:,1]>f0-m)&(p[:,1]<f1+m)).any()
# ---------- utilidades (como en los otros campos)
P=lambda p:np.round(np.array([[(a-x0)*K-.5,(b-f0)*K-.5] for a,b in p])*8).astype('int32')
def cr(q,n):
    o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        for t in np.arange(n)/n:o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return o
def spl(p):p=np.array(p,float);p=p[:-1] if np.allclose(p[0],p[-1]) else p;return cr(np.vstack([p[-1],p,p[0],p[1]]),6)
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
img=I[::-1].copy()   # misma orientación que las máscaras (fila = avance)
# ---------- límites, edificios, caminos
CO=[np.array(f['pts']) for f in FE if f['kind']=='course' and len(f['pts'])==111][0];CP=Polygon(CO).buffer(0)
if t_=='K':pass
bldP=[np.array(f['pts']) for f in FE if f['kind']=='building' and len(f['pts'])>3 and inT(f['pts'],5)]
# edificios que faltan en OSM: la casa club (tejados de pizarra), el pabellón de golf y las casas de al lado: centro, largo, ancho, giro
CLUB=[(508,943,26,13,-.45),(507,926,20,12,-.45),(517,973,19,18,-.12),(489,908,34,13,.18),(462,905,16,12,.2),(246,985,56,46,-.02)]
box=lambda x,y,a,b,r:np.array([(x+u*a/2*np.cos(r)-v*b/2*np.sin(r),y+u*a/2*np.sin(r)+v*b/2*np.cos(r)) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))])
bldP+=[q for q in(box(*c) for c in CLUB) if inT(q,5)]
bld=fill(bldP,False) if bldP else np.zeros((Hh,WW),'uint8')
CM=fill([CO],False);INB=cv2.subtract(CM,cv2.dilate(bld,np.ones((9,9),'uint8')))
hw=lambda *k:[np.array(f['pts']) for f in FE if f['kind']=='road' and f['tags'].get('highway') in k and len(f['pts'])>1 and inT(f['pts'],20)]
pth=[q for q in hw('path','footway','track','service') if LineString(q).intersection(CP).length>4]
big=hw('motorway','trunk','trunk_link','unclassified','tertiary','secondary','residential','cycleway')
# ---------- greens, calles, búnkeres
G={n:fill([green(n)]) for n in MI};mine=[Polygon(green(n)) for r in MINE.values() for n in r]
oth=[np.array(f['pts']) for f in FE if f['kind']=='green' and len(f['pts'])>3 and inT(f['pts'],5)]
oth=[g for g in oth if CP.contains(Point(g[:-1].mean(0))) and min(q.distance(Point(g[:-1].mean(0))) for q in mine)>8]
for i,g in enumerate(oth):G[f'o{i}']=fill([g])
for r in MINE.values():
    for n in r:
        if n not in G and inT(green(n)):G[f'm{n}']=fill([green(n)])
GA=np.maximum.reduce(list(G.values()))
own=[p for r in MINE.values() for n in r for p in fairways(n) if inT(p,5)];FW_=fill(own) if own else np.zeros((Hh,WW),'uint8')
J=cv2.GaussianBlur(img,(0,0),2).astype(int);sm_=J.sum(2);grn=(J[...,1]-J[...,2]>13)&(J[...,1]-J[...,0]>4);V_=np.load(f'veg{t_}.npz');can=V_['can'].copy();hiL=V_['hi']
turf=(grn&(can==0)&(sm_>150)).astype('uint8');turf=cv2.morphologyEx(turf,cv2.MORPH_CLOSE,np.ones((5,5),'uint8'))
def black(p):   # ¿es la calle de uno de los nuestros?
    g=Polygon(p).buffer(0);return any(sum(g.contains(Point(q)) for q in [W(n,(a+b)/2,s) for s,a,b in FW.get(n,[]) if s])>.45*len(FW.get(n,[1])) for n in PAR if FW.get(n)) or any(g.contains(Point(green(n).mean(0))) for n in PAR)
yel=[np.array(f['pts']) for f in FE if f['kind']=='fairway' and len(f['pts'])>4 and inT(f['pts'],5)]
yel=[p for p in yel if CP.contains(Polygon(p).buffer(0).centroid) and not black(p)]
if yel:
    y=cv2.erode(fill(yel,False),cv2.getStructuringElement(2,(41,41)));y[(cv2.dilate(can,np.ones((9,9),'uint8'))>0)]=0;y=smo(y,9);y[sfull(FW_)>-9]=0;FWA=np.maximum(FW_,y)
else:FWA=FW_
BL=[np.array(p) for r in MINE.values() for n in r for p in SA[str(n)] if inT(p,3)]
if t_=='N':BL=[p for p in BL if not(np.hypot(*(p.mean(0)-W(15,16.2,343)))<6)]+[np.array([W(15,o,s) for o,s in[(13,347),(17,347.6),(20.6,345),(20.6,341),(17,338.4),(13.8,341)]])]
# los del amarillo: manchas de arena cerca de sus calles y greens
from sand import sandmask,poly
Sm=sandmask(I)[::-1];Sm=cv2.morphologyEx(Sm,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(11,11)));PA0=line(pth,5);Sm[PA0>127]=0;Sm[sfull(CM)<2]=0;near=np.maximum.reduce([fill(oth) if oth else np.zeros_like(CM),fill(yel,False) if yel else np.zeros_like(CM)]);Sm[sfull(near)<-9]=0
Sm[sfull(fill(BL) if BL else np.zeros_like(CM))>-3]=0
n_,l_,s_t,_=cv2.connectedComponentsWithStats(Sm);ex=[]
for k in range(1,n_):
    a=s_t[k,4]/K/K;w,h=s_t[k,2]/K,s_t[k,3]/K
    if 26<a<420 and a/(w*h)>.42 and max(w,h)<34 and max(w,h)/min(w,h)<3.4:
        p=poly((l_==k).astype('uint8')[::-1],x0,f1)
        if p:ex.append(np.array(p))
print(t_,'greens',len(G),'calles propias',len(own),'amarillo: calles',len(yel),'greens',len(oth),'búnkeres',len(BL),'+',len(ex));BL+=ex
BS=[fill([b]) for b in BL];BUN=np.maximum.reduce(BS) if BS else np.zeros_like(CM);nog=sfull(GA)>-1.6;BUN[nog]=0
for m in BS:m[nog]=0
FWA=cv2.subtract(FWA,cv2.dilate(BUN,cv2.getStructuringElement(2,(9,9))))
Lp=lambda p:sum(np.hypot(*(p[i+1]-p[i])) for i in range(len(p)-1))
# ---------- relieve
Z,HD=loadz('z.asc');BASE=600
def height(X,F):return cv2.remap(Z.astype('float32'),((E0+X-HD['xllcorner'])/5-.5).astype('float32'),((HD['yllcorner']+HD['nrows']*5-N0-F)/5-.5).astype('float32'),cv2.INTER_CUBIC)
# ---------- salidas
TEEP={};CARDM={}
for n in MI:
    p=HL[n];tt=[np.array(q,float) for q in TEE[n]];g=np.array(GR[n]).mean(0);gc=W(n,*g);TEEP[n]=tt;cm=[]
    for q in tt:
        r=p.copy();r[-1]=gc
        if PAR[n]==3:cm.append(np.hypot(*(gc-q)))
        else:
            r[0]=q;cm.append(Lp(r))
    CARDM[n]=[CR[n-1],CY[n-1],CW[n-1],max(CW[n-1],round(cm[3]))];print('salidas',n,'tarjeta',CARDM[n][:3],'medido-tarjeta',[round(a-b) for a,b in zip(cm,CARDM[n])],'negras',CARDM[n][3])
dirT=lambda n,q:np.arctan2(*(HL[n][1]-q)[::-1])
teeO=[np.array(f['pts']) for f in FE if f['kind']=='tee' and len(f['pts'])>3 and inT(f['pts'],3) and CP.contains(Point(np.array(f['pts']).mean(0)))]
TE=np.maximum(fill(teeO) if teeO else np.zeros_like(CM),fill([ell(*q,3.2,5.4,dirT(n,q)) for n in MI for q in TEEP[n]],False));TE[sfull(GA)>-4]=0
# ---------- arroyo Pozuelo: cauce de unos 3,5 m, por tramos cada vez más bajos
ar=[np.array(f_) for f_ in json.load(open('arroyo.json'))];WM=np.zeros((Hh,WW),'uint8');SL=[];ARC=[]
for a in ar:
    d=LineString(a);n=int(d.length/1.5);q=np.array([d.interpolate(i*1.5).coords[0] for i in range(n+1)]);q=np.c_[gf1(q[:,0],2.2,mode='nearest'),gf1(q[:,1],2.2,mode='nearest')]
    if not inT(q,8):continue
    u=np.gradient(q,axis=0);u/=np.hypot(*u.T)[:,None];cs=np.array([height((q[:,0]-u[:,1]*o).astype('float32')[None],(q[:,1]+u[:,0]*o).astype('float32')[None])[0] for o in np.arange(-4,4.1,1)])
    lv=np.minimum.accumulate(gf1(cs.min(0),8,mode='nearest'))-BASE-.55;wd=1.75+.45*np.sin(np.arange(len(q))*.21)+.25*np.sin(np.arange(len(q))*.53+1)
    ok=(q[:,0]>x0-6)&(q[:,0]<x1+6)&(q[:,1]>f0-6)&(q[:,1]<f1+6)
    for i in range(len(q)-1):
        if ok[i]:cv2.line(WM,tuple(map(int,(q[i]-[x0,f0])*K)),tuple(map(int,(q[i+1]-[x0,f0])*K)),255,int(round(wd[i]*2*K)),cv2.LINE_AA)
    ARC.append((q[ok],lv[ok]))
WM=smo(WM,3) if ARC else WM;WM[sfull(BUN)>-1]=0
# ---------- caminos (quitando los que pisan greens, tees y búnkeres)
PA=np.maximum(line([q for q in pth if q is not None],2.5),0);PA[(sfull(GA)>-2.5)|(sfull(TE)>-1.2)|(sfull(BUN)>-1.2)]=0
RD=line(big,9) if big else np.zeros_like(CM)
ds=lambda m,lo:np.where(sfull(m)>lo,255,0).astype('uint8')
semi=np.maximum.reduce([((turf>0)&(CM>127)).astype('uint8')*255,ds(FW_,-7),ds(FWA,-4),ds(GA,-9),ds(TE,-4.5),ds(BUN,-2.5)])
semi[(can>0)&(sfull(FW_)<-2.5)&(sfull(GA)<-6)&(sfull(TE)<-3)]=0
semi=cv2.morphologyEx(smo(semi,7),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(13,13)))
n_,l_,s_t,_=cv2.connectedComponentsWithStats((semi<128).astype('uint8'))
for k in range(1,n_):
    if s_t[k,4]/K/K<40:semi[l_==k]=255
semi[sfull(WM)>-1.4]=0
D=dict(fairway=sdf(FWA),green=np.maximum.reduce([sdf(m) for m in G.values()]),water=sdf(WM),bunker=sdf(BUN),path=sdf(PA),inb=sdf(INB),tee=sdf(TE),in16=sdf(semi))
X,F=np.meshgrid(np.arange(x0,x1)+.5,np.arange(f0,f1)+.5);raw=height(X.astype('float32'),F.astype('float32')).astype(float)-BASE
h=gf(raw,2.6);raw=h.copy();lo=gf(h,16);sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));bmp=lambda x,y,s:np.exp(-((X-x)**2+(F-y)**2)/s)
h=lo+(h-lo)*(1+.30*sm(0,14,-D['green'])*sm(-6,2,D['inb']))
def flat(h,d,val,r):k=sm(-r,0,d);return h*(1-k)+val*k
for n in MI:
    for q in TEEP[n]:
        d=sdf(fill([ell(*q,3.4,5.8,dirT(n,q))],False));A=np.c_[X[d>0],F[d>0],np.ones((d>0).sum())];c,*_=np.linalg.lstsq(A,h[d>0],rcond=None);sl=min(1,.012/max(1e-6,np.hypot(*c[:2])));cx,cf=X[d>0].mean(),F[d>0].mean();h=flat(h,d,h[d>0].mean()+.25+sl*(c[0]*(X-cx)+c[1]*(F-cf)),5.5)
GCEN={}
def shape(k,m,lim,kk=.55):
    global h
    g=sdf(m)
    if (g>0).sum()<30:return
    A=np.c_[X[g>0],F[g>0],np.ones((g>0).sum())];c,*_=np.linalg.lstsq(A,raw[g>0],rcond=None);mm=(A@c).mean()+.45;nn=np.hypot(*c[:2]);q=min(kk,lim/max(nn,1e-6));dx,df=q*c[0],q*c[1];cx,cf=X[g>0].mean(),F[g>0].mean();GCEN[k]=(round(cx,1),round(cf,1))
    if isinstance(k,int):   # caída de conjunto: la real, entre el 1,3 y el 2 %; si el terreno es llano, hacia la entrada
        u=np.array(HL[k][-1]-HL[k][-2]);u/=np.hypot(*u);e=np.array(c[:2])*.6+u*max(0,.012-nn*.6);tg=np.clip(np.hypot(*e),.013,.020);e*=tg/max(1e-6,np.hypot(*e));dx,df=e
    v=mm+dx*(X-cx)+df*(F-cf);rn=np.random.RandomState(sum(map(ord,str(k)))*7%999)
    if isinstance(k,int):
        print('green',k,GCEN[k],round((g>0).sum()),'m2; pendiente real %',round(nn*100,1),'-> %',round(np.hypot(dx,df)*100,1),'cota',round(mm+BASE,1),'plataformas',PIANO[k])
        u=np.array(HL[k][-1]-HL[k][-2]);u/=np.hypot(*u);r_=np.array([u[1],-u[0]]);S_=(X-cx)*u[0]+(F-cf)*u[1];O_=(X-cx)*r_[0]+(F-cf)*r_[1];a,b=np.percentile(S_[g>0],[1,99]);wo=np.percentile(np.abs(O_[g>0]),98)
        for tp,hh,at_ in PIANO[k]:   # escalones suaves: con el rodar del juego (.066), nada por encima del 6 %
            hh*=.62 if tp in('esc','lon') else .75
            if tp=='esc':v=v+hh*sm(-3.8,3.8,S_-(a+(b-a)*at_))-hh*(1-at_)
            elif tp=='lon':v=v+hh*sm(-3.8,3.8,O_-wo*at_)-hh/2
            elif tp=='cub':v=v-hh*np.exp(-((S_-(a+(b-a)*at_))/((b-a)*.24))**2-(O_/(wo*.75))**2)
            else:v=v+hh*np.exp(-((S_-(a+(b-a)*at_))/((b-a)*.17))**2-(O_/(wo*.6))**2)
    h=flat(h,g,v-(v[g>0].mean()-mm),7)
for k,m in G.items():shape(k,m,.020)
# arroyo: tramos de 14 m con su nivel
WL=[]
if ARC:
    dp=D['water'];lvm=np.full(X.shape,np.nan)
    for q,lv in ARC:
        from scipy.spatial import cKDTree
        tr=cKDTree(q);dd,ii=tr.query(np.c_[X.ravel(),F.ravel()],distance_upper_bound=14);ok=np.isfinite(dd);z=np.full(X.size,np.nan);z[ok]=lv[ii[ok]];z=z.reshape(X.shape);lvm=np.where(np.isnan(lvm),z,lvm)
        a,b=q[:,0].min(),q[:,0].max();e=np.arange(np.floor(max(a,x0)),min(b,x1)+14,14)
        for u,v in zip(e[:-1],e[1:]):
            m=(q[:,0]>=u-1)&(q[:,0]<v+1)
            if not m.any():continue
            WL.append([float(u),float(v),float(q[m,1].min()-4),float(q[m,1].max()+4),float(lv[m].min())])
    sl=np.full(X.shape,np.nan)
    for u,v,c,d_,l in WL:m=(X>=u)&(X<v)&(F>=c)&(F<=d_);sl[m]=l
    # orilla: baja al agua en unos metros; el cauce va encajado
    w0=np.where(np.isnan(lvm),0,lvm);k=sm(-7.5,-.3,dp);h=np.where(np.isnan(lvm),h,h*(1-k)+np.minimum(h,w0+.5+.10*np.maximum(0,-dp))*k)
    h=np.where((dp>-.35)&~np.isnan(sl),np.where(dp>0,np.nan_to_num(sl)-.12-.7*sm(0,1.4,dp),np.nan_to_num(sl)+.12),h);print('arroyo: tramos',len(WL),'cotas',round(max(w[4] for w in WL)+BASE,1),'a',round(min(w[4] for w in WL)+BASE,1))
for m in BS:
    d=sdf(m)
    if (d>0).sum()<4:continue
    dep=.7+.5*min(1,(d>0).sum()/180);gk=1-sm(-2.4,-.6,D['green']);h=h+(.20*np.exp(-((d+.8)/.7)**2)-dep*sm(-.25,1.9,d))*np.where(d>0,1,gk)
w_=sm(-4,-1,D['bunker'])*(1-sm(-1.7,-.2,D['green']));h=h*(1-w_)+gf(h,1.6)*w_
h=gf(h,.55)
fine=np.maximum.reduce([D['green'],D['bunker'],D['tee']])>-3;med=np.maximum.reduce([D['fairway'],D['in16'],D['water']+3])>-1
h16=np.round(h/.002).astype('int32');h16=np.where(fine,h16,np.where(med,(np.round(h/.008)*4).astype('int32'),(np.round(gf(h,1.6)/.048)*24).astype('int32')))
print('alturas',h.min().round(1),h.max().round(1),'primera',h[0,0].round(1));assert abs(h[0,0])<64 and h.max()<64
out=[]
clp=dict(fairway=(-6,4),green=(-8,6),water=(-7,12.6),bunker=(-4,2.5),path=(-5,1.6),inb=(-12.6,3),tee=(-5,2),in16=(-12.6,2))
for k_ in ['fairway','green','water','bunker','path','inb','tee','in16']:
    q=np.clip(np.round(np.clip(D[k_],*clp[k_])*10)+128,0,255);far=np.abs(D[k_])>(3.6 if k_!='in16' else .8);st_=8 if k_ in('in16','inb') else 4;q=np.where(far,128+np.round((q-128)/st_)*st_,q).clip(0,255).astype('uint8');out.append(np.diff(q.astype('int16'),axis=1,prepend=0).astype('uint8').tobytes())
dh=np.diff(h16,axis=1,prepend=0);dh=np.diff(dh,axis=0,prepend=0);dh=(dh&0xffff).astype('uint16');out+=[(dh>>8).astype('uint8').tobytes(),(dh&255).astype('uint8').tobytes()]
z=zlib.compress(b''.join(out),9);print('bytes',len(z),'->',len(z)*4//3)
exec(open('veg_cc.py').read())
