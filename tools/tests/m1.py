from hl import *
import time
with sync_playwright() as p:
    b=p.chromium.launch(args=A+['--autoplay-policy=no-user-gesture-required']);pg=mk(b,390,780,True)
    pg.evaluate("lab.pause(0)")
    print(pg.evaluate('document.querySelector(".song")&&document.querySelector(".song").textContent'))
    pg.mouse.click(200,400);time.sleep(1.5)
    print('t0',pg.evaluate('JSON.stringify(lab.song)'))
    for t in (12,10,12,16):
        time.sleep(t);print(t,pg.evaluate('JSON.stringify(lab.song)'))
    print('names',pg.evaluate('document.querySelector(".song").textContent'),errs[:5])
