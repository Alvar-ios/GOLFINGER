# vistas de los hoyos del Recorrido Negro: python3 kk.py salida "1,2,3" modo(tee|aim|fly|libre) [xm]
import sys,json,time,base64,io
from vt import *
from PIL import Image
T={**{h:'KK' for h in(1,2,7,8,9)},**{h:'KL' for h in(3,4,5,6)},**{h:'KM' for h in(10,11,12,16,17,18)},**{h:'KN' for h in(13,14,15)}}
LIB='''window.vista=(x,f,h,lx,lf,lh,fov=55)=>{const g=lab.C16,at=(a,b)=>Math.max(g.f.H(a,b),g.f.wet(a,b)?g.f.lvl(a,b):-99),c=lab.cam;const o=c.fov;c.fov=fov;c.updateProjectionMatrix();const w=lab.C16.root.parent;w.updateMatrixWorld();const p1=lab.cup.p.position.clone().set(x,at(x,f)+h,-f).applyMatrix4(w.matrixWorld),p2=p1.clone().set(lx,at(lx,lf)+lh,-lf).applyMatrix4(w.matrixWorld);c.position.copy(p1);c.lookAt(p2);c.updateMatrixWorld();if(window._sky)_sky();lab.ren.render(lab.scene,c);const u=lab.ren.domElement.toDataURL('image/jpeg',.9);c.fov=o;c.updateProjectionMatrix();return u}'''
def abre(b,hs,W=390,H=844,xm=False,lang='es',tee='blancas',pru='{cc:1}',dpr=1):
    pg=mkv(b,W,H,dpr,tiles=tuple(sorted({T[h] for h in hs})),init="localStorage.setItem('golfNormal','%s');localStorage.setItem('golfPru',JSON.stringify(%s));localStorage.setItem('golpeo',JSON.stringify({lang:'%s',tee:'%s'}))"%('0' if xm else '1',pru,lang,tee))
    pg.evaluate('()=>{'+LIB+';return 1}');return pg
def img(u):return Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB')
def hoja(ims,out,c=None,q=88):
    W,H=ims[0].size;c=min(len(ims),c or(6 if W<800 else 3));r=(len(ims)+c-1)//c;o=Image.new('RGB',(W*c,H*r))
    for i,m in enumerate(ims):o.paste(m,(W*(i%c),H*(i//c)))
    o.save(out,quality=q);print(out,o.size)
if __name__=='__main__':
    out=sys.argv[1];hs=[int(x) for x in sys.argv[2].split(',')];modo=sys.argv[3] if len(sys.argv)>3 else 'tee';xm='xm' in sys.argv
    with sync_playwright() as p:
        b=p.chromium.launch(args=A);t0=time.time();pg=abre(b,hs,xm=xm);print('cargado',round(time.time()-t0,1),errs[:3]);ev=pg.evaluate;ims=[]
        def snap():
            pg.screenshot(path='shots/_k.png');ims.append(Image.open('shots/_k.png').convert('RGB'))
        for h in hs:
            ev(f"lab.startHole({300+h})")
            if modo=='tee':
                for i in range(3):ev("lab.frame(.05)")
                snap();print(h,ev("JSON.stringify(lab.ren.info.render)"))
            elif modo=='aim':
                ev("lab.teeOff()")
                for i in range(30):ev("lab.frame(.05)")
                pg.wait_for_timeout(250);snap()
            elif modo=='fly':
                e=0
                for t in(.1,4,8,11.5):
                    for i in range(round((t-e)/.1)):ev("lab.frame(.1)")
                    e=t;snap()
        print(errs[:6]);b.close()
    hoja(ims,out,4 if modo=='fly' else None)
