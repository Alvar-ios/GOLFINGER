# hoyos 301-318: salidas, línea de juego, vuelo de presentación y textos (español e inglés)
import json,numpy as np
from get_ccv import TILES,MINE as MINES
from ccdata import *
TXT={1:('Salida en lo más alto, con Madrid al fondo. La calle baja y gira un poco a la derecha. Green de dos plataformas.','The tee is the highest point, with Madrid on the horizon. The fairway drops and bends slightly right. Two-tier green.'),
2:('Llano y con fuera de límites por toda la derecha. El green tiene un piano justo a la entrada.','Flat, with out of bounds all down the right. There is a slope right at the front of the green.'),
3:('Par 3 cuesta abajo, por encima del arroyo. Tres búnkeres y un escalón en medio del green.','Downhill par 3 over the stream. Three bunkers and a step in the middle of the green.'),
4:('El arroyo cruza delante de la salida y sigue por la derecha. El green, en alto, tiene tres plataformas.','The stream crosses in front of the tee and runs on down the right. The raised green has three tiers.'),
5:('Salida en alto y arroyo al principio de la calle. Búnkeres a los dos lados y un piano a la entrada del green.','High tee, with the stream at the start of the fairway. Bunkers on both sides and a slope at the front of the green.'),
6:('El más difícil. Gira a la izquierda y baja hasta el arroyo, que corta la calle. El green está arriba y no se ve.','The hardest. It turns left and drops to the stream, which cuts the fairway. The green is up the hill, out of sight.'),
7:('El par 5 más largo: gira a la derecha y baja hasta un green de tres plataformas. Ojo al búnker de la derecha.','The longest par 5: it bends right and runs down to a three-tier green. Mind the bunker on the right.'),
8:('Corto y cuesta arriba. El green no se ve desde la calle y tiene un piano que sube.','Short and uphill. You cannot see the green from the fairway, and it slopes up to a second tier.'),
9:('Par 3 por encima de una vaguada, junto a la casa club. Un piano parte el green a lo largo.','Par 3 over a dip, next to the clubhouse. A ridge splits the green lengthways.'),
10:('La calle baja junto al fuera de límites de la derecha. Al fondo, un green muy movido.','The fairway runs down alongside out of bounds on the right to a very bumpy green.'),
11:('El par 3 más largo, por encima de una vaguada, a un green de tres plataformas.','The longest par 3, over a dip, to a three-tier green.'),
12:('Dos encinas asoman a la calle por la derecha: busca la izquierda. El green tiene búnkeres por todas partes.','Two holm oaks lean into the right side of the fairway, so favour the left. Bunkers all around the green.'),
13:('Gemelo del 1: salida en alto y calle en bajada que gira a la derecha. El green cae en escalones hacia atrás.','Twin of the 1st: a high tee and a downhill fairway that turns right. The green steps down towards the back.'),
14:('Par 5 llano que gira a la izquierda entre búnkeres. El green tiene un escalón que sube y otro que baja.','Flat par 5 that turns left between bunkers. The green steps up and then down again.'),
15:('Corto y cuesta arriba, con fuera de límites por toda la izquierda. Green con un piano en el lado izquierdo.','Short and uphill, with out of bounds all down the left. The green has a slope on its left side.'),
16:('Fuera de límites por la izquierda: mejor por la derecha. El green es una bañera y todo cae al centro.','Out of bounds on the left, so keep right. The green is a bathtub: everything feeds to the middle.'),
17:('El green más pequeño del campo, entre tres búnkeres. Fuera de límites por la izquierda.','The smallest green on the course, among three bunkers. Out of bounds on the left.'),
18:('Cuesta arriba hasta un green en alto de tres plataformas. Tres búnkeres esperan a la izquierda del drive.','Uphill to a raised, three-tier green. Three bunkers wait left of your drive.')}
T_={3:8.5,4:12,5:13.5};out={}
import re,base64
TD=eval(re.search(r'TDIM=(\{0:.*?\]\]\]\});',open('../../index.html',encoding='utf-8').read()).group(1));ARB={}
def libre(t,a,b,m=1.8):
    # ¿la recta de a a b [x, avance, altura sobre el suelo] pasa sin tocar copas?
    if t not in ARB:
        A=np.frombuffer(base64.b64decode(json.load(open(f'cc{t}.json'))['tr']),'<i2').reshape(-1,3).astype(int);w=A[:,2]&0xffff;L=[]
        for (x,f,_),v in zip(A,w):
            s=(v&255)/10*1.08;X,F=x/10+OX,f/10+OF
            for e in TD[(v>>8)&15][2]:L.append((X,F,alt(X,F)+e[0]*s*1.04,e[1]*s,e[2]*s*1.1))
            tk=TD[(v>>8)&15];L.append((X,F,alt(X,F)+tk[1]*s*.5,tk[0]*s,tk[1]*s*.75))
        ARB[t]=np.array(L)
    T=ARB[t];za,zb=alt(*a[:2])+a[2],alt(*b[:2])+b[2];n=int(np.hypot(a[0]-b[0],a[1]-b[1]))+1
    for k in np.linspace(0,1,n+1):
        x,f,z=a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,za+(zb-za)*k
        if (((x-T[:,0])/(T[:,3]+m))**2+((f-T[:,1])/(T[:,3]+m))**2+((z-T[:,2])/(T[:,4]+m))**2<1).any():return False
        if z<alt(x,f)+2:return False
    return True
for t,ns in MINES.items():
    Q=dict(np.load(f'q{t}.npz'));M=json.load(open(f'meta{t}.json'));x0,x1,f0,f1=TILES[t];OX,OF=M['O']
    alt=lambda x,f:float(Q['h'][int(np.clip(f-f0,0,Q['h'].shape[0]-1)),int(np.clip(x-x0,0,Q['h'].shape[1]-1))])
    at=lambda k,x,f:float(Q[k][int(np.clip(f-f0,0,Q[k].shape[0]-1)),int(np.clip(x-x0,0,Q[k].shape[1]-1))])
    for n in ns:
        tees=[np.array(q) for q in M['TEEP'][str(n)]];g=np.array(M['GCEN'][str(n)]);p=HL[n].copy();p[-1]=g;p[0]=tees[3]
        L=sum(np.hypot(*(p[i+1]-p[i])) for i in range(len(p)-1));CL=[]
        if PAR[n]>3:
            fw=[(s,(a+b)/2) for s,a,b in FW[n] if s];ex=np.hypot(*(tees[3]-HL[n][0]));s=40.0
            while s<L-35:   # centro de la calle calcada; antes de que empiece, la recta desde el tee
                sw=s-ex;s0,o0=fw[0]
                q=W(n,np.interp(sw,[a for a,_ in fw],[b for _,b in fw]),sw) if sw>=s0 else tees[3]+(W(n,o0,s0)-tees[3])*s/np.hypot(*(W(n,o0,s0)-tees[3]))
                CL.append(q);s+=20
        else:CL=[g]
        back,red=tees[3],tees[0];first=CL[0];u0=(first-back)/np.hypot(*(first-back))
        pts=[(*(back-u0*20),9.5),(*red,8.5)] if np.hypot(*(red-back))>12 else [(*(back-u0*18),9),(*(back+u0*22),8.5)]
        if PAR[n]>3:
            last=red
            for c in CL:
                if np.hypot(*(c-last))>52 and np.hypot(*(c-g))>38 and (c-red)@u0>20:pts.append((*c,13.5));last=c
        else:pts.append((*((red+g)/2),11))
        # la cámara no atraviesa copas: si la hay en el arranque o al llegar al green, prueba otra distancia, altura o lado
        n0=np.array([u0[1],-u0[0]]);z0=pts[0];z1=pts[1]
        for db,hh,sd in sorted(((db,hh,sd) for db in(20,16,24,12,28,8) for hh in(9.5,12,7.5,14.5) for sd in(0,4,-4,8,-8,12,-12)),key=lambda c:abs(c[0]-20)*.5+abs(c[1]-9.5)*1.2+abs(c[2])*.8):
            q=(*(back-u0*db+n0*sd),hh)
            if libre(t,q,z1):z0=q;break
        else:   # sin sitio detrás de negras (hoyo 1, entre la casa club y los pinos): sale desde blancas o amarillas
            for tt,db,hh,df,h1 in ((tt,db,hh,df,h1) for tt in(tees[2],tees[1]) for h1 in(10,13,17) for df in(45,60,35) for db in(12,8,16,5) for hh in(7.5,6,9.5,12)):
                q=(*(tt-u0*db),hh);q1=(*(tt+u0*df),h1)
                if libre(t,q,q1):z0=q;pts[1]=q1;print('  arranque alternativo',n,db,hh,df,h1);break
            else:print('  arranque sin sitio',n)
        pts[0]=z0
        la=np.array(pts[-1][:2]);u1=(g-la)/np.hypot(*(g-la));n1=np.array([u1[1],-u1[0]]);a1=(*(g-u1*20),8);b1=(*(g+u1*22+n1*6),6.5)
        for db,hh,sd in sorted(((db,hh,sd) for db in(22,18,14,10,26) for hh in(6.5,8,9.5) for sd in(6,-6,2,-2,10,-10)),key=lambda c:abs(c[0]-22)*.5+abs(c[1]-6.5)*1.2+abs(c[2]-6)*.4):
            q=(*(g+u1*db+n1*sd),hh)
            if libre(t,a1,q):b1=q;break
        else:print('  final sin sitio',n)
        pts+=[a1,b1]
        r=lambda q:[round(float(q[0]-OX),1),round(float(q[1]-OF),1),*[round(float(z),1) for z in q[2:]]]
        out[300+n]=dict(tile='K'+t,par=PAR[n],hcp=HCP[n],txt=TXT[n][0],card=M['CARDM'][str(n)],tees=[r(q) for q in tees],gc=r(g),T=T_[PAR[n]],CL=[r(q) for q in CL],fly=[r(q) for q in pts])
        print(n,t,'card',out[300+n]['card'],'CL',len(CL),'en calle',sum(at('fairway',*q)>0 for q in CL),'fly',len(pts),'tee',[round(at('tee',*q),1) for q in tees],'fuera?',[round(at('inb',*q),1) for q in tees])
json.dump(out,open('../../hoyosK.json','w'),ensure_ascii=False,separators=(',',':'));json.dump({a:b for a,b in TXT.values()},open('en_cc.json','w'),ensure_ascii=False)
