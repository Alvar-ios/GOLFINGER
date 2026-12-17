from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate
    q("lab.ren.render=()=>{};0");w=lambda t=.9:(pg.wait_for_timeout(int(t*1000)),adv(pg,.2,.05))
    pg.click('#bEq');w();print('abre',q("[document.body.className,lab.GE]"))
    pg.click('[data-o=low]');w(.1);pg.click('[data-g=iron]');w(.1);pg.click('[data-o=blade]');w(.1);
    pg.click('[data-g=ropa]');w(.1);pg.click('[data-w=z][data-v="1"]');w(.1);pg.click('[data-w=tc][data-v="#ffc93c"]');w(.1);pg.click('[data-g=iron]');w(.1)
    pg.click('#eqY');w();print('probar',q("[document.body.className,document.body.dataset.z,lab.cfg.club,lab.cfg.eq,lab.cfg.ch.z,lab.cfg.ch.tc]"))
    print('audio',q("lab.AC2&&lab.AC2.state"));q("lab.toAddr();lab.hit(1,1,0,0)");adv(pg,12,1/30);print('golpe',q("lab.res.msg"))
    q("document.getElementById('gear').click()");w(.1);pg.click('#home');w();print('menú',q("document.body.className"))
    pg.click('#bBack');w(.1);pg.click('#bEq');w();pg.click('#eqB');w();print('vuelve',q("[document.body.className,lab.cfg.club]"))
    s=q("localStorage.getItem('golpeo')");pg.reload(wait_until='domcontentloaded');pg.wait_for_function('window.lab',timeout=60000);print('recarga',q("[lab.cfg.eq,lab.cfg.ch.tc]"));print(errs[:4]);b.close()
