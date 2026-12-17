from hl import *
import base64
with sync_playwright() as p:
    b=p.chromium.launch(args=A+['--autoplay-policy=user-gesture-required']);pg=mk(b,390,780,True);q=pg.evaluate;print(errs[:4]);adv(pg,.2,.1);pg.screenshot(path='shots/k0.png')
    print('antes de tocar',q("JSON.stringify(lab.song)"));pg.tap('#bJug');time.sleep(2);adv(pg,.2,.1);print('tras tocar',q("JSON.stringify(lab.song)"))
    print('señal',q("""async()=>{const a=lab.AC.createAnalyser();a.fftSize=2048;return lab.AC.state}"""))
    pg.tap('#mNow');time.sleep(1.5);print('cambio',q("[lab.song.n,document.getElementById('mNow').textContent,JSON.stringify(lab.song.dec)]"));pg.screenshot(path='shots/k1.png')
    R="""{sc:[4,4,5,3,2,4,6,2,5],st:[{p:2,g:1,d:228},{p:2,g:1,d:236},{p:2,g:0,d:243},{p:1,g:1,d:224},{p:1,g:1,d:0},{p:2,g:1,d:268},{p:2,g:0,d:241},{p:1,g:1,d:0},{p:2,g:1,d:246}],tee:'amarillas',d:new Date().toISOString(),rec:true}"""
    q("()=>{lab.cfg.last="+R+";lab.cfg.nom='Álvaro';lab.openCard(0)}");time.sleep(.25);pg.screenshot(path='shots/k2.png');time.sleep(.9);pg.screenshot(path='shots/k3.png')
    open('shots/card.png','wb').write(base64.b64decode(q("lab.paintCard(lab.cfg.last).toDataURL('image/png').split(',')[1]")))
    q("()=>{lab.cfg.last.sc=[7,5,6,5,4,5,6,4,6];lab.cfg.last.rec=false;lab.cfg.nom=''}");open('shots/card2.png','wb').write(base64.b64decode(q("lab.paintCard(lab.cfg.last).toDataURL('image/png').split(',')[1]")))
    with pg.expect_download(timeout=4000) as d:pg.tap('#tjS')
    print('descarga',d.value.suggested_filename,q("document.getElementById('tjT').textContent"));print(errs[:5])
    sheet('K',['k0','k1','k2','k3'],390,780,4);b.close()
Image.open('shots/card.png').convert('RGB').save('shots/c1.png');a=Image.open('shots/card.png').convert('RGB');c=Image.open('shots/card2.png').convert('RGB');o=Image.new('RGB',(2160,1350));o.paste(a,(0,0));o.paste(c,(1080,0));o.resize((1620,1012)).save('shots/cards.png')
