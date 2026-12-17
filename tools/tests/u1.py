from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;q("document.body.classList.remove('new')");n=[];print(errs[:4])
    def snap(x):pg.screenshot(path=f'shots/{x}.png');n.append(x)
    q("lab.ren._r=lab.ren.render;window.OFF=()=>lab.ren.render=()=>{};window.ON=()=>{lab.ren.render=lab.ren._r;lab.frame(1/60)}")
    q("lab.startHole(10)");adv(pg,.6,.1);snap('u0')
    q("lab.teeOff();OFF()");adv(pg,1.2,.05);q("ON()");snap('u1')
    q("lab.toAddr();OFF()");adv(pg,1,.05);q("ON()");snap('u2')
    q("OFF();lab.hit(1,1,0,0,0)");adv(pg,2.2,1/30);q("ON()");snap('u3')
    q("OFF()")
    for k in range(400):
        adv(pg,1/30,1/30)
        if q("!!(lab.res&&lab.res.shown)"):break
    adv(pg,.3,1/30);q("ON()");time.sleep(.3);snap('u4')
    q("OFF()");adv(pg,2.2,1/20);q("ON()");time.sleep(.2);snap('u5');q("lab.mapOn();OFF()");adv(pg,1,.05);q("ON()");snap('u6');q("lab.mapOn()")
    q("lab.setSpot(120,-30,0);lab.toAddr();OFF()");adv(pg,1,.05);q("lab.S.max=.55;lab.S.x=.55;lab.S.ph='addr';ON()");adv(pg,.2,.05);snap('u7')
    q("lab.calm;lab.S.max=lab.S.x=0;lab.setSpot(82,-80,0);lab.toAim();OFF()");adv(pg,1,.05);q("ON()");time.sleep(2);snap('u8')
    q("document.getElementById('gear').click()");snap('u9');q("document.getElementById('set').classList.remove('on')")
    q("lab.enter('range');OFF()");adv(pg,1,.05);q("ON()");snap('ua')
    q("lab.menu();document.getElementById('bJug').click()");adv(pg,.2,.1);snap('ub')
    sheet('U',n,390,780,6);print(errs[:6]);b.close()
