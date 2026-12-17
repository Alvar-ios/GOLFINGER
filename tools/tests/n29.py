from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);g=mk(b,844,390,True);q=g.evaluate
    q("document.body.classList.remove('new');lab.pause(0)");time.sleep(1);q("document.getElementById('bJug').click()");time.sleep(1.2);g.screenshot(path='shots/j0.png')
    g2=mk(b,390,780,True);q=g2.evaluate
    q("document.body.classList.remove('new');lab.pause(0)");time.sleep(1);q("document.getElementById('bJug').click()");time.sleep(1.2);g2.screenshot(path='shots/j1.png')
    q("document.getElementById('bJug').click()");print(errs[:3]);b.close()
