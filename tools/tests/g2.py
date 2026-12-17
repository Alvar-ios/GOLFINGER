# vuelta de nueve en grupo con 3 jugadores, recarga a mitad, duelo tras jugar, sin red, apaisado
from net_t import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);a=mk2(b);PL=[a]
    def api(pg,f,o):return pg.evaluate("([f,o])=>lab.api(f,{p_code:lab.cfg.me&&lab.cfg.me.code,...o})",[f,o])
    def reg(pg,n):pg.evaluate("async n=>{const o=await lab.api('join',{p_name:n,p_world:true});lab.cfg.me={code:o.code,name:o.name,world:true};localStorage.setItem('golpeo',JSON.stringify(lab.cfg))}",n)
    try:
        reg(a,'Prueba Uno');g=api(a,'group_new',{'p_name':'Nueve'});m=api(a,'match_new',{'p_group':g['code'],'p_hole':None,'p_tee':'rojas'})
        c=mk2(b,360,640);reg(c,'Prueba Dos');d=mk2(b,844,390);reg(d,'Maximiliano XVI');PL+=[c,d]
        for pg in(c,d):api(pg,'group_join',{'p_group':g['code']})
        for pg in (a,c):
            pg.evaluate("c=>lab.playMatch(c)",m['code']);zz(1.5);fast(pg,.5)
            for h in (range(9) if pg is a else [0]):
                pg.evaluate("document.getElementById('iG').onclick()");zz(.9);fast(pg,.3)
                if pg is c and h==2:
                    shot(pg,.6);pg.evaluate("lab.RP&&document.getElementById('rpA').onclick()");shot(pg,.6);pg.evaluate("lab.RP&&document.getElementById('rpA').onclick()");zz(1);before=pg.evaluate("[lab.HN,lab.RD.n,lab.P.x,lab.P.f,lab.WN.v]")
                    ld(pg);pg.evaluate("c=>lab.playMatch(c)",m['code']);zz(2);fast(pg,.5);pg.evaluate("document.getElementById('iG').onclick()");zz(.9);fast(pg,.3);print('recarga',before,pg.evaluate("[lab.HN,lab.RD.n,lab.P.x,lab.P.f,lab.WN.v,lab.RND.sc.length,lab.S.ph]"))
                r=hole(pg,.8);print(pg.evaluate("[lab.HN,lab.RD.n]"),txt(pg,'#end')[:170],flush=True)
                if h<8 and pg is a:pg.evaluate("document.getElementById('eA').onclick()");zz(1.3);fast(pg,.3)
            zz(1.5);fast(pg,.3);img(pg,'k'+str(PL.index(pg)))
        d.evaluate("c=>lab.playMatch(c)",m['code']);zz(1.5);fast(d,1);img(d,'l0');d.evaluate("document.getElementById('iG').onclick()");zz(.9);fast(d,.3);n=0
        for i in range(3):
            s=shot(d,.5);print(s)
            while d.evaluate("lab.S.ph")=='rp' and n<12:fast(d,1.5);img(d,f'm{n}');n+=1
            skip(d);fast(d,.6);img(d,f'n{i}')
        d.evaluate("lab.cpOpen('g')");zz(1.8);fast(d,.3);img(d,'l1');print(txt(d,'#cpB'))
        d.evaluate("document.querySelector('[data-v=l]').click()");zz(1.8);img(d,'l2');d.evaluate("document.querySelector('[data-v=t]').click()");zz(1.8);img(d,'l3');print(txt(d,'#cpB'))
        # duelo después de jugar un hoyo suelto, y sin conexión
        OFF[0]=1;a.evaluate("lab.cpOpen('w');document.getElementById('cpX').click();lab.RND.all=0;lab.RND.sc=[];lab.startHole(12)");fast(a,.5);a.evaluate("lab.teeOff()");hole(a,.6);print('sin red: cola',a.evaluate("lab.cfg.q.length"),txt(a,'#end')[:150]);a.tap('#eRt');zz(1);print(txt(a,'#bxI'));a.tap('#bx .go');OFF[0]=0
        a.tap('#eRt');zz(3.5);fast(a,.3);img(a,'l4');t=txt(a,'#bxI');print(t);code=a.evaluate("lab.RND.duel")
        e=mk2(b,url='?d='+code);PL.append(e);zz(1.5);fast(e,.5);img(e,'l5');print(txt(e,'#bxI'));e.fill('#nmI','Prueba Tres');e.tap('#bx .go');zz(3);fast(e,1);img(e,'l6')
        print('mismas banderas y viento',a.evaluate("[lab.RND.w.v,lab.cup.position.x]"),e.evaluate("[lab.RND.w.v,lab.HN]"));e.evaluate("document.getElementById('iG').onclick()");zz(.9);fast(e,.3);print(hole(e,1,True));fast(e,.4);zz(.6);img(e,'l7');print(txt(e,'#end'));e.tap('#eA');zz(2);fast(e,.3);img(e,'l8');print(txt(e,'#cpB'))
    finally:
        for y in PL:
            try:y.evaluate("lab.cfg.me&&lab.api('forget',{p_code:lab.cfg.me.code})");print('borrado')
            except Exception as x:print('!!',x)
        print(errs[:8]);from collections import Counter;print(Counter((c[0],c[1]) for c in CALLS));print('max',max(c[3] for c in CALLS),max(c[4] for c in CALLS));b.close()
