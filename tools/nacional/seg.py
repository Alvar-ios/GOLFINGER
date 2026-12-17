import json
from geo import *
R=cv2.imread('rot.png');M=cv2.imread('map.png');Hh,Ww=R.shape[:2]
P=lambda x,f:(int(round((x-X0)*S)),int(round((F1-f)*S)))
def box(x0,x1,f0,f1):
    m=np.zeros((Hh,Ww),'uint8');a=P(x0,f1);b=P(x1,f0);m[a[1]:b[1],a[0]:b[0]]=255;return m
def clean(m,o,c):
    k=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,k(c));return cv2.morphologyEx(m,cv2.MORPH_OPEN,k(o))
def polys(m,mina,sm=3,eps=.35):
    m=(cv2.GaussianBlur(m,(0,0),sm*S/2)>127).astype('uint8');cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);out=[]
    for c in cs:
        if cv2.contourArea(c)<mina*S*S:continue
        q=cv2.approxPolyDP(c,eps*S,True)[:,0,:];out.append([[round(X0+(a+.5)/S,1),round(F1-(b+.5)/S,1)] for a,b in q])
    return sorted(out,key=len,reverse=True)
hsv=cv2.cvtColor(cv2.GaussianBlur(R,(0,0),2),cv2.COLOR_BGR2HSV);h,s,v=cv2.split(hsv);b,g,rr=[c.astype(int) for c in cv2.split(cv2.GaussianBlur(R,(0,0),2))]
# bunkers: arena clara y cálida en la foto
sand=((v>165)&(s<75)&(rr>b+12)).astype('uint8')*255
B=[]
for x0,x1,f0,f1 in [(-28,-11,368,384),(-28,-15,400,412),(-9,-1,411,418),(5,15,396,413),(8,28,375,399),(34,54,355,377),(80,96,207,226)]:
    c=polys(clean(sand&box(x0,x1,f0,f1),3,9),3,1.2,.2);B+=c[:1];print('bunker',(x0,f0),[len(c[0])] if c else None)
# lago: masa oscura (y la punta norte, verde, por el mapa oficial)
w=((v<62)).astype('uint8')*255&box(-25,60,70,375);W1=polys(clean(w,9,31),800,2.2,.35)[:1]
mh,ms,mv=cv2.split(cv2.cvtColor(cv2.GaussianBlur(M,(0,0),1.5),cv2.COLOR_BGR2HSV))
w2=((mh>90)&(mh<115)&(ms>90)).astype('uint8')*255&box(-30,60,70,375);W2=polys(clean(w2,9,41),800,2,.35)[:1]
# calle y green del mapa oficial: verde amarillento claro
mb,mg,mr=[c.astype(int) for c in cv2.split(cv2.GaussianBlur(M,(0,0),1.5))]
fw=((mh>28)&(mh<40)&(ms>120)&(mv>150)).astype('uint8')*255&box(20,100,95,375);FW=polys(clean(fw,17,23),800,3,.4)[:1]
gm=((mh>26)&(mh<38)&(ms>95)&(mv>195)).astype('uint8')*255&box(-16,14,365,406);GR=polys(clean(gm,9,15),200,2,.3)[:1]
print('lago foto',len(W1[0]),'lago mapa',len(W2[0]),'calle',[len(x) for x in FW],'green',[len(x) for x in GR])
json.dump(dict(B=B,W1=W1,W2=W2,FW=FW,GR=GR),open('seg.json','w'))
I=R.copy()
def dr(I,ps,c,t=2):
    for p in ps:cv2.polylines(I,[np.array([P(*q) for q in p],'int32')],True,c,t,cv2.LINE_AA)
for J in (I,):
    dr(J,W1,(255,160,0));dr(J,W2,(255,255,0),1);dr(J,FW,(0,255,255));dr(J,GR,(0,0,255));dr(J,B,(255,0,255))
a=P(-60,430);b_=P(120,60);cv2.imwrite('ov1.jpg',I[a[1]:b_[1],a[0]:b_[0]])
