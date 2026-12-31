# lo que se ve alrededor: suelo pintado, orillas, relieve cercano y lejano, horizonte, árboles, matas, casas y estacas
import os,io,json,zlib,base64,numpy as np,cv2
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
from build_mu import *
b64=lambda b:base64.b64encode(b).decode()
def rej(z,x,f,q,k):
    v=np.round(z/k).astype('int32');d=np.diff(np.diff(v,axis=1,prepend=0),axis=0,prepend=0);assert np.abs(d).max()<32767;d=(d&0xffff).astype('uint16');return dict(x=x,f=f,q=q,w=z.shape[1],h=z.shape[0],z=b64(zlib.compress((d>>8).astype('uint8').tobytes()+(d&255).astype('uint8').tobytes(),9)))
ALT={1:.0,18:.0}
AG=dict(mar=['#4cc3cf','#1f86b8'],lago=['#4fc3cc','#2a93ad'],arroyo=['#4b9a8a','#2f6f6a'],florida=['#4a9fb0','#2d7596'])
def hace(h,cf,pal,A0,L,gc,ZA,wd,wood,wd1,F,FT,g,D,h_,X,Ff,box,TE,ex,rn,base,inv):
    x0,x1,f0,f1=box;hay=(wd>0).any();a=R(*A0,2);Li=A0[3]-340
    # nivel del mar (o del lago) en la tesela
    nm=0. if hay else (-base if cf.get('hz')==1 else -40.)
    col=np.zeros((a.H,a.W,3),'float32');n1,n2,n3=ruido((a.H,a.W),46,h),ruido((a.H,a.W),15,h+40),ruido((a.H,a.W),5,h+80);q=n1*.55+n2*.30+n3*.15;c0,c1,c2=map(rgb,pal['b']);st=lambda u,v,x:np.clip((x-u)/(v-u),0,1)[...,None]
    col[:]=c0;col+=(c1-col)*st(.57,.61,q);col+=(c2-col)*st(.43,.39,q)
    if wood.any():
        w=np.clip(cv2.GaussianBlur(wood.astype('float32')/255,(0,0),3)+(n2-.5)*.25,0,1)[...,None];wf=rgb(pal['w']);wf=wf*(1+.10*(n3-.5))[...,None];col+=(wf-col)*np.clip(w*1.6-.3,0,1)
    mez=lambda m,c,k=1.:col.__iadd__((np.asarray(c)-col)*(cv2.GaussianBlur(m.astype('float32')/255,(0,0),1.0)[...,None]*k))
    dT=lambda r:not(r[:,0].min()>x0-2 and r[:,0].max()<x1+2 and r[:,1].min()>f0-2 and r[:,1].max()<f1+2)
    if h!=18:
        mez(a.fill(F([('golf',('rough',))],A0)),(.43,.66,.31),.75 if cf['p'] in('links','costa') else .9)
        mez(a.fill([r for r in F([('natural',('scrub',))],A0)]),rgb(pal['w']),.75)
        mez(a.fill(F([('natural',('beach','sand'))],A0)) if h not in(11,) else np.zeros((a.H,a.W),'uint8'),(.97,.89,.74),1.) if cf.get('hz')==1 else None
        mez(a.line(F([('highway',('service','residential','unclassified','secondary','tertiary','primary'))],A0,False),6),(.70,.70,.70));mez(a.line(F([('golf',('cartpath',)),('highway',('path','footway','track'))],A0,False),2.4),(.80,.77,.70)) if h!=5 else None
        mez(a.fill([spl(r) for r in F([('golf',('fairway',))],A0)]),(.49,.80,.34));mez(a.fill([spl(r) for r in F([('golf',('tee',))],A0)]),(.55,.84,.40));mez(a.fill([spl(r) for r in F([('golf',('green',))],A0)]),(.62,.91,.46))
        sa=rgb(pal['a']);mez(a.fill([r for r in F([('golf',('bunker',))],A0) if dT(r)]),np.minimum(sa,(.97,.93,.71)))
        if h==10:mez(a.fill(F([('natural',('sand',))],A0)),(.92,.82,.62))
        mez(a.fill(F([('building',None)],A0)),(.72,.70,.66))
        for t,q_,i in FT:   # otras aguas de alrededor
            if (t.get('natural')=='water' or t.get('golf') in('water_hazard',)) and not hay:mez(a.fill([r for r in q_ if len(r)>3 and np.allclose(r[0],r[-1])]),rgb('#3f93b0'))
    if hay:
        ag=AG['mar' if cf.get('mar') else 'arroyo' if h in(12,13) else 'florida' if h==17 else 'lago'];d=cv2.GaussianBlur(wd.astype('float32'),(0,0),1.5);k=sm(1,34 if cf.get('mar') else 16,d+(n2-.5)*5)[...,None];w=rgb(ag[0])*(1-k)+rgb(ag[1])*k;m=(d>-.4)[...,None];col=np.where(m,w,col)
    im=cv2.resize(np.clip(col,0,1),((A0[1]-A0[0]),(A0[3]-A0[2])),interpolation=cv2.INTER_AREA);Image.fromarray((im[::-1]*255).astype('uint8')).save(f'out/W{h:02d}s.webp',quality=82,method=6)   # la textura va con el norte arriba (flipY)
    roc=1 if h in(3,16,18) else 0
    co=np.zeros((a.H//4,a.W//4,3),'uint8');s4=wd[2::4,2::4][:a.H//4,:a.W//4] if hay else np.full((a.H//4,a.W//4),-99.);co[...,0]=np.clip(s4,0,100)*2.55;co[...,1]=np.clip(-s4,0,100)*2.55 if roc and hay else (0 if h==18 else 255)
    Image.fromarray(co[::-1]).save(f'out/W{h:02d}c.webp',lossless=True)
    # relieve cercano (6 m) y lejano (100 m)
    q=6;yy=np.arange(0,ZA.shape[0],q);xx=np.arange(0,ZA.shape[1],q);n=rej(ZA[np.ix_(yy,xx)]-nm,A0[0]+.5,A0[2]+.5,q,.1)
    if h==18:
        import legend;from lejos import alt
        fn='l18.npz'
        if not os.path.exists(fn):
            s=np.arange(-8000,8001,50.);C_,D_=np.meshgrid(s,s);np.savez_compressed(fn,z=alt(*legend.inv(C_,D_+L/2),12).astype('float32'))
        l=np.load(fn)['z'];top=float(alt(np.array([legend.LO]),np.array([legend.LA]),14)[0]);l=l-(top-400);inv=legend.inv
    else:l=np.load(f'l{h}.npz')['z']-base
    o_=160-56;Lz=l[o_:o_+113*1,o_:o_+113][:,:];s=np.arange(-8000,8001,50.);ii=np.arange(48,273,2);Lz=l[np.ix_(ii,ii)];lx,lf=float(s[48]),float(s[48]+L/2)
    # se ajusta para que empalme con el cercano
    ex_,fx=np.meshgrid(s[ii],s[ii]+L/2);inA=(ex_>A0[0]+60)&(ex_<A0[1]-60)&(fx>A0[2]+60)&(fx<A0[3]-60);za=ZA[np.clip((fx[inA]-A0[2]).astype(int),0,ZA.shape[0]-1),np.clip((ex_[inA]-A0[0]).astype(int),0,ZA.shape[1]-1)];of=float(np.median(za-Lz[inA])) if h not in(2,5,18) and inA.any() else 0
    r=np.hypot(ex_,fx-L/2);Lz=Lz+of*np.clip(1.6-r/2500,0,1);mar=1 if cf.get('hz')==1 else 0
    lf_=Lz-nm
    if mar:lf_=np.where(lf_<=1.0,np.minimum(lf_-3,-3),lf_)
    if h==14:lf_=np.where(lf_<=1.2,-4,lf_)
    lj=rej(np.clip(lf_,-60,3000),lx,lf,100,1.)
    # horizonte de verdad más allá de 5 km
    fn=f'hz{h}.npy'
    if not os.path.exists(fn):
        from lejos import alt
        t=np.arange(0,2*np.pi,np.pi/90);Rr=np.arange(5200,60000,400.);A_=alt(*inv(np.sin(t)[:,None]*Rr,np.cos(t)[:,None]*Rr+L/2),9);np.save(fn,A_)
    A_=np.load(fn);Rr=np.arange(5200,60000,400.);z0=float(ZA[int(L*.3)-A0[2],300])+(base if h!=18 else 1344);E=np.degrees(np.arctan2(A_-z0-2-Rr**2/1.49e7,Rr));H1=gf(E[:,:28].max(1),1,mode='wrap');H2=gf(E[:,28:].max(1),1,mode='wrap');lim=lambda e:[round(float(np.clip(v,0,14)),2) if v>.12 else 0 for v in e]
    # árboles
    KP=[];bo=[];bq=cf.get('bosque');cell={}
    qD=lambda k,x,y:float(D[k][int(np.clip(y-f0,0,f1-f0-1)),int(np.clip(x-x0,0,x1-x0-1))])
    den=lambda x,y,m=0:x0+m<x<x1-m and f0+m<y<f1-m
    def libre(x,y,q,k):
        for i in range(-2,3):
            for j in range(-2,3):
                for u,v,e in cell.get((int(x//9)+i,int(y//9)+j),()):
                    if (x-u)**2+(y-v)**2<(k*(q+e))**2:return False
        return True
    tm=[(t,gc) for t in TE]
    def paso(x,y,q):   # línea de juego despejada
        for t,c in tm:
            v=c-t;l=np.hypot(*v);s=((x-t[0])*v[0]+(y-t[1])*v[1])/l;w=abs((x-t[0])*v[1]-(y-t[1])*v[0])/l
            if -16<s<l+6 and w<q+4.5+.03*max(s,0):return False
        return np.hypot(x-gc[0],y-gc[1])>q+13
    def ok(x,y,q):
        if not den(x,y):return True
        return max(qD('green',x,y)+q+1.5,qD('tee',x,y)+q+1.2,qD('bunker',x,y)+q*.6+.6,qD('path',x,y)+1.2,qD('water',x,y)+1.2,(qD('fairway',x,y)+q*.7) if h!=10 else -9)<0 and paso(x,y,q)
    def arbol(x,y,q,k,cl=0):
        far=0 if den(x,y,-18) else 1
        if ok(x,y,q) and libre(x,y,q,.66 if not far else .78):KP.append((x,y,q,k,far,cl));cell.setdefault((int(x//9),int(y//9)),[]).append((x,y,q));return True
    if bq:
        big=R(-900,900,-900,Li+900,.5);W2=big.fill(F([('natural',('wood',)),('landuse',('forest',))],(-900,900,-900,L+900)));wi=F([('natural',('wood',)),('landuse',('forest',))],(-900,900,-900,L+900),True,True)
        if wi:W2=cv2.subtract(W2,big.fill(wi))
        if 'bosque' in ex:
            w_=ex['bosque'](a.fill([]),a);s_=cv2.resize(w_,(300,(A0[3]-A0[2])//2));W2[(A0[2]+900)//2:(A0[2]+900)//2+s_.shape[0],(A0[0]+900)//2:(A0[0]+900)//2+300]=np.maximum(W2[(A0[2]+900)//2:(A0[2]+900)//2+s_.shape[0],(A0[0]+900)//2:(A0[0]+900)//2+300],s_)
        for r in F([('building',None)],(-900,900,-900,L+900)):cv2.fillPoly(W2,[big.P(r)],0,cv2.LINE_8,3)
        W2=cv2.subtract(W2,big.line(F([('highway',('service','residential','unclassified','secondary','tertiary','primary'))],(-900,900,-900,L+900),False),9))
        ks,ps=list(bq['k']),np.array(list(bq['k'].values()));ps=ps/ps.sum();qa,qb=bq['q'];yy,xx=np.where(W2>127);X_,Y_=xx*2-900+1,yy*2-900+1
        ce=(X_>x0-60)&(X_<x1+60)&(Y_>f0-60)&(Y_<f1+60);i=np.where(ce)[0];rn.shuffle(i);c=0
        for j in np.r_[i,i,i][:40000]:
            x,y=X_[j]+rn.rand()*2-1,Y_[j]+rn.rand()*2-1;q_=rn.uniform(qa,qb)*(1.18 if not den(x,y,-12) else 1);c+=bool(arbol(x,y,q_,int(rn.choice(ks,p=ps)),int(rn.choice([0,1,2],p=[.6,.2,.2]))))
            if c>(620 if h!=4 else 760):break
        i=np.where(~ce)[0];rn.shuffle(i);ce2={}
        for j in i[:26000]:
            x,y=X_[j]+rn.rand()*2-1,Y_[j]+rn.rand()*2-1;d=np.hypot(x,y-L/2);sp=8.5+d*.013;k=(int(x//sp),int(y//sp))
            if any((x-u)**2+(y-v)**2<sp*sp for a_ in(-1,0,1) for b_ in(-1,0,1) for u,v in ce2.get((k[0]+a_,k[1]+b_),())):continue
            ce2.setdefault(k,[]).append((x,y));bo.append((x,y,min(12,sp*.62),rn.uniform(9,17)))
            if len(bo)>4200:break
    # sueltos de verdad (los que marca el mapa) y los de cada hoyo
    for t,q_,i in FT:
        if t.get('natural')=='tree' and bq:
            x,y=q_[0][0]
            if den(x,y,-60):arbol(x,y,rn.uniform(*bq['q']),int(rn.choice(list(bq['k']))))
    BU=[];cb={}
    def mata(x,y,s,k,ob=0):
        if not den(x,y,1):return False
        if not ob and max(qD('fairway',x,y)+2.2,qD('green',x,y)+3.5,qD('tee',x,y)+2.4,qD('bunker',x,y)+.9,qD('path',x,y)+1.2,qD('water',x,y)+.7)>0:return False
        kk=(int(x//3),int(y//3))
        for i in(-1,0,1):
            for j in(-1,0,1):
                for u,v,e in cb.get((kk[0]+i,kk[1]+j),()):
                    if (x-u)**2+(y-v)**2<(.60*(s+e))**2:return False
        cb.setdefault(kk,[]).append((x,y,s));BU.append((x,y,s,k,0,0));return True
    import plantas;plantas.pon(h,arbol,mata,qD,den,rn,gc,L,TE,box,D,ex,F,FT,wood,A0)
    def pack(Lk):
        o=np.zeros((len(Lk),3),'<i2')
        for i,(x,y,q_,k,fr,cl) in enumerate(Lk):v=int(min(255,round(q_*10)))|((k&15)<<8)|(fr<<12)|((k>>4)<<13)|(cl<<14);o[i]=(round(x*10),round(y*10),v if v<32768 else v-65536)
        return b64(o.tobytes())
    o=np.zeros((len(bo),3),'<i2')
    for i,(x,y,r_,H_) in enumerate(bo):v=int(min(255,r_*20))|(int(min(255,H_*4))<<8);o[i]=(round(x*10),round(y*10),v if v<32768 else v-65536)
    # estacas rojas en la orilla y donde empieza la roca
    RS=[];mk=np.maximum(D['water'],np.where(D['mar']>-2.9,D['mar'],-9))
    cs,_=cv2.findContours((cv2.resize(mk.astype('float32'),None,fx=2,fy=2)>-1.5).astype('uint8'),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
    for c in cs:
        p=c[:,0,:]/2.;l=0
        for i in range(1,len(p)):
            l+=np.hypot(*(p[i]-p[i-1]))
            if l>13:
                x,y=p[i][0]+x0+.25,p[i][1]+f0+.25
                if den(x,y,4) and max(qD('green',x,y)+3,qD('tee',x,y)+1.5,qD('path',x,y)+.8,qD('fairway',x,y)+1)<0 and not ex.get('isla') and h!=17:RS.append([round(float(x),1),round(float(y),1)]);l=0
    CA=[]
    for t,q_,i in FT:
        if 'building' in t and t['building'] not in('ruins','grandstand') and h not in(1,18):
            for r in q_:
                if len(r)<4:continue
                (cx,cy),(w_,b_),an=cv2.minAreaRect(r.astype('float32'));d=np.hypot(max(x0-cx,0,cx-x1),max(f0-cy,0,cy-f1))
                if d>560 or w_*b_<34:continue
                if w_<b_:w_,b_,an=b_,w_,an+90
                if 'faro' in ex and np.hypot(cx-ex['faro'][0],cy-ex['faro'][1])<16:continue
                lv=t.get('building:levels');hh=float(lv)*3.1+2 if lv and lv.replace('.','').isdigit() else (5.2 if w_*b_<140 else 7.2 if w_*b_<900 else 9.5);CA.append([round(cx,1),round(cy,1),round(w_,1),round(b_,1),round(hh,1),round(np.radians(an),3),int(rn.choice([0,1,2],p=[.5,.2,.3]))])
    GRA=[]
    for t,q_,i in FT:
        if t.get('building')=='grandstand' and h==17:
            for r in q_:
                (cx,cy),(w_,b_),an=cv2.minAreaRect(r.astype('float32'))
                if w_<b_:w_,b_,an=b_,w_,an+90
                if np.hypot(cx,cy-L/2)<190:GRA.append([round(cx,1),round(cy,1),round(w_,1),round(b_,1),round(np.radians(an),3)])
    CA=sorted(CA,key=lambda c:np.hypot(c[0],c[1]-L/2))[:260]
    import build_mu as B;B.ex_arb[h]=KP
    if h==17:   # tablones: el contorno de la isla y de la pasarela
        w_=cv2.resize(D['water'].astype('float32'),None,fx=3,fy=3,interpolation=cv2.INTER_LINEAR);cs,_=cv2.findContours((w_<-.15).astype('uint8'),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);ta=[]
        for c in cs:
            p=c[:,0,:]/3.+np.array([x0+.17,f0+.17]);ok_=np.hypot(p[:,0]-gc[0],p[:,1]-gc[1])<31;run=[]
            for q_,k_ in list(zip(p,ok_))[::4]:
                if k_:run.append([round(float(q_[0]),1),round(float(q_[1]),1)])
                elif len(run)>3:ta.append(run);run=[]
                else:run=[]
            if len(run)>3:ta.append(run+([run[0]] if ok_.all() else []))
        ex['tablas']=ta
    KE={k:ex[k] for k in('tri','faro','ruina','puentes','diablo','isla','piedra','tablas') if k in ex};KE={k:(v if k=='tablas' else [[round(float(u),2) for u in p] for p in v] if isinstance(v,list) and v and hasattr(v[0],'__len__') else v) for k,v in KE.items()}
    print('   árboles',len(KP),'lejos',len(bo),'matas',len(BU),'casas',len(CA),'rojas',len(RS),'mar',round(nm,1),'horizonte',max(lim(H1)),max(lim(H2)))
    return dict(nm=round(nm,2),tr=pack(KP),bu=pack(BU),ob=[],red=RS,n=n,l=lj,hr=[lim(H1),lim(H2)] if h!=18 else [[0]*180,[0]*180],ca=CA,bo=b64(o.tobytes()),agu=3 if h==14 else 2 if cf.get('mar') or cf.get('hz')==1 else 1 if hay else 0,gra=GRA,pal=dict(l=pal['l'],r=pal['r'],n=1500 if h==4 else 9999,q=1050 if h==4 else 9999),K=KE,gr=[round(float(v),2) for v in gc],ts=[[round(float(v),2) for v in q_] for q_ in TE])
