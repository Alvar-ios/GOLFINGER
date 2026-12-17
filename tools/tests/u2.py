from hl import *
from h2 import PLAY
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;n=[];print('nuevo',q("document.body.className"))
    def snap(x):pg.screenshot(path=f'shots/{x}.png');n.append(x)
    q("lab.ren._r=lab.ren.render;window.OFF=()=>lab.ren.render=()=>{};window.ON=()=>{lab.ren.render=lab.ren._r;lab.frame(1/60)}")
    # primera vez, con toques de verdad: práctica, campo
    pg.tap('#bPra');pg.tap('[data-go=range]');time.sleep(1);adv(pg,.6,.05);snap('v0')
    q("OFF();lab.hit(1,1,0,0,0)")
    for k in range(500):
        adv(pg,1/30,1/30)
        if q("!!(lab.res&&lab.res.shown)"):break
    q("ON()");time.sleep(.3);snap('v1');q("OFF()");adv(pg,2,.05);pg.tap('#next');q("ON()");print(q("[lab.S.ph,document.getElementById('cName').textContent]"));pg.tap('#aimB');adv(pg,.8,.05);snap('v2')
    pg.tap('#gear');time.sleep(.2);pg.tap('#home');time.sleep(1);adv(pg,.2,.05);print('salir',q("[lab.S.ph,document.getElementById('set').className,document.getElementById('m2').hidden]"))
    pg.tap('[data-go=chip]');time.sleep(1);adv(pg,.9,.05);snap('v3');pg.tap('#go');adv(pg,.6,.05);q("OFF();lab.hit(.5,1,0,0,0)")
    for k in range(500):
        adv(pg,1/30,1/30)
        if q("!!(lab.res&&lab.res.shown)"):break
    q("ON()");time.sleep(.3);snap('v4')
    q("lab.menu();lab.enter('putt')");adv(pg,.9,.05);snap('v5');pg.tap('#go');adv(pg,.6,.05);q("OFF();lab.hit(.35,1,0,0,0)")
    for k in range(500):
        adv(pg,1/30,1/30)
        if q("!!(lab.res&&lab.res.shown)"):break
    q("ON()");time.sleep(.3);snap('v6')
    # agua, fuera de límites y datos completos
    q("document.body.classList.remove('new');lab.cfg.shots=9;lab.startHole(12);lab.teeOff();lab.setSpot(60,60,0);lab.P={...lab.P,a:2.4};lab.setClub(8);lab.toAddr();OFF();lab.hit(.9,1,0,0,0)")
    for k in range(500):
        adv(pg,1/30,1/30)
        if q("!!(lab.res&&lab.res.shown)"):break
    adv(pg,.2,1/30);q("ON()");time.sleep(.3);snap('v7')
    q("lab.cfg.hud=1;lab.apply();lab.startHole(11);lab.teeOff();OFF()");adv(pg,1,.05);q("ON()");snap('v8');q("lab.toAddr();OFF();lab.hit(1,1,0,0,0)")
    for k in range(500):
        adv(pg,1/30,1/30)
        if q("!!(lab.res&&lab.res.shown)"):break
    q("ON()");time.sleep(.2);snap('v9');q("lab.cfg.hud=0;lab.apply()")
    q("OFF();lab.RND.all=0;lab.startHole(11);lab.teeOff();("+PLAY+")({e:.6})");adv(pg,1,.05);q("ON()");time.sleep(.4);snap('va')
    q("lab.menu()");adv(pg,.2,.1);snap('vb')
    sheet('V',n,390,780,6);print(errs[:5]);b.close()
