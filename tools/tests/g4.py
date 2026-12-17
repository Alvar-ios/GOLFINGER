from net_t import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);a=mk2(b,360,640);c=mk2(b,844,390);e=mk2(b,320,568)
    for n,pg in (('q0',a),('q1',c),('q2',e)):
        fast(pg,1);img(pg,n);pg.evaluate("""()=>{lab.cpOpen('g');const n='Prueba Uno';document.getElementById('cpB').innerHTML=''}""");zz(.3)
    c.fill('#nmI','x') if c.query_selector('#nmI') else None
    for pg in(a,c,e):pg.evaluate("async()=>{const o=await lab.api('join',{p_name:'Prueba Cuatro',p_world:false});lab.cfg.me={code:o.code,name:o.name}}")
    g=c.evaluate("lab.api('group_new',{p_code:lab.cfg.me.code,p_name:'Los del martes y jueves'})")
    c.evaluate("g=>lab.api('match_new',{p_code:lab.cfg.me.code,p_group:g,p_hole:12,p_tee:'negras'})",g['code'])
    for pg in (a,e):pg.evaluate("g=>lab.api('group_join',{p_code:lab.cfg.me.code,p_group:g})",g['code'])
    c.evaluate("g=>lab.api('match',{p_match:g})",'XXXXXXXX') if 0 else None
    for n,pg in (('q3',a),('q4',c),('q5',e)):pg.evaluate("lab.cpOpen('g');lab.cpDraw()");zz(1.5);fast(pg,.2);img(pg,n)
    ld(a,'?d=ZZZZZZZZ');zz(1);img(a,'q6');print(txt(a,'#bxI'))
    for pg in(a,c,e):pg.evaluate("lab.cfg.me&&lab.api('forget',{p_code:lab.cfg.me.code})")
    print(errs[:5]);b.close()
sheet('S8',['q0','q3','q6','q2','q5'],360,640,5);sheet('S9',['q1','q4'],844,390,2)
