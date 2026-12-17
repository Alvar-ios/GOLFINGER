from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);n=[];pg=mk(b,390,780,True);q=pg.evaluate;q("document.body.classList.remove('new');window._r=lab.ren.render;lab.startHole(13);lab.teeOff();0")
    for i,(v,d) in enumerate(((30,90),(30,270),(14,0),(3,90))):
        q("lab.ren.render=()=>{};const g=lab.HOLES[13].gc;lab.setSpot(g[0]-2,g[1]-24,0);lab.toAim();0");q(f"lab.WN={{v:{v},d:{d}}}");adv(pg,1.5,.05);q("lab.ren.render=window._r;0");adv(pg,.1,.05);pg.wait_for_timeout(420);pg.screenshot(path=f'shots/g{i}.png');n.append(f'g{i}')
    sheet('G',n,390,780,4);print(errs[:5]);b.close()
