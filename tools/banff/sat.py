# media de varios veranos de Sentinel-2 (10 m, Copernicus), remuestreada a 2 m en el recuadro de trabajo
import json,urllib.request,os,numpy as np,rasterio
from rasterio.windows import from_bounds
from pyproj import Transformer
from scipy.ndimage import map_coordinates
from cfg import *
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',GDAL_HTTP_MAX_RETRY='4')
g=lambda u:json.load(urllib.request.urlopen(u,timeout=60))
IDS=['S2B_MSIL2A_20240724T183919_R070_T11UPS_20240724T230411','S2A_MSIL2A_20240709T183921_R070_T11UPS_20240710T024312','S2B_MSIL2A_20240823T183919_R070_T11UPS_20240824T000559','S2A_MSIL2A_20240907T183921_R070_T11UPS_20240908T014752','S2B_MSIL2A_20240707T184919_R113_T11UNS_20240707T234256','S2B_MSIL2A_20250821T184919_R113_T11UNS_20250821T211707','S2C_MSIL2A_20260821T184911_R113_T11UNS_20260822T000756','S2B_MSIL2A_20260826T184919_R113_T11UNS_20260826T223721']
t=g('https://planetarycomputer.microsoft.com/api/sas/v1/token/sentinel-2-l2a')['token']
X,F=np.meshgrid(np.arange(BX[0],BX[1],2)+1.,np.arange(BX[2],BX[3],2)+1.);O=[]
for i in IDS:
    a=g('https://planetarycomputer.microsoft.com/api/stac/v1/collections/sentinel-2-l2a/items/'+i)['assets'];V=[]
    for b in('B04','B03','B02','B08'):
        with rasterio.open(a[b]['href']+'?'+t) as r:
            x0,y0=E0+BX[0]-60,N0+BX[2]-60;w=from_bounds(x0,y0,E0+BX[1]+60,N0+BX[3]+60,r.transform).round_offsets().round_lengths();d=r.read(1,window=w).astype('float32')-1000;q=r.window_transform(w);V.append(map_coordinates(d,[(N0+F-q.f)/q.e-.5,(E0+X-q.c)/q.a-.5],order=3,mode='nearest'))
    V=np.stack(V,-1);O.append(V);print(i[11:19],V.mean((0,1)).round())
O=np.stack(O);np.savez_compressed('sat.npz',m=np.median(O,0).astype('float32'))
