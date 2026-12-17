from hl import *
R="""{sc:[4,4,5,3,2,4,6,2,5],st:[{p:2,g:1,d:228},{p:2,g:1,d:236},{p:2,g:0,d:243},{p:1,g:1,d:224},{p:1,g:1,d:0},{p:2,g:1,d:268},{p:2,g:0,d:241},{p:1,g:1,d:0},{p:2,g:1,d:246}],tee:'amarillas',d:new Date().toISOString(),rec:false}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=A)
    pg=mk(b,360,640,True);q=pg.evaluate;q("()=>{lab.cfg.last="+R+"}");pg.tap('#bJug');adv(pg,.2,.1);time.sleep(.3);pg.screenshot(path='shots/m0.png');pg.tap('#bLast');time.sleep(1);pg.screenshot(path='shots/m1.png');pg.tap('#tjM');time.sleep(.2);print('cerrada',q("document.body.className"))
    # música al jugar: más baja, y apagado desde Pausa
    pg.tap('[data-h="14"]');time.sleep(1.2);adv(pg,.3,.1);pg.tap('#iG');time.sleep(1);adv(pg,.6,.1);print('jugando',q("JSON.stringify(lab.song)"));pg.tap('#gear');time.sleep(.2);q("document.querySelector('#set form').scrollTop=900");pg.screenshot(path='shots/m2.png')
    pg.tap('[data-k=mus] [value="0"]');time.sleep(1);print('apagada',q("JSON.stringify(lab.song)"));pg.tap('[data-k=mus] [value="1"]');time.sleep(1);print('encendida',q("JSON.stringify(lab.song)"));pg.tap('#mSet');time.sleep(.5);print(q("document.getElementById('mSet').textContent"))
    g=mk(b,844,390,True);g.evaluate("()=>{lab.cfg.last="+R+";lab.openCard(0)}");time.sleep(1);g.screenshot(path='shots/m3.png')
    sheet('M',['m0','m1','m2'],360,640,3);print(errs[:5]);b.close()
