# lo que rodea al campo, común a las teselas: relieve cercano (12 m), montañas (40 y 200 m), bosque de lejos y casas
import json,base64,zlib,numpy as np,cv2,os
from dat import *
b64=lambda a:base64.b64encode(a).decode()
def z16(a,q):
    v=np.round(a/q).astype('int32');d=np.diff(np.diff(v,axis=1,prepend=0),axis=0,prepend=0);assert np.abs(d).max()<32767;d=(d&0xffff).astype('uint16');return b64(zlib.compress((d>>8).astype('uint8').tobytes()+(d&255).astype('uint8').tobytes(),9))
Z=np.load('z1.npz');z=np.where(Z['dw']<0,np.maximum(-3,-.3+.12*Z['dw']),Z['z']);q=12
from scipy.ndimage import gaussian_filter as gf
s=gf(z,5);s=np.where(Z['dw']<-2,np.minimum(s,-.4),s);xs=np.arange(BX[0]+.5,BX[1],q);fs=np.arange(BX[2]+.5,BX[3],q);n=s[np.ix_((fs-BX[2]).astype(int),(xs-BX[0]).astype(int))]
L=np.load('zl.npz');B=L['b'].copy();lx,lf=L['lx'],L['lf'];C=L['c'].copy();qx,qf=L['qx'],L['qf']
# el de 40 m empalma con el cercano
X,F=np.meshgrid(lx,lf);ins=(X>BX[0]+80)&(X<BX[1]-80)&(F>BX[2]+80)&(F<BX[3]-80)
P=np.load('pinta.npz');bo=P['bosque'];dj=P['dj'];rn=np.random.RandomState(3);T=[];cell={}
yy,xx=np.where(bo>.5);o=rn.permutation(len(yy))
for k in o:
    x,y=xx[k]*2+BX[0]+rn.rand()*2,yy[k]*2+BX[2]+rn.rand()*2;d=dj[yy[k],xx[k]]
    if d>1500 or d<8:continue
    sp=10+max(0,d-60)*.021;c=(int(x//26),int(y//26))
    if any((x-a)**2+(y-b)**2<(.5*(sp+e))**2 for i in(-1,0,1) for j in(-1,0,1) for a,b,e in cell.get((c[0]+i,c[1]+j),())):continue
    cell.setdefault(c,[]).append((x,y,sp));T.append((x,y,min(7.5,sp*.40)*rn.uniform(.85,1.15),rn.uniform(15,25)+max(0,sp-10)*.9))
A=np.zeros((len(T),3),'<i2')
for i,(x,y,r,h) in enumerate(T):v=int(min(255,r*20))|int(min(127,h*3))<<8;A[i]=(round((x-1300)*10),round((y-1150)*10),v)
E=[]
for f in K('building','clubhouse'):
    p=A_(f)
    if len(p)<4 or 'Fairmont Banff Springs' in (f['tags'].get('name') or ''):continue
    (cx,cy),(w,b),an=cv2.minAreaRect(p.astype('float32'))
    if w<b:w,b,an=b,w,an+90
    if w*b<40 or not(-480<cx<2900 and -200<cy<2400):continue
    d=dj[int((cy-BX[2])/2),int((cx-BX[0])/2)]
    if d>900:continue
    lv=f['tags'].get('building:levels');h=float(lv)*3.1+1 if lv and lv.isdigit() else (4.5 if w*b<160 else 6.5 if w*b<900 else 9);E.append([round(cx,1),round(cy,1),round(w,1),round(b,1),round(h,1),round(np.radians(an),3)])
J=dict(n=dict(x=float(xs[0]),f=float(fs[0]),q=q,w=n.shape[1],h=n.shape[0],z=z16(n,.1)),l=dict(x=float(lx[0]),f=float(lf[0]),q=40,w=B.shape[1],h=B.shape[0],z=z16(B,1)),g=dict(x=float(qx[0]),f=float(qf[0]),q=200,w=C.shape[1],h=C.shape[0],z=z16(C,1)),bo=b64(A.tobytes()),ca=E)
json.dump(J,open('alrededor.json','w'),separators=(',',':'));print('alrededor',os.path.getsize('alrededor.json')//1024,'KB copas',len(T),'casas',len(E),n.shape,B.shape,C.shape)
