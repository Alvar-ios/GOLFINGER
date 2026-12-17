import json,numpy as np
from get2 import TILES
FE=json.load(open('feat2.json'))
HL={int(f['tags']['ref']):np.array(f['pts'],float) for f in FE if f['kind']=='hole' and f['tags'].get('ref','').isdigit()}
NAME={1:'Castañeda',2:'La Rivera',3:'Colchón',4:'Conchuga',5:'El Cuartel',6:'El Recodo',7:'El Sulimán',8:'El Barranco',9:'El Cubas',10:'El Pasiego',11:'La Pradera',12:'El Corto',13:'Las Brisas',14:'Miramar',15:'California',16:'El Lago',17:'Las Cuevas',18:'El Castro'}
PAR={1:4,2:3,3:4,4:4,5:4,6:4,7:3,8:4,9:5,10:3,11:5,12:3,13:4,14:4,15:3,16:5,17:4,18:4};HCP={1:15,2:9,3:5,4:1,5:13,6:3,7:11,8:7,9:17,10:16,11:8,12:18,13:2,14:12,15:6,16:14,17:4,18:10}
TXT={1:'Sale junto a la casa club y baja hasta el green. Búnkeres a la izquierda de la calle y del green.',
2:'Par 3 cuesta abajo. Búnkeres a la derecha del green y un estanque más allá.',
3:'Sube suave entre búnkeres a los dos lados de la caída del drive. El green se guarda por la derecha.',
4:'El más difícil: gira a la derecha y un búnker vigila la izquierda de la calle. Al green se entra con búnkeres a la derecha.',
5:'Corto y cuesta arriba, con búnkeres a la izquierda de la calle y a los dos lados del green.',
6:'Cuesta abajo y con un recodo a la derecha. Detrás de las casas de la derecha es fuera de límites.',
7:'Par 3 entre árboles, con el green rodeado de búnkeres.',
8:'Gira a la derecha sobre el barranco y sube a un green con búnkeres a los dos lados.',
9:'Par 5 largo y cuesta arriba junto a la ría de Cubas. Búnkeres a la derecha de la calle y alrededor del green.',
10:'Par 3 corto a un green colgado en la ladera, con búnkeres delante y a la derecha.',
11:'Par 5 largo y cuesta abajo. Búnkeres a los dos lados de la calle y alrededor del green.',
12:'El más fácil: par 3 corto a un green rodeado de búnkeres.',
13:'El más difícil de los segundos nueve: sube 14 metros hasta el green. Búnkeres a la derecha de la calle y delante del green.',
14:'Gira un poco a la izquierda hacia un green muy protegido, con búnkeres delante y a los lados.',
15:'Par 3 largo y cuesta abajo, a un green sin búnkeres.',
16:'Par 5 cuesta abajo que pasa junto al lago. Búnkeres a la derecha de la calle.',
17:'Baja 20 metros hasta el green. Búnkeres a la derecha de la calle y delante del green.',
18:'Vuelta a la casa club. Búnkeres a la izquierda de la calle y del green.'}
T_={3:8.5,4:12,5:13.5}
out={}
for t,ns in (('P',range(1,8)),('Q',(8,9)),('R',range(10,19))):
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
        out[100+n]=dict(tile=t,par=PAR[n],hcp=HCP[n],name=NAME[n],txt=TXT[n],card=M['CARDM'][str(n)],tees=[r(q) for q in tees],gc=r(g),T=T_[PAR[n]],CL=[r(q) for q in CL],fly=[r(q) for q in pts])
        print(n,t,'card',out[100+n]['card'],'CL',len(CL),'fly',len(pts),'tee in tee-sdf',[round(at('tee',*q),1) for q in tees])
json.dump(out,open('../../hoyosP.json','w'),ensure_ascii=False,separators=(',',':'))
