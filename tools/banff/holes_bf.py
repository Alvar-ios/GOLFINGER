# hoyos 601-618: salidas, línea de juego, vuelo de presentación y textos (español e inglés)
import json,re,base64,numpy as np
from cfg import *
from dat import *
TXT={1:('Amanece en las Rocosas. Calle recta y ancha para entrar en calor, con el monte Rundle encima.','Sunrise in the Rockies. A straight, wide fairway to warm up, with Mount Rundle towering above.'),
2:('Par 3 con la montaña justo detrás del green. Es grande y cae hacia ti.','A par 3 with the mountain right behind the green. It is big and tilts towards you.'),
3:('Par 5 cuesta abajo que gira a la derecha entre abetos y acaba contra la pared de roca.','A downhill par 5 that bends right through the firs and ends against the rock wall.'),
4:('El Caldero del Diablo. Todo vuelo sobre un lago glaciar, a un green que recoge la bola hacia el centro.','The Devil\'s Cauldron. All carry over a glacial lake, to a green that gathers the ball towards the middle.'),
5:('Drive entre dos búnkeres grandes. Después gira a la izquierda, de espaldas a la montaña.','Drive between two big bunkers. Then it turns left, away from the mountain.'),
6:('Corto, pero con el green más pequeño del campo, y en alto: si te quedas corto, vuelve rodando.','Short, but with the smallest green on the course, and it is raised: come up short and it rolls back.'),
7:('El más largo, a lo largo del bosque. Green enorme, que cae un poco hacia atrás.','The longest one, running along the forest. A huge green that leans slightly away.'),
8:('Par 3 corto junto al río Bow, con agua delante a la derecha y el green abombado.','A short par 3 by the Bow River, with water front right and a crowned green.'),
9:('Par 5 pegado al río. Calle ancha y un green que cae mucho de izquierda a derecha.','A par 5 along the river. Wide fairway, and a green that falls hard from left to right.'),
10:('Par 3 largo, con un brazo del río delante. El green tiene una joroba en medio.','A long par 3 with an arm of the river in front. The green has a hump in the middle.'),
11:('Recto y con el río a la derecha. Cuidado con los búnkeres de detrás del green.','Straight, with the river on the right. Watch out for the bunkers behind the green.'),
12:('El Gran Arco: el hoyo sigue la curva del río, con una fila de búnkeres a la izquierda.','The Big Bow: the hole follows the bend of the river, with a row of bunkers on the left.'),
13:('El par 3 más largo. La entrada del green está abierta; detrás sube a una meseta.','The longest par 3. The front of the green is open; it climbs to a plateau at the back.'),
14:('Junto al río y hacia el hotel, que se enciende al caer el sol. No dejes que se vaya a la derecha.','Along the river towards the hotel, which lights up as the sun goes down. Don\'t let it drift right.'),
15:('Desde lo alto, al pie del hotel castillo, por encima del río Spray. La mejor vista del campo.','From high up, beside the castle hotel, over the Spray River. The best view on the course.'),
16:('Gira menos de lo que parece. Sale bien por encima del borde derecho de los búnkeres.','It bends less than it seems. Going over the right edge of the bunkers works well.'),
17:('Corto y con opción de birdie. Mejor por la derecha: a la izquierda del green hay arena.','Short, and a birdie chance. Favour the right: there is sand on the left of the green.'),
18:('El último, ya de noche y con aurora. Par 5 que se estrecha hasta un green en alto.','The last one, at night under the aurora. A par 5 that narrows to a raised green.')}
T_={3:9.5,4:12.5,5:14.5};out={}
TD=eval(re.search(r'TDIM=(\{0:.*?\]\});',open('/home/claude/golfinger/index.html',encoding='utf-8').read()).group(1));TD[19]=[.09,.6,[[1.7,.80,1.25,.9],[3.6,.58,1.2,.9],[5.4,.32,1.0,.9]]];TD[20]=[.08,2.6,[[3.6,.62,1.1,.85],[5.2,.42,1.0,.85]]];ARB={}
def libre(t,a,b,m=1.8):
    if t not in ARB:
        A=np.frombuffer(base64.b64decode(json.load(open(f'bf{t}.json'))['tr']),'<i2').reshape(-1,3).astype(int);w=A[:,2]&0xffff;L=[]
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
        out[600+n]=dict(tile='N'+t,par=PAR[n],hcp=HCP[n],txt=TXT[n][0],card=M['CARDM'][str(n)],tees=[r(q) for q in tees],gc=r(g),T=T_[PAR[n]],CL=[r(q) for q in CL],fly=[r(q) for q in pts])
        print(n,t,'card',out[600+n]['card'],'CL',len(CL),'en calle',sum(at('fairway',*q)>0 for q in CL),'fly',len(pts),'tee',[round(at('tee',*q),1) for q in tees],'inb',[round(at('inb',*q),1) for q in tees],'desnivel tee-green',round(alt(*g)-alt(*tees[2]),1))
json.dump(out,open('hoyosN.json','w'),ensure_ascii=False,separators=(',',':'));json.dump({a:b for a,b in TXT.values()},open('en_bf.json','w'),ensure_ascii=False)
