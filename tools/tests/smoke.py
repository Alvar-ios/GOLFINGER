from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True)
    adv(pg,1,1/60)
    print('errs',errs[:5])
    b.close()
