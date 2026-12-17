from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);n=[]
    pg=mk(b,390,780,True);q=pg.evaluate;q("lab.eqOpen();0")
    for g,o in (('wood','max'),('iron','blade'),('wedge','rust'),('putt','mallet'),('ropa','')):
        q((f"lab.cfg.eq.{g}='{o}';" if o else '')+f"lab.eqShow('{g}');0");adv(pg,.7,.05);pg.wait_for_timeout(150);pg.screenshot(path=f'shots/u{g}.png');n.append(f'u{g}')
    sheet('U',n,390,780,5);pg.close();pg=mk(b,780,360,True);q=pg.evaluate;q("lab.eqOpen();0");adv(pg,.7,.05);pg.wait_for_timeout(150);pg.screenshot(path='shots/ul.png');print(errs[:3]);b.close()
    a=Image.open('shots/U.png');l=Image.open('shots/ul.png');o=Image.new('RGB',(a.width,a.height+360));o.paste(a,(0,0));o.paste(l,(0,780));o.save('shots/UL.png')
