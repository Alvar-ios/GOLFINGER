from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;sh=lambda n:pg.screenshot(path=f'shots/{n}.png')
    def fast(t,dt=1/30):q("([n,d])=>{const r=lab.ren.render;lab.ren.render=()=>{};for(let i=0;i<n;i++)lab.frame(d);lab.ren.render=r;lab.frame(d)}",[max(1,round(t/dt)),dt])
    def idle():
        q("(()=>{const r=lab.ren.render;lab.ren.render=()=>{};let n=0;while(!['addr','aim','end'].includes(lab.S.ph)&&n++<900)lab.frame(1/30);for(let i=0;i<20;i++)lab.frame(.05);lab.ren.render=r;lab.frame(.02)})()")
    q("document.body.classList.remove('new');lab.cfg.shots=9;lab.startHole();lab.teeOff();lab.setSpot(-16,376)");fast(.7);q("lab.nest=.15");fast(.1);sh('y0')
    q("lab.toAddr()");fast(.7);q("lab.hit(lab.bsAt(Math.hypot(lab.cupL.x,lab.cupL.z)),0,0,0,0)");fast(.13,1/60);sh('y1');idle();print('arena',q("[lab.res.msg,lab.S.ph,document.getElementById('nT').textContent]"))
    # rough hundido y alto
    for n in(.1,.9):
        q("lab.setSpot(76,300)");fast(.6);q(f"lab.nest={n}");fast(.1);i=q("document.getElementById('info').textContent");d=q("document.getElementById('cName').textContent+' '+document.getElementById('cDist').textContent")
        if n==.9:sh('y2')
        q("lab.setClub(7);lab.toAddr()");fast(.7);q("lab.hit(.8,0,0,0,0)");idle();print('rough',n,i,'|',d,'|',q("[document.getElementById('nC').textContent,document.getElementById('nT').textContent,lab.res.msg,Math.round(lab.res.rpm)]"))
    q("lab.setSpot(44,300)");fast(.6);q("lab.setClub(7);lab.toAddr()");fast(.7);q("lab.hit(lab.bsAt(Math.hypot(lab.cupL.x,lab.cupL.z)),0,0,0,0)");idle();sh('y3');print('calle PW',q("[document.getElementById('nC').textContent,document.getElementById('nT').textContent,lab.res.msg,Math.round(lab.res.rpm),lab.runOut&&0]"))
    q("lab.setSpot(40,310)");fast(.6);q("lab.setClub(8);lab.toAddr()");fast(.7);q("lab.hit(.6,0,0,0,1.5)");fast(1.2);sh('y4');idle();print('tirón',q("[document.getElementById('nC').textContent,document.getElementById('nT').textContent,lab.res.msg,lab.res.word]"))
    q("lab.setSpot(2,378)");fast(.6);q("lab.toAddr()");fast(.6);q("lab.S.x=lab.S.max=lab.bsAt(Math.hypot(lab.cupL.x,lab.cupL.z)+.25)*.8");fast(.3);sh('y5')
    # ratón en el juego corto
    g=mk(b,1100,620,False);g.evaluate("document.getElementById('gl').requestPointerLock=undefined;document.body.classList.remove('new');lab.enter('putt');lab.toAddr()");adv(g,.8,.05);g.mouse.move(500,300);g.mouse.down();g.mouse.up()
    for tf in(.3,.5):
        k=g.evaluate("lab.bsAt(Math.hypot(lab.cupL.x,lab.cupL.z)+.25)")*340
        for i in range(30):g.mouse.move(500+k*(i+1)/30,300);time.sleep(.012)
        time.sleep(.15);t0=time.time()
        while (u:=(time.time()-t0)/tf)<1:g.mouse.move(500+k-(k+120)*u*u*(2-u),300);time.sleep(.004)
        print('ratón putt',g.evaluate("lab.res&&[lab.S.ph,+lab.res.bs.toFixed(2),+lab.res.lr.toFixed(2)]"),'esperado',round(k/340,2));adv(g,9,.05);print('  ',g.evaluate("[lab.res&&lab.res.msg,lab.S.ph]"))
        g.evaluate("lab.S.ph==='aim'&&lab.toAddr()");adv(g,.8,.05)
    print(errs[:5]);sheet('T1',['y0','y1','y2','y3','y4','y5'],390,780,6);b.close()
