from hl import *
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mk(b,390,780,True);q=pg.evaluate;q("lab.eqOpen();0");adv(pg,.2,.05)
    print(q("""()=>{const o=[];for(const[g,v]of[['iron','blade'],['iron','cav'],['iron','pd'],['wood','max'],['wood','low'],['wedge','rust'],['putt','blade'],['putt','mallet'],['iron','blade']]){const a=performance.now();lab.cfg.eq[g]=v;lab.eqShow(g);const b=performance.now();lab.frame(.016);lab.ren.getContext().finish();o.push(g+' '+v+' '+Math.round(b-a)+' + '+Math.round(performance.now()-b)+' ms, programas '+lab.ren.info.programs.length+' geom '+lab.ren.info.memory.geometries+' tex '+lab.ren.info.memory.textures)}return o}"""))
    print(errs[:3]);b.close()
