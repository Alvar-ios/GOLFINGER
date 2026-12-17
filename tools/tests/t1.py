from hl import *
R="""{sc:[4,4,5,3,2,4,6,2,5],st:[{p:2,g:1,d:228},{p:2,g:1,d:236},{p:2,g:0,d:243},{p:1,g:1,d:224},{p:1,g:1,d:0},{p:2,g:1,d:268},{p:2,g:0,d:241},{p:1,g:1,d:0},{p:2,g:1,d:246}],tee:'amarillas',d:new Date().toISOString(),rec:true}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;n=[]
    def snap(x):time.sleep(.25);pg.screenshot(path=f'shots/{x}.png');n.append(x)
    print(q("[...document.fonts].map(f=>f.family+' '+f.status)"))
    adv(pg,.2,.1);snap('s0');pg.tap('#bPra');snap('s1');pg.tap('#bBack');q("()=>{lab.cfg.last="+R+";lab.cfg.r9amarillas=33;lab.cfg.b10amarillas=4}");pg.tap('#bJug');snap('s2')
    q("lab.startHole(12)");adv(pg,.6,.1);snap('s3');q("lab.teeOff()");adv(pg,.9,.1);snap('s4')
    q("document.body.classList.remove('new');lab.setSpot(66,97,0);lab.toAim()");adv(pg,.9,.1);snap('s5');q("lab.toAddr()");adv(pg,.8,.05);q("lab.S.max=.5;lab.S.x=.5");adv(pg,.1,.05);snap('s6');q("lab.S.max=lab.S.x=0")
    q("lab.hit(.9,1,0,0,0)");adv(pg,2,1/20);snap('s7')
    for k in range(400):
        adv(pg,1/20,1/20)
        if q("!!(lab.res&&lab.res.shown)"):break
    snap('s8');q("lab.setSpot(-9,-20,0);lab.toAim()");adv(pg,.9,.1);snap('s9')
    q("document.getElementById('gear').click()");snap('sa');q("document.querySelector('#set form').scrollTop=900");snap('sb');q("document.getElementById('set').classList.remove('on')")
    q("lab.RND.all=1;lab.RND.sc=[4,4];lab.RND.st=[0,0];lab.RD.n=3;lab.toAddr()");adv(pg,.5,.1);q("lab.P={...lab.P,c:[-9,-21]};lab.hit(lab.bsAt(1),1,0,0,0)")
    for k in range(300):
        adv(pg,1/20,1/20)
        if q("lab.S.ph==='end'"):break
    time.sleep(1.3);adv(pg,.3,.1);snap('sc');q("lab.cfg.nom='Álvaro';lab.openCard(1)");time.sleep(1);snap('sd')
    q("lab.closeCard();lab.cfg.hud=1;lab.apply();lab.RND.all=0;lab.startHole(13);lab.teeOff()");adv(pg,.9,.1);snap('se');q("lab.enter('range')");adv(pg,.4,.1);q("lab.hit(1,1,0,0,0)");adv(pg,5,1/15);snap('sf')
    sheet('T1',n[:8],390,780,4);sheet('T2',n[8:],390,780,4);print(errs[:5]);b.close()
