# búnkeres: se recortan de la ortofoto a partir de un punto de cada uno; los del otro recorrido (amarillo), solos
import cv2,numpy as np,json
from get_ccv import *
from ccdata import *
K=4
def sandmask(I):
    f=cv2.GaussianBlur(I,(0,0),1.1).astype(int);B,G,R=f[...,0],f[...,1],f[...,2];return ((R>150)&(G>146)&(B>128)&(R-B<46)&(abs(R-G)<16)).astype('uint8')
def poly(m,x0,f1):
    m=(cv2.GaussianBlur(m.astype('float32'),(0,0),3.2)>.5).astype('uint8');cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    if not cs:return None
    c=max(cs,key=cv2.contourArea)[:,0];n=max(9,int(cv2.arcLength(c[:,None],True)/K/2.2));i=np.linspace(0,len(c),n,endpoint=False).astype(int);return [[round(x0+(a+.5)/K,2),round(f1-(b+.5)/K,2)] for a,b in c[i]]
if __name__=='__main__':
  OUT={};
  for t,(x0,x1,f0,f1) in TILES.items():
      I=cv2.imread(f'p{t}.jpg');M=sandmask(I);H,Wd=M.shape
      for n in MINE[t]:
          L=[]
          for o,s in BK[n]:
              x,f=W(n,o,s);cx,cy=int((x-x0)*K),int((f1-f)*K);r=34*K;a,b,c,d=max(0,cx-r),min(Wd,cx+r),max(0,cy-r),min(H,cy+r);q=cv2.morphologyEx(M[c:d,a:b],cv2.MORPH_OPEN,cv2.getStructuringElement(2,(9,9)));_,l=cv2.connectedComponents(q);k=l[cy-c,cx-a]
              if k==0:
                  yy,xx=np.where(l>0);j=np.argmin((yy-cy+c)**2+(xx-cx+a)**2);dd=np.hypot(yy[j]-cy+c,xx[j]-cx+a)/K;k=l[yy[j],xx[j]];
                  if dd>4:print('!! sin arena',n,o,s,round(dd,1));continue
              z=(l==k).astype('uint8');z=cv2.morphologyEx(z,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(15,15)));p=poly(z,x0+a/K,f1-c/K);ar=z.sum()/K/K;L.append(p);print(n,(o,s),'m2',round(ar),end=' | ')
              if ar>420:print('  <-- grande',end='')
          L+=[[list(map(float,W(n,o,s))) for o,s in q] for q in BP.get(n,[])];OUT[n]=L
      print()
  json.dump(OUT,open('sand.json','w'))
