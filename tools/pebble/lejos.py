# terreno lejano (USGS 1/3") y su color (NAIP): X -5200..8000, F -9000..5000 a 60 m; y el perfil del horizonte por rumbo
import os,numpy as np,cv2,rasterio,json
from rasterio.warp import reproject,Resampling
from rasterio.transform import from_origin
from cfg import *
os.environ.setdefault('CURL_CA_BUNDLE',os.path.expanduser('~/.ccr/ca-bundle.crt'));os.environ['GDAL_DISABLE_READDIR_ON_OPEN']='EMPTY_DIR'
U='/vsicurl/https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/13/TIFF/current/%s/USGS_13_%s.tif'
def dem(a,b,c,d,q,ks,res=Resampling.average):
    W,H=round((b-a)/q),round((d-c)/q);o=np.full((H,W),np.nan,'float32');T=from_origin(E0+a,N0+d,q,q)
    for k in ks:
        with rasterio.open(U%(k,k)) as s:
            t=np.full((H,W),np.nan,'float32');reproject(rasterio.band(s,1),t,dst_transform=T,dst_crs=26910,dst_nodata=np.nan,resampling=res,warp_mem_limit=512);print(k,s.width,np.isfinite(t).mean(),flush=True);o=np.where(np.isfinite(o),o,t)
    return np.nan_to_num(o,nan=0)[::-1]
if __name__=='__main__':
    z=dem(-5200,8000,-9000,5000,60,['n37w122','n37w123']);np.save('lejos.npy',z);print(z.shape,z.min(),z.max());cv2.imwrite('lejos.jpg',np.clip(z[::-1]*.6,0,255).astype('uint8'))
    z2=dem(-20000,60000,-60000,45000,300,['n37w122','n37w123','n36w122','n37w121','n36w121']);np.save('lejos2.npy',z2);print(z2.shape,z2.max())
