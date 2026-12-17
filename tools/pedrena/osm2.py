import xml.etree.ElementTree as ET,json
from pyproj import Transformer
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import linemerge,polygonize,unary_union
T=Transformer.from_crs(4326,25830,always_xy=True);E0,N0=437900,4809900
R=ET.parse('osm.xml').getroot();N={};W={}
for n in R.iter('node'):
    x,y=T.transform(float(n.get('lon')),float(n.get('lat')));N[n.get('id')]=(x-E0,y-N0,{t.get('k'):t.get('v') for t in n.iter('tag')})
for w in R.iter('way'):
    W[w.get('id')]=([N[nd.get('ref')][:2] for nd in w.iter('nd') if nd.get('ref') in N],{t.get('k'):t.get('v') for t in w.iter('tag')})
F=[]
def add(kind,geom,tags):F.append(dict(kind=kind,tags=tags,pts=[[round(a,1),round(b,1)] for a,b in geom]))
for i,(p,tg) in W.items():
    k=tg.get('golf') or ('water' if tg.get('natural')=='water' else 'course' if tg.get('leisure')=='golf_course' else 'road' if 'highway' in tg else 'building' if 'building' in tg else None)
    if k:add(k,p,tg)
for r in R.iter('relation'):
    tg={t.get('k'):t.get('v') for t in r.iter('tag')}
    if 'golf' not in tg and tg.get('natural')!='water':continue
    outs=[LineString(W[m.get('ref')][0]) for m in r.iter('member') if m.get('type')=='way' and m.get('role')=='outer' and m.get('ref') in W and len(W[m.get('ref')][0])>1]
    for pg in polygonize(unary_union(outs)):add(tg.get('golf','water'),list(pg.exterior.coords),tg)
for i,(x,y,tg) in N.items():
    if 'golf' in tg:add(tg['golf'],[(x,y)],tg)
json.dump(F,open('feat2.json','w'))
import collections;print(collections.Counter(f['kind'] for f in F))
