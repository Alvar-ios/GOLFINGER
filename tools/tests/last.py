src=open('e2e.py').read();exec(src[:src.index("with sync_playwright() as p:")])
with sync_playwright() as p:
    A=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
    for n,(w,h,t) in {'movil':(390,780,True),'apaisado':(844,390,True),'pc':(1180,700,False)}.items():
        b=p.chromium.launch(args=A);errs.clear();pg=mk(p,w,h,t);adv(pg,.5,1/10);pg.screenshot(path=f'shots/f_{n}0.png')
        for z in('putt','chip','range'):
            pg.evaluate(f"lab.enter('{z}')");adv(pg,.6,1/20)
            if z=='range':pg.evaluate('lab.toAim()');adv(pg,.6,1/20);pg.screenshot(path=f'shots/f_{n}1.png')
            pg.evaluate("lab.toAddr();for(let i=0;i<14;i++)lab.frame(.05);lab.hit(1,.5,0,0)");adv(pg,12,1/15)
        if n=='movil':
            # putt embocado: busca puntería y fuerza con la misma física y lo tira en el juego
            print(pg.evaluate("""()=>{lab.enter('putt');lab.P={x:-1,f:36.5,a:Math.atan2(2,4.7),c:[1,41.2]};const g=Golf.GR.putt,a0=lab.P.a,D=Math.hypot(2,4.7);let f=null;for(let k=-14;k<15&&!f;k+=.5)for(let v=.4;v<.6;v+=.01){const a=k/57.3,q=Golf.launch(Golf.shot(Golf.CLUBS[9],.3,v,0,0),1);q.gnd=Golf.terrain(g,-1,36.5,a0+a);q.cup=[D*Math.cos(a),-D*Math.sin(a)];Golf.run(q);if(q.mode==='hole'){f=[k,v];break}}
              lab.P={x:-1,f:36.5,a:a0+f[0]/57.3,c:[1,41.2]};lab.toAddr();for(let i=0;i<14;i++)lab.frame(.05);lab.hit(.3,f[1],0,0);let n=0;while(lab.ball&&!Golf.over(lab.ball)&&n++<400)lab.frame(1/60);for(let i=0;i<12;i++)lab.frame(1/60);return[f,lab.ball.mode,lab.res.msg,lab.S.ph]}"""));pg.screenshot(path='shots/f_hole.png');adv(pg,2,1/30);print('tras embocar:',pg.evaluate("[lab.S.ph,lab.st.putt]"))
        if n=='pc':
            pg.evaluate("lab.enter('putt')");adv(pg,.5,1/20);a=pg.evaluate('lab.P.a');pg.keyboard.press('ArrowRight');pg.keyboard.press('Enter');adv(pg,.5,1/20);print('teclado',round(pg.evaluate('lab.P.a')-a,4),pg.evaluate('lab.S.ph'));pg.keyboard.press('a');print(pg.evaluate('lab.S.ph'));pg.keyboard.press('m');time.sleep(.9);print('mover',pg.evaluate('lab.S.ph'))
        print(n,'errores:',[e for e in errs if 'stall' not in e][:3]);b.close()
    o=Image.new('RGB',(390*3+844,780));[o.paste(Image.open(f'shots/{f}.png'),xy) for f,xy in [('f_movil1',(0,0)),('f_hole',(390,0)),('f_movil0',(780,0)),('f_apaisado0',(1170,0)),('f_apaisado1',(1170,390))]];o.save('shots/F.png')
