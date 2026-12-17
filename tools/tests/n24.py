from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A)
    for i,(w,h) in enumerate([(360,600),(844,390)]):
        g=mk(b,w,h,True);g.evaluate("document.body.classList.remove('new');lab.pause(0)");adv(g,.3,.1);g.screenshot(path=f'shots/y{i}.png')
        g.evaluate("lab.cpOpen('w')");time.sleep(4);g.screenshot(path=f'shots/y{i}w.png')
    print(errs[:3]);b.close()
