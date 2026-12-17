from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);g=mk(b,360,640,True);q=g.evaluate
    q("document.body.classList.remove('new');lab.pause(0)");q("lab.cpOpen('w')");time.sleep(4);g.screenshot(path='shots/k0.png')
    q("lab.newMatch&&0");
    print(q("typeof newMatch"))
    try:
        q("newMatch('XXXX')");time.sleep(1);q("document.querySelector('#bx [data-x=p]').click()");time.sleep(.5);g.screenshot(path='shots/k1.png')
    except Exception as e:print(e)
    print(errs[:4]);sheet('K',['k0','k1'],360,640,2);b.close()
