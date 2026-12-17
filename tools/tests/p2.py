from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;q("document.body.classList.remove('new');window.R0=lab.ren.render;0");n=[]
    F="t=>{lab.ren.render=()=>{};for(let i=0;i<t*30;i++)lab.frame(1/30);lab.ren.render=R0;lab.frame(.016)}"
    for h in (1,2,8):
        q(f"lab.cfg.tee='negras';lab.startHole({h});lab.teeOff()");q(F,1);q("document.getElementById('mapB').click()");q(F,1.5);pg.screenshot(path=f'shots/y{h}.png');n.append(f'y{h}')
    # mirando al este desde la salida del 8
    q("document.getElementById('mapB').click()");q(F,1);q("lab.P.a=1.75;lab.pose();0");q(F,.3);pg.screenshot(path='shots/yE.png');n.append('yE')
    q("lab.startHole(4);lab.teeOff();lab.P.a=1.5;lab.pose();0");q(F,.6);pg.screenshot(path='shots/yF.png');n.append('yF')
    q("lab.menu()");q("document.getElementById('bJug').click()");time.sleep(.5);q(F,.4);pg.screenshot(path='shots/ym.png');n.append('ym');q("document.querySelector('#hv [value=b]').click()");pg.screenshot(path='shots/yn.png');n.append('yn')
    g=mk(b,360,600,True);g.evaluate("document.getElementById('bJug').click()");time.sleep(.4);g.evaluate("lab.frame(.1)");g.screenshot(path='shots/yo.png');n.append('yo')
    q("""const sc=[5,4,3,4,6,4,4,5,3,5,4,4,4,3,5,7,3,4];lab.cfg.last={c:'c',sc,st:sc.map((v,i)=>({p:2,g:i%2,d:200+i*3,u:3})),tee:'amarillas',d:new Date().toISOString(),rec:true};lab.openCard(0)""");time.sleep(1.2);pg.screenshot(path='shots/yc.png');n.append('yc')
    h=mk(b,844,390,True);h.evaluate("document.getElementById('bJug').click()");time.sleep(.4);h.evaluate("lab.frame(.1)");h.screenshot(path='shots/yl.png')
    print(errs[:4]);sheet('Y',n,312,624,9);b.close()
