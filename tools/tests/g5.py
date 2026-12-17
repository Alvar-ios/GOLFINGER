# formatos de partida con cuatro jugadores de prueba (no salen en la tabla mundial y se borran al acabar)
from net_t import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);PL=[mk2(b,390,780),mk2(b,360,640),mk2(b,390,780),mk2(b,844,390)];a=PL[0]
    def api(pg,f,o):return pg.evaluate("([f,o])=>lab.api(f,{p_code:lab.cfg.me&&lab.cfg.me.code,...o})",[f,o])
    try:
        for pg,n in zip(PL,('Zprueba Uno','Zprueba Dos','Maximiliano XVI','Zz Cuatro')):pg.evaluate("async n=>{const o=await lab.api('join',{p_name:n,p_world:false});lab.cfg.me={code:o.code,name:o.name,world:false}}",n)
        g=api(a,'group_new',{'p_name':'Zgrupo prueba'});[api(pg,'group_join',{'p_group':g['code']}) for pg in PL[1:]]
        for pg in PL:pg.evaluate("g=>{lab.CP.g=g;lab.cpOpen('g')}",g['code'])
        zz(1.5);a.tap('[data-nm]');zz(.3);img(a,'a0');PL[1].tap('[data-nm]');zz(.3);img(PL[1],'a1')
        a.tap('[data-o=fmt][data-x=ryder]');a.tap('[data-o=pairs][data-x=true]');a.tap('[data-o=c][data-x=h]');zz(.2);a.tap('#bx [data-h="3"]');a.tap('[data-o=wind][data-x="3"]');a.tap('[data-o=swing][data-x=easy]');zz(.2);img(a,'a2');a.tap('#bx .go');zz(2);print(txt(a,'#cpB'));img(a,'a3')
        for pg,s in zip(PL,(1,1,2,2)):
            pg.evaluate("lab.cpDraw()");zz(1.3);pg.evaluate("s=>document.querySelector(`[data-side='${s}']`).click()",s);zz(1.3)
        a.evaluate("lab.cpDraw()");zz(1.2);img(a,'a4');print(txt(a,'#cpB'))
        for i,pg in enumerate(PL):
            pg.evaluate("document.querySelector('[data-play]').click()");zz(2.5);fast(pg,.6);print(pg.evaluate("[lab.S.ph,lab.HN,lab.cfg.assist,lab.cfg.tee,+lab.WN.v.toFixed(1),document.getElementById('iX').textContent]"));
            if i>1:img(pg,f'b{i}')
            pg.evaluate("document.getElementById('iG').onclick()");zz(.9);fast(pg,.3);s=shot(pg,.8);print('  ',s,pg.evaluate("JSON.stringify(lab.FR.map(q=>[q.name,q.side,q.col]))"))
            if s[0]=='rp' and i==3:fast(pg,1.4);img(pg,'b4')
            pg.evaluate("lab.RP&&document.getElementById('rpA').onclick()")
            if pg.evaluate("lab.S.ph")!='end':hole(pg,.8)
            zz(1);fast(pg,.3);print('  ',txt(pg,'#end')[:200]);img(pg,f'c{i}')
        a.evaluate("document.getElementById('eA').onclick()");zz(2);fast(a,.2);img(a,'a5');print(txt(a,'#cpB'));print('ajustes del jugador',a.evaluate("[lab.cfg.assist,lab.cfg.tee,lab.cfg.keep,document.body.className]"))
        # match individual de 18 con varios hoyos jugados por la API
        m=api(a,'match_new',{'p_group':g['code'],'p_hole':None,'p_tee':'amarillas','p_course':'c','p_fmt':'match','p_wind':2,'p_swing':'mid'})['code'];R=[a.evaluate("crypto.randomUUID()") for _ in range(8)]
        api(a,'match_join',{'p_match':m,'p_rid':R[0],'p_assist':'mid','p_side':1});api(PL[2],'match_join',{'p_match':m,'p_rid':R[1],'p_assist':'mid','p_side':2})
        for h in range(1,9):
            for pg,rr,n in ((a,R[0],4),(PL[2],R[1],4+(h%3==0)+(h==7))):api(pg,'hole',{'p_rid':rr,'p_hole':h,'p_n':n,'p_tee':'amarillas','p_assist':'mid','p_match':m})
        m2=api(a,'match_new',{'p_group':g['code'],'p_hole':None,'p_tee':'blancas','p_course':'b','p_fmt':'stroke','p_pairs':True,'p_wind':1,'p_swing':'real'})['code']
        for pg,rr,s in zip(PL,R[2:6],(1,1,2,3)):api(pg,'match_join',{'p_match':m2,'p_rid':rr,'p_assist':'mid','p_side':s})
        for h in range(10,15):
            for pg,rr,n in zip(PL[:3],R[2:5],(4,5-h%2,4)):api(pg,'hole',{'p_rid':rr,'p_hole':h,'p_n':n,'p_tee':'blancas','p_assist':'mid','p_match':m2})
        a.evaluate("lab.cpDraw()");zz(1.5);img(a,'a6');print(txt(a,'#cpB'));PL[1].evaluate("lab.cpOpen('g');lab.cpDraw()");zz(1.5);img(PL[1],'a7');PL[3].evaluate("lab.cpOpen('g');lab.cpDraw()");zz(1.5);img(PL[3],'a8')
        # seguir el match en el hoyo 9: cambia de bloque y pasa al 10
        a.evaluate("m=>lab.playMatch(m)",m);zz(2.5);fast(a,.6);img(a,'d0');print(a.evaluate("[lab.HN,lab.RND.c,lab.RND.sc.length,document.getElementById('iX').textContent]"));a.evaluate("document.getElementById('iG').onclick()");zz(.9);fast(a,.3);print(hole(a,.6)[-1]);fast(a,.4);img(a,'d1');print(txt(a,'#end')[:260]);a.evaluate("document.getElementById('eA').onclick()");zz(1.6);fast(a,.3);print(a.evaluate("[lab.HN,lab.S.ph]"))
        a.evaluate("lab.cpOpen('w')");zz(1.5);img(a,'d2');print(txt(a,'#cpB'));a.evaluate("document.querySelector('[data-m=h]').click()");zz(1.5);img(a,'d3')
    finally:
        for y in PL:
            try:y.evaluate("lab.cfg.me&&lab.api('forget',{p_code:lab.cfg.me.code})");print('borrado',end=' ')
            except Exception as x:print('!!',x)
        print(errs[:6]);print([c for c in CALLS if c[1]!=200]);b.close()
