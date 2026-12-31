# mar, playa, roca y pintura del suelo, a 0,5 m en todo el recuadro (X -100..2400, F -150..1900; fila 0 = sur)
import numpy as np,cv2,json
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
from cfg import *
from pbdata import COURSE,FE,FWS,GREENS,TEES,BKS
D=np.load('terr.npz');z=D['z'];h=D['h'];R=2;H,W=z.shape;XX0,FF0=-100,-150;SL=1.3
P=lambda p:np.round(np.array([[(a-XX0)*R-.5,(b-FF0)*R-.5] for a,b in p])*8).astype('int32')
def fill(ps):
    m=np.zeros((H,W),'uint8')
    for p in ps:cv2.fillPoly(m,[P(p)],255,cv2.LINE_AA,3)
    return m
# --- mar: agua del LiDAR unida al océano
a=(D['sea']|(z<1.45)).astype('uint8');a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((7,7),'uint8'));a[(z>1.75)&~D['sea']]=0;a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5),'uint8'))
a[:int((330-FF0)*R),:int((1150-XX0)*R)]=1;a[:int((130-FF0)*R),:int((1500-XX0)*R)]=1
n,l,s,_=cv2.connectedComponentsWithStats(a);big=1+int(np.argmax(s[1:,4]));sea=(l==big).astype('uint8')
n,l,s,_=cv2.connectedComponentsWithStats(1-sea)       # islotes de menos de 6 m2, fuera
for k in range(1,n):
    if s[k,4]<24:sea[l==k]=1
sea=(gf(sea.astype('float32'),1.6)>.5).astype('uint8')
dsea=(edt(1-sea)-edt(sea)).astype('float32')/R        # + en tierra, - en el agua
# --- foto (2024) en la misma rejilla
f=np.load('f24.npy').astype('float32');f2=np.load('f22.npy').astype('float32');M=np.float32([[R/2.5,0,0],[0,-R/2.5,2050*R]])
wr=lambda q:cv2.warpAffine(np.transpose(q,(1,2,0)),M,(W,H),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
I=wr(f);I2=wr(f2);print(I.shape)
rgb=I[...,:3];nir=I[...,3];lum=rgb.mean(2);nd=(nir-I[...,0])/(nir+I[...,0]+1);sat=rgb.max(2)-rgb.min(2)
CM=fill([COURSE]);dc=((edt(CM<128)-edt(CM>127))/R).astype('float32')
zs=gf(z,1.2);gy,gx=np.gradient(zs,1/R);sl=np.hypot(gx,gy).astype('float32')
# --- franja de costa que se juega como zona roja: de los hoyos 4 al 10, 17 y 18
box=lambda *q:fill([np.array(q)])>127
EXC=box((688,1200),(700,1085),(712,1062),(700,1040),(690,1010),(860,1020),(858,1098),(830,1135),(760,1180))|box((-100,900),(164,900),(164,1215),(120,1300),(-100,1300))|box((1880,-150),(2400,-150),(2400,150),(1893,134),(1875,118))|box((-100,1195),(168,1195),(168,1310),(-100,1310))|box((666,1086),(716,1086),(716,1170),(682,1170))
near=(dsea<62)|(box((1215,640),(1230,790),(1330,770),(1470,740),(1500,560),(1420,600),(1300,690)))
cos=near&(dc>0)&(sea==0)&~EXC
n,l,s,_=cv2.connectedComponentsWithStats(cos.astype('uint8'));print('trozos de costa',[(int(s[k,4]/4),int(s[k,0]/2-100),int(s[k,1]/2-150)) for k in range(1,n) if s[k,4]>400])
np.savez_compressed('mar.npz',sea=sea,dsea=dsea,cos=cos,CM=CM,sl=sl,EXC=EXC)
np.savez_compressed('fot.npz',I=I.clip(0,255).astype('uint8'),nd=nd.astype('float32'))
V=rgb[...,::-1].clip(0,255).astype('uint8').copy()
for m,c in((sea,(255,0,0)),(cos.astype('uint8'),(0,0,255)),((CM>127).astype('uint8'),(255,255,255))):
    cs,_=cv2.findContours(m,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);cv2.drawContours(V,cs,-1,c,2)
cv2.imwrite('mar.jpg',V[::-1][1000:3900,300:4300][::2,::2])
if 0:
  for nm,(x,y) in dict(playa10=(1700,250),playa5=(1010,960),calle=(1260,900),rough=(1230,880),seco=(1200,820),roca7=(1010,520),bosque=(1700,900),asfalto=(150,1400),bunk=(1140,790),hielo=(1300,700),gris8=(1290,700)).items():
      j,i=(y-FF0)*R,(x-XX0)*R;print(nm,I[j-2:j+3,i-2:i+3].mean((0,1)).round(),nd[j,i].round(2),'z',z[j,i].round(1),'sl',sl[j,i].round(2),'h',h[j-3:j+4,i-3:i+4].max().round(1))
