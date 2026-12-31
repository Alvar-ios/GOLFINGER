# robot: juega los 18 de Pebble desde una barra. python3 pbk.py blancas mid 3
from pbv import *
tee,sw,N=sys.argv[1],sys.argv[2],int(sys.argv[3]);HS=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else list(range(1,19))
J="""([h,sd,sw,tee,er])=>{lab.cfg.assist=sw;lab.cfg.tee=tee;lab.cfg.wind=0;let se=sd;const rnd=()=>{se=(se*16807)%2147483647;return se/2147483647};lab.RND.all=0;lab.RND.c='u';lab.RND.ev=null;lab.startHole(400+h);lab.teeOff();let n=0,g=0;while(n<9000&&g<18){lab.frame(1/20);n++;if(document.body.classList.contains('end'))break;if(lab.S.ph==='aim'){lab.toAddr();for(let k=0;k<3;k++)lab.frame(.05);const d=Math.hypot(lab.P.c[0]-lab.P.x,lab.P.c[1]-lab.P.f),c=lab.cfg.club,e=er*(rnd()-.5)*2;lab.hit(c===9||(c>=6&&c<=8)?Math.min(1,lab.bsAt(d+(c===9?.35:0))*(1+e*.12)):1-Math.abs(e)*.08,1,e*3,e*.25,0);g++}}return[h,lab.RD.n,document.body.classList.contains('end')?1:0,lab.RD.h.map(q=>q.c.slice(0,3)+Math.round(q.d||0)+'>'+(q.to||'')).join(' ')]}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=abre(b,HS[:1],tee=tee);pg.evaluate('void(lab.ren.render=()=>{})');tot=[0]*N;H={}
    for h in HS:
        pg.evaluate(f"lab.loadTile('{TP[h]}').then(()=>1)")
        for k in range(N):
            h,n,e,t=pg.evaluate(J,[h,1234+k*777,sw,tee,0 if k==0 else 1]);tot[k]+=n;H.setdefault(h,[]).append(n)
            if k==0 or n>8 or not e:print(k,h,'golpes',n,'' if e else 'SIN ACABAR',t[:330],flush=True)
    print('totales',tot);print(H);print(errs[:5]);b.close()
