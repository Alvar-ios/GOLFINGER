# foto del campo para el menú (y su versión nevada): campos/clubcampo.jpg y -nieve.jpg
import sys;sys.path.insert(0,'/home/claude/golf')
from kk import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A)
    for xm in(False,True):
        pg=abre(b,[1],800,444,xm=xm,dpr=2);ev=pg.evaluate;ev("lab.startHole(301)")
        for i in range(12):ev("lab.frame(.05)")
        m=img(ev("vista(40,-206,17,200,-128,7,46)"));print(m.size);m.resize((800,444),Image.LANCZOS).save('campos/clubcampo'+('-nieve' if xm else '')+'.jpg',quality=84,optimize=False);pg.context.close()
    print([e for e in errs if '404' not in e][:3]);b.close()
