exec(open('shot.py').read().split("with sync_playwright()")[0])
import math
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=mk(p,1100,620,False);adv(pg,.5,1/20)
    pg.evaluate("()=>{window.L=[];document.getElementById('gl').addEventListener('pointermove',e=>{const c=e.getCoalescedEvents();L.push([e.movementX,c.length,c.reduce((a,q)=>a+q.movementX,0),+lab.S.x.toFixed(2),lab.S.ph])})}")
    pg.evaluate("document.getElementById('gl').requestPointerLock=undefined")
    pg.mouse.move(500,300);pg.mouse.down();pg.mouse.up();time.sleep(.4)
    for tf,dy in((.2,0),(.2,0),(.2,0),(.35,0),(.5,0),(.2,120),(.2,-120)):
        pg.evaluate("()=>{for(let i=0;i<400&&lab.S.ph!=='addr';i++)lab.frame(.05);for(let i=0;i<12;i++)lab.frame(.05);L.length=0}")
        t0=time.time()
        while (k:=(time.time()-t0)/.5)<1: pg.mouse.move(500+340*k,300);time.sleep(.005)
        t0=time.time()
        while (k:=(time.time()-t0)/tf)<1: pg.mouse.move(840-640*k*k*(2-k),300+dy*k);time.sleep(.003)
        print('raton',tf,dy,pg.evaluate('lab.res&&[lab.res.bs,lab.res.sp,lab.res.path,lab.res.strike,lab.res.word,lab.S.ph]'),len(pg.evaluate('L')),pg.evaluate('L.length'))
    print([e for e in errs if 'stall' not in e][:8]);b.close()
