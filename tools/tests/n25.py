from hl import *
from h2 import PLAY
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate
    def fast(t,dt=1/30):q("([n,d])=>{const r=lab.ren.render;lab.ren.render=()=>{};for(let i=0;i<n;i++)lab.frame(d);lab.ren.render=r;lab.frame(d)}",[max(1,round(t/dt)),dt])
    q("lab.pause(0);document.body.classList.remove('new')");pg.tap('#bJug');time.sleep(.6);pg.screenshot(path='shots/u0.png')
    pg.tap('#cv [value=p]');time.sleep(.5);pg.screenshot(path='shots/u1.png');print('menu',q("[document.getElementById('m3').dataset.c,document.getElementById('hs').dataset.v,document.getElementById('vp').textContent,[...document.querySelectorAll('#hs button')].filter(e=>e.offsetParent).map(e=>e.dataset.h).join(',')]"))
    pg.tap('#vs [data-h=r]');time.sleep(1.2)
    for i in range(18):
        print('hoyo',q("[lab.HN,lab.S.ph,lab.RND.c]"),q("document.getElementById('iN').textContent"));pg.tap('#iG');time.sleep(1);fast(.5)
        print('  ',q("(()=>{const r=lab.ren.render;lab.ren.render=()=>{};const o=("+PLAY+")({e:.8});lab.ren.render=r;return o})()")[0]);fast(1)
        print('  ',q("[document.getElementById('eN').textContent,document.getElementById('eS').textContent,document.getElementById('eA').textContent]"))
        if i==12:pg.screenshot(path='shots/u2.png')
        if i<17:pg.tap('#eA');time.sleep(1.6);fast(.3)
        else:time.sleep(1.8);fast(.3);print('  tarjeta',q("[document.body.className,JSON.stringify(lab.cfg.last)]"));pg.fill('#tjN','Álvaro');time.sleep(.6);pg.screenshot(path='shots/u3.png')
    g=mk(b,360,600,True);g.evaluate("lab.cfg.campo='p';document.getElementById('bJug').click()");adv(g,.3,.1);g.screenshot(path='shots/u4.png')
    print(errs[:5]);sheet('U1',['u0','u1','u2','u3'],390,780,4);sheet('U2',['u4'],360,600,1);b.close()
