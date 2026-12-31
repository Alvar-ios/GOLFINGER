# NAIP 2022 (USDA, dominio público) desde Planetary Computer: ventana del COG
import json,urllib.request,os,sys,numpy as np,time
from cfg import *
tok=json.load(urllib.request.urlopen('https://planetarycomputer.microsoft.com/api/sas/v1/token/naip',timeout=30))['token']
q={"collections":["naip"],"bbox":[-121.9585,36.553,-121.924,36.578],"datetime":"2020-01-01/2025-12-31","limit":40}
r=urllib.request.Request('https://planetarycomputer.microsoft.com/api/stac/v1/search',data=json.dumps(q).encode(),headers={'Content-Type':'application/json'})
F=json.load(urllib.request.urlopen(r,timeout=60))['features']
for f in F:print(f['id'],f['properties'].get('gsd'),f['assets']['image']['href'][:140])
json.dump([(f['id'],f['assets']['image']['href']) for f in F],open('naip.json','w'));open('/tmp/naip.tok','w').write(tok)
