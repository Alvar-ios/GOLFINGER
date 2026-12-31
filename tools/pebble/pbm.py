# menús: panel de pruebas, elegir campo y preparar la salida, desde cero y con el dedo
from pbv import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);ims=[]
    for W,H,lang in((390,844,'es'),(360,640,'en')):
        c=b.new_context(viewport=dict(width=W,height=H),has_touch=True,is_mobile=True);c.route('**/*.supabase.co/**',lambda r:r.abort());c.add_init_script("if(!localStorage.golpeo)localStorage.setItem('golpeo',JSON.stringify({lang:'%s',bien:1,tu:1,shots:9,nvE:1,eqv:1}))"%lang)
        pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.goto('http://localhost:8765/?pruebas=1');pg.wait_for_function('()=>window.lab&&lab.loadTile',timeout=60000);pg.wait_for_timeout(2500);ev=pg.evaluate;ev('lab.pause(1);lab.frame(.05)')
        def s():
            pg.wait_for_timeout(350);pg.screenshot(path='shots/_m.png');i=Image.open('shots/_m.png').convert('RGB');o=Image.new('RGB',(390,844),'#222');o.paste(i,(0,0));ims.append(o)
        s();ev("document.querySelector('[data-pr=pb]').click()");ev("document.querySelector('[data-pr=va]').click()");s();ev("document.querySelector('#bx .go').click()");ev("document.getElementById('bJug').click()");pg.wait_for_timeout(500);s()
        print(ev("JSON.stringify([...document.querySelectorAll('.crs')].map(e=>[e.dataset.c,e.hidden,Math.round(e.getBoundingClientRect().height)]))"),ev("document.getElementById('menu').scrollHeight+' '+innerHeight"))
        ev("document.getElementById('crM').click()");pg.wait_for_timeout(300);s();ev("document.querySelector('#sQ [value=\"1\"]').click()");s()
        ev("document.querySelector('#mBk').click();document.querySelector('#crV').click()");pg.wait_for_timeout(300);s();c.close()
    print(errs[:5]);b.close()
hoja(ims,'shots/menus.jpg',6)
