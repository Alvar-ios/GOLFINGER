from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,844,390,True);q=pg.evaluate;q("document.body.classList.remove('new')")
    q("lab.menu();lab.enter('range')");adv(pg,.5,.1);pg.screenshot(path='shots/y0.png');q("lab.setPos(-1);lab.hit(1,1,9,0,0)")
    for k in range(500):
        adv(pg,1/10,1/20)
        if q("lab.res&&lab.res.shown"):break
    time.sleep(.3);pg.screenshot(path='shots/y1.png');sheet('Y',['y0','y1'],844,390,2);pg.close()
    pg=mk(b,360,640,True);q=pg.evaluate;q("document.body.classList.remove('new');lab.startHole(11);lab.teeOff()");adv(pg,.8,.1);pg.screenshot(path='shots/y2.png');q("lab.cfg.hud=1;lab.apply();lab.toAim()");adv(pg,.3,.1);pg.screenshot(path='shots/y3.png');pg.close()
    pg=mk(b,360,640,True);pg.evaluate("lab.menu();lab.enter('chip')");adv(pg,.8,.1);pg.screenshot(path='shots/y4.png');sheet('Y2',['y2','y3','y4'],360,640,3);print(errs[:4]);b.close()
