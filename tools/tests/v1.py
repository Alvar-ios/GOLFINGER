from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;n=[]
    def s(k):pg.screenshot(path=f'shots/v{k}.png');n.append(f'v{k}')
    q("document.body.classList.remove('new');window._r=lab.ren.render;0")
    fast=lambda:q("lab.ren.render=()=>{};0")
    slow=lambda:q("lab.ren.render=window._r;0")
    q("lab.startHole(16);lab.WN={v:18,d:53.2+60}");adv(pg,.5,.05);s('intro')
    q("lab.teeOff();lab.WN={v:18,d:53.2+60}");fast();adv(pg,1.5,.05);slow();adv(pg,.1,.05);s('aim')
    q("lab.toAddr()");fast();adv(pg,.9,.05);slow();adv(pg,.1,.05);s('addr')
    q("lab.hit(1,1,2.5,.5)");fast();adv(pg,2.2,.02);slow();adv(pg,.05,.05);s('fly')
    fast();adv(pg,4.5,.02)
    for i in range(80):
        if q("!!(lab.res&&lab.res.shown)"):break
        adv(pg,.1,.02)
    slow();adv(pg,.2,.05);pg.wait_for_timeout(350);s('rest');print(q("[lab.res.msg,lab.windTxt(),lab.res.calm,lab.res.high,lab.res.rpm,document.getElementById('imT').textContent]"))
    fast();adv(pg,2.5,.05);slow();adv(pg,.1,.05);s('aim2')
    sheet('V',n,390,780,6);print(errs[:5]);b.close()
