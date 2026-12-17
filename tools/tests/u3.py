from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A)
    for nm,w,h,t in (('L',844,390,True),('S',360,640,True),('D',1280,720,False)):
        pg=mk(b,w,h,t);q=pg.evaluate;q("document.body.classList.remove('new')");n=[]
        def snap(x):pg.screenshot(path=f'shots/{nm}{x}.png');n.append(f'{nm}{x}')
        q("lab.startHole(12);lab.teeOff()");adv(pg,.9,.1);snap(0);q("lab.toAddr()");adv(pg,.8,.1);snap(1)
        q("lab.ren._r=lab.ren.render;lab.ren.render=()=>{};lab.hit(1,1,0,0,0)")
        for k in range(500):
            adv(pg,1/30,1/30)
            if q("!!(lab.res&&lab.res.shown)"):break
        q("lab.ren.render=lab.ren._r;lab.frame(1/60)");time.sleep(.3);snap(2);q("lab.menu();lab.enter('range')");adv(pg,.6,.1);snap(3)
        q("document.getElementById('gear').click()");snap(4);q("document.getElementById('set').classList.remove('on');lab.menu();document.getElementById('bJug').click()");adv(pg,.1,.1);snap(5)
        sheet('S'+nm,n,w,h,3 if w>h else 6);pg.close()
    print(errs[:5]);b.close()
