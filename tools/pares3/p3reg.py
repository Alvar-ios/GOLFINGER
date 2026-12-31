# los demás campos: el mismo robot con la versión publicada y con la nueva
from p3v import *
import http.server,threading,functools
J="""([n,sd,sw,tee])=>{lab.cfg.assist=sw;lab.cfg.tee=tee;lab.cfg.wind=0;lab.RND.all=0;lab.RND.c='h';lab.RND.ev=null;lab.startHole(n);lab.teeOff();let k=0,g=0;while(k<9000&&g<14){lab.frame(1/20);k++;if(document.body.classList.contains('end'))break;if(lab.S.ph==='aim'){lab.toAddr();for(let q=0;q<3;q++)lab.frame(.05);const d=Math.hypot(lab.P.c[0]-lab.P.x,lab.P.c[1]-lab.P.f);lab.hit(lab.sh()?Math.min(1,lab.bsAt(d)):1,1,.3,0,0);g++}}return lab.RD.h.map(q=>q.c+' '+(q.d||0).toFixed(3)+' '+(q.to||'')).join('|')}"""
R=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=A)
    for old in (1,0):
        c=b.new_context(viewport=dict(width=390,height=600));c.route('**/*.supabase.co/**',lambda r:r.abort())
        if old:c.route('http://localhost:8765/',lambda r:r.fulfill(path='/tmp/old.html',content_type='text/html'))
        c.add_init_script("if(!localStorage.golpeo)localStorage.setItem('golpeo',JSON.stringify({lang:'es',bien:1,tu:1,shots:9,nvE:1,eqv:1}));localStorage.setItem('golfPru',JSON.stringify({pb:1,va:1}));Math.random=()=>.37")
        pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:200]));pg.goto('http://localhost:8765/');pg.wait_for_function('()=>window.lab&&lab.loadTile',timeout=60000);pg.wait_for_timeout(4000)
        print('nueva' if pg.evaluate("!!document.querySelector('#crY')") else 'publicada');pg.evaluate('void(lab.ren.render=()=>{});lab.pause(1)');o={}
        for h in (1,8,18,103,114,204,217,303,311,407,408,418):
            t=pg.evaluate("h=>{const H=lab.HOLES?lab.HOLES[h]:0;return H&&(H.t||H.tile)}",h)
            if t:pg.evaluate("t=>lab.loadTile(t).then(()=>1)",t)
            else:pg.evaluate("h=>{lab.startHole(h)}",h);pg.wait_for_timeout(5000)
            o[h]=pg.evaluate(J,[h,1,'mid','blancas'])
        R.append(o)
    b.close()
for h in R[0]:print(h,'IGUAL' if R[0][h]==R[1][h] else 'DISTINTO\n  '+R[0][h]+'\n  '+R[1][h],R[0][h][:80])
print(errs[:4])
