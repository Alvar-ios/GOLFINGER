from hl import *
import sys
W_,H_=(int(x) for x in sys.argv[2].split('x')) if len(sys.argv)>2 else (390,780)
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,W_,H_,True);q=pg.evaluate;n=[]
    def s(k):pg.wait_for_timeout(150);pg.screenshot(path=f'shots/{k}.png');n.append(k)
    if sys.argv[1]=='menu':
        adv(pg,.2,.05);s('m0');q("lab.eqOpen()")
        for g,o in (('wood',('max','std','low')),('iron',('pd','cav','blade')),('wedge',('rust','chrome')),('putt',('blade','mallet'))):
            for k in o:
                q(f"lab.cfg.eq.{g}='{k}';lab.eqShow('{g}')");adv(pg,1.6,.05);s('q'+g+k)
        q("lab.eqShow('ropa')");adv(pg,1.5,.05);s('r0');q("Object.assign(lab.cfg.ch,{z:1,zc:'#23282e',p:1,pc:'#c9b48a',t:1,tc:'#ff5a3c',g:0});lab.eqShow('ropa')");adv(pg,2,.05);s('r1')
        sheet('EQ',n,W_,H_,7 if W_<H_ else 4)
    print(errs[:4]);b.close()
