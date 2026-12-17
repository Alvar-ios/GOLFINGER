from net_t import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);a=mk2(b)
    try:
        fast(a,1);img(a,'g0');a.tap('#bJug');time.sleep(.3) if 0 else None
        a.evaluate("lab.cpOpen()");time.sleep(.5);fast(a,.3);img(a,'g1');print(txt(a,'#cpB'))
        a.fill('#nmI','Prueba Uno');a.tap('[data-join]');time.sleep(1.5);img(a,'g2');print(txt(a,'#cpB'),a.evaluate("!!lab.cfg.me"))
        a.tap('[data-new]');time.sleep(.3);img(a,'g3');a.fill('#gN','Los del martes');a.tap('#bx [data-c]');time.sleep(1.8);print(txt(a,'#cpB'));img(a,'g4')
        a.tap('[data-nm]');time.sleep(.3);a.tap('#bx [data-a=h]');time.sleep(.2);img(a,'g5');a.tap('#bx .go');time.sleep(2);print(txt(a,'#cpB'));img(a,'g6')
        a.tap('[data-play]');time.sleep(3);fast(a,2);print(a.evaluate("[lab.S.ph,lab.HN,lab.MT&&lab.MT.code,JSON.stringify(lab.RND)]"));img(a,'g7')
        a.tap('#iG');time.sleep(1);fast(a,.5);print(hole(a));fast(a,1);time.sleep(1);img(a,'g8');print(txt(a,'#end'))
        grp=a.evaluate("lab.MT.group.code");m=a.evaluate("lab.MT.code")
        c=mk2(b,url='?g='+grp);time.sleep(1.5);fast(c,.5);img(c,'g9');print(txt(c,'#bxI'));c.fill('#nmI','Prueba Dos');c.tap('#bx .go');time.sleep(3);fast(c,.5);print(txt(c,'#cpB'));img(c,'g10')
        c.tap('[data-play]');time.sleep(3);fast(c,2);img(c,'g11');print(c.evaluate("[JSON.stringify(lab.WN),lab.cup.position.toArray().map(x=>+x.toFixed(2)).join()]"),a.evaluate("[JSON.stringify(lab.seeded&&lab.RND.w)]"),c.evaluate("JSON.stringify(lab.RND.w)"))
        c.tap('#iG');time.sleep(1);fast(c,.5);k=0
        for i in range(40):
            s=shot(c,1);print('  ',s,c.evaluate("JSON.stringify(lab.FR.map(q=>[q.name,q.shots.length,q.at,q.done]))"))
            if s[0]=='rp' and k<14:
                for t in (.3,1.2,1.6,1.6):
                    fast(c,t)
                    if c.evaluate("lab.S.ph")!='rp':break
                    img(c,f'h{k}');k+=1
                skip(c);fast(c,.5);img(c,f'i{i}')
            elif s[0]=='rp':skip(c)
            if c.evaluate("lab.S.ph")=='end':break
        time.sleep(1);fast(c,.5);img(c,'g12');print(txt(c,'#end'));c.tap('#eA');time.sleep(2.5);fast(c,.3);img(c,'g13');print(txt(c,'#cpB'))
        for v in ('[data-v=t]','[data-v=l]','[data-tab=w]','[data-m=h]','[data-tab=d]','[data-tab=y]'):c.tap(v);time.sleep(1.6);img(c,'j'+v[6:-1].replace('=',''));print(v,txt(c,'#cpB')[:300])
    finally:
        for x in b.contexts:
            for y in x.pages:
                try:y.evaluate("lab.cfg.me&&lab.api('forget',{p_code:lab.cfg.me.code})");print('borrado')
                except Exception as e:print('!!',e)
        print(errs[:6]);print(CALLS);b.close()
