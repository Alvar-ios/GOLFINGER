# vistas de Banff: python3 bfv.py salida "1,2,3" modo(tee|aim|fly|green) 
import sys,json,time,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image
A=['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']
from kk import LIB,img,hoja
errs=[]
TP=dict([(h,t) for t,v in dict(NA=[13,14,15,16],NB=[12,17],NC=[11,18],ND=[1,2,10],NE=[8,9],NF=[7],NG=[3,4,5],NH=[6]).items() for h in v])
def abre(b,hs,W=390,H=844,tee='blancas',dpr=1,lang='es',extra='{}'):
    c=b.new_context(viewport=dict(width=W,height=H),device_scale_factor=dpr);c.route('**/*.supabase.co/**',lambda r:r.abort());c.add_init_script("localStorage.setItem('golfPruL',HUELLA);localStorage.setItem('golfPru',JSON.stringify({bf:1}));localStorage.setItem('golpeo',JSON.stringify(Object.assign({lang:'%s',tee:'%s',bien:1,tu:1,shots:9,nvE:1,eqv:1,campo:'z',chv:1,xrG:1},%s)))"%(lang,tee,extra))
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append('ERR '+str(e)[:400]));pg.on('console',lambda m:errs.append(m.text[:500]) if m.type in('error',) and 'ERR_FAILED' not in m.text and '404' not in m.text else None)
    pg.goto('http://localhost:8765/');pg.wait_for_function('()=>window.lab&&lab.loadTile',timeout=60000);pg.wait_for_timeout(600)
    for t in sorted({TP[h] for h in hs}):
        t0=time.time();pg.evaluate(f"lab.loadTile('{t}').then(()=>1)");print(t,'construida en',round(time.time()-t0,1),'s')
    pg.evaluate('()=>{'+LIB+';lab.pause(1);return 1}');return pg
if __name__=='__main__':
    out=sys.argv[1];hs=[int(x) for x in sys.argv[2].split(',')];modo=sys.argv[3] if len(sys.argv)>3 else 'tee';W,H=(844,520) if 'ancho' in sys.argv else (390,844)
    with sync_playwright() as p:
        b=p.chromium.launch(args=A);pg=abre(b,hs,W,H);ev=pg.evaluate;ims=[]
        def snap():
            pg.screenshot(path='shots/_p.png');ims.append(Image.open('shots/_p.png').convert('RGB'))
        for h in hs:
            ev(f"lab.loadTile('{TP[h]}').then(()=>{{lab.startHole({600+h})}})")
            if modo=='tee':
                for i in range(3):ev("lab.frame(.05)")
                snap();print(h,ev("JSON.stringify(lab.ren.info.render)"))
            elif modo=='aim':
                ev("lab.teeOff()")
                for i in range(30):ev("lab.frame(.05)")
                pg.wait_for_timeout(250);snap()
            elif modo=='fly':
                e=0
                for t in(.1,3.5,7,10.5):
                    for i in range(round((t-e)/.1)):ev("lab.frame(.1)")
                    e=t;snap()
        print(errs[:6]);b.close()
    hoja(ims,out,4 if modo=='fly' else None)
