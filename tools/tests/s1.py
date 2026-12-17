from hl import *
import random
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;sh=lambda n:pg.screenshot(path=f'shots/{n}.png');c=pg.context.new_cdp_session(pg)
    print('errores carga',errs[:4])
    def fast(t,dt=1/30):q("([n,d])=>{const r=lab.ren.render;lab.ren.render=()=>{};for(let i=0;i<n;i++)lab.frame(d);lab.ren.render=r;lab.frame(d)}",[max(1,round(t/dt)),dt])
    def ev(t,x=0,y=0):c.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[] if t=='touchEnd' else [{'x':x,'y':y}]})
    def swing(back,tb,fwd,tf,adj=0,hold=.12):
        x,y=170,480;ev('touchStart',x,y);t0=time.time();top=back+adj
        while (k:=(time.time()-t0)/tb)<1: ev('touchMove',x+top*(.5-.5*math.cos(math.pi*k)),y);time.sleep(.006)
        if adj:
            t0=time.time()
            while (k:=(time.time()-t0)/.5)<1: ev('touchMove',x+top-adj*k,y);time.sleep(.01)
        ev('touchMove',x+back,y);time.sleep(hold);t0=time.time()
        while (k:=(time.time()-t0)/tf)<1: e=k*k*(2-k);ev('touchMove',x+back-fwd*e,y);time.sleep(.004)
        ev('touchEnd')
    q("document.body.classList.remove('new');lab.cfg.shots=9;lab.enter('chip');lab.P={x:4,f:27,a:Math.atan2(-3,15),c:[1,42]};lab.lie='semi'");fast(.6);sh('s0');q("lab.toAddr()");fast(.8)
    print('marca',q("[lab.sh(),lab.bsAt(Math.hypot(lab.cupL.x,lab.cupL.z)).toFixed(3),document.getElementById('tick').style.left]"),'recorrido px',q("lab.S.touchPx"))
    # subir y mirar la cifra en vivo
    px=q("lab.S.touchPx*lab.bsAt(Math.hypot(lab.cupL.x,lab.cupL.z))")
    ev('touchStart',170,480)
    for i in range(20):ev('touchMove',170+px*(i+1)/20,480);time.sleep(.01)
    fast(.3);sh('s1');print('en vivo',q("[lab.S.max.toFixed(3),document.getElementById('tgS').textContent,document.getElementById('tgS').className]"))
    ev('touchMove',170+px*.5,480);time.sleep(.2)
    for i in range(12):ev('touchMove',170+px*(.5-.5*i/11),480);time.sleep(.03)
    ev('touchEnd');fast(.2);print('cancela',q("[lab.S.ph,lab.S.max]"))
    for name,tf,adj in (('normal',.22,0),('suave',.34,0),('fuerte',.13,0),('normal',.22,0),('ajustando',.22,35),('normal',.22,0)):
        q("(()=>{if(lab.S.ph==='aim')lab.toAddr()})()");fast(.6);swing(px,.45,px+90,tf,adj);r=q("lab.res&&[lab.S.ph,+lab.res.bs.toFixed(3),+lab.res.lr.toFixed(2)]");fast(9);print(name,tf,r,q("[document.getElementById('nC').textContent,document.getElementById('nT').textContent,document.getElementById('nO').textContent,lab.res.msg,lab.S.ph,+lab.cfg.tempo.t.toFixed(2)]"))
    sh('s2');print(errs[:5])
    sheet('S1',['s0','s1','s2'],390,780,3);b.close()
