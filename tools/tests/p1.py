from hl import *
# vistas de cada hoyo: presentación, salida y green
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;q("document.body.classList.remove('new')");print(errs[:3]);R="window.R0=lab.ren.render;0";q(R)
    hs=[int(x) for x in sys.argv[1].split(',')];n=[]
    for h in hs:
        q(f"lab.cfg.tee='blancas';lab.startHole({h})")
        for k,t in (('a',1.6),('b',3),('c',4),('d',6)):
            q("t=>{lab.ren.render=()=>{};for(let i=0;i<t*20;i++)lab.frame(.05);lab.ren.render=R0;lab.frame(.016)}",t);pg.screenshot(path=f'shots/v{h}{k}.png');n.append(f'v{h}{k}')
        q("lab.teeOff();lab.ren.render=()=>{};for(let i=0;i<30;i++)lab.frame(.05);lab.ren.render=R0;lab.frame(.016)");pg.screenshot(path=f'shots/v{h}e.png');n.append(f'v{h}e')
    print(errs[:5],q("lab.ren.info.render.triangles"));sheet('W'+sys.argv[2],n,312,624,10 if len(hs)>1 else 5);b.close()
