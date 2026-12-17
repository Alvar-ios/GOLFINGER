from hl import *
from h2 import PLAY
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;sh=lambda n:pg.screenshot(path=f'shots/{n}.png')
    def fast(t,dt=1/30):q("([n,d])=>{const r=lab.ren.render;lab.ren.render=()=>{};for(let i=0;i<n;i++)lab.frame(d);lab.ren.render=r;lab.frame(d)}",[max(1,round(t/dt)),dt])
    sh('x0');q("document.body.classList.remove('new');lab.startHole();lab.teeOff();lab.mapOn()");fast(1);sh('x1')
    q("lab.setSpot(46,290);lab.P={...lab.P,a:-1.35};lab.setClub(7);lab.mapOn();lab.toAddr()");fast(.8);q("lab.hit(.5,.55,0,0)")
    print(q("(()=>{const r=lab.ren.render;lab.ren.render=()=>{};let k=0;while(lab.ball&&lab.ball.mode!=='water'&&k++<900)lab.frame(1/60);for(let i=0;i<9;i++)lab.frame(1/60);lab.ren.render=r;lab.frame(1/60);return[k,lab.ball&&lab.ball.mode]})()"));sh('x2');fast(3);sh('x3');print(q("[lab.S.ph,lab.lie,lab.res.msg,lab.RD.n,lab.P.x.toFixed(1),lab.P.f.toFixed(1)]"))
    q("lab.setSpot(66,170)");fast(.8);sh('x4');q("lab.setSpot(30,352)");fast(.8);sh('x5')
    # regresión de práctica
    q("lab.menu()");fast(.3);q("lab.ren.render=()=>{}")
    for z in('putt','chip','range'):
        print(z,q("(z)=>{lab.enter(z);let s=0;for(let i=0;i<25;i++){if(lab.S.ph==='aim')lab.toAddr();for(let j=0;j<12;j++)lab.frame(.05);lab.hit(1,.3+Math.random()*.6,Math.random()*4-2,Math.random()*.6-.3);let k=0;while(!['addr','aim'].includes(lab.S.ph)&&k++<700)lab.frame(.05);if(k>=700)s++}return'atascos '+s+' '+document.getElementById('cDist').textContent}",z))
    tot={}
    for tee,e,n in (('amarillas',1,6),('negras',1.5,6),('rojas',2.5,6)):
        r=[]
        for _ in range(n):
            o=q("([t,e])=>{lab.cfg.tee=t;lab.startHole();lab.teeOff();return("+PLAY+")({e})}",[tee,e]);r.append(o[0]);bad=[x for x in o[1] if 'ATASCO' in x or '?' in x]
            if bad:print(bad)
        print(tee,'error',e,'golpes',r,flush=True)
    print(errs[:5]);sheet('X1',['x0','x1','x2','x3','x4','x5'],390,780,6);b.close()
