import json,urllib.parse
from ele2 import ls,g
from geo import *
P={h:tuple(map(float,marco(h)[2](0,marco(h)[3]*.6))) for h in(3,8,15,6,12,13,4,5,2)}
a=ls('lidar/national-lidar-programme/dtm/27700/gridded/',None)
for w in('NS1907','NS1906','NS1806','NS3329','NS3328','NS3330','NS3429','NT5385','NT5386','NT5485'):print(w,[x.split('/')[-1] for x in a if w in x])
for h in(12,13,6):
    lo,la=P[h]
    for ds in('Digital Elevation Model (DEM) 1 meter','Original Product Resolution (OPR) Digital Elevation Model (DEM)','National Elevation Dataset (NED) 1/9 arc-second','Lidar Point Cloud (LPC)'):
        try:
            r=json.loads(g('https://tnmaccess.nationalmap.gov/api/v1/products?'+urllib.parse.urlencode({'datasets':ds,'bbox':f'{lo-.0005},{la-.0005},{lo+.0005},{la+.0005}','max':8})));print(h,ds[:30],[(x['downloadURL'][-95:]) for x in r['items']][:5])
        except Exception as e:print(h,ds[:20],'ERR',str(e)[:60])
lo,la=P[4]
for c in('hrdem-lidar','hrdem-mosaic-2m','hrdem-arcticdem','mrdem-30'):
    try:print(c,[(f['id'],list(f['assets'])[:6]) for f in json.loads(g(f'https://datacube.services.geo.ca/stac/api/search?collections={c}&bbox={lo-.001},{la-.001},{lo+.001},{la+.001}&limit=5'))['features']])
    except Exception as e:print(c,'ERR',str(e)[:80])
lo,la=P[5]
for s in('GSI_Phase2','GSI_DCHG_DP','OPW','TII','OPW_NASC'):
    for l in(0,1,2):
        try:
            r=json.loads(g(f'https://gsi.geodata.gov.ie/server/rest/services/Lidar/IE_GSI_LiDAR_Coverage_{s}_IE26_ITM/MapServer/{l}/query?'+urllib.parse.urlencode({'geometry':f'{lo},{la}','geometryType':'esriGeometryPoint','inSR':4326,'outFields':'*','returnGeometry':'false','f':'json'})))
            if r.get('features'):print(s,l,json.dumps(r['features'][0]['attributes'])[:600])
        except Exception as e:pass
