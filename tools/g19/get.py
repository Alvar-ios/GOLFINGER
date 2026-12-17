import subprocess,cv2,sys
def ortho(f,e0,n0,e1,n1,k):
    w,h=int((e1-e0)*k),int((n1-n0)*k)
    u=f"https://www.ign.es/wms-inspire/pnoa-ma?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS=OI.OrthoimageCoverage&STYLES=&CRS=EPSG:25830&BBOX={e0},{n0},{e1},{n1}&WIDTH={w}&HEIGHT={h}&FORMAT=image/jpeg"
    print(subprocess.run(['curl','-s','-m','120','-o',f,'-w','%{http_code} %{size_download}',u],capture_output=True,text=True).stdout)
def grid(i,x0,f1,k,s=100,o=None):
    i=i.copy();h,w=i.shape[:2]
    for x in range(int(x0//s)*s,int(x0+w/k)+1,s):q=int((x-x0)*k);cv2.line(i,(q,0),(q,h),(255,200,60),1);cv2.putText(i,str(x),(q+2,14),0,.5,(0,255,255),1,cv2.LINE_AA)
    for y in range(int((f1-h/k)//s)*s,int(f1)+1,s):q=int((f1-y)*k);cv2.line(i,(0,q),(w,q),(255,200,60),1);cv2.putText(i,str(y),(2,q-3),0,.5,(0,255,255),1,cv2.LINE_AA)
    return i
