# misma prueba con la calle de antes y la nueva, siempre desde la salida: drive, hierro 5 desde la salida no; y segundo golpe desde la calle
from bfv import *
OLD=open('/tmp/bfG_old.json').read()
with sync_playwright() as p:
    b=p.chromium.launch(args=A)
    for nom in ('antes','ahora'):
        pg=None;c=b.new_context(viewport=dict(width=390,height=844));c.route('**/*.supabase.co/**',lambda r:r.abort())
        if nom=='antes':c.route('**/bf/NG.json*',lambda r:r.fulfill(status=200,content_type='application/json',body=OLD))
        c.add_init_script("localStorage.setItem('golfPruL','8883ac06e3d6976cf4877e7d49a571af6024d62d587034c6f3fcf494ba1ec1a8');localStorage.setItem('golfPru',JSON.stringify({bf:1}));localStorage.setItem('golpeo',JSON.stringify({lang:'es',tee:'blancas',bien:1,tu:1,shots:9,nvE:1,eqv:1,chv:1,xrG:1,avV:1}))")
        pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.goto('http://localhost:8765/');pg.wait_for_function('()=>window.lab&&lab.loadTile',timeout=60000);pg.wait_for_timeout(800);ev=pg.evaluate
        ev("lab.loadTile('NG').then(()=>1)");ev("lab.pause(1);lab.cfg.assist='mid';lab.cfg.wind=0;lab.RND.c='o'")
        T=0;N=0
        for ci,cl in ((0,'driver'),(1,'madera 3'),(2,'híbrido')):
            r=ev("""(ci)=>{const o=[];for(const e of [-.12,-.06,0,.06])for(const d of [-4,-2,0,2,4]){lab.startHole(603);lab.teeOff();const a=[lab.P.x,lab.P.f];lab.toAddr();for(let k=0;k<3;k++)lab.frame(.05);lab.cfg.club=ci;lab.hit(1+Math.min(0,e),1,d,0,0);let n=0;while(n++<900&&lab.S.ph!=='aim')lab.frame(1/20);o.push([lab.C16.f.surf(lab.P.x,lab.P.f),Math.round(lab.P.x),Math.round(lab.P.f),a[0]|0,a[1]|0])}return o}""",ci)
            k=sum(q[0]=='fairway' for q in r);T+=k;N+=len(r);print(nom,cl,k,'de',len(r),'salidas distintas',len({(q[3],q[4]) for q in r}),{s:sum(q[0]==s for q in r) for s in {q[0] for q in r}})
        print(nom,'TOTAL',T,'de',N);c.close()
    print(errs[:4]);b.close()
