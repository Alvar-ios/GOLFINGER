import sys,time
from playwright.sync_api import sync_playwright
errs=[]
def mk(p,w,h,touch,dpr=1):
    c=b.new_context(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch,device_scale_factor=dpr)
    pg=c.new_page();pg.on('console',lambda m:errs.append(m.text) if m.type in('error','warning') else None);pg.on('pageerror',lambda e:errs.append('PE '+str(e)))
    pg.route('**/cdn.jsdelivr.net/**',lambda r:r.fulfill(path='node_modules/three/build/three.min.js',content_type='text/javascript'))
    pg.goto('file:///home/claude/golf/index.html',wait_until='domcontentloaded');pg.wait_for_function('window.lab',timeout=60000)
    pg.evaluate('lab.pause(1);for(let i=0;i<40;i++)lab.S&&0');return pg
def adv(pg,t,dt=1/60):
    n=round(t/dt);pg.evaluate('([n,d])=>{const r=THREE.WebGLRenderer.prototype;for(let i=0;i<n;i++)lab.frame(d)}',[n,dt])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    t0=time.time()
    pg=mk(p,390,780,True)
    adv(pg,.5,1/20);pg.screenshot(path='shots/p0.png')
    pg.evaluate('lab.S.x=lab.S.max=.9;lab.S.y=.1');adv(pg,.2,1/30);pg.screenshot(path='shots/p1.png')
    pg.evaluate('lab.hit(1,1,-5,.1)');adv(pg,.05,1/60);pg.screenshot(path='shots/p2.png')
    adv(pg,.45,1/30);pg.screenshot(path='shots/p3.png');adv(pg,1.2,1/20);pg.screenshot(path='shots/p4.png');adv(pg,4.4,1/20);pg.screenshot(path='shots/p5.png')
    adv(pg,3.9,1/20);pg.screenshot(path='shots/p6.png')
    print('t',time.time()-t0)
    pg=mk(p,1100,620,False);adv(pg,.4,1/20);pg.screenshot(path='shots/d0.png')
    pg.evaluate('lab.S.x=lab.S.max=1');adv(pg,.2,1/30);pg.screenshot(path='shots/d1.png')
    pg.evaluate('lab.setClub(4)');pg.evaluate('lab.S.x=lab.S.max=.3');adv(pg,.2,1/30);pg.screenshot(path='shots/d2.png')
    pg.evaluate('lab.S.max=0;lab.S.x=0;lab.hit(1,1,0,0)');adv(pg,.06,1/60);pg.screenshot(path='shots/d3.png');adv(pg,2.5,1/20);pg.screenshot(path='shots/d4.png')
    pg.evaluate('lab.ball&&0');adv(pg,9,1/20);pg.evaluate('lab.setClub(9)');adv(pg,.6,1/20);pg.screenshot(path='shots/d5.png')
    pg.evaluate('lab.hit(.3,.42,0,0)');adv(pg,1.2,1/30);pg.screenshot(path='shots/d6.png')
    print(errs[:8]);b.close()
