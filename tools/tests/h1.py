from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);sh=lambda n:pg.screenshot(path=f'shots/{n}.png')
    print(errs[:4]);pg.evaluate("lab.startHole();document.body.classList.remove('new')");adv(pg,.3,.1);sh('i0');t=time.time();adv(pg,4,.2);print('s/frame',(time.time()-t)/20);sh('i1');adv(pg,4,.2);sh('i2');adv(pg,9,.2);sh('i3')
    pg.evaluate("lab.teeOff()");adv(pg,.5,1/20);sh('i4');print(pg.evaluate("[lab.S.ph,lab.cfg.club,document.getElementById('info').textContent,lab.cupL]"))
    pg.evaluate("lab.mapOn()");adv(pg,.9,1/20);sh('i5');print(errs[:6])
    sheet('H1',['i0','i1','i2','i3','i4','i5'],390,780,6);b.close()
