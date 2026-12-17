from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;sh=lambda n:pg.screenshot(path=f'shots/{n}.png');c=pg.context.new_cdp_session(pg)
    def fast(t,dt=1/30):q("([n,d])=>{const r=lab.ren.render;lab.ren.render=()=>{};for(let i=0;i<n;i++)lab.frame(d);lab.ren.render=r;lab.frame(d)}",[max(1,round(t/dt)),dt])
    print('superficies',q("[[15,200],[60,150],[88,216],[-1,385],[-18,377],[43,366],[106,212],[-5,355],[9,349],[14,349],[26,44],[49,150]].map(a=>a+' '+lab.C16.f.surf(...a))"))
    print('alturas',q("[[-8,-4],[70,150],[60,250],[0,372],[-5,397],[85,300]].map(a=>lab.C16.f.H(...a).toFixed(2))"))
    print('green: pendientes %',q("(()=>{const f=lab.C16.f,o=[];for(let X=-9;X<11;X++)for(let F=371;F<399;F++)if(f.sd('green',X,F)>.5)o.push(Math.hypot(...f.grad(X,F))*100);o.sort((a,b)=>a-b);return[o[0],o[o.length>>1],o[o.length-1]].map(v=>v.toFixed(1))})()"))
    def ev(t,x=0,y=0):c.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[] if t=='touchEnd' else [{'x':x,'y':y}]})
    def swing(back,tb,fwd,tf,sf=0):
        x,y=170,480;ev('touchStart',x,y);t0=time.time()
        while (k:=(time.time()-t0)/tb)<1: ev('touchMove',x+back*(.5-.5*math.cos(math.pi*k)),y);time.sleep(.006)
        t0=time.time()
        while (k:=(time.time()-t0)/tf)<1: e=k*k*(2-k);ev('touchMove',x+back-fwd*e,y+sf*fwd*e);time.sleep(.004)
        ev('touchEnd')
    pg.tap('#bJug');time.sleep(1);fast(1);print('intro',q("[lab.S.ph,document.body.className]"));sh('w0')
    pg.tap('#iT [data-t=blancas]');pg.tap('#iG');time.sleep(1);fast(.6);print('tee',q("[lab.S.ph,lab.cfg.tee,document.getElementById('info').textContent]"))
    q("document.body.classList.remove('new')");pg.tap('#mapB');fast(.9);sh('w1');a=q('lab.P.a');ev('touchStart',250,330);ev('touchEnd');fast(.1);print('mapa gira',round((q('lab.P.a')-a)*57.3,1));sh('w2')
    pg.tap('#go');fast(.8);print('addr',q('lab.S.ph'));swing(165,.5,330,.2);print('golpe',q("[lab.S.ph,lab.res&&lab.res.sp.toFixed(2),lab.res&&lab.res.word]"));fast(16);sh('w3');print(q("[lab.S.ph,lab.res.msg,document.getElementById('cName').textContent]"))
    # agua de verdad
    q("lab.toAim();lab.setSpot(50,290);lab.P={...lab.P,a:-1.25};lab.setClub(7);lab.toAddr()");fast(.7);q("lab.hit(.4,.42,0,0)")
    for _ in range(300):
        if q("!lab.ball||lab.ball.mode==='water'"):break
        q("lab.frame(1/60)")
    for _ in range(7):q("lab.frame(1/60)")
    sh('w4');print('agua',q("[lab.ball&&lab.ball.mode,lab.ball&&lab.ball.dry]"));fast(4);sh('w5');print(q("[lab.S.ph,lab.lie,lab.res.msg,lab.P.x.toFixed(1),lab.P.f.toFixed(1),lab.RD.n,lab.C16.f.sd('water',lab.P.x,lab.P.f)]"))
    print(errs[:5])
    for n,(w,h,t) in {'ap':(844,390,True),'pc':(1180,700,False)}.items():
        g=mk(b,w,h,t);g.evaluate("document.body.classList.remove('new');lab.startHole()");adv(g,6,.25);g.screenshot(path=f'shots/{n}0.png');g.evaluate("lab.teeOff()");adv(g,.5,.1);g.screenshot(path=f'shots/{n}1.png');g.evaluate("lab.mapOn()");adv(g,.9,.1);g.screenshot(path=f'shots/{n}2.png')
    print(errs[:5]);sheet('W1',['w0','w1','w2','w3','w4','w5'],390,780,6);sheet('W2',['ap0','ap1','ap2'],844,390,2);sheet('W3',['pc0','pc1','pc2'],826,490,2);b.close()
