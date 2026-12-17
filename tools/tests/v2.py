from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);n=[];L=[]
    def ses(w,h,tag,fn):
        pg=mk(b,w,h,True);q=pg.evaluate;q("document.body.classList.remove('new');window._r=lab.ren.render;0")
        def go(t,d=.05):q("lab.ren.render=()=>{};0");adv(pg,t,d);q("lab.ren.render=window._r;0");adv(pg,.06,.03)
        def s(k):pg.wait_for_timeout(420);pg.screenshot(path=f'shots/{tag}{k}.png');(n if w<h else L).append(f'{tag}{k}')
        fn(pg,q,go,s);pg.close()
    def a(pg,q,go,s):
        q("lab.cfg.hud=1;lab.apply();lab.startHole(11);lab.teeOff();lab.WN={v:24,d:200}");go(1.5);s('aim')
        q("lab.toAddr()");go(.9);q("lab.hit(1,1,-6,-.6)");go(2,.02);s('fly');q("document.getElementById('moreB').click()");go(6,.02);s('card')
        q("document.getElementById('gear').click()");s('set')
    ses(390,780,'A',a)
    def c(pg,q,go,s):
        q("lab.cfg.hud=0;lab.cfg.hand=-1;lab.cfg.set=1;lab.apply();lab.startHole(10);lab.teeOff();const g=lab.HOLES[10].gc;lab.setSpot(g[0]+22,g[1]+12,0);lab.toAim();lab.WN={v:30,d:90}");go(1.5);s('chip')
        q("lab.WN={v:5,d:90}");go(.3);s('calm');q("lab.setClub(7);lab.toAddr()");go(.9);s('lh');q("lab.hit(lab.bsAt(24),1,0,.3,.1)");go(.9,.02);s('lhf')
    ses(390,780,'B',c)
    def d(pg,q,go,s):
        q("lab.cfg.hand=1;lab.cfg.set=2;lab.apply();lab.startHole(14);lab.teeOff();lab.WN={v:12,d:300}");go(1.5);s('aim');q("lab.toAddr()");go(.9);s('ad');q("lab.hit(1,1,0,-.1)");go(2,.02);s('fly')
    ses(780,360,'C',d)
    sheet('V2',n,390,780,4);sheet('V3',L,780,360,2);print(errs[:5]);b.close()
