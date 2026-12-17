from hl import *
from h2 import PLAY
with sync_playwright() as p:
    b=p.chromium.launch(args=A)
    # abierto como archivo suelto, sin servidor: todo va dentro del HTML
    c=b.new_context(viewport={'width':390,'height':780},has_touch=True,is_mobile=True);pg=c.new_page()
    pg.on('console',lambda m:errs.append(m.text[:300]) if m.type in('error','warning') and 'stall' not in m.text else None);pg.on('pageerror',lambda e:errs.append('PE '+str(e)))
    pg.route('**/fonts.g*/**',lambda r:r.abort());pg.route('**/cdn.jsdelivr.net/**',lambda r:r.fulfill(path='node_modules/three/build/three.min.js',content_type='text/javascript'))
    import shutil,os;os.makedirs('/tmp/solo',exist_ok=True);shutil.copy('index.html','/tmp/solo/Golfinger.html')
    pg.goto('file:///tmp/solo/Golfinger.html',wait_until='domcontentloaded');pg.wait_for_function('window.lab',timeout=60000);q=pg.evaluate;t0=time.time();q('lab.pause(1);Promise.all(["A","B","C","D","E"].map(k=>lab.loadTile(k))).then(()=>1)');print('archivo suelto: bloques',q('Object.keys(lab.TL).join()'),round(time.time()-t0,1),'s',errs[:3])
    def fast(t,dt=1/30):q("([n,d])=>{const r=lab.ren.render;lab.ren.render=()=>{};for(let i=0;i<n;i++)lab.frame(d);lab.ren.render=r;lab.frame(d)}",[max(1,round(t/dt)),dt])
    q("document.body.classList.remove('new')");pg.tap('#bJug');pg.tap('[data-h=c]');time.sleep(1)
    for i in range(18):
        print('hoyo',q("[lab.HN,lab.S.ph,lab.RND.all]"));pg.tap('#iG');time.sleep(1);fast(.5)
        print('  ',q("(()=>{const r=lab.ren.render;lab.ren.render=()=>{};const o=("+PLAY+")({e:.8});lab.ren.render=r;return o})()"));fast(1);pg.screenshot(path=f'shots/r{i}.png');print('  ',q("[document.getElementById('eN').textContent,document.getElementById('eS').textContent,document.getElementById('eR').innerText.replace(/\\n+/g,' '),document.getElementById('eA').textContent]"))
        if i<17:pg.tap('#eA');time.sleep(1.6);fast(.3)
        else:time.sleep(1.8);fast(.3);print('  tarjeta',q("[document.body.className,JSON.stringify(lab.cfg.last)]"));pg.screenshot(path='shots/rk.png');pg.fill('#tjN','Álvaro');time.sleep(.6);pg.screenshot(path='shots/rk2.png');pg.tap('#tjA');time.sleep(1.6);fast(.3)
    print('otra vuelta',q("[lab.HN,lab.S.ph,JSON.stringify(lab.RND)]"));pg.tap('#iB');time.sleep(1);fast(.2);pg.screenshot(path='shots/rm.png');print(q("[document.body.className,document.getElementById('h16').textContent,document.getElementById('vc').textContent]"))
    print('13-15 fuera:',q("(()=>{lab.startHole(15);const f=lab.C16.f;return{tapia14:f.out(-170,100),detras15:f.out(222,-175),derecha15:f.out(40,-230),calle15:f.out(20,-140),lago:f.surf(40,10),detras13:f.out(60,262)}})()"))
    print('16/17 izq. del lago:',q("[16,17].map(h=>{lab.startHole(h);return lab.C16.f.out(-25,200)})"))
    for h,x,f,a in((13,-5,10,1.5),(17,-25,200,1.45)):
        q(f"lab.startHole({h});lab.teeOff();lab.setSpot({x},{f});lab.P={{...lab.P,a:{a}}};lab.setClub(8);lab.toAddr()");fast(.8);q("lab.hit(.9,0,0,0,0)")
        print(h,q("(()=>{const r=lab.ren.render;lab.ren.render=()=>{};let k=0;while(lab.ball&&lab.ball.mode!=='water'&&k++<900)lab.frame(1/60);const m=lab.ball&&lab.ball.mode;k=0;while(!['addr','aim'].includes(lab.S.ph)&&k++<400)lab.frame(1/30);lab.ren.render=r;return[m,lab.res.msg,lab.lie,lab.P.x.toFixed(1),lab.P.f.toFixed(1),lab.RD.n]})()"))
    g=mk(b,844,390,True);g.evaluate("document.getElementById('bJug').click()");adv(g,.3,.1);g.screenshot(path='shots/r4.png');g.evaluate("lab.startHole(15)");adv(g,4,.25);g.screenshot(path='shots/rb.png')
    print(errs[:5]);sheet('R1',['r0','r3','r8','r9','rk','rk2','rm'],390,780,7);sheet('R2',['r4','rb'],844,390,2);b.close()
