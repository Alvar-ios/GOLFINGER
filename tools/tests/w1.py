from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;q("document.body.classList.remove('new')");n=[];print(errs[:4])
    def snap(x):pg.screenshot(path=f'shots/{x}.png');n.append(x)
    q("lab.ren._r=lab.ren.render;window.OFF=()=>lab.ren.render=()=>{};window.ON=()=>{lab.ren.render=lab.ren._r;lab.frame(1/60)}")
    def fly(t=None):
        q("OFF()")
        if t:adv(pg,t,1/30)
        else:
            for k in range(600):
                adv(pg,1/30,1/30)
                if q("!!(lab.res&&lab.res.shown)"):break
            adv(pg,.1,1/30)
        q("ON()");time.sleep(.3)
    q("lab.startHole(13);lab.teeOff();lab.setSpot(5,120,0);lab.toAim();OFF()");adv(pg,1,.05);q("ON()");snap('w0');print(q("[document.getElementById('cName').textContent,document.getElementById('cDist').textContent]"))
    bx=pg.locator('#poT').bounding_box();pg.touchscreen.tap(bx['x']+bx['width']-3,bx['y']+20);adv(pg,.3,.05);snap('w1');print(q("[lab.pos,document.getElementById('cDist').textContent]"))
    pg.tap('#go');adv(pg,1,.05);snap('w2');q("lab.toAim()");adv(pg,.6,.05)
    pg.touchscreen.tap(bx['x']+3,bx['y']+20);adv(pg,.3,.05);snap('w3');print(q("[lab.pos,document.getElementById('cDist').textContent]"));pg.tap('#go');adv(pg,1,.05);snap('w4')
    q("lab.hit(lab.sh()?lab.bsAt(Math.hypot(lab.cupL.x,lab.cupL.z)):1,1,0,0,0)");fly(1.6);snap('w5');fly();snap('w6')
    q("lab.menu();lab.enter('chip')");adv(pg,.9,.05);snap('w7');pg.touchscreen.tap(bx['x']+bx['width']-3,bx['y']+20);adv(pg,.3,.05);snap('w8')
    q("lab.menu();lab.enter('range')");adv(pg,.6,.05);snap('w9');r=pg.locator('#poT').bounding_box();pg.touchscreen.tap(r['x']+3,r['y']+15);adv(pg,.5,.05);snap('wa');print(q("lab.pos"));q("lab.hit(1,1,0,0,0)");fly();snap('wb')
    q("OFF()");adv(pg,2,.05);q("ON()");print('sigue',q("[lab.S.ph,lab.pos]"));time.sleep(.2);snap('wc')
    q("lab.menu();lab.enter('putt')");adv(pg,.9,.05);snap('wd');q("lab.toAddr()");adv(pg,.6,.05);q("lab.hit(.4,1,0,0,0)");fly(1);snap('we')
    q("lab.cfg.hand=-1;lab.apply();lab.menu();lab.startHole(13);lab.teeOff();lab.setPos(1)");adv(pg,.8,.05);pg.tap('#go');adv(pg,1,.05);snap('wf');q("lab.cfg.hand=1;lab.apply()")
    sheet('W1',n[:8],390,780,4);sheet('W2',n[8:],390,780,4);print(errs[:6]);b.close()
