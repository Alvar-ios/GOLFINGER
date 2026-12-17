from hl import *
import sys
mode=sys.argv[1]
def mk3(b):
    import hl
    c=b.new_context(viewport={'width':390,'height':780},has_touch=True,is_mobile=True,device_scale_factor=3);pg=c.new_page()
    pg.on('pageerror',lambda e:errs.append('PE '+str(e)+(e.stack or '')[:300]))
    pg.route('**/fonts.g*/**',lambda r:r.abort());pg.route('**/cdn.jsdelivr.net/**',lambda r:r.fulfill(path='node_modules/three/build/three.min.js',content_type='text/javascript'))
    pg.goto('http://127.0.0.1:8765/index.html',wait_until='domcontentloaded');pg.wait_for_function('window.lab',timeout=60000);pg.evaluate('lab.pause(1);Promise.all(["A","B","C"].map(k=>lab.loadTile(k))).then(()=>1)');return pg
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk3(b);q=pg.evaluate;n=[];q("document.body.classList.remove('new');lab.startHole(16);lab.teeOff();lab.ren.setPixelRatio(3)")
    for i in range(10):
        q(f"lab.setSpot({'-5,470' if i==9 else '-30,120'},0)") if i else None
        q("window._r=window._r||lab.ren.render;lab.ren.render=()=>{};0");q(f"lab.setClub({i});lab.toAddr()");adv(pg,.9,.05);q("lab.ren.render=window._r;0")
        poses={'addr':[0],'sw':[0,.12,.35,.75,-.15,-.5]}[mode]
        if mode=='sw' and i not in(0,4,9):continue
        for x in poses:
            if mode=='sw':q(f"lab.S.dx={x}")
            adv(pg,.001,.001);cl=dict(x=150,y=340,width=90,height=90) if mode=='addr' else dict(x=45,y=200,width=300,height=300)
            pg.screenshot(path=f'shots/z{i}_{x}.png',clip=cl);n.append(f'z{i}_{x}')
    sheet('Z'+mode,n,270 if mode=='addr' else 230,270 if mode=='addr' else 230,5 if mode=='addr' else 6);print(errs[:4]);b.close()
