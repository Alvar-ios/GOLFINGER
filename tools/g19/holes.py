# línea de juego y vuelo de presentación de los hoyos 1 a 9, en coordenadas de cada bloque
import numpy as np,json,cv2
from seg import TILES
O=dict(D=(560,540),E=(890,850));Q={t:np.load(f'q{t}.npz') for t in 'DE'}
def at(t,k,x,f):x0,_,f0,_=TILES[t];return float(Q[t][k][int(np.clip(f-f0,0,Q[t][k].shape[0]-1)),int(np.clip(x-x0,0,Q[t][k].shape[1]-1))])
H={1:('D',5,4,[390,476,490,528],[(545,351),(494,285),(487.5,276.5),(463,248)],(765.4,670.9),13.5,(650,520),'Largo y recto, con el lago a la izquierda de la salida. Tres búnkeres guardan un green algo elevado.'),
2:('E',4,10,[265,298,305,305],[(845.5,771),(835,738),(834,733.5),(833,730)],(998.7,952.1),11.5,(880,870),'Gira a la derecha. Todo el lado derecho es fuera de límites y un búnker profundo guarda el green.'),
3:('E',3,18,[123,145,159,172],[(877.5,951.5),(894.5,967.5),(910,974),(918,981)],(790.3,865.9),8.5,None,'Salida en alto y un gran búnker delante de media entrada al green.'),
4:('D',4,6,[295,336,363,419],[(706,686),(729,721.5),(748.5,745),(778,789)],(528.3,452.2),12,(650,620),'Búnkeres a los dos lados de la caída del drive y otro a la izquierda del green.'),
5:('D',5,2,[391,432,448,468],[(494.5,486),(474.3,446.2),(464.5,433),(456.5,415.5)],(704.6,813.5),13,(600,640),'Cuesta arriba. El drive va entre dos grandes búnkeres y otros dos cierran el green por la izquierda.'),
6:('D',4,12,[274,306,319,355],[(545.5,775),(573.5,795.5),(582,804),(611,826)],(371.6,563.6),11.5,(440,680),'Busca la izquierda: a la derecha hay búnkeres y fuera de límites, y detrás del green también.'),
7:('D',4,14,[276,310,326,341],[(443,582),(418.5,556),(407.5,545),(398,534)],(626.7,783.0),11.5,(540,700),'Corto, pero con un green pequeño y un búnker a cada lado.'),
8:('D',4,8,[306,340,358,404],[(559.5,652),(580.5,677),(594,692),(620.5,728)],(401.4,391.2),12,(450,500),'Drive cuesta abajo con un gran búnker a la izquierda de la calle. El green está bien guardado.'),
9:('D',3,16,[115,136,154,168],[(468.5,380),(482,394),(496.5,404.5),(491.5,424)],(415.2,276.8),8.5,None,'El más corto del campo, con la salida en alto y el lago a la izquierda del green.')}
out={}
for n,(t,par,hcp,card,tees,gc,T,seed,txt) in H.items():
    x0,x1,f0,f1=TILES[t];ox,of=O[t];CL=[]
    if seed:
        m=((Q[t]['fairway']>0)&(Q[t]['green']<-6)).astype('uint8');_,l=cv2.connectedComponents(m);k=l[int(seed[1]-f0),int(seed[0]-x0)];M=l==k;ys,xs=np.nonzero(M)
        if n==2:CL=[(873,858),(878,876),(885,892),(894,907),(907,918),(923,925),(940,929),(957,933),(972,939)]
        else:
            # centro de la calle: cortes perpendiculares a la línea del hoyo
            d=np.array(gc)-np.array(tees[0]);d/=np.hypot(*d);u=(xs+x0+.5)*d[0]+(ys+f0+.5)*d[1];v=-(xs+x0+.5)*d[1]+(ys+f0+.5)*d[0]
            for a in np.arange(u.min()+9,u.max()-4,20):w=np.abs(u-a)<2;c=v[w].mean();CL.append((a*d[0]-c*d[1],a*d[1]+c*d[0]))
    else:CL=[gc]
    for c,tt in zip(card,tees):
        L=[tt,*[c_ for c_ in CL],gc] if n==2 else [tt,gc];L=[L[0]]+[q for q in L[1:]];dd=sum(np.hypot(L[i+1][0]-L[i][0],L[i+1][1]-L[i][1]) for i in range(len(L)-1));s_=Q[t]['tee'];print(n,c,round(dd),'tee' if at(t,'tee',*tt)>.6 else '¡fuera del tee! %.1f'%at(t,'tee',*tt),end=' | ')
    print()
    back,red=np.array(tees[3],float),np.array(tees[0],float);first=np.array(CL[0],float);g=np.array(gc);u0=(first-back)/np.hypot(*(first-back))
    pts=[(*(back-u0*20),9.5),(*red,8.5)] if np.hypot(*(red-back))>12 else [(*(back-u0*18),9),(*(back+u0*22),8.5)]
    path=[red]+[np.array(c) for c in CL]
    if seed:
        acc=0;last=red
        for i,c in enumerate(CL):
            c=np.array(c)
            if np.hypot(*(c-last))>52 and np.hypot(*(c-g))>38:pts.append((*c,13.5));last=c
    else:m_=(red+g)/2;pts.append((*m_,11));
    la=np.array(pts[-1][:2]);u1=(g-la)/np.hypot(*(g-la));pts+= [(*(g-u1*20),8),(*(g+u1*22+np.array([u1[1],-u1[0]])*6),6.5)]
    if t=='D' and n==9:pass
    r=lambda q:[round(float(q[0]-ox),1),round(float(q[1]-of),1),*[round(float(z),1) for z in q[2:]]]
    out[n]=dict(tile=t,par=par,hcp=hcp,txt=txt,card=card,tees=[r(q) for q in tees],gc=r(gc),T=T,CL=[r(q) for q in CL],fly=[r(q) for q in pts])
    print('  cota tee',round(at(t,'h',*tees[3]),1),'green',round(at(t,'h',*gc),1),'CL',len(CL),'fly',len(pts))
json.dump(out,open('../../hoyos19.json','w'),ensure_ascii=False,separators=(',',':'))
