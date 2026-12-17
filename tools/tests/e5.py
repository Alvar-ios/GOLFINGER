from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);n=[]
    c=b.new_context(viewport={'width':390,'height':780},has_touch=True,is_mobile=True,device_scale_factor=3);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/cdn.jsdelivr.net/**',lambda r:r.fulfill(path='node_modules/three/build/three.min.js',content_type='text/javascript'))
    pg.goto('http://127.0.0.1:8765/index.html',wait_until='domcontentloaded');pg.wait_for_function('window.lab',timeout=60000);pg.evaluate('lab.pause(1);lab.loadTile("A").then(()=>1)')
    q=pg.evaluate;q("document.body.classList.remove('new');window._r=lab.ren.render;lab.startHole(16);lab.teeOff();lab.ren.setPixelRatio(3)")
    for e in (('max','pd','rust','blade'),('low','cav','chrome','mallet'),('std','blade','rust','blade')):
        q("Object.assign(lab.cfg.eq,{wood:'%s',iron:'%s',wedge:'%s',putt:'%s'});lab.refit();0"%e)
        for i in (0,1,2,4,8,9):
            q("lab.ren.render=()=>{};0");q("lab.startHole(16);lab.teeOff()") if i==0 else q(f"lab.setSpot({'0,372' if i==9 else '58,175'},0)");q(f"lab.setClub({i});lab.toAddr()");adv(pg,.9,.05);q("lab.ren.render=window._r;0");adv(pg,.001,.001);f=f'y{e[0]}{i}';pg.screenshot(path=f'shots/{f}.png',clip=dict(x=145,y=335,width=110,height=100));n.append(f)
    sheet('Y',n,260,236,6);print(errs[:4]);b.close()
