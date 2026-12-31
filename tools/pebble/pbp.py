# pruebas de reglas: playa, rocas, agua y fuera de límites
from pbv import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=abre(b,[10],390,844);ev=pg.evaluate
    J="""([h,X,F,ox,of])=>{lab.RND.all=0;lab.startHole(400+h);lab.teeOff();const f=lab.C16.f;const x=X-ox,z=F-of;return JSON.stringify({surf:f.surf(x,z),roca:f.roca(x,z),playa:f.playa(x,z),wet:f.wet(x,z),out:f.out(x,z),H:+f.H(x,z).toFixed(1),lvl:f.lvl(x,z)})}"""
    for h,t,X,F in[(10,'ME',1760,200),(10,'ME',1730,150),(8,'MC',1290,690),(8,'MC',1250,640),(7,'MC',1012,508),(4,'MB',960,1035),(14,'MD',1420,900),(14,'MD',1300,700),(12,'MF',1640,300)]:
        O=dict(MA=(600,1400),MB=(640,1080),MC=(1190,800),MD=(1270,1070),ME=(1590,470),MF=(1790,450))[t]
        ev(f"lab.loadTile('{t}').then(()=>1)");print(h,X,F,ev(J,[h,X,F,*O]))
    # del 10, un golpe a la playa de verdad
    ev("lab.loadTile('ME').then(()=>1)")
    for a in(.10,.16,.22,.28,.34):
        r=ev("""(a)=>{lab.cfg.wind=0;lab.RND.all=0;lab.startHole(410);lab.teeOff();for(let i=0;i<8;i++)lab.frame(.05);lab.P.a+=a;lab.toAddr();lab.frame(.05);lab.hit(1,1,0,0,0);let n=0;while(n++<600&&!(lab.S.ph==='aim'&&lab.RD.h.length))lab.frame(.05);return JSON.stringify({ph:lab.S.ph,n:lab.RD.n,h:lab.RD.h.map(q=>q.to),x:lab.P.x,f:lab.P.f})}""",a);print(a,r)
        if 'playa' in r:break
    pg.wait_for_timeout(1200);ev('lab.frame(.05)');pg.screenshot(path='shots/_pl.png');print(ev("document.querySelector('#bx.on')?document.querySelector('#bx').innerText.slice(0,200):'sin caja'"))
    ev("document.querySelector('#bx .x').click()");[ev('lab.frame(.05)') for _ in range(20)];print(ev("JSON.stringify({n:lab.RD.n,h:lab.RD.h.map(q=>q.to),x:lab.P.x,f:lab.P.f,s:lab.C16.f.surf(lab.P.x,lab.P.f)})"));print(errs[:4]);b.close()
