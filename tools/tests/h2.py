from hl import *
PLAY="""(o)=>{ // juega con el palo y la puntería recomendados; o = error máximo
 const L=lab,out=[];let g=0;
 while(L.S.ph!=='end'&&g++<40){ if(L.S.ph==='aim')L.toAddr();for(let i=0;i<16;i++)L.frame(.05);
  const putt=L.cfg.club===9,D=Math.hypot(L.cupL.x,L.cupL.z);let sp=1,bs=1,lr=0;
  if(L.sh()){bs=Math.min(1,L.bsAt(D+(putt?.25:0)));bs=Math.max(.03,bs+.02*o.e*(Math.random()-.5)*2);lr=.45*o.e*(Math.random()-.5)}
  else{const car=Golf.CLUBS[L.cfg.club].carry*Golf.YD;if(D<car*.98&&D>30)sp=Math.max(.3,Math.pow(D*.95/car,.72))}
  const e=o.e*(Math.random()-.5),lz=L.lie,nz=L.nest.toFixed(1),cl=Golf.CLUBS[L.cfg.club].id;L.hit(bs,sp*(1+.1*e),e*(L.sh()?3:6),e*(L.sh()?.5:.9),lr);let k=0;while(L.S.ph==='hit'||L.S.ph==='fly'){L.frame(1/30);if(k++>1500){out.push('ATASCO');break}}
  out.push(cl+'@'+lz+(lz==='rough'||lz==='sand'?'('+nz+')':'')+':'+(L.RD.h[L.RD.h.length-1].to||'?')+' '+Math.round(L.RD.h[L.RD.h.length-1].d||0))}
 return[L.RD.n,out]}"""
if __name__=='__main__':
  with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);pg.evaluate("document.body.classList.remove('new')")
    pg.evaluate("lab.ren.render=()=>{}")
    for e in (0,.6,1,1,1.6,1.6,2.4,2.4,2.4):
        pg.evaluate("lab.startHole();lab.teeOff()");print(e,pg.evaluate(PLAY,{'e':e}),flush=True)
    print(errs[:5]);b.close()
