import json,numpy as np,collections
from clas import S,eq
H=collections.defaultdict(list)
for s in S:H[(s['p'],s['r'],s['h'])].append(s)
rows=[]
for k,v in H.items():
    v.sort(key=lambda s:s['i'])
    if not v[-1]['in'] or len(v)!=v[0]['n']:continue
    pen=np.array([1 if s['out'] else 0 for s in v]);left=[len(v)-i+pen[i:].sum() for i in range(len(v))]
    for i,s in enumerate(v):
        c=s['pin'];d=np.hypot(s['st'][0]-c[0],s['st'][1]-c[1]);s['d']=float(d);s['left']=float(left[i]);s['m']='real' if s['a']=='real' else 'mid';s['d2']=float(np.hypot(s['en'][0]-c[0],s['en'][1]-c[1])) if not s['in'] else 0.;s['nx']=v[i+1] if i+1<len(v) else None;rows.append(s)
# golpes esperados según distancia y sitio
KN=np.array([.5,1,1.5,2.5,4,6,9,13,18,30,45,65,90,120,150,190,240,310,420,560])
L={'green':'g','fringe':'f','fairway':'f','tee':'t','semi':'s','rough':'r','sand':'b','ice':'f','path':'f','stone':'r'}
E={}
for m in('mid','real'):
    for l in 'gftsrb':
        q=[(s['d'],s['left']) for s in rows if s['m']==m and L.get(s['k'],'f')==l]
        if len(q)<30:continue
        q=np.array(q);x=np.log(np.maximum(q[:,0],.4));kn=np.log(KN);A=np.zeros((len(x),len(kn)));i=np.clip(np.searchsorted(kn,x)-1,0,len(kn)-2);t=(x-kn[i])/(kn[i+1]-kn[i]);A[np.arange(len(x)),i]=1-t;A[np.arange(len(x)),i+1]=t
        D2=np.diff(np.eye(len(kn)),2,axis=0)*np.sqrt(25);y=np.minimum(q[:,1],9);w=np.linalg.lstsq(np.vstack([A,D2]),np.concatenate([y,np.zeros(len(D2))]),rcond=None)[0];E[m+l]=w.tolist()
def ex(m,k,d):l=L.get(k,'f');w=E.get(m+l) or E[m+'f'];return float(np.interp(np.log(max(d,.4)),np.log(KN),w))
if __name__=='__main__':
    print(len(rows));
    for m in('mid','real'):
        print(m,'dist  green calle semi rough bunker')
        for d in(1,2,4,8,15,30,60,100,140,200,300,400):print(d,[round(ex(m,k,d),2) for k in('green','fairway','semi','rough','sand','tee')])
    P=collections.defaultdict(list)
    for s in rows:
        s['sg']=ex(s['m'],s['k'],s['d'])-1-(1 if s['out'] else 0)-(0 if s['in'] else ex(s['m'],s['nx']['k'] if s['nx'] else 'green',s['nx']['d'] if s['nx'] else 1));P[(s['p'],s['m'])].append(s['sg'])
    niv={k:float(np.mean(v)) for k,v in P.items() if len(v)>=60};json.dump({k[0]+k[1]:v for k,v in niv.items()},open('niv.json','w'))
    print('jugadores con muestra',len(niv))
    def fam(c):return 'dr' if c==0 else 'ir' if 3<=c<=6 else 'we' if c in(7,8) else None
    for m in('mid','real'):
        us=collections.Counter();sg=collections.defaultdict(list)
        for s in rows:
            if s['m']!=m:continue
            e=eq.get((s['p'],s['r']),{});f=fam(s['c'])
            if f=='dr' and s['k']=='tee':g=e.get('dr')
            elif f=='ir':
                q=e.get('_ir');g=None if q is None else (lambda z:'pd' if z>.3 else 'blade' if z<-2.6 else 'cav')(q[0]-6*(q[1]-.95))
            elif f=='we':q=e.get('_we');g=None if q is None else 'rust' if q>1.035 else 'chrome'
            else:continue
            if g:sg[(f,g)].append((s['sg'],niv.get((s['p'],m),0),s['p'],s['r'],s['d'],s['d2'],s['nx']['k'] if s['nx'] else 'in'))
        for k,v in sorted(sg.items()):
            a=np.array([(q[0],q[1]) for q in v]);print(m,k,'golpes',len(v),'rondas',len({q[3] for q in v}),'jug',len({q[2] for q in v}),'SG/golpe',round(a[:,0].mean(),3),'nivel del jugador',round(a[:,1].mean(),3),'dif',round((a[:,0]-a[:,1]).mean(),3))
json.dump(E,open('E.json','w'))
