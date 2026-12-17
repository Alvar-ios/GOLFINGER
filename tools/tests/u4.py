from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,844,390,True);q=pg.evaluate;q("document.body.classList.remove('new')");n=[]
    q("lab.enter('range')");adv(pg,.6,.1);q("lab.ren._r=lab.ren.render;lab.ren.render=()=>{};lab.hit(1,1,0,0,0)")
    for k in range(600):
        adv(pg,1/30,1/30)
        if q("lab.res&&lab.res.shown&&lab.S.ph==='addr'"):break
    q("lab.ren.render=lab.ren._r;lab.frame(1/60)");time.sleep(.4);pg.screenshot(path='shots/x0.png');n.append('x0')
    # pulsar Pausa > Salir a mitad de hoyo, y seguir jugando otro
    q("lab.startHole(10);lab.teeOff()");adv(pg,.6,.1);pg.tap('#mapB');adv(pg,.8,.1);pg.screenshot(path='shots/x1.png');n.append('x1');pg.tap('#mapB');adv(pg,.6,.1);pg.tap('#next');pg.tap('#go');adv(pg,.8,.1);print(q("[lab.S.ph,document.getElementById('info').textContent]"))
    pg.tap('#gear');time.sleep(.2);pg.tap('#home');time.sleep(1);adv(pg,.2,.1);print(q("[lab.S.ph,document.getElementById('m3').hidden]"));pg.tap('[data-h="12"]');time.sleep(1);adv(pg,.3,.1);print(q("[lab.HN,lab.S.ph]"))
    sheet('X',n,844,390,2);print(errs[:5]);b.close()
