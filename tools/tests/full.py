exec(open('shot.py').read().split("with sync_playwright()")[0])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=mk(p,390,780,True);pg.evaluate("document.body.classList.remove('new')")
    # ciclo completo con todos los palos, efectos a tope y sin efectos, y volver siempre a la bola
    for J in (0,1,1.8):
        pg.evaluate(f"lab.cfg.juice={J};lab.apply()")
        for i in range(10):
            pg.evaluate(f"lab.setClub({i})");adv(pg,.5,1/15);pg.evaluate("lab.hit(1,.9,-4,.3)");adv(pg,14,1/15)
            ph,c=pg.evaluate("[lab.S.ph,document.getElementById('nT').textContent]");print(J,i,ph,c,end=' | ')
        print()
    pg.evaluate("lab.setClub(4);lab.hit(1,1,0,1.6)");adv(pg,.3,1/30);pg.screenshot(path='shots/w0.png');adv(pg,1.5,1/30);print('aire',pg.evaluate("lab.S.ph"))
    pg.evaluate("lab.hit(1,1,0,-1.2)");adv(pg,1.4,1/30);pg.screenshot(path='shots/w1.png');adv(pg,8,1/20)
    pg.evaluate("lab.setClub(9)");adv(pg,.6,1/20);pg.evaluate("lab.hit(.4,.5,1,0)");adv(pg,.5,1/30);pg.screenshot(path='shots/w2.png')
    print([e for e in errs if 'stall' not in e][:8]);b.close()
from PIL import Image
w=Image.new('RGB',(390*3,780));[w.paste(Image.open(f'shots/w{i}.png'),(390*i,0)) for i in range(3)];w.save('shots/Wh.png')
