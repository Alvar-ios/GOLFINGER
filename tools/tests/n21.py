from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);g=mk(b,844,390,True);g.evaluate("lab.cfg.campo='n';document.body.classList.remove('new');document.getElementById('bJug').click()");adv(g,.3,.1)
    print(g.evaluate("['cv','vs','hv','hs','b3','m3','menu'].map(i=>{const r=document.getElementById(i).getBoundingClientRect();return i+':'+Math.round(r.top)+'-'+Math.round(r.bottom)+' '+getComputedStyle(document.getElementById(i)).gap})"))
    print(g.evaluate("(()=>{const e=document.querySelector('#hs button');const c=getComputedStyle(e);return[e.getBoundingClientRect().height,c.minHeight,c.paddingTop,document.querySelector('#vs button').getBoundingClientRect().height]})()"))
    b.close()
