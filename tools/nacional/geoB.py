# bloque 13-15: X = este, F = norte, origen en E 437000, N 4481700
import numpy as np,cv2,geo
E0,N0=437000.0,4481700.0;k=4;x0,x1,f0,f1=-215,245,-260,310
o=cv2.imread('oB.jpg');a=o[int((4482015-(N0+f1))*4):int((4482015-(N0+f0))*4),int((E0+x0-436780)*4):int((E0+x1-436780)*4)]
import re
def loadz(f):
    L=open(f,errors='ignore').read().split('\n');i=[q for q,l in enumerate(L) if l.startswith('ncols')][0];h={l.split()[0]:float(l.split()[1]) for l in L[i:i+5]};n=int(h['ncols']);m=int(h['nrows']);v=[]
    for l in L[i+5:]:
        if l.startswith('--'):break
        try:v+=[float(q) for q in l.split()]
        except ValueError:continue
    return np.array(v[:n*m]).reshape(m,n),h
Z,HD=loadz('zB.asc')
def height(X,F):
    E=E0+X;N=N0+F;return cv2.remap(Z,((E-HD['xllcorner'])/5-.5).astype('float32'),((HD['yllcorner']+HD['nrows']*5-N)/5-.5).astype('float32'),cv2.INTER_CUBIC)
def grid(I,a,b,c,d,z,s):
    J=I[int((f1-d)*k):int((f1-c)*k),int((a-x0)*k):int((b-x0)*k)];J=cv2.resize(J,None,fx=z/k,fy=z/k,interpolation=cv2.INTER_CUBIC if z>k else cv2.INTER_AREA)
    for x in range(int(np.ceil(a/s)*s),b,s):q=int((x-a)*z);cv2.line(J,(q,0),(q,J.shape[0]),(255,200,60),1);cv2.putText(J,str(x),(q+2,13),0,.45,(0,255,255),1,cv2.LINE_AA)
    for y in range(int(np.ceil(c/s)*s),d,s):q=int((d-y)*z);cv2.line(J,(0,q),(J.shape[1],q),(255,200,60),1);cv2.putText(J,str(y),(2,q-2),0,.45,(0,255,255),1,cv2.LINE_AA)
    return J
def warp(f,A,G):
    m=cv2.imread(f);W,H=(x1-x0)*k,(f1-f0)*k;px,py=np.meshgrid(np.arange(W),np.arange(H));X=x0+(px+.5)/k;F=f1-(py+.5)/k
    p=complex(*(np.array(A[1],float)-A[0]));g=complex(G[1][0]-G[0][0],-(G[1][1]-G[0][1]));q=g/p;print(f,'m/px',round(abs(q),4),'giro',round(float(np.angle(q,deg=True)),1));Z_=((X-G[0][0])-1j*(F-G[0][1]))/q
    return cv2.remap(m,(Z_.real+A[0][0]).astype('float32'),(Z_.imag+A[0][1]).astype('float32'),cv2.INTER_CUBIC,borderValue=(255,255,255))
