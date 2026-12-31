import xml.etree.ElementTree as ET,json,collections
from pyproj import Transformer
from shapely.geometry import LineString
from shapely.ops import polygonize,unary_union
from cfg import *
T=Transformer.from_crs(4326,26910,always_xy=True);R=ET.parse('osm.xml').getroot();N={};W={}
for n in R.iter('node'):
    x,y=T.transform(float(n.get('lon')),float(n.get('lat')));N[n.get('id')]=(x-E0,y-N0,{t.get('k'):t.get('v') for t in n.iter('tag')})
for w in R.iter('way'):W[w.get('id')]=([N[q.get('ref')][:2] for q in w.iter('nd') if q.get('ref') in N],{t.get('k'):t.get('v') for t in w.iter('tag')})
F=[]
def add(k,g,t,i=0):F.append(dict(kind=k,id=i,tags=t,pts=[[round(a,1),round(b,1)] for a,b in g]))
def kind(t):
    n=t.get('natural')
    return t.get('golf') or ('water' if n=='water' else 'coast' if n=='coastline' else n if n in('beach','cliff','bare_rock','wood','sand','rock','scrub','tree_row') else 'course' if t.get('leisure')=='golf_course' else 'pool' if t.get('leisure')=='swimming_pool' else 'pitch' if t.get('leisure')=='pitch' else 'pier' if t.get('man_made')=='pier' else 'parking' if t.get('amenity')=='parking' else 'road' if 'highway' in t else 'building' if 'building' in t else None)
for i,(p,t) in W.items():
    k=kind(t)
    if k:add(k,p,t,i)
for r in R.iter('relation'):
    t={x.get('k'):x.get('v') for x in r.iter('tag')};k=kind(t)
    if not k:continue
    L=[LineString(W[m.get('ref')][0]) for m in r.iter('member') if m.get('type')=='way' and m.get('role')!='inner' and m.get('ref') in W and len(W[m.get('ref')][0])>1]
    if L:
        for g in polygonize(unary_union(L)):add(k,list(g.exterior.coords),t,r.get('id'))
    for m in r.iter('member'):
        if m.get('role')=='inner' and m.get('ref') in W and len(W[m.get('ref')][0])>3:add('isla:'+k,W[m.get('ref')][0],t,m.get('ref'))
for i,(x,y,t) in N.items():
    k=t.get('golf') or ('tree' if t.get('natural')=='tree' else None)
    if k:add(k,[(x,y)],t,i)
json.dump(F,open('feat2.json','w'));print(collections.Counter(f['kind'] for f in F))
for f in F:
    if f['kind'] in('course',):print(f['tags'].get('name'),len(f['pts']),min(p[0] for p in f['pts']),max(p[0] for p in f['pts']),min(p[1] for p in f['pts']),max(p[1] for p in f['pts']))
