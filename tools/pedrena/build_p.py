# Pedreña, hoyos 1 a 9: contornos de OpenStreetMap comprobados sobre la ortofoto (PNOA) y relieve del MDT05
import sys,json,zlib,base64,numpy as np,cv2
from scipy.ndimage import gaussian_filter as gf
sys.path.insert(0,'../g19')
from get import grid
from get2 import TILES,E0,N0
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
HL={int(f['tags']['ref']):np.array(f['pts']) for f in FE if f['kind']=='hole' and f['tags'].get('ref','').isdigit()}
MINE={'P':[1,2,3,4,5,6,7],'Q':[8,9],'R':[10,11,12,13,14,15,16,17,18]}[t_]
CARD={1:[266,298,331],2:[155,181,190],3:[267,350,357],4:[324,357,394],5:[261,274,287],6:[299,373,380],7:[126,146,154],8:[289,328,349],9:[366,434,434],10:[82,125,139],11:[367,476,497],12:[115,145,150],13:[319,346,352],14:[258,306,320],15:[179,206,212],16:[376,447,474],17:[285,348,355],18:[311,324,330]}
PAR={1:4,2:3,3:4,4:4,5:4,6:4,7:3,8:4,9:5,10:3,11:5,12:3,13:4,14:4,15:3,16:5,17:4,18:4};HCP={1:15,2:9,3:5,4:1,5:13,6:3,7:11,8:7,9:17,10:16,11:8,12:18,13:2,14:12,15:6,16:14,17:4,18:10}
Lp=lambda p:sum(np.hypot(*(p[i+1]-p[i])) for i in range(len(p)-1))
def along(p,s):  # punto a s metros desde el inicio de la línea (s<0: por detrás)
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
fair=feat('fairway')
if t_=='Q':fair.append(np.array([(814,262),(811,300),(811,340),(814,380),(818,420),(824,460),(831,495),(842,518),(856,520),(866,503),(870,470),(868,430),(864,398),(860,372),(866,345),(872,310),(871,280),(861,263),(838,253)]))
if t_=='R':  # la calle del 13 no está en OSM: franja de 30 m sobre la línea del hoyo
    p0,p1=HL[13][0].astype(float),HL[13][-1].astype(float);u=(p1-p0)/np.hypot(*(p1-p0));nn=np.array([u[1],-u[0]]);L13=np.hypot(*(p1-p0))
    ss=np.linspace(60,L13-32,12);wd=[13+3*np.sin(np.pi*k/11) for k in range(12)]
    fair.append(np.array([p0+u*s+nn*w for s,w in zip(ss,wd)]+[p0+u*s-nn*w for s,w in zip(ss[::-1],wd[::-1])]))
FW=fill(fair)
OB=feat('bunker');BS=[fill([b]) for b in OB]
# arena que no está en OSM: claro y poco saturado, dentro del campo
course=[np.array(f['pts']) for f in FE if f['kind']=='course'][0];CM=fill([course],False)
hsv=cv2.cvtColor(cv2.GaussianBlur(img,(0,0),1.2),cv2.COLOR_BGR2HSV);sand=((hsv[...,2]>182)&(hsv[...,1]<55)&(CM>127)).astype('uint8')
sand=cv2.morphologyEx(sand,cv2.MORPH_OPEN,np.ones((7,7),'uint8'));known=np.maximum.reduce(BS) if BS else np.zeros((Hh,W),'uint8')
roads=[np.array(f['pts']) for f in FE if f['kind']=='road' and len(f['pts'])>1 and inT(f['pts'],5)]
RD=line(roads,6);bld=fill([np.array(f['pts']) for f in FE if f['kind']=='building' and inT(f['pts'],5)],False)
near=np.maximum.reduce([FW,fill(feat('green')),fill(teeO,False) if (teeO:=feat('tee')) else FW]);near=(sfull(near)>-12).astype('uint8');sand&=near
n_,l_,st,_=cv2.connectedComponentsWithStats(sand);extra=0
for k in range(1,n_):
    a=st[k,4]/K/K
    if not 14<a<260:continue
    cs,_=cv2.findContours(((l_==k)*1).astype('uint8'),0,1);(_,(rw,rh),_)=cv2.minAreaRect(cs[0])
    if max(rw,rh)/max(1,min(rw,rh))>3.2:continue
    if not (known[l_==k]>0).any() and not (RD[l_==k]>0).any() and not (bld[l_==k]>0).any():BS.append(smo(((l_==k)*255).astype('uint8'),2));extra+=1
print('búnkeres OSM',len(OB),'añadidos de la foto',extra)
BUN=np.maximum.reduce(BS)
INB=cv2.subtract(CM,cv2.dilate(bld,np.ones((9,9),'uint8')))
def loadz(f):
    L=open(f,errors='ignore').read().split('\n');i=[q for q,l in enumerate(L) if l.startswith('ncols')][0];h={l.split()[0]:float(l.split()[1]) for l in L[i:i+5]};n=int(h['ncols']);m=int(h['nrows']);v=[]
    for l in L[i+5:]:
        if l.startswith('--'):break
        try:v+=[float(q) for q in l.split()]
        except ValueError:continue
    return np.array(v[:n*m]).reshape(m,n),h
Z,HD=loadz('z.asc');BASE=20
def height(X,F):return cv2.remap(Z.astype('float32'),((E0+X-HD['xllcorner'])/5-.5).astype('float32'),((HD['yllcorner']+HD['nrows']*5-N0-F)/5-.5).astype('float32'),cv2.INTER_CUBIC)
zat=lambda q:float(height(np.array([[q[0]]],'float32'),np.array([[q[1]]],'float32'))[0,0])
# salidas: a la distancia de la tarjeta por la línea del hoyo; si no cabe por detrás (árboles, casas, fuera del campo), lo más atrás que se pueda
sIN,sB,sG=sfull(INB),sfull(BUN),sfull(np.maximum.reduce(list(G.values())));dk=cv2.GaussianBlur(img,(0,0),2.5).astype(int).sum(2)
def ok(q):
    i,j=int((q[1]-f0)*K),int((q[0]-x0)*K)
    return 0<=i<Hh and 0<=j<W and sIN[i,j]>4 and sB[i,j]<-3 and sG[i,j]<-4 and dk[i,j]>215
TEEP={};CARDM={}
for n in MINE:
    p=HL[n].astype(float);L=Lp(p);tt=[];cm=[]
    for d in CARD[n]:
        s_=L-d
        z0=zat(p[0])
        while s_<0 and not all(ok(along(p,z)) and zat(along(p,z))>z0-1.2 for z in np.arange(s_,0.01,2)):s_+=1
        tt.append(along(p,s_));cm.append(round(L-s_))
    TEEP[n]=tt+[tt[-1]];CARDM[n]=cm+[cm[-1]]
    print('salidas',n,'tarjeta',CARD[n],'en el juego',cm)
teeO=feat('tee');TE=np.maximum(fill(teeO,False),fill([ell(*q,3.2,5.5,np.arctan2(*(HL[n][1]-HL[n][0])[::-1])) for n in MINE for q in TEEP[n][:3]],False))
water=feat('water');water=[w for w in water if inT(w)]
WM=fill(water) if water else np.zeros((Hh,W),'uint8')
paths=[np.array(f['pts']) for f in FE if f['kind']=='road' and f['tags'].get('highway') in ('service','track','footway','path') and len(f['pts'])>1 and inT(f['pts'])]
paths=[p for p in paths if CM[int(np.clip((p[len(p)//2][1]-f0)*K,0,Hh-1)),int(np.clip((p[len(p)//2][0]-x0)*K,0,W-1))]>0]
PA=line(paths,2.8)
rough=feat('rough');RO=fill(rough) if rough else np.zeros((Hh,W),'uint8')
opn=smo((((dk>235)&(CM>127))*255).astype('uint8'),4)
semi=np.maximum.reduce([RO,opn,line([np.vstack([TEEP[n][3],HL[n][1:]]) for n in MINE if PAR[n]>3],22),np.where(sfull(FW)>-7,255,0).astype('uint8'),np.where(sfull(np.maximum.reduce(list(G.values())))>-7,255,0).astype('uint8'),np.where(sfull(TE)>-4,255,0).astype('uint8')])
D=dict(fairway=sdf(FW),green=np.maximum.reduce([sdf(m) for m in G.values()]),water=sdf(WM),bunker=sdf(BUN),path=sdf(PA),inb=sdf(INB),tee=sdf(TE),in16=sdf(smo(semi,3)))
# ---------- relieve
X,F=np.meshgrid(np.arange(x0,x1)+.5,np.arange(f0,f1)+.5);raw=height(X.astype('float32'),F.astype('float32')).astype(float)-BASE
h=gf(raw,2.6);raw=h.copy();lo=gf(h,16);sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));bmp=lambda x,y,s:np.exp(-((X-x)**2+(F-y)**2)/s)
h=lo+(h-lo)*(1+.35*sm(0,14,-D['green'])*sm(1,8,-D['water'])*sm(-6,2,D['inb']))
def flat(h,d,val,r):k=sm(-r,0,d);return h*(1-k)+val*k
for n in MINE:
    for q in TEEP[n][:3]:
        d=sdf(fill([ell(*q,3.4,5.8,np.arctan2(*(HL[n][1]-HL[n][0])[::-1]))],False));A=np.c_[X[d>0],F[d>0],np.ones((d>0).sum())];c,*_=np.linalg.lstsq(A,h[d>0],rcond=None);sl=min(1,.012/max(1e-6,np.hypot(*c[:2])));cx,cf=X[d>0].mean(),F[d>0].mean();h=flat(h,d,h[d>0].mean()+.12+sl*(c[0]*(X-cx)+c[1]*(F-cf)),4.5)
GCEN={}
def shape(k,m,lim,kk=.6):
    global h
    g=sdf(m)
    if (g>0).sum()<30:return
    A=np.c_[X[g>0],F[g>0],np.ones((g>0).sum())];c,*_=np.linalg.lstsq(A,raw[g>0],rcond=None);mm=(A@c).mean()+.35;n=np.hypot(*c[:2]);q=min(kk,lim/max(n,1e-6));cx,cf=X[g>0].mean(),F[g>0].mean();GCEN[k]=(round(cx,1),round(cf,1))
    if isinstance(k,int):print('green',k,GCEN[k],round((g>0).sum()),'m2; pendiente real %',(c[:2]*100).round(1),'-> x',round(q,2),'cota',round(mm,1))
    v=mm+q*c[0]*(X-cx)+q*c[1]*(F-cf);rn=np.random.RandomState(abs(hash(str(k)))%999)
    if isinstance(k,int):
        ax=np.linalg.svd(A[:,:2]-A[:,:2].mean(0),full_matrices=False)[2][0]
        for s_,a in ((-8,.09),(1,-.08),(8.5,.08)):p=rn.uniform(-3.5,3.5);v=v+a*bmp(cx+ax[0]*s_-ax[1]*p,cf+ax[1]*s_+ax[0]*p,rn.uniform(34,50))
    h=flat(h,g,v-(v[g>0].mean()-mm),8)
for k,m in G.items():shape(k,m,.02)
WL=[]
for wp in water:
    dp=sdf(fill([wp]));LV=float(np.median(raw[dp>2])) if (dp>2).sum()>5 else float(raw[dp>0].min());gk=1-sm(-2.2,-.4,D['green']);wk=(1-sm(0,4,-dp))*gk
    h=np.where(dp>0,LV-.2-1.2*sm(0,3,dp),h*(1-wk)+wk*np.maximum(h*0+LV+.35*sm(-.2,.8,-dp),np.minimum(h,LV+2.5)));WL.append((wp,LV));print('agua',round(LV,2))
for m in BS:
    d=sdf(m);dep=.6+.4*min(1,(d>0).sum()/180);h=h+.12*np.exp(-((d+.8)/.7)**2)-dep*sm(-.25,1.9,d)
w_=sm(-4,-1,D['bunker'])*(1-sm(-1,1.5,D['green']));h=h*(1-w_)+gf(h,1.6)*w_
h=gf(h,.55);h16=np.round(h/.002).astype('int32');print('alturas',h.min().round(1),h.max().round(1))
out=[]
for k_ in ['fairway','green','water','bunker','path','inb','tee','in16']:
    q=np.clip(np.round(D[k_]*10)+128,0,255).astype('uint8');out.append(np.diff(q.astype('int16'),axis=1,prepend=0).astype('uint8').tobytes())
dh=np.diff(h16,axis=1,prepend=0);dh=np.diff(dh,axis=0,prepend=0);dh=(dh&0xffff).astype('uint16');out+=[(dh>>8).astype('uint8').tobytes(),(dh&255).astype('uint8').tobytes()]
z=zlib.compress(b''.join(out),9);print('bytes',len(z),'->',len(z)*4//3)
# ---------- árboles y matas, de la foto
def blobs(zone,lim,rmin,rmax,gap,cap):
    J=cv2.GaussianBlur(img,(0,0),1.6).astype(int);dark=((J.sum(2)<lim)&(J[...,1]>=J[...,2]-4)).astype('uint8')&zone;d=fd(dark);o=[];pk=(d==cv2.dilate(d,np.ones((9,9))))&(d>rmin);yy,xx=np.where(pk)
    for i in np.argsort(-d[yy,xx]):
        x,y,q=xx[i]/K+x0,yy[i]/K+f0,min(rmax,d[yy[i],xx[i]]*1.35)
        if all((x-a)**2+(y-c)**2>(gap+.55*(q+e))**2 for a,c,e in o):o.append((round(float(x),1),round(float(y),1),round(float(q),1)))
        if len(o)>=cap:break
    return o
up=lambda q:cv2.resize(q.astype('float32'),(W,Hh));mow=up(np.maximum.reduce([D['in16'],D['green'],D['water'],D['path'],D['bunker'],D['tee']]))
nob=np.maximum(cv2.dilate(bld,np.ones((15,15),'uint8')),RD)
# árboles: copas del LiDAR (PNOA) más las zonas oscuras de la foto; en Pedreña hay árboles muy grandes
MG=100;L2=2;veg=np.load(f'veg{t_}.npy')[::-1].astype('uint8')   # 2 px/m, con 100 m de margen; fila = avance
J=cv2.GaussianBlur(img,(0,0),1.6).astype(int);darkT=((J.sum(2)<190)&(J[...,1]>=J[...,2]-4)).astype('uint8')
can=veg.copy();o_=MG*L2;can[o_:o_+(f1-f0)*L2,o_:o_+(x1-x0)*L2]|=cv2.resize(darkT,((x1-x0)*L2,(f1-f0)*L2),interpolation=cv2.INTER_NEAREST)
inside=np.zeros_like(can);inside[o_:o_+(f1-f0)*L2,o_:o_+(x1-x0)*L2]=1
keep_=cv2.resize(((mow<-1.0)&(nob<100)).astype('uint8'),((x1-x0)*L2,(f1-f0)*L2),interpolation=cv2.INTER_NEAREST)
cm=can.copy();cm[o_:o_+(f1-f0)*L2,o_:o_+(x1-x0)*L2]&=keep_
cm=cv2.morphologyEx(cm,cv2.MORPH_OPEN,np.ones((3,3),'uint8'))
dd=cv2.distanceTransform(cm,cv2.DIST_L2,5)/L2;pk=(dd==cv2.dilate(dd,np.ones((5,5))))&(dd>1.2);yy,xx=np.where(pk);TR=[]
for i in np.argsort(-dd[yy,xx]):
    x,y,q=xx[i]/L2+x0-MG,yy[i]/L2+f0-MG,min(9.0,dd[yy[i],xx[i]]*1.2+.6)
    if all((x-a)**2+(y-c)**2>(.5*(q+e))**2 for a,c,e in TR):TR.append((round(float(x),1),round(float(y),1),round(float(q),1)))
    if len(TR)>=1500:break
print('árboles grandes (copa >6 m):',sum(q>6 for *_,q in TR))
zn=((mow<-1.4)&(up(D['inb'])>-30)&(nob<100)).astype('uint8')
for x,f,q in TR:cv2.circle(zn,(int((x-x0)*K),int((f-f0)*K)),int((q+1)*K),0,-1)
BU=blobs(zn,255,.32,2,.9,800);print('árboles',len(TR),'matas',len(BU))
hz=round(float(np.median(np.r_[h[0],h[-1],h[:,0],h[:,-1]])),1);print('horizonte',hz)
OX,OF=dict(P=(280,440),Q=(670,350),R=(610,480))[t_];sh=lambda p:[[round(float(q[0])-OX,1),round(float(q[1])-OF,1),*[round(float(z),1) for z in q[2:]]] for q in p]
wat=[[round(float(wp[:,0].min())-OX-2,1),round(float(wp[:,0].max())-OX+2,1),round(float(wp[:,1].min())-OF-2,1),round(float(wp[:,1].max())-OF+2,1),round(LV,2)] for wp,LV in WL]
json.dump(dict(id=t_,semi=1,hz=hz,tr=sh(TR),bu=sh(BU),x0=x0-OX,f0=f0-OF,w=x1-x0,h=f1-f0,waters=wat,lake=sh(WL[0][0][::3]) if WL else [],ponds=[sh(w[::3]) for w,_ in WL[1:]],inb=sh(course[::2]),data=base64.b64encode(z).decode()),open(f'../../campo{t_}.json','w'),separators=(',',':'))
np.savez_compressed(f'q{t_}.npz',h=h,**D)
json.dump(dict(CARDM=CARDM,TEEP={n:[list(map(float,q)) for q in v] for n,v in TEEP.items()},GCEN={str(k):v for k,v in GCEN.items() if isinstance(k,int)},O=[OX,OF]),open(f'meta{t_}.json','w'))
V=I.copy();cols=dict(fairway=(0,255,255),green=(0,0,255),water=(255,170,0),bunker=(255,0,255),path=(200,255,200),inb=(255,255,255),tee=(0,140,255),in16=(120,220,60))
for k_,cc in cols.items():
    q=cv2.resize(D[k_][::-1].astype('float32'),(W,Hh));cs,_=cv2.findContours((q>0).astype('uint8'),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);cv2.drawContours(V,cs,-1,cc,3,cv2.LINE_AA)
[cv2.circle(V,(int((a-x0)*K),int((f1-c)*K)),int(q*K),(0,90,255),2) for a,c,q in TR];[cv2.circle(V,(int((a-x0)*K),int((f1-c)*K)),int(q*K),(255,255,0),1) for a,c,q in BU]
for n in MINE:
    for q,cc in zip(TEEP[n],[(0,0,255),(0,220,255),(255,255,255)]):cv2.circle(V,(int((q[0]-x0)*K),int((f1-q[1])*K)),9,cc,-1)
cv2.imwrite(f'ov{t_}.jpg',cv2.resize(grid(V,x0,f1,4,50),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
# ---------- casas: tejados rojos de la foto fuera del campo
hsv2=cv2.cvtColor(cv2.GaussianBlur(img,(0,0),1),cv2.COLOR_BGR2HSV);hh_,ss_,vv_=hsv2[...,0],hsv2[...,1],hsv2[...,2]
roof=(((hh_<16)|(hh_>168))&(ss_>45)&(vv_>80)&(CM<128)).astype('uint8');roof=cv2.morphologyEx(roof,cv2.MORPH_OPEN,np.ones((5,5),'uint8'))
n_,l_,st_,_=cv2.connectedComponentsWithStats(roof);HS=[]
for k in range(1,n_):
    a=st_[k,4]/K/K
    if not 25<a<900:continue
    cs,_=cv2.findContours(((l_==k)*1).astype('uint8'),0,1);(cx,cy),(rw,rh),ang=cv2.minAreaRect(cs[0])
    X,Fq=cx/K+x0,cy/K+f0;w_,l2=rw/K,rh/K;rot=np.radians(ang)
    if l2>w_:w_,l2,rot=l2,w_,rot+np.pi/2
    if min(w_,l2)<5:continue
    HS.append([round(X-OX,1),round(Fq-OF,1),round(w_,1),round(l2,1),round(6+min(4,a/120),1),round(float(rot),2)])
print('casas',len(HS))
m_=json.load(open(f'meta{t_}.json'));m_['HS']=HS;json.dump(m_,open(f'meta{t_}.json','w'))
