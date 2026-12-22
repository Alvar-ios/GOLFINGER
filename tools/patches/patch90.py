# Reto Navideño: Centro Nacional congelado, 18 hoyos, tabla propia y gorro para los 10 mejores. Lee v90.html y escribe index.html
import re,json
s=open('/home/claude/golf/v90.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
# ===== física =====
rep(" water:  {e:.1,  mu:.1, soft:0,  keep:.1, hop:1,  roll:9,   slide:1}};",""" water:  {e:.1,  mu:.1, soft:0,  keep:.1, hop:1,  roll:9,   slide:1},
 ice:    {e:1,   mu:.05,soft:.60,keep:.97,hop:.55,roll:.075,slide:.05,bst:3,c0:.97,c1:.72,ice:1}};
/* ---------- Campo congelado (Reto Navideño) ----------
   La altura del bote va con el cuadrado de la velocidad de salida: por 1,73 son 3 veces más altura. La calle helada bota el triple que
   la normal y el lago, el triple que la calle helada. bst multiplica el bote; c0 y c1 son los topes del primero y de los siguientes. */
const SURF0=JSON.parse(JSON.stringify(SURF)),FZ={on:0},FROZEN={
 fairway:{bst:1.732,c0:.95,c1:.64,mu:.34,keep:.93,roll:.14,slide:.32},tee:{bst:1.732,c0:.95,c1:.64,mu:.36},
 semi:{bst:1.45,c0:.8,c1:.6},rough:{bst:1.1,c0:.6,c1:.5},fringe:{bst:1.2,c0:.7,c1:.55},green:{bst:1.18,c0:.7,c1:.55},stone:{}};
const freeze=v=>{FZ.on=v?1:0;for(const k in FROZEN)Object.assign(SURF[k],{bst:0},SURF0[k],v?FROZEN[k]:{})};""")
rep("const z=[-g.hf/l,1/l,-g.hr/l],up=dot(b.v,z);return","const z=[-g.hf/l,1/l,-g.hr/l];let up=dot(b.v,z);if(m.bst&&up>0){const u=Math.max(up,Math.min(up*m.bst,v0*(b.bounces?m.c1:m.c0)));b.v=b.v.map((x,i)=>x+z[i]*(u-up));up=u}return")
rep(" const z=[-g.hf/l,1/l,-g.hr/l];let up=dot(b.v,z);"," if(m.ice)b.W=W0.map(x=>x*.8); /* en el hielo patina: sale con un 20 % menos de spin del que traía */\n const z=[-g.hf/l,1/l,-g.hr/l];let up=dot(b.v,z);")
rep("const m=SURF[g.k]||SURF.fairway,l=Math.hypot(g.hf,1,g.hr);","const m=SURF[g.k]||SURF.fairway,W0=b.W,l=Math.hypot(g.hf,1,g.hr);")
rep("return{grove,GEAR","return{freeze,FZ,grove,GEAR")
rep("const hg=(X,F)=>{const u=X-x0-.5","const hr=(X,F)=>{const u=X-x0-.5")
rep(" const wet=(X,F)=>sd('water',X,F)>0,lvl="," const hg=(X,F)=>FZ.on&&wet(X,F)?[lvl(X,F),0,0]:hr(X,F); /* con el lago helado se pisa el hielo, no el fondo */\n const wet=(X,F)=>sd('water',X,F)>0,lvl=")
rep("me={h16:0,d,S,sd,hg,wet,lvl,","me={h16:0,d,S,sd,hg,hr,wet,lvl,")
rep("wet(X,F)?'water':sd('path'","wet(X,F)?FZ.on?'ice':'water':sd('path'")
rep("k=q.surf(X,F),w=k==='water',","k=q.surf(X,F),w=k==='water'||k==='ice',")
rep(" if(k==='path')return{v:.97,s:1.12,la:-2,pull:0};"," if(k==='path')return{v:.97,s:1.12,la:-2,pull:0};\n if(k==='ice')return{v:.97,s:.72,la:-1,pull:0};")
rep("add(X,F,y,rt,ht,cr){const t={X,F,y,rt,","add(X,F,y,rt,ht,cr,ice){const t={ice,X,F,y,rt,")
rep(" for(const t of L){\n  if(y<t.top"," for(const t of L){if(t.ice&&!FZ.on)continue;\n  if(y<t.top")
rep("e_=.20+.14*hash(t.X,t.F);","e_=t.ice?.12:.20+.14*hash(t.X,t.F);")
rep("b.treed=2;b.ev={type:'tree',vn:-vn};","b.treed=t.ice?3:2;b.ev={type:'tree',vn:-vn,ice:t.ice};")
exec(open('/home/claude/golf/patch90b.py').read()) if __import__('os').path.exists('/home/claude/golf/patch90b.py') else None
open('/home/claude/golf/index.html','w').write(s);print('ok',len(s))
