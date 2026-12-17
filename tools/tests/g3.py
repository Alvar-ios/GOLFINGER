# vuelta de nueve en grupo con 3 jugadores, recarga a mitad, duelo tras jugar, sin red, apaisado
from net_t import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);a=mk2(b);PL=[a]
    def api(pg,f,o):return pg.evaluate("([f,o])=>lab.api(f,{p_code:lab.cfg.me&&lab.cfg.me.code,...o})",[f,o])
    def reg(pg,n):pg.evaluate("async n=>{const o=await lab.api('join',{p_name:n,p_world:true});lab.cfg.me={code:o.code,name:o.name,world:true};localStorage.setItem('golpeo',JSON.stringify(lab.cfg))}",n)
    try:
        reg(a,'Prueba Uno')
        # duelo después de jugar un hoyo suelto, y sin conexión
        OFF[0]=1;a.evaluate("lab.cfg.tee='amarillas';document.body.classList.remove('menu');lab.RND.all=0;lab.RND.sc=[];lab.startHole(12)");fast(a,.5);a.evaluate("lab.teeOff()");hole(a,.6);print('sin red: cola',a.evaluate("lab.cfg.q.length"),txt(a,'#end')[:150]);a.tap('#eRt');zz(1);print(txt(a,'#bxI'));a.tap('#bx .go');OFF[0]=0
        a.tap('#eRt');zz(3.5);fast(a,.3);img(a,'l4');t=txt(a,'#bxI');print(t);code=a.evaluate("lab.RND.duel")
        e=mk2(b,url='?d='+code);PL.append(e);zz(1.5);fast(e,.5);img(e,'l5');print(txt(e,'#bxI'));e.fill('#nmI','Prueba Tres');e.tap('#bx .go');zz(3);fast(e,1);img(e,'l6')
        print('mismas banderas y viento',a.evaluate("[lab.RND.w.v,lab.cup.position.x]"),e.evaluate("[lab.RND.w.v,lab.HN]"));e.evaluate("document.getElementById('iG').onclick()");zz(.9);fast(e,.3);print(hole(e,1,True));fast(e,.4);zz(.6);img(e,'l7');print(txt(e,'#end'));e.tap('#eA');zz(2);fast(e,.3);img(e,'l8');print(txt(e,'#cpB'))
    finally:
        OFF[0]=0
        for y in PL:
            try:y.evaluate("lab.cfg.me&&lab.api('forget',{p_code:lab.cfg.me.code})");print('borrado')
            except Exception as x:print('!!',x)
        print(errs[:8]);from collections import Counter;print(Counter((c[0],c[1]) for c in CALLS));print('max',max(c[3] for c in CALLS),max(c[4] for c in CALLS));b.close()
