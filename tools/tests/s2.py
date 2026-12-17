from hl import *
from h2 import PLAY
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate
    q("document.body.classList.remove('new');lab.ren.render=()=>{}")
    print('plan ms',q("(()=>{lab.enter('chip');const o=[];for(let i=0;i<8;i++){lab.moveBall();const P=lab.P;lab.P={...P,a:P.a+.01*i};const t=performance.now();lab.nest=.3+i*.01;o.push((performance.now()-t).toFixed(0))}return o})()"))
    al=[]
    for tee,e,n in (('amarillas',1,6),('negras',1.5,5),('blancas',2.2,5)):
        r=[]
        for k in range(n):
            o=q("([t,e])=>{lab.cfg.tee=t;lab.startHole();lab.teeOff();return("+PLAY+")({e})}",[tee,e]);r.append(o[0]);al+=o[1]
            if k<2:print('  ',o)
        print(tee,e,'golpes',r,flush=True)
    print('atascos',[x for x in al if 'ATASCO' in x or ':?' in x][:5])
    for z in('putt','chip','range'):
        print(z,q("(z)=>{lab.enter(z);let s=0,m={};for(let i=0;i<40;i++){if(lab.S.ph==='aim')lab.toAddr();for(let j=0;j<12;j++)lab.frame(.05);const D=Math.hypot(lab.cupL.x,lab.cupL.z),k=lab.sh()&&lab.P.c?Math.min(1,lab.bsAt(D+(z==='putt'?.25:0))):.5+Math.random()*.5;lab.hit(k+(Math.random()-.5)*.04,.6+Math.random()*.5,Math.random()*3-1.5,Math.random()*.4-.2,(Math.random()-.5)*.8);let n=0;while(!['addr','aim'].includes(lab.S.ph)&&n++<700)lab.frame(.05);if(n>=700)s++;const t=lab.res.msg;m[t]=(m[t]||0)+1;if(z==='chip'&&lab.S.ph==='addr'){lab.moveBall();lab.toAim()}}return['atascos '+s,JSON.stringify(lab.st[z]||0),Object.keys(m).slice(0,9)]}",z))
    print(errs[:5]);b.close()
