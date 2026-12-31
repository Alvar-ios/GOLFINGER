# vistas libres: lista de (hoyo, x,f,h, lx,lf,lh, fov) en metros del campo
import sys,json
from pbv import *
from pbv import abre
sys.path.insert(0,'pb');import cfg
def toma(L,out,W=900,H=500,col=2,fr=14,q=88):
    with sync_playwright() as p:
        b=p.chromium.launch(args=A);pg=abre(b,[l[0] for l in L],W,H);ims=[]
        for h,*v in L:
            O=cfg.ORI[TP[h][1]];pg.evaluate(f"lab.loadTile('{TP[h]}').then(()=>{{lab.startHole({400+h})}})")
            for i in range(fr):pg.evaluate("lab.frame(.12)")
            x,f,a,lx,lf,la,fov=v;ims.append(img(pg.evaluate(f"vista({x-O[0]},{f-O[1]},{a},{lx-O[0]},{lf-O[1]},{la},{fov})")))
        print(errs[:5]);b.close()
    hoja(ims,out,col,q)
if __name__=='__main__':
    toma([(7,1000,655,7,1020,535,1,52),(8,1235,640,8,1364,730,2,60),(8,1150,560,28,1330,700,0,60),(18,600,985,6,430,1130,2,62),(18,330,1165,12,185,1221,1,60),(6,1130,860,14,1050,626,6,60),(9,1560,560,14,1679,450,0,60),(10,1735,420,18,1825,169,0,60),(17,672,1165,7,608,1027,1,55),(5,1000,1085,7,1110,946,1,58)],'shots/pbw1.jpg')
