from hl import *
# vista de golpeo de cada palo, en reposo y arriba
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;n=[];q("document.body.classList.remove('new');lab.startHole(16);lab.teeOff()")
    for i in (0,1,2,4,8,9):
        q(f"lab.setSpot({'-5,470' if i==9 else '-30,120'},0)") if i else None
        q(f"lab.setClub({i});lab.toAddr()");adv(pg,.9,.05);pg.screenshot(path=f'shots/cl{i}.png',clip=dict(x=45,y=250,width=300,height=330));n.append(f'cl{i}')
    sheet('CL',n,300,330,3);print(errs[:4]);b.close()
