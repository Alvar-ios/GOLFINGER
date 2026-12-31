import sys,json,urllib.request,numpy as np,rasterio,os
from rasterio.windows import from_bounds
from pyproj import Transformer
from scipy.ndimage import map_coordinates
from geo import *
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif',GDAL_HTTP_MAX_RETRY='3',GDAL_HTTP_RETRY_DELAY='2')
S='https://srsp-open-data.s3.eu-west-2.amazonaws.com/lidar/'
def pc(c,id):
    r=json.load(urllib.request.urlopen(f'https://planetarycomputer.microsoft.com/api/stac/v1/collections/{c}/items/{id}',timeout=40));h=r['assets']['data']['href'];t=json.load(urllib.request.urlopen('https://planetarycomputer.microsoft.com/api/sas/v1/token/'+c,timeout=40))['token'];return h+'?'+t
U='https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/1m/Projects/'
SRC={1:[U+'AZ_MaricopaPinal_2020_B20/TIFF/USGS_1M_12_x41y373_AZ_MaricopaPinal_2020_B20.tif'],14:[U+'ID_NorthernID_2019_D19/TIFF/USGS_1M_11_x51y528_ID_NorthernID_2019_D19.tif'],16:[U+'CA_AZ_FEMA_R9_Lidar_2017_D18/TIFF/USGS_1M_10_x59y405_CA_AZ_FEMA_R9_Lidar_2017_D18.tif'],
3:[S+f'phase-4/dtm/27700/gridded/NS10{q}_50CM_DTM_PHASE4.tif' for q in('NE','SE')],8:[S+f'phase-4/dtm/27700/gridded/NS32{q}_50CM_DTM_PHASE4.tif' for q in('NW','NE')],11:[S+f'phase-5/dtm/27700/gridded/NO41{q}_50CM_DTM_PHASE5.tif' for q in('NW','NE','SW','SE')],15:[S+f'phase-3/dtm/27700/gridded/NT58{q}_50CM_DTM_PHASE3.tif' for q in('NW','SW')],
6:lambda:[pc('3dep-lidar-dtm-native','USGS_LPC_CA_LosAngeles_2016_LAS_2018-dtm_native-2m-4-9')],9:lambda:[pc('3dep-lidar-dtm-native','CT_Statewide_B1_2016-dtm_native-2m-7-4')],10:lambda:[pc('3dep-lidar-dtm-native','USGS_LPC_DE_DelawareValley_HD_2015_LAS_2017-dtm_native-2m-7-11')],12:lambda:[pc('3dep-lidar-dtm-native','USGS_LPC_SC_6County_Aiken_2012_LAS_2017-dtm_native-2m-0-5')],13:lambda:[pc('3dep-lidar-dtm-native','USGS_LPC_SC_6County_Aiken_2012_LAS_2017-dtm_native-2m-0-5')],17:lambda:[pc('3dep-lidar-dtm-native','FL_StJohnsCo_2008-dtm_native-2m-3-0'),pc('3dep-lidar-dtm-native','FL_DuvalCo_2007-dtm_native-2m-7-1')]}
def ban():
    r=json.load(urllib.request.urlopen('https://datacube.services.geo.ca/stac/api/search?collections=hrdem-mosaic-1m&bbox=-115.55,51.165,-115.54,51.17&limit=2',timeout=40))['features'][0]['assets'];return [r['dtm']['href']]
SRC[4]=ban
AX=np.arange(-300,300)+.5
def leer(h,fs):
    k,fw,inv,L,a,w=marco(h);AF=np.arange(-240,int(L)+340)+.5;X,F=np.meshgrid(AX,AF);lo,la=inv(X,F);Z=np.full(X.shape,np.nan)
    for u in fs:
        try:
            with rasterio.open(u) as r:
                x,y=Transformer.from_crs(4326,r.crs,always_xy=True).transform(lo,la);b=r.bounds
                m=4;x0,x1,y0,y1=max(x.min()-m,b.left),min(x.max()+m,b.right),max(y.min()-m,b.bottom),min(y.max()+m,b.top)
                if x1<=x0 or y1<=y0:print('  fuera',u.split('/')[-1][:50]);continue
                wd=from_bounds(x0,y0,x1,y1,r.transform).round_offsets().round_lengths();d=r.read(1,window=wd,masked=True).astype('float32').filled(np.nan);d[(d<-100)|(d>9000)]=np.nan;t=r.window_transform(wd)
                c,q=(x-t.c)/t.a-.5,(y-t.f)/t.e-.5;v=map_coordinates(d,[q,c],order=1,cval=np.nan);Z=np.where(np.isnan(Z),v,Z)
        except Exception as e:print('  ERR',h,u.split('?')[0][-60:],str(e)[:120])
    return Z
if __name__=='__main__':
    for h in ([int(x) for x in sys.argv[1:]] or SRC):
        f=SRC[h];f=f() if callable(f) else f;Z=leer(h,f);print(h,Z.shape,'huecos %',round(np.isnan(Z).mean()*100,1),'min/max',np.nanmin(Z).round(1) if (~np.isnan(Z)).any() else None,np.nanmax(Z).round(1) if (~np.isnan(Z)).any() else None);np.savez_compressed(f'z{h}.npz',z=Z.astype('float32'))
