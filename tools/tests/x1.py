from hl import *
import sys
W=sys.argv[1]
def op(b,ds=2):
    c=b.new_context(viewport={'width':390,'height':780},has_touch=True,is_mobile=True,device_scale_factor=ds);pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)+(e.stack or '')[:300]));pg.on('console',lambda m:errs.append(m.text[:600]) if m.type=='error' else None)
    pg.route('**/cdn.jsdelivr.net/**',lambda r:r.fulfill(path='node_modules/three/build/three.min.js',content_type='text/javascript'))
    pg.goto('http://127.0.0.1:8765/index.html',wait_until='domcontentloaded');pg.wait_for_function('window.lab',timeout=60000);pg.evaluate('lab.pause(1);Promise.all(["A","B","C"].map(k=>lab.loadTile(k))).then(()=>1)');pg.evaluate("document.body.classList.remove('new');window._r=lab.ren.render;0");return pg
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=op(b);q=pg.evaluate;n=[]
    def go(t,d=.05):q("lab.ren.render=()=>{};0");adv(pg,t,d);q("lab.ren.render=window._r;0")
    def s(k,clip=None):adv(pg,.001,.001);pg.screenshot(path=f'shots/{k}.png',**({'clip':clip} if clip else {}));n.append(k)
    if W=='cup':
        q("lab.startHole(16);lab.teeOff();const c=lab.P.c;lab.setSpot(c[0]+1.2,c[1]-1.6,0);lab.toAddr();0");go(1);s('c0');q("lab.hit(lab.bsAt(2.35),1,0,0,0)")
        for i in range(300):
            if q("lab.ball.mode==='cup'"):break
            go(1/60,1/60)
        s('c1')
        for k in range(6):go(.09,1/60);s(f'c{k+2}')
        go(.7,1/60);s('c8');print(q("[lab.ball.mode,lab.ball.cy,lab.ball.p,lab.ball.cup,lab.res.msg]"));sheet('CU',n,390,780,9)
    if W=='close':
        q("lab.startHole(16);lab.teeOff();lab.setSpot(58,175,0);lab.setClub(4);lab.toAddr();lab.ren.setPixelRatio(3);0");go(1);print(q("lab.lie"))
        q("lab.turf({kind:'iron'},1,0,'fairway')") if 0 else None
        q("lab.mark('divot',.0,-.2,0,.13,.36);lab.mark('scuff',.28,-.2,.1,.13,.36);lab.mark('blast',.55,-.2,0,.2,.5);lab.mark('pitch',.3,.3,0,.2,.25);lab.mark('dent',.6,.3,0,.2,.2);lab.mark('crater',.6,.05,0,.3,.3);0");s('k0',dict(x=90,y=150,width=260,height=260))
        q("lab.hit(1,1,0,0)")
        for k in range(4):go(.09,1/60);s(f'k{k+1}',dict(x=0,y=200,width=390,height=390))
        sheet('KL',n,520,520,3)
    if W=='land':
        def rest():
            for i in range(140):
                if q("!!(lab.res&&lab.res.shown)"):break
                go(.1,1/60)
        q("lab.startHole(18);lab.teeOff();const g=lab.HOLES[18].gc;lab.setSpot(g[0]-8,g[1]-80,0);lab.setClub(7);lab.WN={v:1,d:0};lab.toAddr();0");go(1);q("lab.hit(.97,.97,0,0)")
        for i in range(300):
            if q("lab.ball.bounces>0"):break
            go(1/60,1/60)
        go(.12,1/60);s('l0');rest();s('l1');print(q("lab.marks.filter(m=>m.visible).map(m=>m.c[5]+' '+m.c[2].toFixed(2))"))
        go(2.2,.05);q("lab.toAddr()");go(1);s('l2')
        q("const h=lab.C16;let B=null;for(let x=-110;x<0&&!B;x+=1)for(let f=330;f<400;f+=1)if(h.f&&h.f.sd('bunker',x,f)>2.2){B=[x,f];break};lab.setSpot(B[0],B[1],0);lab.setClub(8);lab.toAddr();0");go(1);print(q("lab.lie"));s('l3');q("lab.hit(.7,1,0,0,0)");go(.16,1/60);s('l4');rest();s('l5')
        q("lab.enter('range');lab.setClub(5);lab.toAddr();0");go(1)
        for i in range(4):
            q(f"lab.hit(1,1,{(-4,2,0,5)[i]},0)");rest();go(2,.05)
        s('l6');q("lab.toAim()");go(1);s('l7');sheet('LA',n,390,780,8)
    if W=='prac':
        for z in ('putt','chip'):
            q(f"lab.enter('{z}');lab.toAddr();0");go(1);d=q("Math.hypot(lab.cupL.x,lab.cupL.z)");s(z+'0')
            q("lab.hit(.4,1,0,0,0)");go(.5,1/60)
            q("{const b=lab.ball,g=b.gnd(b.cup[0]-.5,b.cup[1]-.02);b.p=[b.cup[0]-.5,g.h,b.cup[1]-.02];b.v=[1.25,0,0];b.W=null;b.mode='roll';b.al=1;b.bounces=1}0")
            s(z+'1')
            for t in range(3):go(.28,1/60);s(z+str(t+2))
            go(.8,1/60);s(z+'5');print(z,q("lab.ball&&[lab.ball.mode,lab.res.msg,lab.ball.lip]"))
        sheet('PR',n,390,780,6)
    if W=='turf':
        q("lab.startHole(16);lab.teeOff();lab.setSpot(58,160,0);lab.setClub(4);lab.toAddr();0");go(1);print(q("lab.lie"));q("lab.hit(1,1,-3,0)")
        for k,t in enumerate((.10,.12,.15,.25)):go(t,1/60);s(f't{k}')
        q("lab.ball&&0");go(9,1/30)
        q("lab.setSpot(0,372,0);lab.toAim();lab.mark('divot',.25,-.2,0,.13,.36);lab.mark('scuff',.5,-.2,.1,.13,.36);lab.mark('blast',.75,-.2,0,.2,.5);lab.mark('pitch',.2,.3,0,.15,.19);lab.mark('dent',.45,.3,0,.2,.2);lab.mark('crater',.75,.3,0,.3,.3);lab.toAddr();0");go(1);s('t4')
        q("lab.toAim()");go(1);s('t5');sheet('TU',n,390,780,6)
    print(errs[:4]);b.close()
