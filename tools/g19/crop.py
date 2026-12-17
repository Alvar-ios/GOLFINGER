from get import *
import sys
D=cv2.imread('oD.jpg');E=cv2.imread('oE.jpg')
def crop(n,a,b,c,d,z,s=20,src=None):
    I,x0,f1=(D,340,865) if src!='E' else (E,730,1010)
    J=I[int((f1-d)*4):int((f1-c)*4),int((a-x0)*4):int((b-x0)*4)];J=cv2.resize(J,None,fx=z/4,fy=z/4,interpolation=cv2.INTER_CUBIC if z>4 else cv2.INTER_AREA);cv2.imwrite(n,grid(J,a,d,z,s))
