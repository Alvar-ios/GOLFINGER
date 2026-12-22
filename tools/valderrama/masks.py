import cv2,numpy as np,sys
from get_va import *
for t in TILES:
    L=cv2.imread(f'l{t}.png').astype(int);L=cv2.medianBlur(L.astype('uint8'),5).astype(int);B,G,R=L[...,0],L[...,1],L[...,2]
    s=L.sum(2)
    eg=2*G-R-B;hi=((eg>12)&(s<400)).astype('uint8');lo=((G>=R-2)&(G>B+14)&(s>=400)).astype('uint8');bl=((R>G+45)&(R>B+35)).astype('uint8');wa=((B>R+45)&(B>G+8)).astype('uint8');hi=cv2.morphologyEx(hi,cv2.MORPH_CLOSE,np.ones((5,5),'uint8'))&(1-bl)
    np.savez_compressed(f'veg{t}.npz',hi=hi[::-1],lo=lo[::-1],bl=bl[::-1],wa=wa[::-1])
    v=np.zeros((*hi.shape,3),'uint8')+230;v[hi>0]=(60,110,40);v[lo>0]=(120,210,160);v[bl>0]=(60,60,230);v[wa>0]=(230,150,40);cv2.imwrite(f'mk{t}.png',v);print(t,hi.mean().round(2),lo.mean().round(2))
