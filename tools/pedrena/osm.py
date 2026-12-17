import xml.etree.ElementTree as ET,json,collections
from pyproj import Transformer
T=Transformer.from_crs(4326,25830,always_xy=True)
R=ET.parse('osm.xml').getroot();N={}
for n in R.iter('node'):N[n.get('id')]=(float(n.get('lon')),float(n.get('lat')),{t.get('k'):t.get('v') for t in n.iter('tag')})
F=[]
for w in R.iter('way'):
    tg={t.get('k'):t.get('v') for t in w.iter('tag')}
    if 'golf' in tg or tg.get('natural')=='water' or tg.get('leisure')=='golf_course':
        pts=[T.transform(*N[nd.get('ref')][:2]) for nd in w.iter('nd') if nd.get('ref') in N]
        F.append(dict(id=w.get('id'),tags=tg,pts=[(round(x,1),round(y,1)) for x,y in pts]))
for i,(lo,la,tg) in N.items():
    if 'golf' in tg:x,y=T.transform(lo,la);F.append(dict(id=i,tags=tg,pts=[(round(x,1),round(y,1))]))
json.dump(F,open('feat.json','w'))
c=collections.Counter(f['tags'].get('golf',f['tags'].get('natural',f['tags'].get('leisure'))) for f in F);print(c)
for f in F:
    if f['tags'].get('golf')=='hole':print(f['tags'].get('ref'),f['tags'].get('par'),f['tags'].get('name'),f['tags'].get('handicap'),f['pts'])
