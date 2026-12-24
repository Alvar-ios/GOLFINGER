# ---------- árboles: cada copa de la foto (y del LiDAR en el margen), con su especie. Se ejecuta desde build_cc.py
L2=2;o_=MG*L2;gw,gh=(x1-x0)*L2,(f1-f0)*L2;core=(slice(o_,o_+gh),slice(o_,o_+gw))
half=lambda m,i=cv2.INTER_AREA:cv2.resize(m,(gw,gh),interpolation=i)
rn=np.random.RandomState(ord(t_)*13)
CA=hiL.copy();CA[core]=(half(can.astype('float32'))>.5).astype('uint8')
mow=np.maximum.reduce([D['green']+3.2,D['tee']+3.2,D['bunker']+1.0,D['path']+1.8,D['water']+1.2,np.where(D['fairway']>-1.2,1,-9)]);mow=cv2.resize(mow.astype('float32'),(gw,gh))
# las encinas del hoyo 12 que asoman a la calle se quedan: son parte del hoyo
CA[core]&=(mow<0).astype('uint8');rdM=half(np.maximum(RD,cv2.dilate(bld,np.ones((13,13),'uint8'))));CA[core]&=(rdM<60).astype('uint8')
# instalaciones del club que se ven desde el campo: hockey y piscina olímpica (OpenStreetMap), y las marquesinas del aparcamiento
DEP=[q for q in((1,915.4,984.4,95,57.4,-1.275),(2,758.1,905.2,45.8,24.9,-1.437),(3,841,949.5,43,11.5,-1.30),(3,829.5,945,33,7,-1.30),(3,852,957,34,6,-1.30)) if inT([q[1:3]],12)]
if DEP:
    m_=fill([box(x,y,a+10,b+10,r) for _,x,y,a,b,r in DEP],False);CA[core]&=(half(m_)<60).astype('uint8')
CA=cv2.morphologyEx(CA,cv2.MORPH_OPEN,np.ones((3,3),'uint8'))
od=np.zeros(CA.shape,'uint8');od[core]=(cv2.resize(np.maximum(D['in16'],D['fairway']).astype('float32'),(gw,gh))>0);od=cv2.distanceTransform(1-od,cv2.DIST_L2,5)/L2  # m hasta lo abierto
inC=np.zeros(CA.shape,'uint8');inC[core]=half(CM,cv2.INTER_NEAREST)>0
colr=np.zeros((*CA.shape,3),'float32');colr[core]=cv2.resize(cv2.GaussianBlur(img.astype('float32'),(0,0),4),(gw,gh),interpolation=cv2.INTER_AREA)
dd=cv2.distanceTransform(CA,cv2.DIST_L2,5)/L2;TR=[];cell={}
def free(x,y,q,k):
    for i in range(-2,3):
        for j in range(-2,3):
            for a,c,e in cell.get((int(x//9)+i,int(y//9)+j),()):
                if (x-a)**2+(y-c)**2<(k*(q+e))**2:return False
    return True
def add(x,y,q):TR.append([x,y,q]);cell.setdefault((int(x//9),int(y//9)),[]).append((x,y,q))
pk=(dd==cv2.dilate(dd,np.ones((7,7))))&(dd>1.25);yy,xx=np.where(pk)
for i in np.argsort(-dd[yy,xx]):
    x,y,q=xx[i]/L2+x0-MG,yy[i]/L2+f0-MG,float(np.clip(dd[yy[i],xx[i]]*1.10+.4,1.7,6.2))
    if od[yy[i],xx[i]]<75 and free(x,y,q,.60):add(x,y,q)
yy,xx=np.where((dd>1.5)&(od<95));o=rn.permutation(len(yy))
for band,(a,b,sp) in enumerate(((0,14,(3.6,5.8)),(14,34,(4.8,6.8)),(34,88,(7.5,10)))):
    for i in o:
        d_=od[yy[i],xx[i]]
        if not a<=d_<b:continue
        x,y=xx[i]/L2+x0-MG,yy[i]/L2+f0-MG;q=rn.uniform(*sp);q=min(q,dd[yy[i],xx[i]]*1.1+1.4)
        if free(x,y,q,.70 if band<2 else .80):add(x,y,q)
near_b=cv2.distanceTransform((cv2.copyMakeBorder((half(bld)>60).astype('uint8'),o_,o_,o_,o_,cv2.BORDER_CONSTANT)==0).astype('uint8'),cv2.DIST_L2,5)/L2
wd_=np.minimum(cv2.distanceTransform((cv2.copyMakeBorder((half(WM)>60).astype('uint8'),o_,o_,o_,o_,cv2.BORDER_CONSTANT)==0).astype('uint8'),cv2.DIST_L2,5)/L2,99)
ns=lambda x,y,s,p:np.sin(x/s+p)*np.sin(y/s*1.13+p*2.1)+.6*np.sin(x/s*2.3+y/s*1.7+p)
# 1 olivo 3 pino piñonero 5 ciprés 8 morera 11 olmo o fresno 12 encina 13 cedro 14 chopo 15 árbol del amor
CED=[(845,1238),(855,1246),(858,1232),(849,1228),(866,1213),(640,1450),(1045,1400)] ;AMOR=[]
def species(x,y,q):
    i,j=int((y-f0+MG)*L2),int((x-x0+MG)*L2);r=rn.rand();w=wd_[i,j];B_,G_,R_=colr[i,j];dec=G_-R_>13 and G_-B_>8;blu=G_-B_<-1 and G_-R_>4
    if x>690 and y>1724 and x<860:return 1 if r<.9 else 12              # olivar al norte del 3
    if x>795 and 1290<y<1480:return 1 if r<.75 else 11
    if any((x-a)**2+(y-b)**2<64 for a,b in CED):return 13
    if near_b[i,j]<14 and r<.42:return [5,15,13,11][rn.choice(4,p=[.34,.26,.14,.26])]
    if w<15:return 14 if r<.26 else 11 if r<.74 else 8 if r<.84 else 12
    if dec:return 11 if r<.60 else 8 if r<.72 else 15 if r<.80 else 12
    p=ns(x,y,58,ord(t_));pin=.50 if t_ in 'MN' else .17
    if q>4.4:pin+=.10
    if blu:pin+=.24
    pin+=.22*np.clip(p,-1,1)
    return 3 if r<pin else 12 if r<.97 else 1
KP=[]
for x,y,q in TR:
    i,j=int((y-f0+MG)*L2),int((x-x0+MG)*L2)
    if q<2.2 and od[i,j]<1.5 and rn.rand()<.75:continue
    k=species(x,y,q);far=od[i,j]
    KP.append((x,y,{5:1.35+.3*rn.rand(),14:1.7+.5*rn.rand(),13:min(q,4.0),15:min(q,2.6),1:min(q,3.2),3:min(max(q,3.4),5.6)*1.04,11:min(q,4.6),12:min(q,6.2)}.get(k,q),k,0 if far<11 or k in(5,13,14,15) and far<26 else 1))
# las dos encinas de la calle del 12 (a unos 15 y 28 m del borde): la foto las enseña dentro del recorte
if t_=='M':
    for o,s,q in((21.5,284,4.2),(21,268.5,3.4)):x,y=W(12,o,s);KP=[k for k in KP if np.hypot(k[0]-x,k[1]-y)>4];KP.append((float(x),float(y),q,12,0))
# la línea de vista de cada salida queda libre: los árboles de la ladera, por debajo
Hq=lambda x,y:float(h[int(np.clip(y-f0,0,h.shape[0]-1)),int(np.clip(x-x0,0,h.shape[1]-1))]);KP2=[]
TOP={3:2.75,14:5.6,5:6.2,13:4.4,11:2.7,12:2.35,8:2.0,1:1.6,15:1.9}
for k in KP:
    x,y,q=k[:3];keep=q
    for n in MI:
        end=HL[n][-1] if PAR[n]==3 else HL[n][1]
        for a in TEEP[n]:
            v=end-a;L=np.hypot(*v);m=min(1,(L if PAR[n]==3 else 175)/L);t=((np.array([x,y])-a)@v)/(v@v)
            if not 0<t<m:continue
            w=abs((x-a[0])*v[1]-(y-a[1])*v[0])/L
            if w<8.5+.45*q+.03*t*L:
                sight=(Hq(*a)+1.2)*(1-t)+(Hq(*end)-.5)*t+ ((0 if n==1 else 2.5)*4*t*(1-t) if L*t>45 else 0);keep=min(keep,(sight-Hq(x,y))/(TOP.get(k[3],2.4)*1.08))
    if keep>=1.5 or keep==q:KP2.append((x,y,keep,*k[3:]))
print('árboles quitados o bajados por la línea de salida',len(KP)-len(KP2),sum(1 for a in KP2 if a[2]<1.7));KP=KP2
print('árboles',len(KP),'de cerca',sum(1-k[4] for k in KP),dict(collections.Counter(k[3] for k in KP)))
# ---------- matorral y flores
# 1 jara 2 retama 3 cantueso 4 adelfa 8 junco 9 romero 0 coscoja
BU=[];bc={}
def addb(x,y,q,k,gap=.8):
    c=(int(x//4),int(y//4))
    for i in range(-1,2):
        for j in range(-1,2):
            for a,b,e in bc.get((c[0]+i,c[1]+j),()):
                if (x-a)**2+(y-b)**2<(gap*(q+e))**2:return 0
    BU.append((x,y,q,k));bc.setdefault(c,[]).append((x,y,q));return 1
at=lambda k,x,f:D[k][int(np.clip(f-f0,0,D[k].shape[0]-1)),int(np.clip(x-x0,0,D[k].shape[1]-1))]
clear=lambda x,y,m=1.2:max(at('in16',x,y)+m,at('path',x,y)+1.6,at('green',x,y)+6,at('tee',x,y)+3,at('bunker',x,y)+2,at('fairway',x,y)+4,at('water',x,y)+1.2)<0
inb_=lambda x,y,m=1:x0+m<x<x1-m and f0+m<y<f1-m
def bed(cx,cy,rad,n,ks,qr,free_=lambda x,y:True):
    for _ in range(n*8):
        a,r=rn.rand()*6.283,rad*rn.rand()**.5;x,y=cx+r*np.cos(a),cy+r*np.sin(a)
        if inb_(x,y) and free_(x,y) and addb(x,y,rn.uniform(*qr),ks[rn.randint(len(ks))],.72):
            n-=1
            if n<=0:break
def lane(x,y,m=7.5):
    for n in MI:
        p1=HL[n][1]
        for q in TEEP[n]:
            e=q+(p1-q)*min(1,130/np.hypot(*(p1-q)));v=e-q;t=((np.array([x,y])-q)@v)/(v@v)
            if 0<t<1 and abs((x-q[0])*v[1]-(y-q[1])*v[0])/np.hypot(*v)<m:return False
    return True
nogo=lambda x,y:lane(x,y) and max(at('path',x,y)+1.5,at('green',x,y)+4,at('tee',x,y)+1.6,at('bunker',x,y)+1.6,at('fairway',x,y)+3.5,at('water',x,y)+1)<0
for n in MI:   # macizos junto a las salidas, siempre por detrás de la línea de tiro
    p=HL[n]
    for j,q in enumerate(TEEP[n]):
        u=(p[1]-q)/np.hypot(*(p[1]-q));nn=np.array([-u[1],u[0]])
        for s_ in(-1,1):c=q-u*(4.5+rn.rand()*3)+nn*s_*(6.6+rn.rand()*1.6);bed(*c,2.3,6,[[3,3,9],[9,1,3],[3,2,3],[1,3,9]][(n+j)%4],(.40,.66),nogo)
for q,lv in ARC:   # orilla del arroyo: juncos, adelfas y rocas las pone el juego
    for i in range(0,len(q)-1):
        u=q[min(i+1,len(q)-1)]-q[i];u=u/(np.hypot(*u)+1e-6);nn=np.array([-u[1],u[0]])
        for s_ in(-1,1):
            x,y=q[i]+nn*s_*(2.0+rn.rand()*1.1)
            if inb_(x,y) and ns(x,y,9,1)>-.45 and at('fairway',x,y)<-2.5 and at('path',x,y)<-1:addb(x,y,rn.uniform(.5,.95),8,.42)
            if rn.rand()<.16:
                x,y=q[i]+nn*s_*(3.6+rn.rand()*3)
                if inb_(x,y) and nogo(x,y):addb(x,y,rn.uniform(.8,1.4),4 if rn.rand()<.6 else 2,.8)
yy,xx=np.where((near_b>1.2)&(near_b<4)&(od<60))
for i in rn.permutation(len(yy))[:5000]:
    x,y=xx[i]/L2+x0-MG,yy[i]/L2+f0-MG
    if inb_(x,y) and nogo(x,y) and rn.rand()<.09:addb(x,y,rn.uniform(.8,1.5),[4,9,3,4][rn.randint(4)],1.0)
yy,xx=np.where((od>1.0)&(od<12));cnt=0
for i in rn.permutation(len(yy)):   # sotobosque de dehesa: retama, jara, cantueso y romero por manchas
    x,y=xx[i]/L2+x0-MG,yy[i]/L2+f0-MG
    if cnt>=(1250 if t_ in 'KM' else 950):break
    if not inb_(x,y) or not clear(x,y) or not lane(x,y,4) or inC[yy[i],xx[i]]==0 and rn.rand()<.7:continue
    p,p2=ns(x,y,13,2),ns(x,y,21,5)
    if p<-.35:continue
    k=2 if p2<-.30 else 1 if p2<.12 else 3 if p2<.55 else 9 if p2<.85 else 2
    if rn.rand()<.12:k=0
    cnt+=addb(x,y,rn.uniform(*{0:(.7,1.2),1:(.6,1.1),2:(.8,1.5),3:(.4,.7),9:(.45,.85)}[k]),k,.78)
print('matas',len(BU),dict(collections.Counter(b[3] for b in BU)))
hz=round(float(np.percentile(np.r_[h[0],h[-1],h[:,0],h[:,-1]],30)),1);print('horizonte',hz)
OX,OF=ORI[t_]
sh=lambda p:[[round(float(q[0])-OX,1),round(float(q[1])-OF,1)] for q in p]
pack=lambda p:base64.b64encode(np.array([[round((q[0]-OX)*10),round((q[1]-OF)*10),round(q[2]*10)|(q[3]|(q[4] if len(q)>4 else 0)<<4)<<8] for q in p],'int32').astype('<i2').tobytes()).decode()
wat=[[round(u-OX,1),round(v-OX,1),round(c-OF,1),round(d_-OF,1),round(l,2)] for u,v,c,d_,l in WL]
HS=[]
for f in FE:
    if f['kind']!='building' or len(f['pts'])<4:continue
    p=np.array(f['pts'],'float32');c=p.mean(0)
    if not(x0-70<c[0]<x1+70 and f0-70<c[1]<f1+70):continue
    (cx,cy),(a,b),an=cv2.minAreaRect(p);an=np.radians(an)
    if b>a:a,b,an=b,a,an+np.pi/2
    if b<4.5 or a*b<45:continue
    HS.append([round(cx-OX,1),round(cy-OF,1),round(a,1),round(b,1),round(3.4+min(6,a*b/150),1),round(float(np.arctan2(np.sin(an),np.cos(an))),2)])
HS.sort(key=lambda q:np.hypot(q[0],q[1]));HS=HS[:60]
CU=[[round(x-OX,1),round(y-OF,1),a,b,r] for x,y,a,b,r in CLUB if inT([(x,y)],60)]
ars=[[[round(float(a)-OX,1),round(float(b)-OF,1),round(float(l),2)] for (a,b),l in zip(q[::3],lv[::3])] for q,lv in ARC]
# puentes: donde un camino cruza el arroyo
BR=[]
for q,lv in ARC:
    A=LineString(q)
    for p in pth:
        B_=LineString(p);z_=B_.intersection(A)
        for g in ([z_] if z_.geom_type=='Point' else getattr(z_,'geoms',[])):
            if g.geom_type!='Point':continue
            s=B_.project(g);a,b=B_.interpolate(max(0,s-3)),B_.interpolate(min(B_.length,s+3))
            if all(np.hypot(g.x-c[0]-OX,g.y-c[1]-OF)>7 for c in BR) and inb_(g.x,g.y,8):BR.append([round(g.x-OX,1),round(g.y-OF,1),round(float(np.arctan2(b.y-a.y,b.x-a.x)),2)])
cour=np.array(Polygon(CO).simplify(1).exterior.coords)[:-1]
print('casas',len(HS),'club',len(CU),'puentes',len(BR),'arroyo',[len(a) for a in ars])
js=dict(id='K'+t_,va=1,cc=1,semi=1,rm=1.1,hz=hz,tr=pack(KP),bu=pack(BU),x0=x0-OX,f0=f0-OF,w=x1-x0,h=f1-f0,o=[OX,OF],waters=wat,lake=[],ponds=[],st=[],ar=ars,br=BR,cu=CU,dp=[[k,round(x-OX,1),round(y-OF,1),a,b,r] for k,x,y,a,b,r in DEP],hs=HS,po=[],inb=sh(cour),data=base64.b64encode(z).decode())
json.dump(js,open(f'cc{t_}.json','w'),separators=(',',':'));print('json',os.path.getsize(f'cc{t_}.json'),'árboles',len(js['tr']),'matas',len(js['bu']))
np.savez_compressed(f'q{t_}.npz',h=h,**{k:v.astype('float32') for k,v in D.items()})
json.dump(dict(CARDM=CARDM,TEEP={n:[list(map(float,q)) for q in v] for n,v in TEEP.items()},GCEN={str(k):v for k,v in GCEN.items() if isinstance(k,int)},O=[OX,OF]),open(f'meta{t_}.json','w'))
V=I.copy();cols=dict(fairway=(0,255,255),green=(0,0,255),water=(255,170,0),bunker=(255,0,255),path=(200,255,200),inb=(255,255,255),tee=(0,140,255),in16=(120,220,60))
for k_,cc in cols.items():
    q=cv2.resize(D[k_][::-1].astype('float32'),(WW,Hh));cs,_=cv2.findContours((q>0).astype('uint8'),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);cv2.drawContours(V,cs,-1,cc,3,cv2.LINE_AA)
SC={1:(210,220,160),3:(0,120,255),5:(255,120,40),8:(0,0,0),11:(0,255,160),12:(40,90,60),13:(255,60,60),14:(0,255,0),15:(255,60,200)}
for a,c,q,k,l in KP:cv2.circle(V,(int((a-x0)*K),int((f1-c)*K)),int(q*K),SC.get(k,(255,255,255)),3 if not l else 1)
for n in MI:
    for q,cc in zip(TEEP[n],[(0,0,255),(0,220,255),(255,255,255),(0,0,0)]):cv2.circle(V,(int((q[0]-x0)*K),int((f1-q[1])*K)),9,cc,-1)
cv2.imwrite(f'ov{t_}.jpg',cv2.resize(grid(V,x0,f1,4,50),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
