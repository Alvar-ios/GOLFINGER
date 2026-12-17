from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;q("document.body.classList.remove('new')");q("window.R0=lab.ren.render")
    n=[]
    for h in [int(x) for x in sys.argv[1].split(',')]:
        q(f"lab.cfg.tee='blancas';lab.startHole({h})");q("lab.teeOff();lab.ren.render=()=>{};for(let i=0;i<30;i++)lab.frame(.05);lab.ren.render=R0;lab.frame(.016)")
        q("lab.mapOn()");q("lab.ren.render=()=>{};for(let i=0;i<40;i++)lab.frame(.05);lab.ren.render=R0;lab.frame(.016)");pg.screenshot(path=f'shots/m{h}.png');n.append(f'm{h}')
        q("lab.mapOn()")
    print(errs[:4]);sheet('MP'+sys.argv[2],n,390,780,len(n));b.close()
