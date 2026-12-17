from hl import *
from h2 import PLAY
P2=PLAY.replace("const putt=L.cfg.club===9","if(L.S.ph==='addr'&&L.cfg.club!==9&&o.pos!==0)L.setPos(o.pos??[-1,-.5,.5,1][Math.random()*4|0]);const putt=L.cfg.club===9")
assert P2!=PLAY
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,844,390,True);q=pg.evaluate;q("document.body.classList.remove('new')");n=[]
    q("lab.startHole(15);lab.teeOff();lab.setPos(.5)");adv(pg,.8,.1);pg.screenshot(path='shots/y0.png');n.append('y0')
    q("lab.enter('range')");adv(pg,.5,.1);pg.screenshot(path='shots/y1.png');n.append('y1');q("lab.hit(1,1,0,0,0)");adv(pg,1.6,1/10);pg.screenshot(path='shots/y2.png');n.append('y2')
    sheet('Y',n,844,390,3)
    q("lab.ren.render=()=>{}")
    # precisión del juego corto sin error, con la bola en cada sitio
    print(q("""()=>{const o={};for(const pos of [-1,-.5,0,.5,1]){const e=[];lab.enter('chip');for(let i=0;i<14;i++){if(lab.S.ph==='aim')lab.toAddr();for(let j=0;j<10;j++)lab.frame(.05);lab.setPos(pos);const D=Math.hypot(lab.cupL.x,lab.cupL.z),k=lab.bsAt(D);if(k<1){lab.hit(k,1,0,0,0);let n=0;while(!(lab.res&&lab.res.shown)&&n++<900)lab.frame(.04);e.push(lab.res.left??0);n=0;while(!['addr','aim'].includes(lab.S.ph)&&n++<200)lab.frame(.05)}lab.moveBall()}o[pos]=[e.length,+(e.reduce((a,b)=>a+b,0)/e.length).toFixed(2),+Math.max(...e).toFixed(2)]}return JSON.stringify(o)}"""))
    for h,t in ((10,'amarillas'),(11,'rojas'),(12,'negras'),(14,'blancas'),(16,'amarillas'),(17,'rojas'),(18,'amarillas')):
        q(f"lab.cfg.tee='{t}';lab.startHole({h});lab.teeOff()");n_,o=q(P2,{'e':.8});print(h,t,n_,' | '.join(o)[:260],flush=True)
    print(errs[:5]);b.close()
