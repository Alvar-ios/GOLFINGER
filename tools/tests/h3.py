from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);sh=lambda n:pg.screenshot(path=f'shots/{n}.png');q=pg.evaluate
    def fast(t,dt=1/30):q("([n,d])=>{const r=lab.ren.render;lab.ren.render=()=>{};for(let i=0;i<n;i++)lab.frame(d);lab.ren.render=r;lab.frame(d)}",[round(t/dt),dt])
    q("document.body.classList.remove('new');lab.cfg.shots=9;lab.startHole();lab.teeOff();lab.toAddr()");fast(.8);sh('v0')
    q("lab.hit(1,1,-1,.1)");fast(1.3);sh('v1');fast(2.6);sh('v2');fast(2.6);sh('v3');fast(3.6);sh('v4');print(q("[lab.S.ph,lab.lie,lab.res.msg,document.getElementById('info').textContent]"))
    q("lab.setSpot(86,250)");fast(.6);sh('v5');print(q("document.getElementById('info').textContent+' '+lab.lie"));q("lab.toAddr()");fast(.7);sh('v6')
    q("lab.toAim();lab.setSpot(17,390)");fast(.8);sh('v7');q("lab.toAddr()");fast(.7);sh('v8');q("lab.hit(.5,.42,0,0)");fast(.9);sh('v9');fast(5.2);sh('v10');print(q("[lab.S.ph,lab.lie,lab.res.msg,document.getElementById('info').textContent]"))
    # agua
    q("lab.toAim();lab.setSpot(50,290);lab.P={...lab.P,a:-1.0};lab.toAddr()");fast(.7);q("lab.hit(.4,.5,0,0)");k=0
    while q("lab.ball&&lab.ball.mode!=='water'") and k<200:fast(.03);k+=1
    fast(.2);sh('v11');print('agua',q("[lab.ball&&lab.ball.mode]"));fast(3.5);sh('v12');print(q("[lab.S.ph,lab.lie,lab.res.msg,lab.P.x,lab.P.f,document.getElementById('info').textContent,lab.RD.n]"))
    # fuera de límites
    x0=q("[lab.P.x,lab.P.f]");q("lab.P={...lab.P,a:1.3};lab.setClub(4);lab.toAddr()");fast(.7);q("lab.hit(1,1,0,0)");fast(9);print('ob',q("[lab.S.ph,lab.res.msg,lab.RD.n]"),x0,q("[lab.P.x,lab.P.f]"))
    # por encima del lago a la izquierda (fuera de límites interno)
    q("lab.setSpot(50,290);lab.P={...lab.P,a:-1.35};lab.setClub(6);lab.toAddr()");fast(.7);q("lab.hit(1,1,0,0)");fast(9);print('izq',q("[lab.S.ph,lab.res.msg]"))
    q("lab.setSpot(1,384)");fast(.7);sh('v13');q("""()=>{const c=lab.P.c;lab.setSpot(c[0]+.35,c[1]-.5);lab.toAddr()}""");fast(.7);q("lab.hit(.2,.17,0,0)");fast(6);sh('v14');print(q("[lab.S.ph,lab.res.msg]"))
    print(errs[:5]);sheet('V1',['v0','v1','v2','v3','v4'],390,780,5);sheet('V2',['v5','v6','v7','v8','v9'],390,780,5);sheet('V3',['v10','v11','v12','v13','v14'],390,780,5);b.close()
