# vegetación: copas del LiDAR (2 px/m, con margen) y de la foto (4 px/m)
import cv2,numpy as np,sys
from get_ccv import *
def lidar(t):
    L=cv2.imread(f'l{t}.png').astype('float32');s=cv2.GaussianBlur(L,(0,0),1.3);B,G,R=s[...,0],s[...,1],s[...,2]
    raw=cv2.GaussianBlur(L,(0,0),.8);lum=raw.sum(2);loc=cv2.blur(lum,(25,25))
    red=((R>G+38)&(R>B+30)).astype('uint8');wat=((B>R+25)&(B>G+4)).astype('uint8')
    v=((G-R>1.5)|((G-R>-3)&(lum<330))).astype('uint8')&(1-red)&(1-wat)
    v=cv2.morphologyEx(cv2.morphologyEx(v,cv2.MORPH_CLOSE,np.ones((3,3),'uint8')),cv2.MORPH_OPEN,np.ones((3,3),'uint8'));return v,red,wat
def foto(I):
    f=I.astype('float32');g=f.mean(2);m=cv2.blur(g,(11,11));sd=np.sqrt(np.maximum(cv2.blur(g*g,(11,11))-m*m,0));sm=cv2.GaussianBlur(f,(0,0),2.6);B,G,R=sm[...,0],sm[...,1],sm[...,2];lum=sm.mean(2)
    c=((lum<53)|((lum<68)&(sd>8.5)&(G-R<19))|((lum<88)&(sd>15)&(G-R>2))).astype('uint8')
    c=cv2.morphologyEx(c,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(5,5)));c=cv2.morphologyEx(c,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(9,9)))
    n,l,st,_=cv2.connectedComponentsWithStats(c);ok=np.zeros(n,'uint8');ok[1:]=st[1:,4]>6*16;return ok[l],lum,sd
if __name__=='__main__':
  for t in TILES:
    v,red,wat=lidar(t);I=cv2.imread(f'p{t}.jpg');c,lum,sd=foto(I)
    np.savez_compressed(f'veg{t}.npz',hi=v[::-1],lo=np.zeros_like(v),bl=red[::-1],wa=wat[::-1],can=c[::-1]);print(t,'lidar',v.mean().round(3),'foto',c.mean().round(3))
    o=2*MG;q=cv2.resize(v[o:-o,o:-o],(I.shape[1],I.shape[0]),interpolation=0);V=I.copy()
    for m,k in((q,(0,140,255)),(c,(0,255,255))):
        cs,_=cv2.findContours(m,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);cv2.drawContours(V,cs,-1,k,2)
    cv2.imwrite(f'mk{t}.jpg',V)
