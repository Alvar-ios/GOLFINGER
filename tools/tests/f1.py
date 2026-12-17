from hl import *
import sys
with sync_playwright() as p:
    b=p.chromium.launch(args=A);n=[]
    for tag,blk in (('con',0),('sin',1)):
        c=b.new_context(viewport={'width':390,'height':780},has_touch=True,is_mobile=True);pg=c.new_page();log=[]
        pg.on('response',lambda r:log.append((r.status,r.url[:90])) if 'font' in r.url else None);pg.on('requestfailed',lambda r:log.append(('FALLA',r.url[:90])) if 'font' in r.url else None)
        pg.route('**/cdn.jsdelivr.net/**',lambda r:r.fulfill(path='node_modules/three/build/three.min.js',content_type='text/javascript'))
        if blk:pg.route('**/fonts.g*/**',lambda r:r.abort())
        pg.goto('http://127.0.0.1:8765/index.html',wait_until='domcontentloaded');pg.wait_for_function('window.lab',timeout=60000);time.sleep(2);adv(pg,.2,.1);print(tag,log[:6],pg.evaluate("[...document.fonts].map(f=>f.family+' '+f.weight+' '+f.status).slice(0,8)"));pg.screenshot(path=f'shots/f_{tag}.png');n.append(f'f_{tag}');c.close()
    sheet('F',n,390,780,2);b.close()
