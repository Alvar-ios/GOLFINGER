import sys
s=open('v05.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# spin base más alto, sobre todo de hierro 7 para abajo; el carry no cambia porque vmax se resuelve
for a,b in [('la:13.2,spin:2650','la:13.2,spin:2800'),('la:12.6,spin:3500','la:12.6,spin:3800'),('la:13.6,spin:4300','la:13.6,spin:4800'),('la:14.6,spin:5200','la:14.8,spin:6000'),('la:18,  spin:6700','la:18.2,spin:7600'),('la:20.5,spin:7500','la:20.8,spin:8500'),('la:23.5,spin:8200','la:23.8,spin:9200'),('la:27, spin:8600','la:27.5,spin:9700'),('la:34, spin:7600','la:35, spin:9600')]:r(a,b)
r("KEEPSPIN=.70,BITE=1.7; /* cuánto del spin teórico se gasta en cada bote: menos de 1 deja spin para el segundo. BITE exagera un poco el agarre para que se note */",
"""HOT=[3900,8400];
/* HOT: entre esas vueltas la bola pasa de soltarse a morder. Con mucho spin, la cara resbala en el primer bote y guarda vueltas
   para el segundo y para la rodadura, que es cuando de verdad retrocede; con poco, lo gasta todo al caer y corre */""")
r("const e=Math.min(.78,(vn<20?","const hot=ss(HOT[0],HOT[1],len(b.W)*9.549),BITE=1.2+.25*hot,e=Math.min(.78,(vn<20?")
r("b.W=b.W.map((x,i)=>x-2.5/R*t[i]*KEEPSPIN);","const use=Math.min(1,(.80-.50*hot)*(m.soft<1&&m.e>=.95?m===SURF.green||m===SURF.fringe?1:1.35:1.6));b.W=b.W.map((x,i)=>x-2.5/R*t[i]*use);")
r("""const bl=(x,y,k)=>{const a=Math.atan2(y,x);return 1+.1*Math.sin(2*a+k)+.06*Math.sin(3*a+2*k)},bump=(x,y,s)=>Math.exp(-(x*x+y*y)/s),
 ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};""","""const bl=(x,y,k)=>{const a=Math.atan2(y,x);return 1+.1*Math.sin(2*a+k)+.06*Math.sin(3*a+2*k)},bump=(x,y,s)=>Math.exp(-(x*x+y*y)/s);""")
r("const MU={range:.17,green:.066};","const MU={range:.17,green:.066},ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};")
r('const j=Math.min(2/7*C,m.mu*(1+e)*vn)','const j=Math.min(2/7*C,m.mu*(b.bounces?1:1-.28*hot)*(1+e)*vn)')
r('roll:.066,slide:.34','roll:.066,slide:.28')
r(' if(m.keep<.9)b.W=b.W.map(x=>x*m.keep);',' if(m.keep<.9)b.W=b.W.map(x=>x*m.keep);\n if(m.soft){const q=len(b.W)*9.549,c=4800;if(q>c)b.W=b.W.map(x=>x*(c+(q-c)*.25)/q)} /* tope: que ni el mejor wedge vuelva quince metros */')
r("b.W[1]*=1-2*h;","b.W[1]*=1-2*h;if(b.land)b.far=Math.max(b.far??-1e9,b.p[0]);")
# palo contra bola: en el tee y en arena limpia, más spin
r(" if(k==='semi')return{v:.97,s:.80,la:.6,pull:0};"," if(k==='tee')return{v:1,s:c.kind==='wood'?1.2:1.12,la:0,pull:0}; /* bola alta y limpia: nada se mete entre la cara y la bola */\n if(k==='semi')return{v:.97,s:.80,la:.6,pull:0};")
r("{v:mix(.90,.56),s:mix(.85,.15),la:mix(7,-5),pull:0}:c.kind==='wedge'?{v:mix(.82,.44),s:mix(.75,.15),la:mix(4,-4),pull:0}:{v:mix(.90,.42)*(c.kind==='wood'?.88:1),s:mix(.80,.2),la:mix(0,-5),pull:0}","{v:mix(.90,.56),s:mix(1.38,.12),la:mix(7,-5),pull:0}:c.kind==='wedge'?{v:mix(.82,.44),s:mix(1.18,.12),la:mix(4,-4),pull:0}:{v:mix(.90,.42)*(c.kind==='wood'?.88:1),s:mix(1.05,.2),la:mix(0,-5),pull:0}")
open('p8.html','w').write(s)
