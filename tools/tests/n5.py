from hl import *
# backspin a la vista: hierro a green desde el tee del 14 (rojas), y búnker del 13
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;q("document.body.classList.remove('new')");n=[]
    q("lab.cfg.tee='rojas';lab.startHole(14);lab.teeOff();lab.setClub(6);const d=lab.cupL;lab.toAddr()");adv(pg,1,1/20)
    q("lab.ren._r=lab.ren.render;lab.ren.render=()=>{}")
    q("lab.hit(1,1,0,0)")
    for k in range(400):
        adv(pg,1/30,1/30)
        if q("!!(lab.ball&&lab.ball.land)"):break
    def snap(i):
        q("lab.ren.render=lab.ren._r;lab.frame(1/60);lab.ren.render=()=>{}");pg.screenshot(path=f'shots/b{i}.png');n.append(f'b{i}')
    snap(0)
    for i in range(1,5):
        adv(pg,.55,1/30);snap(i);print(i,q("[lab.ball.mode,lab.ball.p.map(x=>+x.toFixed(1)),lab.ball.far,lab.ball.slip,lab.ball.bk]"))
    adv(pg,1.2,1/30);snap(5);print(q("lab.res.msg"))
    # búnker del 13
    q("lab.startHole(13);lab.teeOff();lab.P={...lab.P,c:[8,246]};lab.setSpot(28,217,0);lab.nest=.15;lab.toAddr()");adv(pg,1,1/20);print(q("[lab.lie,lab.nest,lab.cfg.club,Math.hypot(lab.cupL.x,lab.cupL.z),lab.bsAt(Math.hypot(lab.cupL.x,lab.cupL.z))]"));snap(6)
    q("lab.hit(lab.bsAt(Math.hypot(lab.cupL.x,lab.cupL.z)),1,0,0,0)");adv(pg,.2,1/30);snap(7)
    for k in range(300):
        adv(pg,1/30,1/30)
        if q("!!(lab.ball&&lab.ball.bk)||lab.S.ph!=='fly'"):break
    snap(8);adv(pg,.7,1/30);snap(9);print(q("[lab.res.rpm|0,lab.ball&&[lab.ball.far,lab.ball.p[0],lab.ball.mode]]"))
    for k in range(200):
        adv(pg,1/20,1/20)
        if q("lab.S.ph!=='fly'"):break
    print(q("lab.res.msg+' | '+lab.S.ph"));snap(10)
    q("lab.ren.render=lab.ren._r;lab.RND.all=1;lab.RND.sc=[5,3,6];lab.menu()");adv(pg,.2,1/30);q("document.getElementById('bJug').click()");adv(pg,.3,1/30);pg.screenshot(path='shots/b11.png');n.append('b11')
    sheet('bs',n,390,780,6)
    print(errs[:6]);b.close()
