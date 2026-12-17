import json,zlib,base64
from geo import *
from scipy.ndimage import gaussian_filter as gf
seg=json.load(open('seg.json'))
x0,x1,f0,f1=-135,175,-85,500;K=4;W=(x1-x0)*K;Hh=(f1-f0)*K
P=lambda p:np.round(np.array([[(a-x0)*K-.5,(b-f0)*K-.5] for a,b in p])*8).astype('int32')   # fila 0 = f0
def spl(p,n=8):
    p=np.array(p,float);m=len(p);o=[]
    for i in range(m):
        a,b,c,d=p[i-1],p[i],p[(i+1)%m],p[(i+2)%m]
        for t in np.arange(n)/n:o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o)
def fill(ps,smooth=True):
    m=np.zeros((Hh,W),'uint8')
    for p in ps:cv2.fillPoly(m,[P(spl(p) if smooth else p)],255,cv2.LINE_AA,3)
    return m
def line(ps,w):
    m=np.zeros((Hh,W),'uint8')
    for p in ps:
        q=np.array(p,float);q=np.vstack([q[0]*2-q[1],q,q[-1]*2-q[-2]]);o=[]
        for i in range(1,len(q)-2):
            a,b,c,d=q[i-1:i+3]
            for t in np.arange(10)/10:o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
        o.append(q[-2]);cv2.polylines(m,[P(o)],False,255,int(w*K),cv2.LINE_AA,3)
    return m
def sdf(m):
    b=(m>127).astype('uint8');d=(cv2.distanceTransform(b,cv2.DIST_L2,5)-cv2.distanceTransform(1-b,cv2.DIST_L2,5))/K
    d=cv2.GaussianBlur(d,(0,0),1.2);return d.reshape((f1-f0),K,(x1-x0),K).mean((1,3))
# --- calle: mapa oficial, corregida a la foto (el dibujo va ~4 m a la derecha en la zona media)
FW=[(57,102),(51,108),(49.5,118),(52,130),(57,140),(61,148),(64,158),(63.5,166),(62,174),(62,184),(64,195),(63,203),(59,212),(57,222),(57,235),(56,245),(52,253),(46,260),(40,266),(35,274),(33,283),(32.5,295),(32.5,308),(31,320),(29,332),(25,342),(20,350),(15,357),(9,363),(4,367.5),(-4,368.5),(-9,373),(-12,382),(-12.5,391),(-9.5,399),(-4,402),(2,401),(6.5,396),(8.5,389),(12,382),(16,376),(22,372),(28,369),(33,364),(38,357),(46,354),(52,348),(54,340),(53,331),(53.5,322),(56,312),(58.5,303),(59,294),(60,286),(64,278),(69,270),(70.5,262),(70.5,252),(74,244),(79,236),(81,226),(82.5,217),(87,210),(93,205),(97.5,199),(98,190),(95.5,183),(94.5,174),(96,167),(97,160),(95,150),(91,142),(87,133),(83,124),(79,118),(74,112),(69,106),(63,102.5)]
sh=lambda f:-4*np.interp(f,[95,130,250,300],[.5,1,1,0])
FW=[(a+float(sh(b)),b) for a,b in FW]
GR=[(-4,399),(-8,396),(-10,390),(-9,384),(-7,377),(-4,372),(0,370.3),(5,370.5),(9,373.5),(10.5,378),(9,383),(6,388),(5,393),(2,397.5),(-1,399)]
BK=[[(-21.5,373),(-20,371),(-17,370.3),(-13,371.5),(-10.7,374),(-9.8,379),(-10.6,382),(-13,383.5),(-15.5,383),(-17,380.5),(-16.5,377.5),(-18.5,376),(-21,375.5)],
[(-23,407),(-22,410),(-19,411),(-16.5,409.5),(-15.7,406),(-17,403),(-19.5,402),(-22,404)],
[(-6.2,415),(-5,417),(-3,417.2),(-1.5,415.3),(-2.5,413.7),(-4.8,413.3)],
[(6,409),(8,410.2),(11,409.8),(13.5,407),(14,404.5),(13,402),(12.5,399),(11,397),(9,397.5),(8.5,401),(7.8,404.5)],
[(9.3,388.5),(13,390),(15.5,393),(17,396.5),(19.5,397.8),(23,396),(25,392),(24.7,388.5),(22.5,385.5),(21.3,382),(21.5,379),(20,378.5),(16.5,380.5),(14.5,383.5),(11,386)],
[(38.3,371.5),(39,374),(42,375),(46,374.2),(50,371),(51,366.5),(50,362),(47,358),(42,357.3),(40.3,359.5),(40.5,363),(41.5,365.5),(39.5,368)],
[(82.5,216),(83,221.5),(85,223.7),(88.5,223.5),(90.5,221),(90,217),(92,214.5),(93.3,212),(92.5,209.8),(87,209.7),(84,211.5),(82.5,214)]]
EXB=[[(-72,391),(-70,395),(-67,395),(-66,391),(-69,388)],[(-54,395),(-52,399),(-48,398),(-49,392),(-52,387),(-55,390)],[(-70,209),(-67,213),(-62,212),(-61,202),(-64,194),(-69,199)],[(16,-22),(21,-22),(22,-27),(19.5,-33),(21,-39),(19,-43),(16,-43.5),(14.5,-38),(12,-33),(13,-29)],[(5,-60),(6.5,-56),(10,-55.5),(14,-56.5),(17,-54.3),(20.5,-55.5),(21.5,-59),(19,-63),(15.5,-62),(12,-61.5),(8.5,-64.5)]]
POND=[(-60,350),(-55,356),(-48,357),(-41,354),(-38,348),(-38,340),(-41,332),(-46,324),(-53,321),(-59,324),(-60,331),(-58,338),(-61,344)]
# lago: foto; punta norte (verde en la foto) calcada aparte
w=fill(seg['W1'],False);f=np.arange(Hh)/K+f0;w[f>279]=0
NT=[(26.5,268),(24.5,277),(23,283),(21.5,290),(21.2,297),(21.5,305),(21,313),(19.5,321),(17,328),(13.5,335),(11,340),(9.5,347),(8.5,352),(5.5,355.5),(2,360),(0,362),(-3,363),(-8,362.5),(-12,359),(-15,355),(-15.5,350),(-13.5,345),(-9,341),(-6,337),(-4.2,330),(-4.5,320),(-4,310),(-2.2,300),(-2,290),(-4.5,280),(-6,268)]
w=np.maximum(w,fill([NT]));w=cv2.morphologyEx(w,cv2.MORPH_CLOSE,np.ones((9,9),'uint8'));w=((cv2.GaussianBlur(w,(0,0),6)>127)*255).astype('uint8');lake=w.copy()
w=np.maximum(w,fill([POND]))
G17=[(-30,141),(-35,136),(-35,129),(-31,121),(-25,113),(-18,107),(-12,107),(-8,111),(-9,118),(-13,125),(-18,132),(-23,139)]
G18=[(-73,375),(-68,382),(-60,383),(-50,378),(-42,370),(-44,361),(-54,358),(-64,358),(-71,366)]
F17=[(-44,150),(-48,135),(-44,118),(-36,104),(-22,96),(-9,95),(-2,101),(0,110),(-5,125),(-10,140),(-17,155),(-22,170),(-24,186),(-32,186),(-40,170)]
F18=[(-97,165),(-72,162),(-66,180),(-70,215),(-62,250),(-60,285),(-64,318),(-66,340),(-64,356),(-76,372),(-88,392),(-100,396),(-106,380),(-108,340),(-100,300),(-95,260),(-100,215),(-104,190)]
G15=[(33,-36),(31,-25),(34,-13),(40,-9),(46,-10),(48.5,-16),(46.5,-28),(44,-37),(38,-40)]
TS=[(-24,-36),(-27,-28),(-22,-16),(-18,-4),(-9,8),(0,18),(6,28),(10,40),(20,53),(34,50),(33,42),(28,34),(20,25),(8,16),(2,5),(-2,-8),(-4,-20),(-8,-32),(-16,-44),(-30,-56),(-42,-62),(-44,-52),(-34,-42)]
TEES=dict(negras=(-31,-49,3.2,6),blancas=(-21,-25,3.4,5.5),amarillas=(-8,-4,3.6,7.5),azules=(17,30,3.2,4.6),rojas=(26,44,3.6,5))
def ell(x,y,a,b,t=.52):return [(x+a*np.cos(k)*np.cos(t)+b*np.sin(k)*np.sin(t),y-a*np.cos(k)*np.sin(t)+b*np.sin(k)*np.cos(t)) for k in np.linspace(0,6.283,17)[:-1]]
T17=[ell(-21,299,5,13,0),ell(-22,270,4.6,7,0),ell(-27.5,254,4.2,6,0),ell(-29,237,4,5.5,0),ell(-29,218,4.4,6,0)]
PA=[[(-33,399),(-31,408),(-26,415),(-20,420),(-8,422.5),(5,424),(17,424),(24,420),(29,413),(30.5,405),(29,397),(31,391),(36,389),(45,389.5),(50,387),(56,378),(60,368),(61,352),(67,340),(71,326),(72,312),(71.5,304),(76,292),(80,275),(84,263),(90,248),(96,235),(102,222),(107,210),(108,200),(110,190),(113.5,178),(112.5,165),(110,150),(109,138),(104,128),(96,120),(91,114),(88.5,105),(89,95),(86,82),(78,72),(67,66.5),(58,65),(52,64),(45,60),(38,52),(36,45),(33,36),(28,29),(20,21),(10,13),(5,5),(2,-5),(1,-12),(2,-18),(0,-26),(-6,-35),(-11,-44),(-14,-53),(-17,-63),(-28,-76)],
[(38,52),(28,55.5),(18,56),(8,58.5),(-3,59),(-14,59),(-22,64),(-28,70),(-32,84),(-45,102),(-55,130),(-57,150),(-50,170),(-45,195),(-37,235),(-33,270),(-28,300),(-30,315),(-37,322),(-36,335),(-32,345),(-30,358),(-28,372),(-32,390),(-33,399),(-45,408),(-70,420)],
[(-29,357),(-20,360),(-13,366.2),(-6,368.2),(0,367.2),(5,364)],[(108,200),(122,210),(138,225)],[(-12,57.5),(-5,48),(0,40),(4,32)],[(-29,71),(-31,55),(-32,42),(-38,32),(-44,23)]]
ROAD=[[(44,445),(50,430),(58,408),(73,370),(81,350),(88,330),(94.5,310),(101.5,290),(109,270),(118,250),(130,232),(150,212),(178,190)]]
# --- fuera de límites (reglas locales del club): valla a la derecha y detrás, y margen izquierdo del lago hasta el tee de negras del 17
IN=[(-135,-85),(70,-85),(66,-40),(60,0),(58,30),(60,50),(72,60),(84,68),(94,80),(96,95),(96,108),(104,116),(113,126),(118,140),(119,160),(121,178),(118,192),(128,204),(138,214),(124,232),(113,250),(104,270),(96,290),(89.5,310),(83,330),(76,350),(68,370),(57,397),(47,424),(44,434),(20,432),(-10,430.5),(-28,428),(-32,416),(-39,409),(-60,412),(-135,412)]
inb=fill([IN],False);lk=lake>127
# interior izquierda: todo lo que queda a la izquierda del borde exterior del muro del lago entre F 92 y F 318
fr=np.arange(Hh)/K+f0;xx=np.arange(W)/K+x0;d_l=cv2.distanceTransform(255-lake,cv2.DIST_L2,5)/K
for j in range(Hh):
    if 90<fr[j]<318:
        c=np.where(lk[j])[0]
        if len(c): inb[j,:max(0,c[0]-int(2.6*K))]=0
chan=dict(fairway=np.maximum.reduce([fill([FW]),fill([F17]),fill([F18]),fill([TS])]),green=fill([GR,G17,G18,G15]),water=w,bunker=fill(BK+EXB),path=np.maximum(line(PA,2.6),line(ROAD,6)),inb=inb,tee=np.maximum.reduce([fill([ell(*t)]) for t in TEES.values()]+[fill([t]) for t in T17]),lake=lake)
D={k:sdf(v) for k,v in chan.items()};np.savez('sdf.npz',**D)
# --- alturas: terreno real del IGN, relativo al agua (633 m)
gx,gf_=np.meshgrid(np.arange(x0,x1)+.5,np.arange(f0,f1)+.5);h=height(gx.astype('float32'),gf_.astype('float32')).astype(float)-633
h=gf(h,2.6);lo=gf(h,16);sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
raw=h.copy();amp=1+.55*sm(0,14,-D['green'])*sm(1,8,-D['water']);h=lo+(h-lo)*amp   # relieve local algo exagerado, menos en green y orilla
def flat(h,d,val,r):k=sm(-r,0,d);return h*(1-k)+val*k
for n,(x,y,a,b) in TEES.items():
    d=sdf(fill([ell(x,y,a,b)]));v=h[d>0].mean()+.12;h=flat(h,d,v,3.5)
gm=sdf(fill([GR]));X,F=gx,gf_
A=np.c_[X[gm>0],F[gm>0],np.ones((gm>0).sum())];c,_,_,_=np.linalg.lstsq(A,raw[gm>0],rcond=None);print('inclinación real green %: x',c[0]*100,'f',c[1]*100)
mean=(A@c).mean()+.35;b=lambda x,y,s:np.exp(-((X-x)**2+(F-y)**2)/s)
gh=mean+c[0]*.6*(X-0)+min(c[1]*.6,.024)*(F-385)+.10*b(-5,393,45)-.09*b(4,380,40)+.06*b(3,372,30)-.05*b(-6,383,30)
gh=gh-(gh[gm>0].mean()-mean);h=flat(h,gm-.0,gh,9)
# orilla: el contorno calcado queda justo en el nivel del agua
pl=float(raw[sdf(fill([POND]))>1].mean());print('laguna del 18',pl)
dl=D['lake'];rim=.45;h=np.where(dl>0,-.15-1.4*sm(0,4,dl),h*sm(.3,4.5,-dl)+(1-sm(.3,4.5,-dl))*np.maximum(rim,np.minimum(h,1.3))*sm(-.25,.9,-dl))
dp=sdf(fill([POND]));h=np.where(dp>0,pl-.2-1.2*sm(0,3,dp),h*sm(0,4,-dp)+(1-sm(0,4,-dp))*(pl+.35*sm(-.2,.8,-dp)))
# bunkers hondos, con labio
for i,p in enumerate(BK+EXB):
    d=sdf(fill([p]));dep=[1.15,.9,.6,1.0,1.35,1.2,1.0][i] if i<7 else .8;base=gf(h,3);m=d>-2.5;h=h+.16*np.exp(-((d+.8)/.7)**2)-dep*sm(-.25,1.9,d)
h=gf(h,.55);h16=np.round(h/.002).astype('int32');print('alturas',h.min(),h.max())
out=[]
for k in ['fairway','green','water','bunker','path','inb','tee']:
    q=np.clip(np.round(D[k]*10)+128,0,255).astype('uint8');out.append(np.diff(q.astype('int16'),axis=1,prepend=0).astype('uint8').tobytes())
dh=np.diff(h16,axis=1,prepend=0);dh=np.diff(dh,axis=0,prepend=0);dh=(dh&0xffff).astype('uint16');out+=[(dh>>8).astype('uint8').tobytes(),(dh&255).astype('uint8').tobytes()]
z=zlib.compress(b''.join(out),9);print('bytes',len(z))
edge=lambda p:[[round(a,1),round(b_,1)] for a,b_ in p]
cs,_=cv2.findContours((lake>127).astype('uint8'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);c=max(cs,key=len)[:,0,:][::10];LK=[[round(a/K+x0,1),round(b_/K+f0,1)] for a,b_ in c]
json.dump(dict(id='cng16',x0=x0,f0=f0,w=x1-x0,h=f1-f0,pond=round(pl,2),tees={k:[v[0],v[1]] for k,v in TEES.items()},lake=LK,inb=edge(IN),data=base64.b64encode(z).decode()),open('../hole16.json','w'),separators=(',',':'))
np.save('h.npy',h);np.save('raw.npy',raw)
for k,v in TEES.items():
    q=abs(np.hypot(v[0]-84,v[1]-195))+np.hypot(84-0,195-385);print(k,'metros por el codo',round(q))
# comprobación: contornos sobre foto y mapa
I=cv2.imread('rot.png');M=cv2.imread('map.png');cols=dict(fairway=(0,255,255),green=(0,0,255),water=(255,170,0),bunker=(255,0,255),path=(200,255,200),inb=(255,255,255),tee=(0,140,255))
res=[]
for J in (I,M):
    J=J.copy()
    for k,cc in cols.items():
        d=cv2.resize(D[k][:F1-f0][::-1].astype('float32'),(J.shape[1],J.shape[0]),interpolation=cv2.INTER_LINEAR);cs,_=cv2.findContours((d>0).astype('uint8'),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);cv2.drawContours(J,cs,-1,cc,2,cv2.LINE_AA)
    res.append(J)
cv2.imwrite('ov2.jpg',cv2.resize(np.hstack(res),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
