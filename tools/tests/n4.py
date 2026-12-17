from hl import *
import sys
hs=[int(x) for x in sys.argv[1].split(',')]
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;q("document.body.classList.remove('new')");print(errs[:4])
    for h in hs:
        q(f"lab.startHole({h})")
        print(h,q("""(()=>{const H=lab.HOLES[lab.HN],f=lab.C16.f,d=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);return JSON.stringify({tees:H.tees.map(t=>[f.surf(...t),+f.H(...t).toFixed(1),Math.round(d(t,H.gc)),f.sd('tee',...t).toFixed(1)]),card:H.card,CL:H.CL.map(c=>f.surf(...c)),gc:f.surf(...H.gc),alto:+f.H(...H.gc).toFixed(1),fly:H.fly.map(a=>+(f.H(a[0],a[1])).toFixed(0))})})()"""))
        n=[];T=q("lab.HOLES[lab.HN].T")
        for i,t in enumerate((.6,T*.35,T*.3,T*.3)):
            adv(pg,t,1/20);pg.screenshot(path=f'shots/q{i}.png');n.append(f'q{i}')
        q("lab.teeOff()");adv(pg,1.2,1/20);pg.screenshot(path='shots/q4.png');n.append('q4')
        q("lab.mapOn()");adv(pg,1.2,1/20);pg.screenshot(path='shots/q5.png');n.append('q5')
        sheet(f'h{h}',n,390,780,6)
    print(errs[:6]);b.close()
