from p3v import *
ims=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=A)
    for W,H,l in ((390,844,'es'),(360,640,'en')):
        c=b.new_context(viewport=dict(width=W,height=H),has_touch=True,is_mobile=True)
        c.route('**/*.supabase.co/**',lambda r:r.abort());c.add_init_script("if(!localStorage.golpeo)localStorage.setItem('golpeo',JSON.stringify({lang:'%s',bien:1,tu:1,shots:9,nvE:1,eqv:1,campo:'y',tee:'blancas',me:{name:'Prueba',code:'xxxx'}}));localStorage.setItem('golfPru',JSON.stringify({pb:1,va:1,p3:1}))"%l)
        pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.goto('http://localhost:8765/');pg.wait_for_function('()=>window.lab&&lab.loadTile',timeout=60000);pg.wait_for_timeout(2500);ev=pg.evaluate
        def f():
            pg.wait_for_timeout(500);ims.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB').resize((390,int(390*H/W))))
        ev("lab.page(4)");f();ev("()=>{const e=document.querySelector('#crY');e.scrollIntoView({block:'center'})}");f()
        ev("document.querySelector('#crY').click()");pg.wait_for_timeout(500);f()
        if l=='es':ev("lab.manGo&&0")
        ev("document.querySelector('#bGo6').click()");pg.wait_for_timeout(6000);f()
    print(errs[:4]);b.close()
hoja(ims,'shots/menus.jpg',8)
