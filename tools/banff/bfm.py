from bfv import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);ims=[]
    def s(pg,t=700):
        pg.wait_for_timeout(t);pg.screenshot(path='shots/_z.png');ims.append(Image.open('shots/_z.png').convert('RGB').resize((390,844)) if pg.viewport_size['width']<500 else Image.open('shots/_z.png').convert('RGB'))
    pg=abre(b,[1],390,844);ev=pg.evaluate;ev("lab.pause(0)")
    ev("lab.page?lab.page(4):0");s(pg,900);ev("document.querySelector('#crZ').scrollIntoView();document.querySelector('#crZ').click()");s(pg,900)
    print(ev("[document.querySelector('#crZ').hidden,document.querySelector('#c5')?document.querySelector('#c5').innerText.slice(0,160):'']"))
    ev("lab.cfg.nxx=1");pg.evaluate("()=>{const g=[...document.querySelectorAll('button')].find(b=>b.offsetParent&&/Empezar|¡A jugar|Jugar|Salir/.test(b.textContent)&&b.classList.contains('big'));window.G_=g&&g.textContent;g&&g.click()}");print(ev("window.G_"));pg.wait_for_timeout(6000);s(pg);print(ev("[lab.S.ph,lab.HN]"))
    ev("lab.loadTile('NC').then(()=>lab.startHole(618))");pg.wait_for_timeout(5000);ev("lab.teeOff()");s(pg,2500)
    ev("lab.menu()");s(pg,2500);print('vuelta al menú',ev("[lab.S.ph,lab.scene.fog.color.getHexString(),lab.NZ&&1]"))
    for h,t in((1,'A'),(301,'KK')):
        ev(f"void lab.go({h})");s(pg,8000)
    print([e for e in errs if 'GPU' not in e][:6]);b.close()
hoja(ims,'/tmp/b6.png',len(ims))
