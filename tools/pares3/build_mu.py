# Los 18 pares 3: una tesela por hoyo. Contornos de OpenStreetMap, relieve de LiDAR público (o el de 30 m retocado a mano). Uso: build_mu.py [hoyos]
import sys,json,zlib,base64,os,numpy as np,cv2
from scipy.ndimage import gaussian_filter as gf, label
from cfg import *
from geo import *
Y=.9144;K=4
rgb=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],float)/255
def cr(q,n):
    o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        for t in np.arange(n)/n:o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return o
def spl(p):p=np.array(p,float);p=p[:-1] if np.allclose(p[0],p[-1]) else p;return np.array(cr(np.vstack([p[-1],p,p[0],p[1]]),4)) if len(p)>2 else p
ell=lambda x,y,a,b,t=0:np.array([(x+a*np.cos(k)*np.cos(t)+b*np.sin(k)*np.sin(t),y-a*np.cos(k)*np.sin(t)+b*np.sin(k)*np.cos(t)) for k in np.linspace(0,6.283,17)[:-1]])
def ruido(sh,s,seed):
    r=np.random.RandomState(seed);n=gf(r.rand(sh[0]+8*int(s)+8,sh[1]+8*int(s)+8).astype('float32'),s)[4*int(s):4*int(s)+sh[0],4*int(s):4*int(s)+sh[1]];n=n-n.min();q=np.argsort(np.argsort(n[::4,::4].ravel()));return np.interp(n,np.sort(n[::4,::4].ravel()),np.linspace(0,1,len(q)))
class R:   # rejilla: máscaras de un recuadro a k píxeles por metro
    def __init__(s,x0,x1,f0,f1,k):s.x0,s.x1,s.f0,s.f1,s.k=x0,x1,f0,f1,k;s.W,s.H=int((x1-x0)*k),int((f1-f0)*k)
    def P(s,p):p=np.asarray(p,float);return np.round(np.c_[(p[:,0]-s.x0)*s.k-.5,(p[:,1]-s.f0)*s.k-.5]*8).astype('int32')
    def fill(s,ps,smooth=False):
        m=np.zeros((s.H,s.W),'uint8')
        for p in ps:
            if len(p)>2:cv2.fillPoly(m,[s.P(spl(p) if smooth else p)],255,cv2.LINE_AA,3)
        return m
    def line(s,ps,w):
        m=np.zeros((s.H,s.W),'uint8')
        for p in ps:
            if len(p)>1:cv2.polylines(m,[s.P(p)],False,255,max(1,int(round(w*s.k))),cv2.LINE_AA,3)
        return m
def sfull(m,k):b=(m>127).astype('uint8');return (cv2.distanceTransform(b,cv2.DIST_L2,5)-cv2.distanceTransform(1-b,cv2.DIST_L2,5))/k
smo=lambda m,s:(cv2.GaussianBlur((m>127).astype('float32'),(0,0),s)>.5).astype('uint8')*255
def build(h):
    cf=C[h];pal=P[cf['p']];rn=np.random.RandomState(h*17)
    if h==18:
        import legend;L,fw,FT,Zar,GP,extra=legend.datos()
    else:
        k_,fw,inv,L,az,way=marco(h);FT=[]
        for t,o,i in osm(k_):
            q=[fw(r) for r in o if len(r)>=1];q=[r for r in q if len(r) and r[:,0].max()>-900 and r[:,0].min()<900 and r[:,1].max()>-900 and r[:,1].min()<L+900]
            if q:FT.append((t,q,[fw(r) for r in i]))
        Zar=np.load(f'z{h}.npz')['z'].astype(float)
    Li=int(L);A0=(-300,300,-240,Li+340);x0,x1=cf['w'];f0,f1=-cf.get('b',42),int(L)+cf['e']
    def F(kv,box=None,cerr=True,inn=False):
        o=[]
        for t,q,i in FT:
            if any((a in t and (b is None or t[a] in b)) for a,b in kv):
                for r in (i if inn else q):
                    if cerr and (len(r)<4 or not np.allclose(r[0],r[-1])):continue
                    if box and (r[:,0].max()<box[0] or r[:,0].min()>box[1] or r[:,1].max()<box[2] or r[:,1].min()>box[3]):continue
                    o.append(r)
        return o
    T=(x0-3,x1+3,f0-3,f1+3);g=R(x0,x1,f0,f1,K);a=R(*A0,2)
    # ---------- green del hoyo: el que contiene o está más cerca del final de la línea
    if h!=18:
        gr=F([('golf',('green',))],A0);d=[cv2.pointPolygonTest(r.astype('float32').reshape(-1,1,2),(0.,float(L)),True) for r in gr];GP=gr[int(np.argmax(d))];extra={}
    import hoyos;hoyos.toca(h,FT,extra,L,F)       # retoques de cada hoyo
    GP=extra.get('green',GP);GPS=spl(GP);m=cv2.moments((GPS*100).astype('int32'));gc=np.array(extra.get('gc',(m['m10']/m['m00']/100,m['m01']/m['m00']/100)))
    GIN=extra.get('gin',[]);G=g.fill([GPS]);GA=np.maximum.reduce([G]+[g.fill([spl(r)]) for r in F([('golf',('green',))],T) if r is not GP and h!=18 and 'green' not in extra or (r is not GP and np.hypot(*(r.mean(0)-gc))>25)]) if h!=18 else G
    # ---------- agua
    WL=None;wa=np.zeros((a.H,a.W),'uint8')
    if cf.get('agua') and not cf.get('isla'):
        for t,q,i in FT:
            if t.get('natural')=='water' or t.get('golf') in('water_hazard','lateral_water_hazard'):
                q=[r for r in q if len(r)>3 and np.allclose(r[0],r[-1])];mm=a.fill(q)
                if i:mm=cv2.subtract(mm,a.fill(i))
                if h in(9,12) or mm.any():wa=np.maximum(wa,mm)
        wa=extra['agua'](wa,a) if 'agua' in extra else wa
    if cf.get('mar') not in(None,0) or cf.get('isla'):
        ln=a.line(F([('natural',('coastline',) if not cf.get('isla') else ('water',))],None,False),1.2);fre,_=label(ln<100);se=extra['mar'];lab={fre[int((q[1]-A0[2])*2),int((q[0]-A0[0])*2)] for q in se};wa=np.maximum(wa,(np.isin(fre,list(lab))|(ln>=100)).astype('uint8')*255)
        if 'tierra' in extra:wa=cv2.subtract(wa,a.fill(extra['tierra'],True))
        if 'agua' in extra:wa=extra['agua'](wa,a)
    hay=wa.any();wd=sfull(wa,2) if hay else np.full(wa.shape,-99.)
    up=lambda m,o=cv2.INTER_LINEAR:cv2.resize(m[int((f0-A0[2])*2):int((f1-A0[2])*2),int((x0-A0[0])*2):int((x1-A0[0])*2)].astype('float32'),(g.W,g.H),interpolation=o)
    WM=smo(np.where(cv2.GaussianBlur(up(wd),(0,0),3)>0,255,0).astype('uint8'),3) if hay else np.zeros((g.H,g.W),'uint8')
    sf=lambda m:sfull(m,K)
    down=lambda d:cv2.GaussianBlur(d.astype('float32'),(0,0),1.2).reshape((f1-f0),K,(x1-x0),K).mean((1,3))
    sdf=lambda m:down(sf(m)) if m.any() else np.full((f1-f0,x1-x0),-99.,'float32')
    ds=lambda m,lo:np.where(sf(m)>lo,255,0).astype('uint8') if m.any() else np.zeros_like(m)
    WM[sf(GA)>-1.2]=0
    # ---------- calles, búnkeres
    FW=np.maximum(g.fill([spl(r) for r in F([('golf',('fairway',))],T)]),g.fill([spl(r) for r in extra.get('calle',[])]))
    fi=[r for r in F([('golf',('fairway',))],T,True,True)]
    if fi:FW=cv2.subtract(FW,g.fill(fi))
    BL=[spl(r) if len(r)<60 else r for r in F([('golf',('bunker',))],T)]+[spl(r) for r in extra.get('bunker',[])]
    if h==10:BL+=[r for r in F([('natural',('sand',))],T)]
    if 'sinb' in extra:BL=[r for r in BL if not extra['sinb'](r)]
    BS=[g.fill([b]) for b in BL];BUN=np.maximum.reduce(BS) if BS else np.zeros_like(G)
    bi=F([('golf',('bunker',)),('natural',('sand',))],T,True,True)
    if bi:
        q=g.fill(bi)
        if h!=10:q=cv2.subtract(q,G)
        BUN=cv2.subtract(BUN,q)
    BIN=g.fill([spl(r) for r in GIN]) if GIN else np.zeros_like(G)      # búnker dentro del green
    nog=(sf(GA)>-1.1)&~(sf(BIN)>-.1 if GIN else np.zeros(G.shape,bool));BUN[nog]=0;BUN=np.maximum(BUN,BIN);G=cv2.subtract(G,BIN);GA=cv2.subtract(GA,BIN)
    BUN[sf(WM)>-1.4]=0 if hay else BUN[sf(WM)>-1.4]
    if 'diablo' in extra:   # el búnker del diablo va suelto, con su labio de hierba
        dx,df=extra['diablo'];md=g.fill([ell(dx,df,2.7,2.9)]);BUN[(sf(md)>-3.4)&(md<128)]=0;BUN=np.maximum(BUN,md);BS=[np.where(sf(md)>-3.4,0,m_).astype('uint8') for m_ in BS]+[md]
    BS=[cv2.min(m_,BUN) for m_ in BS]+([BIN] if GIN else [])
    FW=cv2.subtract(FW,cv2.dilate(BUN,cv2.getStructuringElement(2,(7,7))));FW[sf(WM)>-1.5]=0 if hay else FW[sf(WM)>-1.5]
    # ---------- salidas: cada barra, en la plataforma real que mejor cuadra con su distancia
    PT=[r for r in F([('golf',('tee',))],T) if -30<r[:,1].mean()<L*.62 and abs(r[:,0].mean())<46];pm=g.fill(PT);pd=sf(pm) if PT else np.full((g.H,g.W),-99.)
    yy,xx=np.mgrid[2:g.H:4,2:g.W:4];pX,pF=xx/K+x0,yy/K+f0;pin=pd[2:g.H:4,2:g.W:4];dist=np.hypot(pX-gc[0],pF-gc[1]);TE=[];nue=[]
    for i,y in enumerate(cf['y']):
        t_=y*Y
        if 'tees' in extra and extra['tees'][i] is not None:q=np.array(extra['tees'][i],float);TE.append(q);nue.append(q);continue
        ok=pin>1.3;c=np.where(ok,np.abs(dist-t_)+.05*np.abs(pX),1e9)
        if ok.any() and c.min()<9:j=np.unravel_index(c.argmin(),c.shape);q=np.array([pX[j],pF[j]])
        else:
            u=-gc/np.hypot(*gc);q=gc+u*t_;nue.append(q)
        TE.append(q)
    card=[int(round(np.hypot(*(q-gc)))) for q in TE]
    dirT=lambda q:np.arctan2(*(gc-q))
    TM=np.maximum(g.fill([r for r in PT]),g.fill([ell(*q,3.2,5.0,dirT(q)) for q in TE]));TM[sf(GA)>-3]=0
    if BUN.any():BUN[sf(g.fill([ell(*q,3.2,5.0,dirT(q)) for q in TE]))>-1.6]=0;TM[sf(BUN)>-1.2]=0
    if hay:WM[sf(TM)>-1.2]=0
    # ---------- caminos
    PA=np.maximum(g.line(F([('golf',('cartpath','path')),('highway',('path','footway','track'))],T,False),2.2),g.line(F([('highway',('service','residential','unclassified','secondary','tertiary'))],T,False),5.5)) if not cf.get('sincam') and h!=18 else np.zeros_like(G)
    if 'camino' in extra:PA=extra['camino'](PA,g)
    PA[(sf(GA)>-2)|(sf(TM)>-.8)|(sf(BUN)>-.8)|(sf(FW)>-.6)]=0
    if hay and h not in(12,17):PA[sf(WM)>-2.5]=0
    if h in(12,17):PA[sf(WM)>-.3]=0
    if h==5:PA=np.zeros_like(PA)
    RG=g.fill([r for r in F([('golf',('rough',))],T)])
    semi=np.maximum.reduce([ds(FW,-5.5),ds(GA,-7),ds(TM,-4),ds(BUN,-1.8)]);semi=np.maximum(semi,smo(RG,3))
    if h in(5,3):semi=np.maximum.reduce([ds(FW,-3.5),ds(GA,-4),ds(TM,-3),ds(BUN,-1.4)])
    wood=np.zeros((a.H,a.W),'uint8');wq=F([('natural',('wood',)),('landuse',('forest',))],A0);wi=F([('natural',('wood',)),('landuse',('forest',))],A0,True,True)
    if wq:
        wood=a.fill(wq)
        if wi:wood=cv2.subtract(wood,a.fill(wi))
    if 'bosque' in extra:wood=extra['bosque'](wood,a)
    if cf.get('semi'):semi=np.maximum(semi,np.where(cv2.GaussianBlur(up(wood),(0,0),4)<110,255,0).astype('uint8'))
    if h==10:semi=np.maximum(ds(np.maximum.reduce([FW,GA,TM]),-3.2),g.fill([ell(*extra['diablo'],6.0,6.2)]))
    if h in(1,18):semi=np.maximum.reduce([ds(FW,-6),ds(GA,-10),ds(TM,-5),ds(BUN,-3),g.fill(extra.get('semi',[]),True)])
    semi=smo(semi,6)
    bld=[r for r in F([('building',None)],T)];INB=g.fill([np.array(extra.get('campo',[(x0-20,f0-20),(x1+20,f0-20),(x1+20,f1+20),(x0-20,f1+20)]))])
    if bld and h!=18:INB=cv2.subtract(INB,cv2.dilate(g.fill(bld),np.ones((25,25),'uint8')))
    INB=np.maximum(INB,WM)
    ROC=extra['roca'](g,sf,WM,GA,FW,TM,BUN,semi) if 'roca' in extra else np.zeros_like(G)
    D=dict(fairway=sdf(FW),green=sdf(GA),water=sdf(WM),bunker=sdf(BUN),path=sdf(PA),inb=sdf(INB) if (INB<127).any() else np.full((f1-f0,x1-x0),3.,'float32'),tee=sdf(TM),in16=sdf(semi),mar=sdf(ROC))
    dB=sdf(BUN)
    # ---------- relieve: cota 0 = el agua (o lo más bajo de la tesela)
    from lejos import alt
    XA,FA=np.meshgrid(np.arange(A0[0],A0[1])+.5,np.arange(A0[2],A0[3])+.5)
    bad=np.isnan(Zar)
    if bad.any():
        z3=alt(*inv(XA,FA),14);of=np.nanmedian(Zar-z3);w_=np.clip(cv2.distanceTransform((~bad).astype('uint8'),cv2.DIST_L2,5)/12,0,1);Zar=np.where(bad,z3+of,Zar*w_+(z3+of)*(1-w_)) if not(hay and cf.get('agua')) else np.where(bad,np.nanpercentile(Zar[max(0,240):240+Li],3),Zar)
    a1=lambda m:m.reshape(m.shape[0]//2,2,m.shape[1]//2,2).mean((1,3))
    wd1=a1(wd)
    if hay and cf.get('agua') and not cf.get('isla') and 'base' not in extra:   # nivel del agua: la orilla que se ve desde el hoyo
        v=gc/np.hypot(*gc);s_=XA*v[0]+FA*v[1];w_=np.abs(XA*v[1]-FA*v[0]);ring=(wd1<-.5)&(wd1>-4)&(w_<42)&(s_>-15)&(s_<L+25)&~bad;extra['base']=float(np.percentile(Zar[ring],12))-.25;Zar=np.where(wd1>-.5,extra['base']-1,Zar)
    base=extra.get('base',float(np.percentile(Zar[wd1>1.5],25)) if hay and (wd1>1.5).any() else float(Zar[-f0+240-60:Li+300,x0+300:x1+300].min()) if h!=18 else 0.);Zar=Zar-base
    if 'z' in extra:Zar=extra['z'](Zar,XA,FA,wd1,gc)
    crop=lambda q:q[f0-A0[2]:f1-A0[2],x0-A0[0]:x1-A0[0]]
    X,Ff=np.meshgrid(np.arange(x0,x1)+.5,np.arange(f0,f1)+.5);raw=crop(gf(Zar,1.1));h_=crop(gf(Zar,.8)).copy()
    k=sm(-1,1.5,D['fairway']);h_=h_*(1-k)+crop(gf(Zar,2.0))*k
    if hay:
        w=D['water'];cal=1 if cf.get('agua') else 0;lo_=.25 if cal else .1
        if cal and not cf.get('isla') and h!=17:h_=np.minimum(h_,.30+.62*np.clip(-w,0,60))   # orillas en cuesta, no a pico
        bed=np.where(w>0,-.12-.20*np.clip(w,0,12.6)-.02*np.clip(w,0,3)**2,np.maximum(h_,.12+.05*np.minimum(-w,6)));k=sm(-1.2,.4,w);h_=np.where(w>-1.2,np.maximum(h_,lo_)*(1-k)+bed*k,np.maximum(h_,.15+.08*np.clip(-w,0,4)));h_=np.where(w>.4,bed,h_)
    def flat(h_,d,val,r):k=sm(-r,0,d);return h_*(1-k)+val*k
    for q in TE:
        d=sdf(g.fill([ell(*q,3.4,5.6,dirT(q))]))
        A=np.c_[X[d>0],Ff[d>0],np.ones((d>0).sum())];c,*_=np.linalg.lstsq(A,h_[d>0],rcond=None);sl=min(1,.012/max(1e-6,np.hypot(*c[:2])));h_=flat(h_,d,max(.6,np.median(h_[d>0])+.15+extra.get('teeup',0))+sl*(c[0]*(X-X[d>0].mean())+c[1]*(Ff-Ff[d>0].mean())),4.5)
    info=[]
    lab_,ng=label(D['green']>.4)
    for n in range(1,ng+1):
        k=lab_==n
        if k.sum()<40:continue
        mio=lab_[int(gc[1]-f0)+3,int(gc[0]-x0)]==n or lab_[int(gc[1]-f0)-3,int(gc[0]-x0)]==n
        A=np.c_[X[k]-X[k].mean(),Ff[k]-Ff[k].mean(),np.ones(k.sum())];src=raw if not(mio and 'gz' in extra) else extra['gz'](raw,X,Ff,gc);c,*_=np.linalg.lstsq(A,src[k],rcond=None);t=np.hypot(*c[:2])*100;mx=extra.get('incl',4.2) if mio else 3.4;tt=max(min(t,1.4+.45*t,mx) if t>1.4 else t,.8);u=c[:2]/max(np.hypot(*c[:2]),1e-6)*tt/100
        pl=c[0]*(X-X[k].mean())+c[1]*(Ff-Ff[k].mean())+c[2];res=gf(src-pl,.8);qp=u[0]*(X-X[k].mean())+u[1]*(Ff-Ff[k].mean())+c[2]
        for sc,sg in((1,.8),(.95,1.),(.9,1.3),(.85,1.6),(.8,1.9),(.74,2.2),(.68,2.6),(.6,3),(.5,3.4),(.4,3.6),(.3,3.6)):
            v=qp+sc*gf(res,sg);gy,gx=np.gradient(gf(v,.6));s_=np.hypot(gx,gy)[k];p98=np.percentile(s_,96)
            if p98<(extra.get('tope',.055) if mio else .05):break
        v=gf(v,.6)
        if mio and 'gmas' in extra:v=extra['gmas'](v,X,Ff,gc)
        dg=np.where(cv2.dilate((lab_==n).astype('uint8'),np.ones((13,13),'uint8'))>0,D['green'],-99);h_=flat(h_,dg,v+.05,extra.get('talud',4.0) if mio else 4.)
        if mio:info=[int(k.sum()),round(t,1),round(tt,1),round(sc,2),round(float(p98*100),1),round(c[2],1)]
    for m_ in BS:
        d=sdf(m_)
        if (d>0).sum()<4:continue
        ar=(d>0).sum();dep=.55+.45*min(1,ar/160);gk=1-sm(-2.2,-.5,D['green']);rim=(d>-1.6)&(d<.2);lip=np.median(h_[rim]);cur=np.median(h_[d>max(.6,np.percentile(d[d>0],60))]);dep=max(.25,dep-max(0,lip-cur)*.8);ho=extra.get('hondo')
        if ho:
            cx,cy=X[d>0].mean(),Ff[d>0].mean();q=ho(cx,cy,ar);dep=q if q else dep
        h_=h_+(.16*np.exp(-((d+.7)/.6)**2)-dep*sm(-.25,1.7 if dep<1.5 else 1.25,d))*np.where(d>0,1,gk)
    w_=sm(-4,-1,dB)*(1-sm(-1.7,-.2,D['green']));h_=h_*(1-w_)+gf(h_,1.0)*w_;h_=np.where(D['green']>-.5,h_,gf(h_,.45))
    if 'zfin' in extra:h_=extra['zfin'](h_,X,Ff,D,gc)
    fine=np.maximum.reduce([D['green'],D['bunker'],D['tee']])>-3;med=np.maximum(D['fairway'],D['in16'])>-1
    z0=round(float(h_[0,0]),1) if h==18 else 0;h_=h_-z0;h16=np.round(h_/.002).astype('int32');h16=np.where(fine,h16,np.where(med,(np.round(h_/.008)*4).astype('int32'),(np.round(gf(h_,.8)/.032)*16).astype('int32')));h16=np.where(D['water']>2,(np.round(h_/.2)*100).astype('int32'),h16)
    out=[];clp=dict(fairway=(-6,4),green=(-8,6),water=(-7,12.6),bunker=(-4,2.5),path=(-5,1.6),inb=(-12.6,3),tee=(-5,2),in16=(-12.6,2),mar=(-3,2))
    for k_ in ['fairway','green','water','bunker','path','inb','tee','in16','mar']:
        q=np.clip(np.round(np.clip(D[k_],*clp[k_])*10)+128,0,255);far=np.abs(D[k_])>(3.6 if k_ not in('in16','mar') else .8);st_=8 if k_ in('in16','inb','water','mar') else 4;q=np.where(far,128+np.round((q-128)/st_)*st_,q).clip(0,255).astype('uint8');out.append(np.diff(q.astype('int16'),axis=1,prepend=0).astype('uint8').tobytes())
    L9=out.pop();dh=np.diff(h16,axis=1,prepend=0);dh=np.diff(dh,axis=0,prepend=0);assert np.abs(dh).max()<32767,np.abs(dh).max();dh=(dh&0xffff).astype('uint16');out+=[(dh>>8).astype('uint8').tobytes(),(dh&255).astype('uint8').tobytes(),L9]
    z=zlib.compress(b''.join(out),9);h_=h_+z0
    # el relieve de alrededor sigue al de la tesela
    ZA=gf(Zar,1.2);ZA[f0-A0[2]:f1-A0[2],x0-A0[0]:x1-A0[0]]=h_;ZA=np.minimum(ZA,.30+.62*np.clip(-wd1,0,90)) if hay and cf.get('agua') and h not in(14,17) else ZA;ZA=np.where(wd1>0,np.minimum(ZA,-.3-.1*np.clip(wd1,0,25)),np.where(hay,np.maximum(ZA,.35+.04*np.clip(-wd1,0,20)),ZA))
    import entorno;ex=entorno.hace(h,cf,pal,A0,L,gc,ZA,wd,wood,wd1,F,FT,g,D,h_,X,Ff,(x0,x1,f0,f1),TE,extra,rn,base,None if h==18 else inv)
    J=dict(id=f'W{h:02d}',x0=x0,f0=f0,w=x1-x0,h=f1-f0,o=[0,0],semi=1,va=1,pb=1,mu=h,z0=z0,rm=-5,hz=ex.pop('nm'),waters=[[x0,x1,f0,f1,0]],lake=[],ponds=[],inb=[],hs=[],po=[],st=[],ar_=[A0[0],A0[2],A0[1]-A0[0],A0[3]-A0[2]],**ex,data=base64.b64encode(z).decode())
    json.dump(J,open(f'out/W{h:02d}.json','w'),separators=(',',':'),ensure_ascii=False);np.savez_compressed(f'out/q{h}.npz',h=h_.astype('float32'),x0=x0,f0=f0,**{k:v.astype('float32') for k,v in D.items()})
    json.dump(dict(tees=[q.tolist() for q in TE],gc=gc.tolist(),card=card,L=L),open(f'out/meta{h}.json','w'))
    at=lambda x,f:float(h_[int(np.clip(f-f0,0,f1-f0-1)),int(np.clip(x-x0,0,x1-x0-1))])
    print(f'{h:2d} {cf["n"][0][:22]:22s} tarjeta {card} pide {[round(y*Y) for y in cf["y"]]} nuevas {len(nue)} green m2/incl/queda/x/max/cota {info} salida {at(*TE[3]):.1f} alturas {h_.min():.1f} {h_.max():.1f} KB {os.path.getsize(f"out/W{h:02d}.json")//1024} base {base:.1f} agua {hay}')
    # vista de control
    V=cv2.resize(cv2.flip(ex_v(D,h_),0),None,fx=2,fy=2,interpolation=cv2.INTER_LINEAR)
    for x,y,q,k,*_ in ex_arb.pop(h,[]):cv2.circle(V,(int((x-x0)*2),int((f1-y)*2)),max(1,int(q*2)),(50,90,40),1,cv2.LINE_AA)
    for q,c in zip(TE,((0,0,255),(0,200,255),(255,255,255),(0,0,0))):cv2.circle(V,(int((q[0]-x0)*2),int((f1-q[1])*2)),4,c,-1)
    cv2.circle(V,(int((gc[0]-x0)*2),int((f1-gc[1])*2)),3,(0,0,255),-1);cv2.putText(V,str(h),(6,28),0,.9,(0,0,0),2);cv2.imwrite(f'out/ov{h}.jpg',V)
ex_arb={}
def ex_v(D,h_):
    Q=np.zeros(h_.shape+(3,),'float32')+np.array((.50,.66,.52),'float32')
    def put(m,c):Q[m]=c
    put(D['in16']>0,(.40,.68,.35));put(D['fairway']>0,(.45,.86,.45));put(D['inb']<0,(.45,.55,.60));put(D['mar']>0,(.45,.62,.75));put(D['path']>0,(.7,.7,.7));put(D['tee']>0,(.5,.95,.7));put(D['green']>0,(.5,1,.75));put(D['bunker']>0,(.75,.95,1));put(D['water']>0,(.75,.50,.15))
    gy,gx=np.gradient(gf(h_,.7));Q*=np.clip(1-(gx*.6-gy*.6)*.9,.55,1.4)[...,None];return (Q*255).clip(0,255).astype('uint8')
if __name__=='__main__':
    os.makedirs('out',exist_ok=True)
    import __main__;sys.modules['build_mu']=__main__
    for h in ([int(q) for q in sys.argv[1:]] or [k for k in C]):
        try:build(h)
        except Exception as e:
            import traceback;print('!!',h,repr(e)[:200],traceback.format_exc().splitlines()[-3:-1])
