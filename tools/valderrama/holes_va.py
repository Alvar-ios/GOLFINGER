import json,numpy as np
from get_va import TILES,MINE as MINES
from shapely.geometry import Polygon,Point
FE=json.load(open('feat2.json'))
CP=Polygon([f['pts'] for f in FE if f['kind']=='course' and 'Valderrama' in f['tags'].get('name','')][0]).buffer(12)
HL={int(f['tags']['ref']):np.array(f['pts'],float) for f in FE if f['kind']=='hole' and f['tags'].get('ref','').isdigit() and CP.contains(Point(f['pts'][0])) and CP.contains(Point(f['pts'][-1]))}
NAME=dict(zip(range(1,19),['Sol y Sombra','El Árbol','El Túnel','La Cascada','Los Altos','El Vallejo','El Mirador','El Búnker','El Muro','El Lago','Un Sueño','Las Camelias','Sin Búnker','La Piedra','El Puerto','Muy Difícil','Los Gabiones','Casa Club']))
PAR=dict(zip(range(1,19),[4,4,3,5,4,3,4,4,4,4,5,3,4,4,3,4,5,4]));HCP=dict(zip(range(1,19),[11,7,17,3,13,15,1,9,5,18,8,2,16,12,14,6,10,4]))
TXT={1:'Calle estrecha entre alcornoques que tapan el green si te vas a la derecha. Green en alto.',
2:'El alcornoque del centro de la calle le da nombre. Gira a la derecha hacia un green pequeño y elevado.',
3:'Par 3 desde una salida en alto, entre olivos, con un búnker profundo a la izquierda del green.',
4:'El hoyo más famoso: un green de dos plataformas, con una cascada y un estanque pegados a la derecha.',
5:'Gira a la izquierda. El green está en alto y rodeado de búnkeres.',
6:'El par 3 más corto, entre acebuches. Siete búnkeres rodean un green que cae hacia ti.',
7:'El más difícil del campo. La calle lleva la bola a la derecha, hacia los búnkeres y los alcornoques.',
8:'Corto y muy estrecho. Un gran búnker en herradura protege toda la entrada del green.',
9:'La calle cae de izquierda a derecha entre alcornoques, hasta un green algo elevado.',
10:'Bordea el lago por la derecha y sube a un green en alto: si te quedas corto, la bola vuelve.',
11:'Par 5 cuesta arriba y abierto al viento, con búnkeres a la derecha y una entrada estrecha al green.',
12:'Par 3 largo a un green pequeño y elevado, rodeado de camelias y de laderas que echan la bola fuera.',
13:'El único sin búnkeres: no los necesita. Los alcornoques de la derecha tapan el green.',
14:'Sube hasta un green en alto, pequeño y muy protegido por los búnkeres.',
15:'Par 3 largo por encima de la vaguada. El green es más alto por delante que por detrás.',
16:'La calle cae a la derecha y los alcornoques cierran la izquierda. Su nombre lo dice todo.',
17:'Par 5 con un estanque pegado al green: lo que se queda corto, rueda hasta el agua.',
18:'Vuelta a la casa club, girando a la izquierda por un pasillo de alcornoques.'}
T_={3:8.5,4:12,5:13.5}
out={}
for t,ns in MINES.items():
    Q=dict(np.load(f'q{t}.npz'));M=json.load(open(f'meta{t}.json'));x0,x1,f0,f1=TILES[t];OX,OF=M['O']
    at=lambda k,x,f:float(Q[k][int(np.clip(f-f0,0,Q[k].shape[0]-1)),int(np.clip(x-x0,0,Q[k].shape[1]-1))])
    for n in ns:
        tees=[np.array(q) for q in M['TEEP'][str(n)]];g=np.array(M['GCEN'][str(n)]);p=HL[n].copy();p[-1]=g;p[0]=tees[3]
        L=sum(np.hypot(*(p[i+1]-p[i])) for i in range(len(p)-1));CL=[]
        if PAR[n]>3:
            s=40.0
            while s<L-35:
                acc=0
                for i in range(len(p)-1):
                    l=np.hypot(*(p[i+1]-p[i]))
                    if s<=acc+l:q=p[i]+(p[i+1]-p[i])*(s-acc)/l;d=(p[i+1]-p[i])/l;break
                    acc+=l
                nr=np.array([d[1],-d[0]]);o=[k for k in np.arange(-40,41,1.0) if at('fairway',*(q+nr*k))>0]
                if o:
                    # tramo de calle que toca la línea (o el más cercano)
                    o=np.array(o);seg=np.split(o,np.where(np.diff(o)>1.5)[0]+1);sg=min(seg,key=lambda z:min(abs(z)))
                    q=q+nr*(sg.mean())
                CL.append(q);s+=20
        else:CL=[g]
        back,red=tees[3],tees[0];first=CL[0];u0=(first-back)/np.hypot(*(first-back))
        pts=[(*(back-u0*20),9.5),(*red,8.5)] if np.hypot(*(red-back))>12 else [(*(back-u0*18),9),(*(back+u0*22),8.5)]
        if PAR[n]>3:
            last=red
            for c in CL:
                if np.hypot(*(c-last))>52 and np.hypot(*(c-g))>38:pts.append((*c,13.5));last=c
        else:m_=(red+g)/2;pts.append((*m_,11))
        la=np.array(pts[-1][:2]);u1=(g-la)/np.hypot(*(g-la));pts+=[(*(g-u1*20),8),(*(g+u1*22+np.array([u1[1],-u1[0]])*6),6.5)]
        r=lambda q:[round(float(q[0]-OX),1),round(float(q[1]-OF),1),*[round(float(z),1) for z in q[2:]]]
        out[200+n]=dict(tile='V'+t,par=PAR[n],hcp=HCP[n],name=NAME[n],txt=TXT[n],card=M['CARDM'][str(n)],tees=[r(q) for q in tees],gc=r(g),T=T_[PAR[n]],CL=[r(q) for q in CL],fly=[r(q) for q in pts])
        print(n,t,'card',out[200+n]['card'],'CL',len(CL),'fly',len(pts),'tee in tee-sdf',[round(at('tee',*q),1) for q in tees])
json.dump(out,open('../../hoyosV.json','w'),ensure_ascii=False,separators=(',',':'))
