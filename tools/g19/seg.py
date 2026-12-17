from get import *
import numpy as np,os
K=4
TILES=dict(D=(325,840,215,900),E=(725,1055,690,1005))
for t,(a,b,c,d) in TILES.items():
    f=f'p{t}.jpg'
    if not os.path.exists(f):ortho(f,437000+a,4481700+c,437000+b,4481700+d,4)
def load(t):return cv2.imread(f'p{t}.jpg')
def grass(I):
    J=cv2.GaussianBlur(I,(0,0),3.2).astype(float);b,g,r=J[...,0],J[...,1],J[...,2];m=((g-r>7)&(g-b>6)&(g>52)).astype('uint8')
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))
    n,l,s,_=cv2.connectedComponentsWithStats(m);k=np.zeros(n,'uint8');k[1:]=s[1:,4]>120*16;m=k[l]
    q=cv2.GaussianBlur(m.astype('float32'),(0,0),7);return (q>.5).astype('uint8')
def seed(I,x0,f1,pts,tol,sig=1.2):
    J=cv2.GaussianBlur(I,(0,0),sig);o=[]
    for x,f in pts:
        m=np.zeros((I.shape[0]+2,I.shape[1]+2),'uint8');cv2.floodFill(J.copy(),m,(int((x-x0)*K),int((f1-f)*K)),0,(tol,)*3,(tol,)*3,8|(255<<8)|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE)
        m=(m[1:-1,1:-1]>0).astype('uint8');m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)));n,l=cv2.connectedComponents(m);k=l[int((f1-f)*K),int((x-x0)*K)];m=(l==k).astype('uint8') if k else m;c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);m[:]=0
        if c:cv2.drawContours(m,[max(c,key=cv2.contourArea)],-1,1,-1)
        o.append(m)
    return o
GR=dict(D={1:(765,675),3:(790,866),4:(528,452),5:(705,812),6:(370,565),7:(628,783),8:(400,392),9:(415,278),'p1':(358,495),'p2':(368,452),'pg':(425,222)},E={2:(998,952),3:(790,866)})
BK=dict(D=[(748,674),(782,666),(768,645),(776,653),(588,565),(636,578),(602,659),(605,621),(684,815),(696,799),(387,584),(352,576),(422,667),(419,652),(618,797),(617,761),(560,743),(572,717),(471,513),(424,492),(419,396),(544,460),(629,455),(428,612),(372,485),(825,888),(812,872)],E=[(995,936),(825,888),(812,872)])
if __name__=='__main__':
    for t,(a,b,c,d) in TILES.items():
        I=load(t);g=grass(I);V=I.copy()
        cs,_=cv2.findContours(g,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);cv2.drawContours(V,cs,-1,(0,255,255),3)
        gs=seed(I,a,d,GR[t].values(),13);bs=seed(I,a,d,BK[t],40)
        for k,m in zip(GR[t],gs):print(t,'green',k,round(m.sum()/16),end=' m2; ');cs,_=cv2.findContours(m,0,1);cv2.drawContours(V,cs,-1,(0,0,255),3)
        print()
        for k,m in zip(BK[t],bs):print('b',k,round(m.sum()/16),end='; ');cs,_=cv2.findContours(m,0,1);cv2.drawContours(V,cs,-1,(255,0,255),3)
        print();cv2.imwrite(f's{t}.jpg',cv2.resize(grid(V,a,d,4,50),None,fx=.72,fy=.72,interpolation=cv2.INTER_AREA))
