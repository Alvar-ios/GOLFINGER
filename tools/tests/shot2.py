exec(open('shot.py').read().split("with sync_playwright()")[0])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=mk(p,390,780,True);adv(pg,.5,1/20)
    pg.evaluate('lab.S.max=1;lab.hit(1,1,-3,.1)')
    n=0
    for t in [.2,.12,.12,.12,.15,.2,.6,1.4]:
        adv(pg,t,1/60);pg.screenshot(path=f'shots/a{n}.png');n+=1
    c=pg.context.new_cdp_session(pg)
    pg2=mk(p,844,390,True);adv(pg2,.5,1/20);pg2.screenshot(path='shots/l0.png')
    pg2.evaluate("lab.cfg.hand=-1;lab.cfg.shots=5;document.body.classList.remove('new');lab.apply();lab.S.x=lab.S.max=.6");adv(pg2,.4,1/20);pg2.screenshot(path='shots/l1.png')
    pg2.evaluate("lab.S.x=lab.S.max=0;lab.hit(1,1,-6,0)");adv(pg2,2.2,1/30);pg2.screenshot(path='shots/l2.png')
    pg2.evaluate("document.getElementById('gear').click()");pg2.screenshot(path='shots/l3.png')
    pg3=mk(p,390,780,True);pg3.evaluate("document.getElementById('gear').click()");pg3.screenshot(path='shots/s0.png')
    pg3.evaluate("document.getElementById('ok').click();document.body.classList.remove('new');lab.setClub(4);lab.hit(.9,1,4,.5)");adv(pg3,10,1/20);pg3.evaluate("document.getElementById('moreB').click()");pg3.screenshot(path='shots/s1.png')
    print([e for e in errs if 'stall' not in e][:8]);b.close()
from PIL import Image
w=Image.new('RGB',(390*5,780*2));[w.paste(Image.open(f'shots/{n}.png'),(390*(i%5),780*(i//5))) for i,n in enumerate(['a0','a1','a2','a3','a4','a5','a6','a7','s0','s1'])];w.save('shots/A.png')
w=Image.new('RGB',(844*2,390*2));[w.paste(Image.open(f'shots/l{i}.png'),(844*(i%2),390*(i//2))) for i in range(4)];w.save('shots/L.png')
