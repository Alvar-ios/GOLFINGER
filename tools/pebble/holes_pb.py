# hoyos 401-418: salidas, línea de juego, vuelo de presentación y textos (español e inglés)
import json,re,base64,numpy as np
from cfg import *
from pbdata import *
TXT={1:('Empieza tranquilo, tierra adentro. La calle gira a la derecha y el green, pequeño, está inclinado hacia ti.','A gentle inland start. The fairway bends right to a small green that tilts towards you.'),
2:('Par 5 corto y ancho. Antes del green, un búnker enorme cruza todo el hoyo.','A short, wide par 5. A huge bunker cuts right across the hole just before the green.'),
3:('Gira a la izquierda por encima de una vaguada con árboles. Al fondo ya se ve el mar.','It turns left over a wooded gully. Your first glimpse of the sea is at the end.'),
4:('Corto, pegado al acantilado por la derecha. Uno de los greens más pequeños del campo.','Short, with the cliff all down the right. One of the smallest greens on the course.'),
5:('Par 3 colgado sobre la playa. Todo lo que se vaya a la derecha acaba abajo.','A par 3 perched above the beach. Anything right ends up down there.'),
6:('Par 5 con el mar a la derecha. El segundo golpe sube un muro de hierba hasta lo alto del cabo.','Par 5 with the sea on the right. The second shot climbs a wall of grass to the top of the headland.'),
7:('El más corto y el más famoso: 97 metros cuesta abajo, a un green rodeado de arena y olas.','The shortest and the most famous: about 100 yards downhill to a green ringed by sand and surf.'),
8:('El drive, a ciegas y con cuidado: la calle acaba en un acantilado. El segundo lo cruza por encima del mar.','A blind drive, and careful: the fairway ends at a cliff. The second shot carries over the sea.'),
9:('Cuesta abajo y con la playa de Carmel a la derecha. Todo cae hacia el mar.','Downhill with Carmel Beach on the right. Everything leans towards the sea.'),
10:('El último junto al acantilado. La calle cae hacia la playa y el green está en el borde.','The last of the cliff holes. The fairway falls towards the beach and the green sits on the edge.'),
11:('Vuelta tierra adentro, cuesta arriba. Green estrecho y muy inclinado de atrás hacia delante.','Back inland and uphill. A narrow green that slopes hard from back to front.'),
12:('Par 3 a un green ancho pero con poco fondo, con un búnker grande delante.','A par 3 to a wide but shallow green, with a big bunker in front.'),
13:('Sube recto. A la izquierda, un búnker larguísimo; el green cae mucho hacia la izquierda.','Straight uphill. There is a very long bunker on the left, and the green falls sharply left.'),
14:('El par 5 más difícil. Gira a la derecha y sube hasta un green con escalón y un búnker muy hondo.','The hardest par 5. It bends right and climbs to a stepped green behind a very deep bunker.'),
15:('Drive por encima de la vaguada y calle entre pinos. Búnkeres a la izquierda.','Drive over the gully to a fairway among the pines. Bunkers wait on the left.'),
16:('Drive cuesta abajo con un búnker en medio de la calle. El green está hundido entre árboles.','A downhill drive with a bunker in the middle of the fairway. The green sits low among the trees.'),
17:('Par 3 hacia el mar. El green tiene forma de reloj de arena, con una loma en medio.','A par 3 towards the sea. The green is shaped like an hourglass, with a ridge in the middle.'),
18:('Par 5 con el océano por toda la izquierda, de la salida al green. Dos árboles vigilan la calle.','Par 5 with the ocean all down the left, from tee to green. Two trees guard the fairway.')}
T_={3:9.5,4:12.5,5:14.5};out={}
TD=eval(re.search(r'TDIM=(\{0:.*?\]\]\]\});',open('/home/claude/golfinger/index.html',encoding='utf-8').read()).group(1));TD[16]=[.12,.9,[[1.75,1.0,.5,1.1]]];ARB={}
def libre(t,a,b,m=1.8):
    if t not in ARB:
        A=np.frombuffer(base64.b64decode(json.load(open(f'pb{t}.json'))['tr']),'<i2').reshape(-1,3).astype(int);w=A[:,2]&0xffff;L=[]
        for (x,f,_),v in zip(A,w):
            s=(v&255)/10*1.08;X,F=x/10+OX,f/10+OF;k=(v>>8&15)|((v>>13&1)<<4);cl=[1.04,.75,1.3,1.62][v>>14]
            for e in TD[k][2]:L.append((X,F,alt(X,F)+e[0]*s*cl,e[1]*s,e[2]*s*cl))
            L.append((X,F,alt(X,F)+TD[k][1]*s*.5*cl,TD[k][0]*s,TD[k][1]*s*.75*cl))
        ARB[t]=np.array(L)
    T=ARB[t];za,zb=alt(*a[:2])+a[2],alt(*b[:2])+b[2];n=int(np.hypot(a[0]-b[0],a[1]-b[1]))+1
    for k in np.linspace(0,1,n+1):
        x,f,z=a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,za+(zb-za)*k
        if (((x-T[:,0])/(T[:,3]+m))**2+((f-T[:,1])/(T[:,3]+m))**2+((z-T[:,2])/(T[:,4]+m))**2<1).any():return False
        if z<alt(x,f)+2:return False
    return True
for t,ns in MINE.items():
    Q=dict(np.load(f'q{t}.npz'));M=json.load(open(f'meta{t}.json'));x0,x1,f0,f1=TILES[t];OX,OF=M['O']
    alt=lambda x,f:float(Q['h'][int(np.clip(f-f0,0,Q['h'].shape[0]-1)),int(np.clip(x-x0,0,Q['h'].shape[1]-1))])
    at=lambda k,x,f:float(Q[k][int(np.clip(f-f0,0,Q[k].shape[0]-1)),int(np.clip(x-x0,0,Q[k].shape[1]-1))])
    for n in ns:
        tees=[np.array(q) for q in M['TEEP'][str(n)]];g=GC[n];p=HOLE[n].copy();p[-1]=g;p[0]=tees[3];L=Lp(p);CL=[]
        if PAR[n]>3:
            # puntos cada 20 m sobre la línea del hoyo, llevados al centro de la calle a lo ancho
            d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];s=40.0
            while s<L-35:
                q=np.array([np.interp(s,d,p[:,0]),np.interp(s,d,p[:,1])]);k=min(len(p)-2,int(np.searchsorted(d,s)-1));u=(p[k+1]-p[k])/np.hypot(*(p[k+1]-p[k]));v=np.array([u[1],-u[0]])
                c=[w for w in np.arange(-34,34.1,1) if at('fairway',*(q+v*w))>.5]
                if c:   # el tramo de calle más cercano a la línea
                    gr=[];
                    for w in c:
                        if gr and w-gr[-1][-1]<2.5:gr[-1].append(w)
                        else:gr.append([w])
                    r=min(gr,key=lambda r:abs(np.mean(r)));q=q+v*(np.mean(r))
                elif at('water',*q)>-3 or at('mar',*q)>-3:s+=20;continue
                CL.append(q);s+=20
            C=np.array(CL);C[1:-1]=(C[:-2]+2*C[1:-1]+C[2:])/4;CL=list(C)
        else:CL=[g]
        back,red=tees[3],tees[0];far=next((c for c in CL if np.hypot(*(c-back))>70),CL[-1]);u0=(far-back)/np.hypot(*(far-back))
        pts=[(*(back-u0*20),9.5),(*(back+u0*24),9)]
        if PAR[n]>3:
            last=pts[-1][:2]
            for c in CL:
                if np.hypot(*(c-last))>52 and np.hypot(*(c-g))>38 and (c-back)@u0>50:pts.append((*c,14));last=c
        else:pts.append((*((back+g)/2),12))
        n0=np.array([u0[1],-u0[0]]);z0=pts[0]
        for db,hh,sd in sorted(((db,hh,sd) for db in(20,16,24,12,28,8) for hh in(9.5,12,7.5,14.5) for sd in(0,4,-4,8,-8,12,-12)),key=lambda c:abs(c[0]-20)*.5+abs(c[1]-9.5)*1.2+abs(c[2])*.8):
            q=(*(back-u0*db+n0*sd),hh)
            if libre(t,q,pts[1]):z0=q;break
        else:print('  arranque sin sitio',n)
        pts[0]=z0;la=np.array(pts[-1][:2]);u1=(g-la)/np.hypot(*(g-la));n1=np.array([u1[1],-u1[0]]);a1=(*(g-u1*22),8.5);b1=(*(g+u1*22+n1*6),7)
        for db,hh,sd in sorted(((db,hh,sd) for db in(22,18,14,10,26) for hh in(6.5,8,9.5) for sd in(6,-6,2,-2,10,-10)),key=lambda c:abs(c[0]-22)*.5+abs(c[1]-6.5)*1.2+abs(c[2]-6)*.4):
            q=(*(g+u1*db+n1*sd),hh)
            if libre(t,a1,q):b1=q;break
        else:print('  final sin sitio',n)
        pts+=[a1,b1];r=lambda q:[round(float(q[0]-OX),1),round(float(q[1]-OF),1),*[round(float(z),1) for z in q[2:]]]
        out[400+n]=dict(tile='M'+t,par=PAR[n],hcp=HCP[n],txt=TXT[n][0],card=M['CARDM'][str(n)],tees=[r(q) for q in tees],gc=r(g),T=T_[PAR[n]],CL=[r(q) for q in CL],fly=[r(q) for q in pts])
        print(n,t,'card',out[400+n]['card'],'CL',len(CL),'en calle',sum(at('fairway',*q)>0 for q in CL),'fly',len(pts),'tee',[round(at('tee',*q),1) for q in tees],'inb',[round(at('inb',*q),1) for q in tees],'desnivel tee-green',round(alt(*g)-alt(*tees[2]),1))
json.dump(out,open('hoyosM.json','w'),ensure_ascii=False,separators=(',',':'));json.dump({a:b for a,b in TXT.values()},open('en_pb.json','w'),ensure_ascii=False)
