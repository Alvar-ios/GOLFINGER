from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);g=mk(b,844,390,True);q=g.evaluate
    q("document.body.classList.remove('new');lab.pause(0)");time.sleep(1.5);g.screenshot(path='shots/m0.png')
    g2=mk(b,360,640,True);q=g2.evaluate
    q("document.body.classList.remove('new');lab.pause(0)");q("newMatch('XXXX')");time.sleep(1);g2.screenshot(path='shots/m1.png')
    q("lab.cpOpen('w')");time.sleep(3.5);g2.screenshot(path='shots/m2.png')
    print(errs[:4]);sheet('M',['m0','m1','m2'],360,640,3);b.close()
