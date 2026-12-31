# pintura del suelo a 2 m por píxel: la foto pasada a manchas lisas de pocos colores, para el estilo del juego
import numpy as np,cv2
from scipy.ndimage import gaussian_filter as gf
from cfg import *
from util import XX0,FF0
import util
R=1;H,W=2050,2500
fill=lambda ps:util.fill(ps,1)
P=lambda p:util.P(p,1)
from pbdata import COURSE,FE,FWS,GREENS,TEES,BKS
M=np.load('mar.npz');Q=np.load('fot.npz');T=np.load('terr.npz');I=Q['I'].astype('float32');nd=Q['nd'];half=lambda a:cv2.resize(np.asarray(a).astype('float32'),(W,H),interpolation=cv2.INTER_AREA)
I=half(I);nd=half(nd);h=T['h'].reshape(H,2,W,2).max((1,3));sea,cos=[half(M[k])>.5 for k in('sea','cos')];dsea,CM,sl=[half(M[k]) for k in('dsea','CM','sl')]
b=lambda a,s=1.1:cv2.GaussianBlur(a.astype('float32'),(0,0),s)
r,g,bl=[b(I[...,i]) for i in range(3)];nd=b(nd);lum=(r+g+bl)/3;ss=lambda a,c,x:np.clip((x-a)/(c-a),0,1)
bld=fill([f['pts'] for f in FE if f['kind']=='building' and len(f['pts'])>3])>127
can=cv2.dilate(((h>2.2)&~bld).astype('uint8'),np.ones((3,3),'uint8'));can=cv2.morphologyEx(can,cv2.MORPH_CLOSE,np.ones((5,5),'uint8'))
hw=[f for f in FE if f['kind']=='road' and f['tags'].get('highway') in('primary','secondary','tertiary','residential','unclassified','service','trunk')]
rd=np.zeros((H,W),'uint8')
for f in hw:cv2.polylines(rd,[P(f['pts'])],False,255,int((5 if f['tags']['highway']=='service' else 8)*R),cv2.LINE_AA,3)
pk=fill([f['pts'] for f in FE if f['kind']=='parking']);rd=np.maximum(rd,pk)
tenis=fill([f['pts'] for f in FE if f['kind']=='pitch' and len(f['pts'])>3])/255.;pool=fill([f['pts'] for f in FE if f['kind']=='pool' and len(f['pts'])>3])/255.
own=fill(FWS+GREENS+TEES+BKS)>127
K=dict(cesped=(.37,.66,.27),seco=(.83,.74,.44),bosque=(.33,.47,.25),arena=(1.,.965,.87),roca=(.80,.69,.52),asfalto=(.63,.64,.67),hielo=(.50,.60,.33),tierra=(.72,.60,.42),pista=(.36,.66,.58),agua=(.30,.82,.93),mar=(.20,.52,.62))
w={k:np.zeros((H,W),'float32') for k in K}
w['cesped']=ss(.17,.27,nd)*1.0;w['seco']=ss(.26,.14,nd)*ss(14,34,r-bl)*ss(205,180,lum)*1.0;w['tierra']=ss(.12,.02,nd)*ss(24,46,r-bl)*.9
w['asfalto']=(rd>127)*3.;w['arena']=ss(196,214,lum)*(cos|(CM>127)|(dsea<60))*2.2
w['roca']=cos*(.45+ss(.25,.55,sl)*.7);w['hielo']=cos*ss(.10,.20,nd)*1.3;w['bosque']=can*1.5;w['cesped'][own]=4;w['cesped']+=.12;w['mar']=sea*9.
w['pista']=tenis*6;w['agua']=pool*9
for k in w:
    if k not in('mar','agua'):w[k]=b(w[k],1.3)
A=np.stack(list(w.values()),-1);A=A**3.2;A/=A.sum(-1,keepdims=True)+1e-9;C=A@np.array(list(K.values()),'float32')
# el mar: turquesa en la orilla y sobre la arena de Carmel, azul hondo fuera y manchas de kelp donde las enseña la foto
gs=lambda a,q:cv2.GaussianBlur(a.astype('float32'),(0,0),q);d_=np.clip(-dsea,0,None);mx=lambda a,b_,t:a*(1-t[...,None])+np.array(b_,'float32')*t[...,None]
fr=np.arange(H)[:,None]-150;xs=np.arange(W)[None]-100;ok=(sea&(lum>8)).astype('float32');G2=gs(np.where(sea,g-r,0),9)/np.maximum(gs(sea.astype('float32'),9),.05);L2=gs(np.where(sea,np.minimum(lum,120),0),7)/np.maximum(gs(sea.astype('float32'),7),.05)
S_=np.zeros((H,W,3),'float32')+np.array((.40,.86,.86),'float32');S_=mx(S_,(.20,.66,.82),ss(2,34,d_));S_=mx(S_,(.10,.47,.72),ss(24,150,d_));S_=mx(S_,(.33,.82,.80),ss(38,86,G2)*.85*ss(320,120,d_))
bay=ss(330,480,fr)*ss(1500,1350,xs)*ss(60,150,xs);S_=mx(S_,(.10,.40,.50),ss(74,58,L2)*bay*.62*ss(6,26,d_))
S_=np.stack([gs(S_[...,i],3) for i in range(3)],-1);C=np.where(sea[...,None],S_,C)
cz=lambda a:cv2.resize((np.clip(a,0,100)*2.55).astype('uint8'),(W//4,H//4),interpolation=cv2.INTER_AREA)[::-1]
cv2.imwrite('costa.webp',cv2.merge([cz(d_)*0,cz(dsea),cz(d_)]),[cv2.IMWRITE_WEBP_QUALITY,82])
C=cv2.resize(C,(W//2,H//2),interpolation=cv2.INTER_AREA);cv2.imwrite('suelo.png',(C[::-1,:,::-1]*255).clip(0,255).astype('uint8'));cv2.imwrite('suelo.jpg',(C[::-1,:,::-1]*255).clip(0,255).astype('uint8'),[cv2.IMWRITE_JPEG_QUALITY,78]);import os;print(C.shape,os.path.getsize('suelo.jpg'));cv2.imwrite('suelo.webp',(C[::-1,:,::-1]*255).clip(0,255).astype('uint8'),[cv2.IMWRITE_WEBP_QUALITY,72]);print('suelo',os.path.getsize('suelo.webp'),'costa',os.path.getsize('costa.webp'))
np.savez_compressed('pinta.npz',can=can,bld=bld,rd=rd,play=(A[...,3]>.5)&(sl<.35)&cos)
