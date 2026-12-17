import time,math,sys,os
URL=os.environ.get('GOLF_URL','http://127.0.0.1:8765/index.html')  # GOLF_URL=https://golfinger.vercel.app/ para probar la web publicada
from PIL import Image
from playwright.sync_api import sync_playwright
errs=[];A=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
def mk(b,w,h,touch):
    c=b.new_context(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch);pg=c.new_page()
    pg.on('console',lambda m:errs.append(m.text[:400]) if m.type in('error','warning') and 'stall' not in m.text else None);pg.on('pageerror',lambda e:errs.append('PE '+str(e)+(e.stack or '')[:300]))
    pg.route('**/fonts.g*/**',lambda r:r.abort());pg.route('**/cdn.jsdelivr.net/**',lambda r:r.fulfill(path='node_modules/three/build/three.min.js',content_type='text/javascript'))
    pg.goto(URL,wait_until='domcontentloaded');pg.wait_for_function('window.lab',timeout=60000);pg.evaluate('lab.pause(1);Promise.all(["A","B","C","D","E","P","Q","R"].map(k=>lab.loadTile(k))).then(()=>1)');return pg
def adv(pg,t,dt=1/60):pg.evaluate('([n,d])=>{for(let i=0;i<n;i++)lab.frame(d)}',[round(t/dt),dt])
def sheet(n,names,w,h,cols):
    r=(len(names)+cols-1)//cols;o=Image.new('RGB',(w*cols,h*r));[o.paste(Image.open(f'shots/{x}.png').resize((w,h)),(w*(i%cols),h*(i//cols))) for i,x in enumerate(names)];o.save(f'shots/{n}.png')
