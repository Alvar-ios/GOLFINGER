import urllib.request,os,json
def g(u):return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'golfinger-map/1.0'}),timeout=120).read()
for k,b in dict(o='-115.600,51.148,-115.560,51.192',c='-115.560,51.148,-115.530,51.192',e='-115.530,51.148,-115.490,51.192').items():
    if not os.path.exists(k+'.xml'):
        try:open(k+'.xml','wb').write(g('https://api.openstreetmap.org/api/0.6/map?bbox='+b));print(k,os.path.getsize(k+'.xml')//1024)
        except Exception as e:print(k,getattr(e,'read',lambda:b'')()[:200] or e)
q=json.dumps({"collections":["sentinel-2-l2a"],"bbox":[-115.57,51.15,-115.51,51.18],"datetime":"2022-07-10/2026-09-10","limit":100,"query":{"eo:cloud_cover":{"lt":6}}}).encode()
r=json.load(urllib.request.urlopen(urllib.request.Request('https://planetarycomputer.microsoft.com/api/stac/v1/search',data=q,headers={'Content-Type':'application/json'}),timeout=60))
L=sorted([(f['properties']['datetime'][5:10],f['id'],f['properties']['eo:cloud_cover'],f['properties'].get('s2:nodata_pixel_percentage')) for f in r['features']])
for l in L:print(l)
