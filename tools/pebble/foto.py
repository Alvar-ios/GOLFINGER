# monta la foto NAIP de un año en la rejilla local (metros desde E0,N0), a PPM píxeles por metro
import os,sys,numpy as np,cv2,rasterio
from rasterio.warp import reproject,Resampling
from rasterio.transform import from_origin
from cfg import *
os.environ.setdefault('CURL_CA_BUNDLE',os.path.expanduser('~/.ccr/ca-bundle.crt'));os.environ['GDAL_DISABLE_READDIR_ON_OPEN']='EMPTY_DIR';os.environ['CPL_VSIL_CURL_ALLOWED_EXTENSIONS']='.tif'
tok=open('/tmp/naip.tok').read()
def foto(Y,a,b,c,d,ppm,fn):
    W,H=round((b-a)*ppm),round((d-c)*ppm);T=from_origin(E0+a,N0+d,1/ppm,1/ppm);o=np.zeros((4,H,W),'uint8')
    import json
    for i,u in json.load(open('naip.json')):
        if f'/{Y}/' not in u:continue
        q=i;u=f'/vsicurl/{u}?{tok}'
        with rasterio.open(u) as s:
            t=np.zeros((4,H,W),'uint8');w=s.window(E0+a-20,N0+c-20,E0+b+20,N0+d+20).intersection(rasterio.windows.Window(0,0,s.width,s.height)) if 1 else None
            if w.width<2 or w.height<2:continue
            z=s.read(window=w);print(q,s.crs,s.width,s.height,z.shape,flush=True)
            reproject(z,t,src_transform=s.window_transform(w),src_crs=s.crs,dst_transform=T,dst_crs=26910,resampling=Resampling.cubic,num_threads=4)
            m=o.sum(0)==0;o[:,m]=t[:,m]
    np.save(fn,o)
    cv2.imwrite(fn.replace('.npy','.jpg'),np.transpose(o[[2,1,0]],(1,2,0)),[cv2.IMWRITE_JPEG_QUALITY,93]);print(fn,o.shape,(o.sum(0)==0).mean())
if __name__=='__main__':
    foto(2024,-100,2400,-150,1900,2.5,'f24.npy');foto(2022,-100,2400,-150,1900,2.5,'f22.npy')
