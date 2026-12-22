from vt import *
import json
J="""([h,t])=>{const L=lab;L.cfg.tee=t;L.startHole(h);L.teeOff();for(let i=0;i<4;i++)L.frame(.05);L.toAddr();for(let i=0;i<16;i++)L.frame(.05);
 if(!window._l){window._l=1;const s=Golf.step;Golf.step=(b,q)=>{if(b.trees)window._b=b;return s(b,q)}}window._b=null;L.hit(1,1,0,0);let k=0;while((L.S.ph==='hit'||L.S.ph==='fly')&&k++<900&&!window._b)L.frame(1/60);const g=window._b.gnd;return[...g.at(0,0),...g.at(1,0),L.TLid||'']}"""
o={}
with sync_playwright() as p:
    b=p.chromium.launch(args=A);pg=mkv(b,390,780,tiles=['P','Q','R']);pg.evaluate("lab.ren.render=()=>{}")
    for h in range(101,119):
        for t in('rojas','amarillas','negras'):o[f'{h}{t}']=pg.evaluate(J,[h,t])
    b.close()
json.dump(o,open('lin.json','w'));print(o['106negras'])
