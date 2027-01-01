# fotos libres de Banff: python3 bfc.py salida "hoyo:x,f,alto>x,f,alto;..."  (metros de la tesela). 'g6' = al green del 6 desde d metros
from bfv import *
import math
H=json.load(open('bf/hoyosN.json'));out=sys.argv[1];W,HH=(900,520)
with sync_playwright() as p:
    b=p.chromium.launch(args=A);L=sys.argv[2].split(';');hs=[int(q.split(':')[0]) for q in L];pg=abre(b,hs,W,HH);ims=[];ev=pg.evaluate
    for q in L:
        h,c=q.split(':');h=int(h);z=H[str(600+h)]
        if c[0]=='g':
            d,al=[float(v) for v in c[1:].split(',')];g=z['gc'];e=z['CL'][-2] if z['par']>3 else z['tees'][2];l=math.hypot(g[0]-e[0],g[1]-e[1]);u=((g[0]-e[0])/l,(g[1]-e[1])/l);a=[g[0]-u[0]*d,g[1]-u[1]*d,al];t=[g[0],g[1],1]
        else:a,t=[[float(v) for v in r.split(',')] for r in c.split('>')]
        ev(f"lab.loadTile('{TP[h]}').then(()=>{{lab.startHole({600+h})}})")
        for i in range(3):ev("lab.frame(.05)")
        ev("([a,z])=>{const g=lab.C16,G=g.f,v=q=>{const o=lab.cam.position.clone();o.set(q[0],Math.max(G.H(q[0],q[1]),0)+q[2],-q[1]);g.root.updateWorldMatrix(true,false);return g.root.localToWorld(o)};lab.cam.position.copy(v(a));lab.cam.up.set(0,1,0);lab.cam.lookAt(v(z));lab.cam.updateMatrixWorld();lab.ren.render(lab.scene,lab.cam);lab.ren.render(lab.scene,lab.cam);window.FOTO=lab.ren.domElement.toDataURL('image/jpeg',.92)}",[a,t])
        d=ev("FOTO");ims.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize((W,HH)))
    print(errs[:4]);b.close()
hoja(ims,out,2)
