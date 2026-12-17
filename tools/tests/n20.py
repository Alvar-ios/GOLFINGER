from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A)
    for i,(w,h) in enumerate([(360,600),(844,390),(1280,720)]):
        g=mk(b,w,h,w<800);g.evaluate("lab.cfg.campo='n';document.body.classList.remove('new');document.getElementById('bJug').click()");adv(g,.3,.1);g.screenshot(path=f'shots/x{i}.png')
        print(g.evaluate("(()=>{const r=document.getElementById('bBack3').getBoundingClientRect(),c=document.getElementById('cv').getBoundingClientRect();return[r.bottom,innerHeight,c.top]})()"))
    print(errs[:3]);b.close()
