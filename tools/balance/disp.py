import json,numpy as np,collections
from clas import S,eq,V0
niv=json.load(open('niv.json'));out={}
gr={}
for m in('mid','real'):
    v=sorted([(x,k) for k,x in niv.items() if k.endswith(m)]);n=len(v);print(m,n,[round(a,3) for a,_ in v][::max(1,n//12)])
    for i,(x,k) in enumerate(v):gr[k]=m+('A' if i<n/2 else 'B')
json.dump(gr,open('gr.json','w'))
def tipo(q):z=q[0]-6*(q[1]-.95);return 'pd' if z>.3 else 'blade' if z<-2.6 else 'cav'
for g in('midA','midB','realA','realB'):
    for fam,var in(('dr','std'),('dr','low'),('dr','max'),('ir','cav'),('ir','pd')):
        T=[];V=[];Lt=[]
        for s in S:
            if 'f' not in s:continue
            m='real' if s['a']=='real' else 'mid'
            if gr.get(s['p']+m)!=g:continue
            e=eq.get((s['p'],s['r']),{})
            if fam=='dr':
                if s['c'] or s['k']!='tee' or e.get('dr')!=var:continue
                vm={'std':63.3,'low':67.9,'max':60.1}[var]
            else:
                if not 3<=s['c']<=6 or s['k'] not in('fairway','tee') or '_ir' not in e or tipo(e['_ir'])!=var:continue
                vm=V0[s['c']]*(1.016 if var=='pd' else 1)
            T.append(s['f'][4]);V.append(s['f'][0]/vm);Lt.append(s['f'][1])
        if len(T)<25:continue
        o=dict(n=len(T),tilt=np.percentile(T,[5,10,25,50,75,90,95]).round(1).tolist(),v=np.percentile(V,[5,10,25,50,75,90]).round(3).tolist(),la=np.percentile(Lt,[10,50,90]).round(1).tolist());out[f'{g}_{fam}_{var}']=o;print(g,fam,var,o)
json.dump(out,open('disp.json','w'))
