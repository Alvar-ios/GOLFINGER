from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);n=[]
    c=b.new_context(viewport={'width':390,'height':780},has_touch=True,is_mobile=True,device_scale_factor=3);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/cdn.jsdelivr.net/**',lambda r:r.fulfill(path='node_modules/three/build/three.min.js',content_type='text/javascript'))
    pg.goto('http://127.0.0.1:8765/index.html',wait_until='domcontentloaded');pg.wait_for_function('window.lab',timeout=60000);pg.evaluate('lab.pause(1);Promise.all(["C"].map(k=>lab.loadTile(k))).then(()=>1)')
    q=pg.evaluate;q("document.body.classList.remove('new');window._r=lab.ren.render;lab.startHole(12);lab.teeOff();lab.ren.setPixelRatio(3)")
    for st in (1,2):
        q(f"lab.cfg.set={st};lab.apply()")
        for i in (0,1,2,4,7,8,9):
            q("lab.ren.render=()=>{};0");q(f"lab.setSpot({'-9,-28' if i==9 else '82,100'},0)") ;q(f"lab.setClub({i});lab.toAddr()");adv(pg,.9,.05);q("lab.ren.render=window._r;0");adv(pg,.001,.001);pg.screenshot(path=f'shots/s{st}{i}.png',clip=dict(x=150,y=340,width=100,height=90));n.append(f's{st}{i}')
    sheet('S',n,220,198,7)
    q("lab.ren.setPixelRatio(1);lab.cfg.hud=1;lab.apply();lab.ren.render=()=>{};lab.setSpot(124,146,0);lab.setClub(5);lab.WN={v:22,d:210};lab.toAddr();0");adv(pg,1,.05);q("lab.hit(1,1,-3,.1)")
    for i in range(120):
        if q("!!(lab.res&&lab.res.shown)"):break
        adv(pg,.1,.02)
    q("document.getElementById('card').classList.add('full')");adv(pg,.1,.05);q("lab.ren.render=window._r;0");adv(pg,.01,.01);pg.wait_for_timeout(400);pg.screenshot(path='shots/cardfull.png')
    q("lab.cfg.hud=0;lab.apply();lab.ren.render=()=>{};const g=lab.HOLES[12].gc;lab.setSpot(g[0]+20,g[1]+12,0);lab.toAim();lab.WN={v:30,d:90};0");adv(pg,1.5,.05);q("lab.ren.render=window._r;0");adv(pg,.1,.05);pg.wait_for_timeout(400);pg.screenshot(path='shots/flag.png')
    sheet('F',['cardfull','flag'],520,1040,2);print(errs[:5]);b.close()
