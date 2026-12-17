from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);g=mk(b,360,640,True);q=g.evaluate
    q("document.body.classList.remove('new');lab.pause(0);lab.cfg.nm={hcp:true,fmt:'match'}");q("newMatch('XXXX')");time.sleep(.8)
    print(q("[...document.querySelectorAll('#bx [data-o=hcp]')].map(x=>x.textContent+':'+x.getAttribute('aria-pressed'))"),errs[:3]);b.close()
