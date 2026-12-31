# secuencia de un golpe con fotos: python3 p3w.py salida hoyo palo fuerza "t1,t2,..."
from p3v import *
out,h,c,pw,ts=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),[float(x) for x in sys.argv[5].split(',')]
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=abre(b,[h],tee=sys.argv[6] if len(sys.argv)>6 else 'negras');ev=pg.evaluate;ims=[]
    snap=lambda:(pg.screenshot(path='shots/_p.png'),ims.append(Image.open('shots/_p.png').convert('RGB')))
    ev("lab.cfg.wind=0");ev(f"lab.startHole({500+h})")
    if 'fly' in sys.argv:
        for t in(2.5,6.5,11):
            for i in range(28):ev("lab.frame(.1)")
            snap()
    ev("lab.teeOff()")
    for i in range(30):ev("lab.frame(.05)")
    if c>=0:ev(f"lab.cfg.club={c}")
    ev("lab.frame(.05)");pg.wait_for_timeout(200);snap()
    ev("lab.toAddr()")
    for i in range(12):ev("lab.frame(.05)")
    snap();ev(f"lab.hit({pw},1,0,0,0)");e=0
    for t in ts:
        for i in range(round((t-e)*30)):ev("lab.frame(1/30)")
        e=t;snap()
    print(ev("JSON.stringify(lab.RD.h)")[:300],errs[:3]);b.close()
hoja(ims,out,None)
