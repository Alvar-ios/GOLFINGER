# junta los tres trozos de OpenStreetMap en feat.json (metros del campo)
import xml.etree.ElementTree as ET,json,collections
from shapely.geometry import LineString
from shapely.ops import polygonize,unary_union
from cfg import *
N={};W={};RL={}
for f in 'oce':
    R=ET.parse(f+'.xml').getroot()
    for n in R.iter('node'):
        x,y=xy(float(n.get('lon')),float(n.get('lat')));N[n.get('id')]=(x,y,{t.get('k'):t.get('v') for t in n.iter('tag')})
    for w in R.iter('way'):W[w.get('id')]=([q.get('ref') for q in w.iter('nd')],{t.get('k'):t.get('v') for t in w.iter('tag')})
    for r in R.iter('relation'):RL[r.get('id')]=([(m.get('type'),m.get('ref'),m.get('role')) for m in r.iter('member')],{t.get('k'):t.get('v') for t in r.iter('tag')})
W={i:([N[a][:2] for a in p if a in N],t) for i,(p,t) in W.items()};F=[]
def add(k,g,t,i=0):F.append(dict(kind=k,id=i,tags=t,pts=[[round(a,1),round(b,1)] for a,b in g]))
def kind(t):
    n=t.get('natural')
    return t.get('golf') or ('bosque' if n=='wood' or t.get('landuse')=='forest' else 'water' if n=='water' else 'rio' if t.get('waterway') in('river','stream') else n if n in('cliff','bare_rock','sand','scrub','scree','wetland','grassland','glacier') else 'course' if t.get('leisure')=='golf_course' else 'hierba' if t.get('landuse') in('grass','meadow') else 'pitch' if t.get('leisure')=='pitch' else 'parking' if t.get('amenity')=='parking' else 'road' if 'highway' in t else 'building' if 'building' in t else None)
for i,(p,t) in W.items():
    k=kind(t)
    if k:add(k,p,t,i)
for i,(M,t) in RL.items():
    k=kind(t)
    if not k or t.get('type')!='multipolygon':continue
    for role in('o','i'):
        L=[LineString(W[a][0]) for ty,a,r in M if ty=='way' and (r=='inner')==(role=='i') and a in W and len(W[a][0])>1]
        if L:
            for g in polygonize(unary_union(L)):add(('isla:' if role=='i' else '')+k,list(g.exterior.coords),t,i)
for i,(x,y,t) in N.items():
    k='tree' if t.get('natural')=='tree' else 'peak' if t.get('natural')=='peak' else None
    if k:add(k,[(x,y)],t,i)
json.dump(F,open('feat.json','w'));print(collections.Counter(f['kind'] for f in F))
for f in F:
    if f['kind'] in('course','fairway','water','peak','bare_rock','cliff','rio','water_hazard','lateral_water_hazard'):
        q=f['pts'];print(f['kind'],f['tags'].get('name',''),f['tags'].get('ele',''),len(q),[round(v) for v in(min(a[0] for a in q),max(a[0] for a in q),min(a[1] for a in q),max(a[1] for a in q))],'cerrado' if q[0]==q[-1] else '')
