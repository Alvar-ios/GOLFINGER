# vuelta entera por la interfaz: jugar → 18 hoyos con el robot, pasando de hoyo con los botones
from p3v import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);c=b.new_context(viewport=dict(width=390,height=844),has_touch=True,is_mobile=True);api=[]
    c.route('**/*.supabase.co/**',lambda r:(api.append(r.request.url.split('/')[-1][:40]),r.abort()));c.add_init_script("if(!localStorage.golpeo)localStorage.setItem('golpeo',JSON.stringify({lang:'es',bien:1,tu:1,shots:9,nvE:1,eqv:1,campo:'y',tee:'amarillas',me:{name:'Prueba',code:'xxxx'}}));localStorage.setItem('golfPru',JSON.stringify({pb:1,va:1,p3:1}))")
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.goto('http://localhost:8765/');pg.wait_for_function('()=>window.lab&&lab.loadTile',timeout=60000);pg.wait_for_timeout(2000);ev=pg.evaluate
    ev("()=>{lab.pause(1);window.R0=lab.ren.render;lab.ren.render=()=>{};lab.page(3)}");ev("document.querySelector('#bGo6').click()")
    J="""()=>{let n=0,g=0;while(n<9000&&g<16){lab.frame(1/20);n++;if(document.body.classList.contains('end'))break;if(lab.S.ph==='aim'){lab.toAddr();for(let k=0;k<3;k++)lab.frame(.05);const d=Math.hypot(lab.P.c[0]-lab.P.x,lab.P.c[1]-lab.P.f),c=lab.cfg.club;lab.hit(lab.sh()?Math.min(1,lab.bsAt(d+(c===9?.35:0))):1,1,0,0,0);g++}}return[lab.RD.n,document.body.classList.contains('end')]}"""
    for i in range(18):
        for _ in range(60):
            pg.wait_for_timeout(250);ev("lab.frame(.05)")
            if ev("document.body.classList.contains('intro')&&!document.body.classList.contains('menu')"):break
        hn=ev("document.querySelector('.big')&&lab.RND.sc.length");t=ev("document.body.dataset.z");ev("lab.teeOff()");r=ev(J)
        print(i+1,r,ev("JSON.stringify(lab.RND.sc)"),flush=True)
        ev("lab.S2&&0");pg.wait_for_timeout(300)
        if i in(0,17):
            ev("()=>{lab.ren.render=R0;lab.frame(.05)}");pg.screenshot(path=f'shots/_u{i}.png');ev("lab.ren.render=()=>{}")
        if i<17:ev("document.querySelector('#eA').click()")
    print(errs[:5],sorted(set(api)));b.close()
