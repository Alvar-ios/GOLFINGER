# Junta las cabezas nuevas en ficheros ligeros para el juego: python3 arma.py  ->  sal/{ring,finger,feet}.bin y .webp
import json,os,sys,math,numpy as np,fast_simplification as fs
from scipy.spatial import cKDTree
from PIL import Image
import trimesh
S=1.7/1000;REST=.069;PIV=np.array([-.55,1.35,0]);D0=-PIV/np.linalg.norm(PIV);HA=PIV+D0*.62-np.array([0,0,REST])
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));nz=lambda v:v/np.maximum(1e-12,np.linalg.norm(v,axis=-1,keepdims=True))
# palo: triángulos de cada pieza, tramo del cuello que se dobla y a qué altura
Q={'nail':dict(t=5200,f=(33,50),tp=dict(placa=700,chapa=250)),'p67':dict(t=5200,f=(33,50)),'420':dict(t=7000,f=(33,50)),
 'f69':dict(t=5000,f=(36,54)),'pulgar':dict(t=5000,f=(36,54)),'nokey':dict(t=5000,f=(36,54)),
 'f410':dict(t=6500,f=(44,76)),'freezer':dict(t=6000,f=(44,76)),'gta6':dict(t=6000,f=(44,76)),'f410m':dict(t=5200,f=(30,60)),'freezerm':dict(t=5000,f=(30,60)),'gta6m':dict(t=5000,f=(30,60)),
 'answer':dict(t=5200,f=(76,86)),'camaron':dict(t=5200,f=(76,86)),'hormiga':dict(t=6000,f=(16,28),tp=dict(placa=260,pesas=400))}
def lee(n):
    J=json.load(open(f'm/{n}.json'));B=open(f'm/{n}.bin','rb').read();P={}
    for q in J['p']:
        v=np.frombuffer(B,'f4',q['v']*6,q['o']).reshape(-1,6) if 0 else None
        p=np.frombuffer(B,'f4',q['v']*3,q['o']).reshape(-1,3).astype('f8');nn=np.frombuffer(B,'f4',q['v']*3,q['o']+q['v']*12).reshape(-1,3).astype('f8');f=np.frombuffer(B,'u4',q['t']*3,q['o']+q['v']*24).reshape(-1,3).astype('i8')
        u=np.unique(f);r=np.zeros(len(p),'i8');r[u]=np.arange(len(u));P[q['n']]=[p[u],nz(nn[u]),r[f],u]
    return J,P
def rot(a,b):
    v=np.cross(a,b);c=a@b;K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
def dobla(p,n,A,d,a,t0,t1,r):
    '''el cuello pasa de la dirección d a la a entre las alturas t0 y t1; lo que está lejos del cuello no se mueve'''
    N=24;ts=np.linspace(t0,t1,N+1);dirs=[nz(d*(1-ss(0,1,k/N))+a*ss(0,1,k/N)) for k in range(N+1)];C=[A+d*t0]
    for k in range(N):C.append(C[-1]+(dirs[k]+dirs[k+1])/2*(t1-t0)/N)
    C=np.array(C);R=np.array([rot(d,q) for q in dirs]);t=(p-A)@d;x=p-A-np.outer(t,d);rr=np.linalg.norm(x,axis=1);w=1-ss(r*1.5,r*3.2,rr);w=np.where(t<=t0,0,w)
    k=np.clip((t-t0)/(t1-t0)*N,0,N);i=np.minimum(k.astype(int),N-1);fr=(k-i)[:,None];c=C[i]*(1-fr)+C[i+1]*fr;c=c+np.outer(np.maximum(0,t-t1),a);RR=R[np.minimum(np.round(k).astype(int),N)]
    q=c+np.einsum('nij,nj->ni',RR,x);m=np.einsum('nij,nj->ni',RR,n);return p+(q-p)*w[:,None],nz(n+(m-n)*w[:,None]),lambda t:C[-1]+a*(t-t1)
def cara0(J,P,put):
    '''z de la cara (mm) a ras de suelo, siguiendo el loft'''
    v,n,_,_=P['cuerpo'];L=0 if put else math.radians(J['L']);fn=np.array([0,math.sin(L),-math.cos(L)]);s=(n@fn>.985)&(np.abs(v[:,0])<10)&(v[:,1]>4)
    if not s.any():s=(n@fn>.95)&(np.abs(v[:,0])<12)
    return float(np.median(v[s,2]-v[s,1]*math.tan(L))),L
z0J=lambda L,mad:(-.0335-.036*math.tan(L)*.6) if mad else (.036*(1-math.sin(L)))/math.cos(L)-.069-.0015
def simp(p,n,f,t):
    a,b=fs.simplify(p.astype('f4'),f.astype('i4'),target_count=60000,agg=3) if len(f)>70000 else (p,f)
    for ag in(4,5,6,7,8):
        if len(b)>t*1.08:a,b=fs.simplify(np.asarray(a,'f4'),np.asarray(b,'i4'),target_count=t,agg=ag)
    a=np.asarray(a,'f8');b=np.asarray(b,'i8')
    T=cKDTree(p);_,i=T.query(a,k=3);m=nz(n[i].sum(1));e=np.cross(a[b[:,1]]-a[b[:,0]],a[b[:,2]]-a[b[:,0]]);ok=np.linalg.norm(e,axis=1)>1e-9;b=b[ok];return a,m,b,i[:,0]
def aristas(V,N,F,cr=.80,plano=False):
    '''en las aristas vivas cada cara lleva su propia normal; el contorno sigue usando la suave.
    plano: en cada esquina mandan las caras grandes, para que las zonas llanas se vean llanas y el brillo se quede en los cantos'''
    f=np.concatenate([g for _,g in F]);e=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]]);ar=np.linalg.norm(e,axis=1);G=nz(e);por=[[] for _ in range(len(V))]
    for k,t in enumerate(f):
        for i in t:por[i].append(k)
    V2,N2,org=list(V),list(N),list(range(len(V)));h=f.copy()
    for i,q in enumerate(por):
        if not q:continue
        P=list(range(len(q)))
        def r(a):
            while P[a]!=a:a=P[a]
            return a
        S_=[set(f[k])-{i} for k in q]
        for a in range(len(q)):
            for b in range(a):
                if S_[a]&S_[b] and G[q[a]]@G[q[b]]>cr:P[r(a)]=r(b)
        gr={}
        for a in range(len(q)):gr.setdefault(r(a),[]).append(q[a])
        for n_,(x,L) in enumerate(gr.items()):
            m=nz((G[L]*ar[L,None]).sum(0)+1e-12);t=ss(2,14,ar[L].max()/2) if plano else 0;b=N[i] if N[i]@m>.86 else m;m=nz(b*(1-t)+m*t);d=i
            if n_:
                d=len(V2);V2.append(V[i]);N2.append(m);org.append(i)
                for k in L:h[k][f[k]==i]=d
            else:N2[i]=m
    O=[];k0=0
    for nombre,g in F:O.append((nombre,h[k0:k0+len(g)]));k0+=len(g)
    return np.array(V2),np.array(N2),np.array(org),O
def parte(p,at,f,s):
    '''corta los triángulos por donde s cambia de signo; at: datos por vértice'''
    p=list(p);at=list(at);s=list(s);cor={};A=[];B=[]
    def c(i,j):
        k=(min(i,j),max(i,j))
        if k not in cor:
            t=s[i]/(s[i]-s[j]);p.append(p[i]*(1-t)+p[j]*t);at.append(at[i]*(1-t)+at[j]*t);s.append(0);cor[k]=len(p)-1
        return cor[k]
    for t in f:
        g=[s[i]>=0 for i in t]
        if all(g):A.append(t);continue
        if not any(g):B.append(t);continue
        k=[q for q in range(3) if g[q]!=g[(q+1)%3] and g[q]!=g[(q+2)%3]][0];a,b,d=t[k],t[(k+1)%3],t[(k+2)%3];x,y=c(a,b),c(a,d);(A if g[k] else B).append([a,x,y]);(B if g[k] else A).extend([[x,b,d],[x,d,y]])
    return np.array(p),np.array(at),np.array(A).reshape(-1,3).astype('i8'),np.array(B).reshape(-1,3).astype('i8')
def ao(malla,p,n,k=96,lejos=26):
    r=np.random.default_rng(3);d=nz(r.normal(size=(k,3)));O=[];D=[]
    for q in d:s=np.sign(n@q)[:,None];s[s==0]=1;O.append(p+n*.25);D.append(nz(q*s+n*.35))
    h,_,ri=malla.ray.intersects_location(np.concatenate(O),np.concatenate(D),multiple_hits=False) if 0 else (None,None,None)
    X=malla.ray.intersects_location(np.concatenate(O),np.concatenate(D),multiple_hits=False);dd=np.full(len(p)*k,9e9);dd[X[1]]=np.linalg.norm(X[0]-np.concatenate(O)[X[1]],axis=1);return (np.clip(dd/lejos,0,1)**.7).reshape(k,-1).mean(0)
def hueco(malla,p,n):
    a=np.where(np.abs(n[:,:1])<.8,[[1,0,0]],[[0,1,0]]);u=nz(np.cross(n,a));v=np.cross(n,u);m=np.full(len(p),99.)
    for an,k in((0,1),(28,6),(52,10)):
        for j in range(k):
            t=2*np.pi*j/k;d=nz(n*math.cos(math.radians(an))+(u*math.cos(t)+v*math.sin(t))*math.sin(math.radians(an)));o=p+n*.12;X=malla.ray.intersects_location(o,d,multiple_hits=False);m[X[1]]=np.minimum(m[X[1]],np.linalg.norm(X[0]-o[X[1]],axis=1))
    return m
def recorta(poly,ax,v,sg):
    o=[]
    for i in range(len(poly)):
        a,b=poly[i],poly[(i+1)%len(poly)];x,y=sg*(a[ax]-v),sg*(b[ax]-v)
        if x>=0:o.append(a)
        if (x>=0)!=(y>=0):t=x/(x-y);o.append(a*(1-t)+b*t)
    return o
def calca(p,n,f,c,caja):
    '''triángulos que ven la calca, recortados a su caja. Devuelve pos, normal, uv'''
    o,u,v,N=[np.array(c[k],'f8') for k in('o','u','v','n')];q=p-o;U=q@u/c['w']+.5;V=.5-q@v/c['h'];d=q@N;G=nz(np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]))@N
    ok=(d>-c['lejos'])&(d<c['cerca']);mn=c['min'];x0,y0,x1,y1=caja;PP,NN,UV,I=[],[],[],[];BB=[];idx={}
    for k,t in enumerate(f):
        if G[k]<mn-.12 or (n[t]@N).mean()<mn-.06 or not ok[t].all():continue
        if U[t].max()<x0 or U[t].min()>x1 or V[t].max()<y0 or V[t].min()>y1:continue
        poly=[np.concatenate([p[i],n[i],[U[i],V[i]],np.eye(3)[j]]) for j,i in enumerate(t)]
        for ax,val,sg in((6,x0,1),(6,x1,-1),(7,y0,1),(7,y1,-1)):
            if len(poly)<3:break
            poly=recorta(poly,ax,val,sg)
        if len(poly)<3:continue
        e=[]
        for w in poly:
            K=tuple(np.round(w[:3],3))
            if K not in idx:idx[K]=len(PP);m=nz(w[3:6]);PP.append(w[:3]+m*.10);NN.append(m);BB.append([k,w[8],w[9]]);UV.append([(w[6]-x0)/(x1-x0),(w[7]-y0)/(y1-y0)])
            e.append(idx[K])
        for i in range(1,len(e)-1):I.append([e[0],e[i],e[i+1]])
    return np.array(PP),np.array(NN),np.array(UV),np.array(I),np.array(BB)
MARCA={'ring':['f410','f410m','nail','f69','answer'],'finger':['freezer','freezerm','p67','pulgar','hormiga'],'feet':['gta6','gta6m','420','nokey','camaron']}
H_=list('23456789');W_=['46','50','52','54','56','58','60'];M_=['3','5','7','3H','4H']
VAR={'nail':H_,'p67':H_,'420':H_,'f69':W_,'pulgar':W_,'nokey':W_,'f410m':M_,'freezerm':M_,'gta6m':M_}
def grupos(n):
    vs=VAR.get(n,['']);mad=n in('f410m','freezerm','gta6m');E=[json.load(open(f'bj/{n}_{v}.json' if v else f'bj/{n}.json')) for v in vs];G=[]
    if mad:E.append(json.load(open(f'bj/{n}_-.json')))  # la suela sin número: el número va aparte, para no repetir la suela entera cinco veces
    for i in range(len(E[0]['cal'])):
        c=E[0]['cal'][i];k=(c['k'],*np.round(c['o']+c['u']+c['v'],2),c['w'],c['h'])
        if G and G[-1][0]==k and c['w']==124:G[-1][1].append(i)
        else:G.append((k,[i]))
    o=[]
    def mete(c,im,den,me):
        A=np.max([np.asarray(b)[...,3] for b in im],0);ys,xs=np.where(A>6);W,H=im[0].size;p=3;x0,x1,y0,y1=max(0,xs.min()-p),min(W,xs.max()+1+p),max(0,ys.min()-p),min(H,ys.max()+1+p)
        w=max(8,round((x1-x0)/W*c['w']*den));h=max(8,round((y1-y0)/H*c['h']*den));R=[b.crop((x0,y0,x1,y1)).convert('RGBa').resize((w,h),Image.LANCZOS).convert('RGBA') for b in im]
        if len(R)>1 and all(np.abs(np.asarray(R[0]).astype(int)-np.asarray(r)).max()<12 for r in R[1:]):R=R[:1]
        o.append(dict(c=c,caja=(x0/W,y0/H,x1/W,y1/H),im=R,me=me))
    for k,I in G:
        c=E[0]['cal'][I[0]];den=6 if c['w']==124 else 5.5 if c['k']=='cara' else 6 if c['w']==96 else 8;im=[]
        for e in E:
            b=None
            for i in I:
                q=Image.open(e['cal'][i]['png']).convert('RGBA');b=q if b is None else Image.alpha_composite(b,q)
            im.append(b)
        me=len(I)==1 and c['me']>=.5 and c['k']!='cara'
        if mad:
            z=im.pop();Z=np.asarray(z).astype(int);N=[]
            for b in im:
                B=np.asarray(b);d=np.abs(B.astype(int)-Z).max(-1)>5;q=B.copy();q[~d]=0;N.append(Image.fromarray(q));
            mete(c,[z],den,me)
            if any(np.asarray(q)[...,3].max()>20 for q in N):mete(c,N,den+2,me)
        else:mete(c,im,den,me)
    return o,E[0]
import scipy.ndimage
def recara(g,P):
    '''cara de las maderas: el dibujo se recorta con el contorno de la pieza y se le marca el canto. Va pegado al cuerpo, solo por delante'''
    import cv2
    from PIL import ImageFilter
    c=g['c'];p,_,t=P[:3];x0,y0,x1,y1=g['caja'];k=4
    for j,im in enumerate(g['im']):
        W,H=im.size;U=(p-np.array(c['o']))@np.array(c['u'])/c['w']+.5;V=.5-(p-np.array(c['o']))@np.array(c['v'])/c['h']
        q=np.stack([(U-x0)/(x1-x0)*W*k,(V-y0)/(y1-y0)*H*k],1);mm=W/((x1-x0)*c['w']);M=np.zeros((H*k,W*k),'u1');cv2.fillConvexPoly(M,cv2.convexHull(np.round(q).astype('i4')),255)
        for _ in range(3):M=(cv2.GaussianBlur(M,(0,0),3.2*mm*k,borderType=cv2.BORDER_CONSTANT)>122).astype('u1')*255  # contorno limpio, sin picos
        D=cv2.distanceTransform(M,cv2.DIST_L2,5)/k;a=cv2.resize(M,(W,H),interpolation=cv2.INTER_AREA)/255.;d=cv2.resize(D,(W,H),interpolation=cv2.INTER_AREA)
        A=np.asarray(im).astype('f4').copy()
        liso=np.stack([scipy.ndimage.median_filter(A[...,q_],(int(3.4*mm)|1,1)) for q_ in range(3)],-1);b=np.clip((d/mm-2.6)/.35,0,1)
        lb,_n=scipy.ndimage.label(np.abs(A[...,:3]-liso).max(-1)*(b>0)>14)
        for j_,z in enumerate(scipy.ndimage.find_objects(lb)):  # fuera los trocitos sueltos que quedan al cortar una raya
            if z[1].stop-z[1].start<2.2*mm and (b[z][lb[z]==j_+1]<1).any():b[max(0,z[0].start-3):z[0].stop+3,max(0,z[1].start-3):z[1].stop+3]=0
        b=b[...,None];A[...,:3]=A[...,:3]*b+liso*(1-b)  # las rayas paran antes del canto
        canto=np.exp(-((d-.45*mm)/(.42*mm))**2)[...,None];luz=np.exp(-((d-1.35*mm)/(.40*mm))**2)[...,None]
        A[...,:3]=A[...,:3]*(1-.62*canto)+luz*(255-A[...,:3])*.16;A[...,3]*=a;g['im'][j]=Image.fromarray(np.clip(A,0,255).astype('u1'),'RGBA')
    c['min']=.45;c['cerca']=c['lejos']=30
def cabeza(n):
    J,P=lee(n);put='L' not in J;mad='yc' in J;za,L=cara0(J,P,put);tz=-.0335-S*za if put else z0J(L,mad)-S*za;A,d=np.array(J['A'],'f8'),nz(np.array(J['d'],'f8'));cal,E=grupos(n);vl=E['varilla']['vl'];q=Q[n];t0,t1=q['f'];a=d
    for _ in range(6):
        N_=24;ds=[nz(d*(1-ss(0,1,k/N_))+a*ss(0,1,k/N_)) for k in range(N_+1)];C=A+d*t0
        for k in range(N_):C=C+(ds[k]+ds[k+1])/2*(t1-t0)/N_
        top=C+a*(J['hz']-t1);a=nz(HA-(S*(top+a*vl)+np.array([0,0,tz])))
    for k in P:P[k][0],P[k][1],ej=dobla(P[k][0],P[k][1],A,d,a,t0,t1,J['r'])
    top=ej(J['hz']);print(n,'gira',round(math.degrees(math.acos(min(1,d@a))),1),'boca',top.round(1),'tz',round(tz,4),'L',round(math.degrees(L),1),flush=True)
    p,m,f,near=simp(P['cuerpo'][0],P['cuerpo'][1],P['cuerpo'][2],q['t']);pul=np.ones(len(p))
    zf=f'm/{n}_z.npy'
    if os.path.exists(zf):z=np.load(zf)[P['cuerpo'][3]];pul=z[near]
    G=[]
    if mad:
        def sd(X,Y):  # distancia con signo a la frontera entre dos trozos
            Tx,Ty=cKDTree(P[X][0]),cKDTree(np.concatenate([P[y][0] for y in Y]));return Ty.query(p)[0]-Tx.query(p)[0]
        at=np.concatenate([m,pul[:,None],sd('corona',['suela'])[:,None]],1);sk=at[:,4].copy();sk[np.abs(sk)<.05]=.05;p,at,fa,fb=parte(p,at,f,sk);m=nz(at[:,:3]);pul=at[:,3];G=[('corona',fa),('suela',fb)]
    else:
        if not put:  # cortes en la zona del talón donde se tuerce la cara al cambiar el loft, para que las ranuras no se quiebren
            for k in np.linspace(0,1,6):
                xs=A[0]+7+k*(26 if J['L']>50 else 18);sx=p[:,0]-xs;sx[np.abs(sx)<.15]=.15;at=np.concatenate([m,pul[:,None]],1);p,at,fa,fb=parte(p,at,f,sx);m=nz(at[:,:3]);pul=at[:,3];f=np.concatenate([fa,fb])
        G=[('cuerpo',f)]
    if mad:
        for g in cal:
            if g['c']['k']=='cara':recara(g,P['cara'])
    PZ={'*':(p,m,np.concatenate([g[1] for g in G]))}
    for g in G:PZ[g[0]]=(p,m,g[1])
    V,NN,PU=[p],[m],[pul];F=[(k,g) for k,g in G];o=len(p)
    for k in P:
        if k in('cuerpo','corona','suela','cara'):continue
        x,y,z,_=simp(P[k][0],P[k][1],P[k][2],q['tp'][k]);PZ[k]=(x,y,z);V.append(x);NN.append(y);PU.append(np.ones(len(x)));F.append((k,z+o));o+=len(x)
    V,NN,PU=np.concatenate(V),np.concatenate(NN),np.concatenate(PU);M=trimesh.Trimesh(V,np.concatenate([g for _,g in F]),process=False);oc=ao(M,V,NN);wh=ss(.45,.85,oc)*ss(3.2,8.5,hueco(M,V,NN));wh=np.where(wh<.05,0,wh)
    sh=np.clip((.50+.55*oc),0,1)*(1 if n not in('nail','p67','420','f69','pulgar','nokey') else (.84+.16*PU))
    fh=np.concatenate([g for _,g in F]);nb=len(V);NS=NN.copy();V,NN,org,F=aristas(V,NN,F,plano=not mad and n!='hormiga');sh=sh[org];TD=np.concatenate([g for k,g in F if k in('cuerpo','corona','suela','cara')]);PZ={k:(V,NN,g) for k,g in F};PZ['*']=(V,NN,TD);T0={'*':0};z0=0
    for k,g in F:T0[k]=z0;z0+=len(g)
    CA=[]
    for g in cal:
        k=g['c']['k'];k='cuerpo' if k=='cara' and mad else k;x,y,z=PZ['*' if k=='cuerpo' else k];r=calca(x,y,z,g['c'],g['caja'])
        if not len(r[3]):print('  calca vacía',k,g['c']['o']);continue
        g['t0']=T0['*' if k=='cuerpo' else k];CA.append((g,r))
    print('  ',nb,len(V),'v',sum(len(g) for _,g in F),'t','calcas',[(c[0]['c']['k'],len(c[1][3]),c[0]['im'][0].size,len(c[0]['im'])) for c in CA],flush=True)
    return dict(n=n,V=V,N=NN,sh=sh,F=F,fh=fh,nb=nb,wh=wh,NS=NS,CA=CA,E=E,meta=dict(L=round(math.degrees(L),2),za=round(za,3),tz=round(tz,5),put=int(put),mad=int(mad),ax=a.round(5).tolist(),top=top.round(3).tolist(),r=J['r'],xA=round(A[0],2),cm=[V.min(0).round(1).tolist(),V.max(0).round(1).tolist()]))
def empaca(ims,W=2048):
    o=sorted(range(len(ims)),key=lambda i:-ims[i].height);x=y=h=0;R=[None]*len(ims)
    for i in o:
        w,g=ims[i].size
        if x+w+4>W:x=0;y+=h+4;h=0
        R[i]=(x+2,y+2,w,g);x+=w+4;h=max(h,g)
    H=y+h+4;H=(H+3)//4*4;A=np.zeros((H,W,4),'u1')
    for i,(a,b,w,g) in enumerate(R):A[b:b+g,a:a+w]=np.asarray(ims[i])
    import cv2
    m=(A[...,3]<8).astype('u1');rgb=A[...,:3].copy();q=rgb.astype('f4')*(1-m[...,None]);wt=(1-m).astype('f4')
    for s in(3,9,27):
        b=cv2.blur(q,(s,s));c=cv2.blur(wt,(s,s));z=(m>0)&(c>1e-4);z&=(rgb.sum(-1)==0)|(m>0)
        if s==3:tomado=np.zeros_like(m,bool)
        z&=~tomado;rgb[z]=np.clip(b[z]/c[z][:,None],0,255);tomado|=z
    A[...,:3]=rgb;return Image.fromarray(A),R
def guarda(marca,hs):
    ims=[];ix={}
    for h in hs:
        for g,_ in h['CA']:
            g['id']=[len(ims)+j for j in range(len(g['im']))];ims+=g['im']
    at,R=empaca(ims);os.makedirs('sal',exist_ok=True);at.save(f'sal/{marca}.webp',quality=88,alpha_quality=92,method=6,exact=True);W,H=at.size;B=bytearray();J={}
    def mete(a):
        while len(B)%4:B.append(0)
        o=len(B);B.extend(a.tobytes());return o
    for h in hs:
        e=dict(h['meta']);e['mats']=h['E']['mats'];e['var']=h['E']['varilla'];e['nv']=len(h['V']);assert e['nv']<65536
        e['p']=mete(np.round(h['V']*200).astype('i2'));e['n']=mete(np.round(h['N']*127).astype('i1'));e['s']=mete(np.round(h['sh']*255).astype('u1'));e['g']=[[k,mete(f.astype('u2')),int(f.size)] for k,f in h['F']]
        e['h']=[mete(h['fh'].astype('u2')),int(h['fh'].size)];e['w']=mete(np.round(h['wh']*255).astype('u1'));e['nb']=int(h['nb']);e['ns']=mete(np.round(h['NS']*127).astype('i1'));e['c']=[]
        for g,(p,n,u,f,bb) in h['CA']:
            r=[[round(R[i][0]/W,5),round(R[i][1]/H,5),round(R[i][2]/W,5),round(R[i][3]/H,5)] for i in g['id']]
            bq=np.stack([bb[:,0]+g['t0'],np.round(np.clip(bb[:,1],0,1)*65535),np.round(np.clip(bb[:,2],0,1)*65535)],1).astype('u2')
            e['c'].append(dict(nv=len(p),b=mete(bq),u=mete(np.round(np.clip(u,0,1)*65535).astype('u2')),i=mete(f.astype('u2')),ni=int(f.size),r=r,m=int(g['me'])))
        J[h['n']]=e
    t=json.dumps(J,separators=(',',':')).encode();t+=b' '*((4-len(t)%4)%4);open(f'sal/{marca}.bin','wb').write(np.array([len(t)],'u4').tobytes()+t+bytes(B))
    import gzip;print(marca,'bin',os.path.getsize(f'sal/{marca}.bin')//1024,'KB gz',len(gzip.compress(open(f'sal/{marca}.bin','rb').read()))//1024,'KB webp',os.path.getsize(f'sal/{marca}.webp')//1024,'KB',at.size,flush=True)
if __name__=='__main__':
    for k in (sys.argv[1:] or MARCA):guarda(k,[cabeza(n) for n in MARCA[k]])
