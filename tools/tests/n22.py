from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);g=mk(b,360,640,True);q=g.evaluate
    q("document.body.classList.remove('new');lab.pause(0)");q("lab.cpOpen('w')");time.sleep(4);g.screenshot(path='shots/k0.png')
    q("document.querySelector('[data-m=p]').click()");time.sleep(3);g.screenshot(path='shots/k1.png')
    q("document.querySelector('[data-m=h]').click()");time.sleep(2);q("[...document.querySelectorAll('#cpB .lnk')].find(e=>e.textContent.includes('Pedreña')).click()");time.sleep(3);g.screenshot(path='shots/k2.png')
    print(errs[:4]);sheet('K',['k0','k1','k2'],360,640,3);b.close()
