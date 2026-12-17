from hl import *
from h2 import PLAY
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate
    q("document.body.classList.remove('new');lab.RND.all=1;lab.RND.sc=[5,3];lab.startHole(18);lab.teeOff();(()=>{const r=lab.ren.render;lab.ren.render=()=>{};("+PLAY+")({e:1});for(let i=0;i<30;i++)lab.frame(.05);lab.ren.render=r;lab.frame(.05)})()");pg.screenshot(path='shots/z0.png');q("lab.menu()");adv(pg,.3,.1);pg.screenshot(path='shots/z1.png')
    q("lab.ren.render=()=>{}")
    for z in('putt','chip','range'):print(z,q("(z)=>{lab.enter(z);let s=0;for(let i=0;i<20;i++){if(lab.S.ph==='aim')lab.toAddr();for(let j=0;j<12;j++)lab.frame(.05);lab.hit(.5,.8,1,.1,0);let n=0;while(!['addr','aim'].includes(lab.S.ph)&&n++<700)lab.frame(.05);if(n>=700)s++}return'atascos '+s}",z))
    print(errs[:4]);sheet('Z',['z0','z1'],390,780,2);b.close()
