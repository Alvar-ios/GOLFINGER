exec(open('shot.py').read().split("with sync_playwright()")[0])
from PIL import Image
def sheet(n,names,w,h,cols):
    r=(len(names)+cols-1)//cols;o=Image.new('RGB',(w*cols,h*r));[o.paste(Image.open(f'shots/{x}.png').resize((w,h)),(w*(i%cols),h*(i//cols))) for i,x in enumerate(names)];o.save(f'shots/{n}.png')
import math
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=mk(p,390,780,True);sh=lambda n:pg.screenshot(path=f'shots/{n}.png');c=pg.context.new_cdp_session(pg)
    def ev(t,x=0,y=0):c.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[] if t=='touchEnd' else [{'x':x,'y':y}]})
    def swing(back,tb,fwd,tf,sf=0):
        x,y=170,480;ev('touchStart',x,y);t0=time.time()
        while (k:=(time.time()-t0)/tb)<1: e=.5-.5*math.cos(math.pi*k);ev('touchMove',x+back*e,y);time.sleep(.006)
        x2=x+back;t0=time.time()
        while (k:=(time.time()-t0)/tf)<1: e=k*k*(2-k);ev('touchMove',x2-fwd*e,y+sf*fwd*e);time.sleep(.004)
        ev('touchEnd')
    q=lambda e:pg.evaluate(e)
    adv(pg,.5,1/10);pg.tap('#bJug');print('jugar:',q("document.getElementById('jT').textContent"),q("lab.S.ph"))
    pg.tap('#bPra');pg.tap('[data-go=putt]');time.sleep(.9);adv(pg,.6,1/20);print('tras menú:',q("[lab.S.ph,document.body.className,document.body.dataset.z]"))
    q("document.body.classList.remove('new')")
    a0=q('lab.P.a');ev('touchStart',200,400)
    for i in range(20):ev('touchMove',200+i*4,400);time.sleep(.01)
    ev('touchEnd');print('apuntar gira',round((q('lab.P.a')-a0)*57.3,2),'°');adv(pg,.3,1/20);sh('e0')
    pg.tap('#go');adv(pg,.8,1/20);sh('e1');print('fase',q("[lab.S.ph,document.getElementById('tick').style.left]"))
    for k,(bk,fw,tf) in enumerate([(50,150,.6),(60,170,.45),(50,150,.35)]):
        swing(bk,.4,fw,tf);r=q("lab.res&&[+lab.res.sp.toFixed(2),lab.S.ph]");adv(pg,9,1/30);print('putt',r,q("[lab.res&&lab.res.msg,lab.S.ph,document.getElementById('nT').textContent,document.getElementById('nO').textContent]"))
        if q("lab.S.ph")=='aim':pg.tap('#go');adv(pg,.6,1/20)
    sh('e2');pg.tap('#movB');time.sleep(.9);adv(pg,.6,1/20);print('mover',q("lab.S.ph"));sh('e3')
    pg.tap('#home');time.sleep(.9);adv(pg,.4,1/10);sh('e4');print('menú',q("document.body.className"))
    pg.tap('[data-go=chip]');time.sleep(.9);adv(pg,.6,1/20);sh('e5');pg.tap('#go');adv(pg,.8,1/20)
    for bk,fw,tf in [(80,220,.5),(80,220,.35)]:
        swing(bk,.4,fw,tf);adv(pg,9,1/30);print('chip',q("[+lab.res.sp.toFixed(2),lab.res.msg,lab.S.ph,document.getElementById('nC').textContent,document.getElementById('nO').textContent,document.getElementById('tick').style.left]"))
        if q("lab.S.ph")=='aim':pg.tap('#go');adv(pg,.6,1/20)
    # bucle masivo: todas las zonas, sin atascos
    r=q("""()=>{const out={};for(const z of ['putt','chip','range']){lab.enter(z);let hole=0,stuck=0,n=0;for(let i=0;i<40;i++){if(lab.S.ph==='aim')lab.toAddr();for(let j=0;j<12;j++)lab.frame(.05);lab.hit(.5+Math.random()*.5,z==='putt'?.2+Math.random()*.4:.2+Math.random()*.8,(Math.random()-.5)*6,(Math.random()-.5)*.8);let k=0;while(!['addr','aim'].includes(lab.S.ph)&&k++<600)lab.frame(.05);if(k>=600)stuck++;n++}out[z]=[n,stuck,JSON.stringify(lab.st[z]||0)]}return out}""");print(r)
    pg=mk(p,844,390,True);adv(pg,.5,1/10);pg.screenshot(path='shots/h0.png');pg.evaluate("document.getElementById('bPra').click()");pg.screenshot(path='shots/h1.png')
    pg.evaluate("document.getElementById('wipe').className='';lab.enter('putt');document.body.classList.remove('new')");adv(pg,.6,1/20);pg.screenshot(path='shots/h2.png');pg.evaluate("lab.toAddr()");adv(pg,.6,1/20);pg.screenshot(path='shots/h3.png')
    pg=mk(p,1180,700,False);adv(pg,.5,1/10);pg.screenshot(path='shots/k0.png');pg.evaluate("lab.enter('chip')");adv(pg,.6,1/20);pg.screenshot(path='shots/k1.png');pg.evaluate("lab.enter('range');lab.toAim()");adv(pg,.7,1/20);pg.screenshot(path='shots/k2.png')
    print([e for e in errs if 'stall' not in e][:8])
    sheet('Y1',['e0','e1','e2','e3','e4','e5'],390,780,6);sheet('Y2',['h0','h1','h2','h3'],844,390,2);sheet('Y3',['k0','k1','k2'],826,490,2);b.close()
