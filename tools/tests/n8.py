from hl import *
from h2 import PLAY
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;q("document.body.classList.remove('new')");q("lab.ren.render=()=>{}")
    for h,tee,e,k in [(107,'negras',1.6,6),(107,'amarillas',1.2,4),(102,'negras',1.6,4),(105,'rojas',1,3)]:
        r=[]
        for i in range(k):
            q(f"lab.cfg.tee='{tee}';lab.startHole({h});lab.teeOff()");n,o=q(PLAY,{'e':e});r.append(n)
        print(h,tee,e,r,flush=True)
    print(errs[:3]);b.close()
