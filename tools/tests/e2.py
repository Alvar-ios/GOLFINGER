from hl import *
import json
W1=json.dumps
with sync_playwright() as p:
    b=p.chromium.launch(args=A);n=[];L=[]
    pg=mk(b,390,780,True);q=pg.evaluate;q("document.body.classList.remove('new');window._r=lab.ren.render;0")
    def go(t,d=.05):q("lab.ren.render=()=>{};0");adv(pg,t,d);q("lab.ren.render=window._r;0");adv(pg,.02,.02)
    def s(k):pg.wait_for_timeout(200);pg.screenshot(path=f'shots/{k}.png');n.append(k)
    looks=[({'z':0,'zc':'#fffdf6','p':0,'pc':'#2c5a86','t':0,'tc':'#3f8fe0','g':1,'gc':'#fffdf6','s':'#f3b98c'},dict(wood='max',iron='pd',wedge='rust',putt='blade'),1),
      ({'z':1,'zc':'#fffdf6','p':1,'pc':'#c9b48a','t':1,'tc':'#ff5a3c','g':1,'gc':'#23282e','s':'#f3b98c'},dict(wood='low',iron='blade',wedge='chrome',putt='mallet'),1),
      ({'z':1,'zc':'#23282e','p':1,'pc':'#16324a','t':1,'tc':'#fffdf6','g':0,'gc':'#fffdf6','s':'#8a5636'},dict(wood='std',iron='cav',wedge='rust',putt='blade'),-1)]
    for j,(ch,eq,h) in enumerate(looks):
        q(f"Object.assign(lab.cfg.ch,{W1(ch)});Object.assign(lab.cfg.eq,{W1(eq)});lab.cfg.hand={h};lab.apply();lab.startHole(16);lab.teeOff();lab.toAddr();0");go(1);s(f'g{j}0')
        q("lab.setSpot(58,175,0);lab.setClub(4);lab.toAddr();0");go(1);s(f'g{j}1');q("lab.hit(1,1,0,.1)");go(.16,1/60);s(f'g{j}2');go(9,1/30);q("lab.setSpot(lab.P.c[0]+2,lab.P.c[1]-3,0);lab.toAddr();0");go(1);s(f'g{j}3')
    sheet('GA',n,300,600,6);print(errs[:4]);pg.close()
    pg=mk(b,780,360,True);q=pg.evaluate;n=[]
    adv(pg,.2,.05);s('w0');q("lab.eqOpen()");adv(pg,1.5,.05);s('w1');q("lab.eqShow('ropa')");adv(pg,1.5,.05);s('w2');pg.close()
    pg=mk(b,360,640,True);q=pg.evaluate;adv(pg,.2,.05);q("lab.eqOpen();lab.eqShow('iron')");adv(pg,1.5,.05);s('w3');q("lab.eqShow('ropa')");adv(pg,1.5,.05);s('w4')
    a=[Image.open(f'shots/w{i}.png') for i in range(5)];o=Image.new('RGB',(1560+720,720));[o.paste(a[i],(780*(i%2),360*(i//2))) for i in range(3)];o.paste(a[3],(1560,0));o.paste(a[4],(1920,0));o.save('shots/GL.png')
    print(errs[:4]);b.close()
