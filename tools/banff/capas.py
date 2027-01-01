# bosque, roca y pintura del suelo nevado a 2 m; orillas. Salen suelo.webp, costa.webp y pinta.npz
import numpy as np,cv2
from PIL import Image
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
from suelo0 import *
z=np.load('z1.npz');dw=z['dw'].reshape(H,2,W,2).mean((1,3));Z=z['z'].reshape(H,2,W,2).mean((1,3))
gy,gx=np.gradient(gf(Z,1.5)/2);sl=np.hypot(gx,gy)
juego=fill(FWS+GREENS+TEES+BKS);dj=edt(juego<100)*2
ca=line([HOLE[n] for n in HOLE]+[HO9[n] for n in HO9],16)
osm=fill([A_(f) for f in K('bosque')])-0;osm=np.where(fill([A_(f) for f in K('isla:bosque')])>127,0,osm)
can=(nd>.40)&(n<2750)&(br<560)&(dw>2);cam=line([A_(f) for f in K('road') if f['tags'].get('highway') in('primary','secondary','tertiary','residential','unclassified','service')],7)
edi=fill([A_(f) for f in K('building','parking','pitch')])
bosque=gf(can.astype('float32'),1.2)*.6+gf((osm>127).astype('float32'),1.5)*.5;bosque[(dj<7)|(ca>60)|(cam>60)|(edi>40)|(dw<2)]=0;bosque=np.clip((bosque-.30)*2.6,0,1)
roca=np.clip((gf(((nd<.33)&(br>520)).astype('float32'),1)-.3)*2,0,1)*np.clip((sl-.28)/.3,0,1);ro=fill([A_(f) for f in K('bare_rock','cliff') if len(f['pts'])>3]);roca=np.maximum(roca,np.clip((sl-.75)/.4,0,1)*(Z>25));roca[dw<1]=0
if __name__=='__main__':
    print('bosque',(bosque>.5).mean().round(3),'roca',(roca>.5).mean().round(3))
    def ru(s,sd):q=cv2.resize(gf(np.random.RandomState(sd).rand(int(H*2/s)+4,int(W*2/s)+4),1.0).astype('float32'),(W,H),interpolation=cv2.INTER_CUBIC);return (q-q.mean())/q.std()
    n1,n2,n3=ru(46,1),ru(15,2),ru(5,3);hx=lambda c:np.array([int(c[i:i+2],16)/255 for i in(1,3,5)],'float32')
    col=np.zeros((H,W,3),'float32')+hx('#eef4fb');q=(n1*.6+n2*.4)[...,None];col+=(hx('#d9e5f3')-col)*np.clip(q*.55,0,1);col+=(hx('#fbfdff')-col)*np.clip(-q*.6,0,1)
    k=np.clip(cv2.GaussianBlur(bosque,(0,0),2)+n2*.10,0,1)[...,None];col+=(hx('#b9cbdd')*(1+.05*n3[...,None])-col)*k*.85
    m=lambda a,c,k=1.:col.__iadd__((hx(c)-col)*(cv2.GaussianBlur(a.astype('float32')/255,(0,0),.9)[...,None]*k))
    m(line([A_(f) for f in K('road') if f['tags'].get('highway') in('path','footway','track','cycleway')]+[A_(f) for f in K('path')],3),'#cfd6de',.6);m(cam,'#b9c0c9',.85);m(fill([A_(f) for f in K('parking')]),'#c3cad3',.8)
    m(fill(FWS),'#cfe6cf',.75);m(fill(TEES),'#9ccf86');m(fill(GREENS),'#8fd07c');m(fill(BKS),'#dfe7f0')
    m(edi,'#dfe8f2')
    r1=np.clip(.5+.35*n3+.25*n2,0,1)[...,None];rc=hx('#8d93a3')*(1-r1)+hx('#b7b3b5')*r1;col+=(rc-col)*cv2.GaussianBlur(roca,(0,0),1)[...,None]
    a=np.clip(-dw/14+n2*.10,0,1)[...,None];w=hx('#7fc4cf')*(1-a)+hx('#1f6f8c')*a;col=np.where((dw<.3)[...,None],w,col)
    Image.fromarray((np.clip(col,0,1)[::-1]*255).astype('uint8')).save('suelo.webp',quality=84,method=6)
    co=np.zeros((H//2,W//2,3),'uint8');d=dw.reshape(H//2,2,W//2,2).mean((1,3));co[...,0]=np.clip(-d,0,100)*2.55;co[...,1]=np.clip(d,0,100)*2.55;co[...,2]=(cv2.resize(roca,(W//2,H//2),interpolation=cv2.INTER_AREA)*255)
    Image.fromarray(co[::-1]).save('costa.webp',lossless=True);np.savez_compressed('pinta.npz',bosque=bosque.astype('float32'),roca=roca.astype('float32'),dj=dj.astype('float32'))
    V=(np.clip(col,0,1)[...,::-1]*255).astype('uint8');V[bosque>.5]=(V[bosque>.5]*.45+np.array([40,70,30])*.55).astype('uint8');cv2.imwrite('suelo_v.jpg',V[::-1])
    import os;print(os.path.getsize('suelo.webp')//1024,os.path.getsize('costa.webp')//1024,'KB')
