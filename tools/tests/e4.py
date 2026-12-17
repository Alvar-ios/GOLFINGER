from hl import *
import sys
def big(b):
    c=b.new_context(viewport={'width':390,'height':780},device_scale_factor=2);pg=c.new_page();pg.route('**/cdn.jsdelivr.net/**',lambda r:r.fulfill(path='node_modules/three/build/three.min.js',content_type='text/javascript'));pg.goto('http://127.0.0.1:8765/index.html',wait_until='domcontentloaded');pg.wait_for_function('window.lab',timeout=60000);pg.evaluate('lab.pause(1);lab.ren.setPixelRatio(2)');return pg
K_=sys.argv[1].split(',')
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True) if len(sys.argv)<3 else big(b);q=pg.evaluate;n=[];q("lab.eqOpen();0")
    for k in K_:
        g,o=k.split(':');q(f"lab.cfg.eq.{g}='{o}';lab.eqShow('{g}');0");adv(pg,.6,.05)
        for i in range(3 if g=='putt' else 4):
            f=f'h{g}{o}{i}';pg.screenshot(path=f'shots/{f}.png',clip=dict(x=0,y=0,width=390,height=440));n.append(f);q("window._r=window._r||lab.ren.render;lab.ren.render=()=>{};0");adv(pg,2.88,.08);q("lab.ren.render=window._r;0");adv(pg,.02,.02)
        if g=='putt':n.append(n[-1])
    sheet('H',n,390,440,4);print(errs[:4]);b.close()
