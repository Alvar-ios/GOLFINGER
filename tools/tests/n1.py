from hl import *
from h2 import PLAY
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;sh=lambda n:pg.screenshot(path=f'shots/{n}.png')
    def fast(t,dt=1/30):q("([n,d])=>{const r=lab.ren.render;lab.ren.render=()=>{};for(let i=0;i<n;i++)lab.frame(d);lab.ren.render=r;lab.frame(d)}",[max(1,round(t/dt)),dt])
    print('carga',errs[:4]);q("document.body.classList.remove('new')");pg.tap('#bJug');sh('p0')
    print('superficies',q("[[-21,124],[-20.3,311],[-27.5,236],[-30,148],[-15,160],[-58,369],[-60,30],[-82,220],[-65,204],[-101,220],[-50,340],[-52,392],[-64,310],[-97,-55],[-180,-30]].map(a=>a+' '+lab.C16.f.surf(...a))"))
    for h,ts in ((17,(1.2,5.5,11)),(18,(1.2,6.5,16))):
        q(f"lab.RND.all=0;lab.startHole({h})");t0=0
        for i,t in enumerate(ts):fast(t-t0,.05);t0=t;sh(f'q{h}{i}')
        q("lab.teeOff()");fast(.7);sh(f'q{h}3');print(h,q("[lab.S.ph,document.getElementById('cName').textContent,document.getElementById('info').textContent,lab.lie]"));q("lab.mapOn()");fast(1);sh(f'q{h}4')
    print(errs[:4]);sheet('N1',['p0','q170','q171','q172','q173','q174'],390,780,6);sheet('N2',['q180','q181','q182','q183','q184'],390,780,5)
    q("lab.ren.render=()=>{}")
    for h in(16,17,18):
        for tee,e in(('amarillas',0),('amarillas',1),('negras',1.5),('rojas',2)):
            r=[];ex=None
            for k in range(5):
                o=q("([h,t,e])=>{lab.cfg.tee=t;lab.startHole(h);lab.teeOff();return("+PLAY+")({e})}",[h,tee,e]);r.append(o[0]);ex=ex or o[1]
                if any('ATASCO' in x or ':?' in x for x in o[1]):print('!!',o)
            print(h,tee,e,r,ex,flush=True)
    print(errs[:4]);b.close()
