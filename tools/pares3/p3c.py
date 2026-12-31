# foto desde cualquier sitio: python3 p3c.py salida "hoyo:x,f,alto>x,f,alto;..." [ancho]
from p3v import *
out=sys.argv[1];L=[q.split(':') for q in sys.argv[2].split(';')];W,H=(844,480) if len(sys.argv)>3 else (390,600)
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=abre(b,[int(L[0][0])],W,H);ims=[];ev=pg.evaluate;print(ev("Object.keys(lab).join(' ')")[:900]);u=None
    for h,c in L:
        h=int(h);a,z=[[float(v) for v in q.split(',')] for q in c.split('>')]
        if h!=u:
            ev(f"lab.loadTile('{TP[h]}').then(()=>{{lab.startHole({500+h})}})");u=h
            for i in range(3):ev("lab.frame(.05)")
        ev("([a,z])=>{const g=lab.C16,G=g.f,y=(X,F)=>Math.max(G.H(X,F),-3),v=(q)=>{const o=lab.cam.position.clone();o.set(q[0],y(q[0],q[1])+q[2],-q[1]);g.root.updateWorldMatrix(true,false);return g.root.localToWorld(o)};const p=v(a),t=v(z);lab.cam.position.copy(p);lab.cam.up.set(0,1,0);lab.cam.lookAt(t);lab.cam.updateMatrixWorld();lab.ren.render(lab.scene,lab.cam);window.FOTO=lab.ren.domElement.toDataURL('image/jpeg',.9)}",[a,z])
        d=ev("FOTO");ims.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize((W,H)))
    print(errs[:4]);b.close()
hoja(ims,out,3 if W>500 else None)
