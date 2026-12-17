from hl import *
from h2 import PLAY
import json
hs=[int(x) for x in sys.argv[1].split(',')]
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;q("document.body.classList.remove('new')");q("lab.ren.render=()=>{}")
    for h in hs:
        for tee,es in (('rojas',(0,1)),('amarillas',(0,.6,1.2)),('negras',(0,1.6))):
            for e in es:
                q(f"lab.cfg.tee='{tee}';lab.startHole({h});lab.teeOff()");n,o=q(PLAY,{'e':e});print(h,tee,e,'=>',n,' | '.join(o)[:330],flush=True)
    print(errs[:5]);b.close()
