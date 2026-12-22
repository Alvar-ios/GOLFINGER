# Navidad (nieve suave, rendimiento, activación), árboles sólidos, Pedreña por especies, búnker, tutorial, guía, inicio y jugadores en vivo.
# Lee v80.html (main tras cbcc9ba) y escribe index.html
import re,json
s=open('/home/claude/golf/v80.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
# ===== 1. Física: búnker =====
rep("o.v*=f.v*(1-q*(k==='sand'?.22:k==='rough'?.12:0));o.rpm*=f.s;","""o.v*=f.v*(1-q*(k==='sand'?.22:k==='rough'?.12:0));o.rpm*=f.s;
 /* arena: entre la cara y la bola hay arena, así que abrir la cara levanta la bola pero no le da más vueltas. Y hay un tope: 5.000 rpm */
 if(k==='sand'&&c.kind==='wedge'){const p=o.pos||0;if(p>0)o.rpm*=1-.22*p;o.rpm=o.rpm>2600?2600+(o.rpm-2600)*.34:o.rpm;if(o.la>50)o.la=50+(o.la-50)*.4}""")
# ===== 2. Física: árboles =====
rep("const dot=(a,c)=>a[0]*c[0]","""/* ---------- Árboles ----------
   El tronco es un cilindro macizo: la bola rebota y pierde fuerza. La copa es un elipsoide de hojas: frena a cada metro y,
   de vez en cuando, una rama la desvía. Todo sale de la posición, sin azar: el mismo golpe da siempre el mismo resultado. */
const grove=()=>{const m=new Map(),C=8;return{n:0,
 /* rt radio del tronco · ht alto del tronco · cr copas [x,y,f, radio, medio alto, espesor] */
 add(X,F,y,rt,ht,cr){const t={X,F,y,rt,top:y+ht,cr:cr.map(c=>[X+c[0],y+c[1],F+c[2],c[3],c[4],c[5]??1])};let R=rt+.3;for(const c of cr)R=Math.max(R,Math.hypot(c[0],c[2])+c[3]);this.n++;
  for(let i=Math.floor((X-R)/C);i<=Math.floor((X+R)/C);i++)for(let j=Math.floor((F-R)/C);j<=Math.floor((F+R)/C);j++){const k=i*4096+j,l=m.get(k);l?l.push(t):m.set(k,[t])}},
 near:(X,F)=>m.get(Math.floor(X/C)*4096+Math.floor(F/C))}};
function treeHit(b,h){
 const g=b.gnd,[X,F]=g.at(b.p[0],b.p[2]),L=b.trees.near(X,F);if(!L){b.leaf=null;return}
 const y=b.p[1]+g.h0,v=b.v,sp=Math.hypot(v[0],v[1],v[2]);let leaf=null,den=1;
 for(const t of L){
  if(y<t.top&&y>t.y-1){const[a,e]=g.loc(t.X,t.F),r=t.rt+R,x0=b.p[0]-v[0]*h-a,z0=b.p[2]-v[2]*h-e,A=v[0]*v[0]+v[2]*v[2],B=x0*v[0]+z0*v[2],D=x0*x0+z0*z0-r*r;
   if(A>1e-6&&D>=0&&B<0){const q=B*B-A*D;if(q>0){const k=(-B-Math.sqrt(q))/A;if(k<=h){
    const nx=(x0+v[0]*k)/r,nz=(z0+v[2]*k)/r,vn=v[0]*nx+v[2]*nz,e_=.20+.14*hash(t.X,t.F);
    v[0]=(v[0]-(1+e_)*vn*nx)*.80;v[2]=(v[2]-(1+e_)*vn*nz)*.80;v[1]*=.72;b.p[0]=a+nx*(r+.002);b.p[2]=e+nz*(r+.002);b.w*=.25;b.W=b.W.map(x=>x*.25);
    if(b.mode==='roll')b.W=[v[2]/R,0,-v[0]/R];b.treed=2;b.ev={type:'tree',vn:-vn};b.leaf=t;return}}}}
  if(b.mode==='air'&&!leaf)for(const c of t.cr){const q=((X-c[0])/c[3])**2+((y-c[1])/c[4])**2+((F-c[2])/c[3])**2;if(q<1){leaf=t;den=c[5]*(q<.35?.8:1.15);break}}}
 if(!leaf){b.leaf=null;return}
 const ds=sp*h,k=Math.exp(-.105*den*ds);v[0]*=k;v[1]*=k;v[2]*=k;b.w*=Math.exp(-.10*ds);
 const o=b.twig||0;b.twig=o+ds;if(Math.floor(b.twig/1.1)>Math.floor(o/1.1)){const n=Math.floor(b.twig/1.1),q=hash(n+t0(X),t0(F));if(q<.26*den){const a=(hash(t0(F)+n,3.7)-.5)*1.1,c=Math.cos(a),e=Math.sin(a),x=v[0],z=v[2];v[0]=(x*c-z*e)*.70;v[2]=(x*e+z*c)*.70;v[1]=v[1]*.6-sp*.06}}
 if(b.leaf!==leaf){b.leaf=leaf;b.treed=b.treed||1;b.ev={type:'leaves',vn:sp}}}
const t0=x=>Math.round(x*2)/2;
const dot=(a,c)=>a[0]*c[0]""")
rep(" b.w*=1-h/24;b.W=b.ax.map(x=>x*b.w);if(b.p[1]>b.apex)b.apex=b.p[1];"," if(b.trees&&b.gnd.at){treeHit(b,h);if(b.ev&&b.ev.type==='tree')return b}\n  b.w*=1-h/24;b.W=b.ax.map(x=>x*b.w);if(b.p[1]>b.apex)b.apex=b.p[1];")
rep("b.p[0]+=b.v[0]*h;b.p[2]+=b.v[2]*h;\n   if(b.gnd){","b.p[0]+=b.v[0]*h;b.p[2]+=b.v[2]*h;if(b.trees&&b.gnd.at&&s>.05)treeHit(b,h);\n   if(b.gnd){")
rep("t.wet=(pf,pr)=>q.wet(...at(pf,pr));t.at=at;return t}","t.wet=(pf,pr)=>q.wet(...at(pf,pr));t.at=at;t.h0=h0;t.loc=(X,F)=>[(X-x)*s+(F-f)*c,(X-x)*c-(F-f)*s];return t}")
rep("return{GEAR,DEF,equip,","return{grove,GEAR,DEF,equip,")
rep("b.cup=[-cupL.z,cupL.x];b.pole=!putt();","b.cup=[-cupL.z,cupL.x];b.pole=!putt();if(G.f&&G.f.trees)b.trees=G.f.trees;")
# qué se ve y se oye
rep(" else if(e.type==='hop')"," else if(e.type==='tree'){const Q=V(b.p[2],b.p[1]+.03,-b.p[0]),k=clamp(e.vn/22);tone(310,120,.10,.12+.26*k,'triangle');puff('bandpass',900,.07,.10+.22*k,1.4);if(e.vn>3){word('¡Al tronco!');try{navigator.vibrate&&navigator.vibrate(24)}catch(x){}}if(J&&e.vn>2)burst(Q,(10+16*k)*J|0,['#8a5a3c','#b98a5e','#6b4630'],1.6+2*k,2.4,.05,V(0,0,0))}\n else if(e.type==='leaves'){const Q=V(b.p[2],b.p[1]+.03,-b.p[0]),k=clamp(e.vn/30);puff('highpass',2600,.22,.05+.14*k);puff('bandpass',1500,.16,.04+.10*k,.7);if(J&&e.vn>4)burst(Q,(12+18*k)*J|0,XM?['#ffffff','#dfeaf5','#7fa553']:['#4f8f3c','#7fb550','#a9cf6e'],1.8+2.4*k,1.6,.05,V(0,0,0))}\n else if(e.type==='hop')")
rep("a '+far(L)+' del hoyo.'+(spinSays()","a '+far(L)+' del hoyo.'+(b.treed===2?' Ha dado en un tronco.':b.treed?' Las ramas la han frenado.':spinSays()")
# ===== 3. Árboles: colisiones en todos los campos y Pedreña por especies =====
P={t:json.load(open(f'/home/claude/golf/tr{t}2.json')) for t in 'PQR'}
for t in 'PQR':
    h=f'id="campo{t}">';i=s.index(h)+len(h);j=s.index('</script>',i);d=json.loads(s[i:j]);d['tr']=P[t];s=s[:i]+json.dumps(d,separators=(',',':'))+s[j:]
rep("else if(!eV)for(const[X,F,q]of d.tr)tr.push(eP?[X,F,q,1]:[X,F,clamp(q/2.3,.5,1.7)]);","else if(!eV&&!eP)for(const[X,F,q]of d.tr)tr.push([X,F,clamp(q/2.3,.5,1.7)]);f.trees=Golf.grove();")
rep(" if(eD&&!eV){const far=(X,F)=>"," if(eD&&!eV&&!eP){const far=(X,F)=>")
i=s.index("else if(eP){const n=tr.length,tk=");j=s.index("}else{const n=tr.length,a=new T.InstancedMesh(new T.CylinderGeometry(.3,.45,2.6,6)",i)
s=s[:i]+"else{const n=tr.length,a=new T.InstancedMesh(new T.CylinderGeometry(.3,.45,2.6,6)"+s[j+len("}else{const n=tr.length,a=new T.InstancedMesh(new T.CylinderGeometry(.3,.45,2.6,6)"):]
rep(" if(eV)g.va=vaDeco(d,f,root,at);"," if(eV||eP)g.va=vaDeco(d,f,root,at);")
rep("tr.forEach(([X,F,k],i)=>{const y=at(X,F),c=cs[rnd()*5|0];","tr.forEach(([X,F,k],i)=>{const y=at(X,F),c=cs[rnd()*5|0];f.trees.add(X,F,y,.36*k,3.4*k*low,[[0,3.9*k*low,0,(eB?2.4:2)*k,(eB?1.7:2.1)*k],[k*(eB?1.1:.5),5.6*k*low,-k*.3,1.35*k,1.35*k]]);")
rep("xmInst(root,b,1,3,.34)}","xmInst(root,b,1,2,.36)}")
rep("s.frustumCulled=false;root.add(s);xmInst(root,s,1,0);","s.frustumCulled=false;root.add(s);xmInst(root,s,0,0);")
rep("c*=1.+clamp(dot(sl,vec2(.62,-.78))*1.55,-.30,.24)*","c*=1.+clamp(dot(sl,vec2(.62,-.78))*1.55,-.30+.18*xm*smoothstep(.50,.80,min(c.r,c.b)),.24)*")
# modelos nuevos
rep("...crown([[0,1.14,0,.86,.68,.86]],'#4c9336','#a5d75a')])]];","""...crown([[0,1.14,0,.86,.68,.86]],'#4c9336','#a5d75a')])],
  /* pino radiata: tronco alto y oscuro, copa por pisos que se abre arriba */
  [J([[cy(.06,.115,3.3,7),'#4d392c','#7b5a44'],up_(.42,.12,2.15,.5,.035,'#6b4d3a'),up_(-.40,-.14,2.45,.45,.035,'#6b4d3a'),up_(.05,.4,1.75,.4,.03,'#6b4d3a'),...crown([[.40,2.62,.14,.58,.30,.54],[-.42,2.86,-.16,.56,.31,.54],[.04,2.42,.44,.46,.25,.44],[.02,3.24,-.06,.74,.36,.72],[.16,3.70,.08,.56,.34,.54],[-.04,4.08,0,.34,.30,.34]],'#1f4a30','#4f8a45',.24)]),
   J([[cy(.06,.11,3,5),'#5c4333'],...crown([[0,2.74,0,.88,.46,.84],[.04,3.52,0,.66,.66,.64]],'#1f4a30','#4f8a45',.24)])],
  /* eucalipto: tronco claro y liso, copas sueltas verde azulado */
  [J([[cy(.045,.085,4.3,7),'#b9a78f','#e6dcc8',[0,0,0],[1,1,1],[0,0,.03]],up_(.34,.1,2.7,.9,.032,'#dccfb8'),up_(-.34,-.06,3.1,.8,.03,'#dccfb8'),up_(.04,-.3,3.4,.7,.028,'#dccfb8'),...crown([[.44,3.62,.14,.46,.40,.44],[-.46,3.98,-.10,.46,.42,.44],[.06,4.30,-.34,.42,.38,.42],[.0,4.72,.08,.56,.44,.54],[.10,5.12,0,.34,.30,.34]],'#4c7f70','#a3cfae',.30)]),
   J([[cy(.045,.08,4.1,5),'#d6c9b2'],...crown([[.1,3.86,0,.70,.52,.66],[-.04,4.72,0,.54,.50,.52]],'#4c7f70','#a3cfae',.28)])],
  /* tilo: copa ovalada, tupida y clara */
  [J([[cy(.085,.13,.7,7),'#6f6052','#8d7b69'],...crown([[0,1.38,0,.88,.74,.86],[.34,1.06,.24,.52,.42,.50],[-.36,1.12,-.2,.52,.44,.50],[.02,2.02,0,.60,.54,.58]],'#3f8a3a','#9bd15a',.16)]),
   J([[cy(.085,.13,.8,5),'#7c6c5c'],...crown([[0,1.48,0,.92,.96,.90]],'#3f8a3a','#9bd15a',.16)])],
  /* encina: copa redonda, oscura y cenicienta */
  [J([[cy(.12,.18,.7,7),'#5c5348','#7c7164'],up_(.3,.1,.6,.5,.07,'#6f665b'),up_(-.3,0,.6,.5,.07,'#6f665b'),...crown([[0,1.34,0,.86,.60,.84],[.46,1.08,.16,.52,.40,.50],[-.48,1.10,-.12,.54,.42,.52],[.0,1.74,.06,.52,.38,.50]],'#2f4d33','#6d8b57',.18)]),
   J([[cy(.12,.17,.8,5),'#6b6156'],...crown([[0,1.32,0,.98,.68,.96]],'#2f4d33','#6d8b57',.18)])]];""")
rep("if(XM&&snow&&n.y>.45)k.set('#f3f7fb')","if(XM&&snow&&n.y>.66)k.set('#f3f7fb')")
# vaDeco vale para los dos: lo propio de Valderrama, aparte
rep(" for(const q of un(d.bu))if(!casc(q))"," if(d.va)for(const q of un(d.bu))if(!casc(q))")
rep(" for(let i=0,n=0;n<3400&&i<80000;i++){"," if(!XM)for(let i=0,n=0;n<(d.va?3400:1300)&&i<80000;i++){")
rep("const p=n2(X*.021+9,F*.021+4)*5.9+rnd()*.9;","const p=d.va?n2(X*.021+9,F*.021+4)*5.9+rnd()*.9:rnd()<.8?1:2;")
rep(" /* casas de los alrededores: todas en una sola malla */"," /* colisiones: [radio del tronco, alto del tronco, copas], en radios de copa */\n for(const c of cells.values())for(const k in c.t)for(const q of c.t[k]){const D=TDIM[k],s=q[2]*1.08,h=q[8]??=.9+rnd()*.28;f.trees.add(q[0],q[1],at(q[0],q[1])-.06*s,Math.max(.1,D[0]*s),D[1]*s*h,D[2].map(e=>[0,e[0]*s*h,0,e[1]*s,e[2]*s*h,e[3]??1]))}\n const an=[];\n /* luces de Navidad: solo en los árboles que rodean el juego y solo de cerca */\n if(XM)for(const c of cells.values()){const L=[];for(const k in c.t)for(const q of c.t[k]){if(q[4]||k==='6'||L.length>90||rnd()>.5)continue;const D=TDIM[k],e=D[2][0],s=q[2]*1.08,y=at(q[0],q[1]);for(let i=0;i<5;i++){const a=i*2.4+rnd(),u=-.5+.25*i,r=Math.sqrt(1-u*u);L.push([q[0]+Math.cos(a)*r*e[1]*s,y+(e[0]+u*e[2])*s*q[8],q[1]+Math.sin(a)*r*e[1]*s])}}\n  if(L.length)for(const p of[0,1]){const l=L.filter((_,i)=>i%2===p),m=new T.InstancedMesh(V_.oc,xmB[p],l.length);l.forEach(([X,y,F],i)=>{O.position.set(X,y,-F);O.rotation.set(0,0,0);O.scale.setScalar(.17);O.updateMatrix();m.setMatrixAt(i,O.matrix);m.setColorAt(i,BC[(i*5+p*3)%BC.length])});m.frustumCulled=false;c.hi.add(m)}}\n if(d.va){\n /* casas de los alrededores: todas en una sola malla */")
rep("const rk=[],an=[];for(const s of d.st)","const rk=[];for(const s of d.st)")
rep(" /* en cada imagen: solo las celdas que se ven;"," }\n /* en cada imagen: solo las celdas que se ven;")
rep("function vaDeco(d,f,root,at){","""const TDIM={0:[.13,.80,[[1.33,.95,.55]]],1:[.15,.55,[[1.05,.85,.55]]],2:[.11,.95,[[1.42,.80,.80]]],3:[.10,1.95,[[2.10,.95,.36]]],4:[.14,.5,[[.82,.95,.55]]],5:[.13,.5,[[3.1,.48,2.6,1.3]]],6:[.09,2.8,[[2.75,1.1,.4,.5]]],7:[.09,1,[[1.5,.82,.5,.8]]],8:[.13,.8,[[1.14,.85,.68]]],9:[.10,3.2,[[2.72,.80,.50],[3.55,.62,.75]]],10:[.075,4.1,[[3.85,.66,.55,.7],[4.75,.52,.58,.7]]],11:[.115,.8,[[1.48,.90,.98,1.15]]],12:[.16,.8,[[1.33,.96,.68]]]};
const xmB=XM?[0,Math.PI].map(p=>{const m=new T.MeshBasicMaterial({color:'#ffffff',fog:false});XL.push([m,p]);return m}):[];
function vaDeco(d,f,root,at){""")
# ===== 4. Navidad: nieve más ligera =====
rep("bulbG=new T.IcosahedronGeometry(1,1),BC=","bulbG=new T.IcosahedronGeometry(1,0),BC=")
rep("if((p[i+1]+p[i+4]+p[i+7])/3>.3)","if((p[i+1]+p[i+4]+p[i+7])/3>.5)")
rep(",c=mix(c,SN,xm);" if False else "*(1.+.05*(g3-.5)*near);c=mix(c,SN,xm);","""*(1.+.05*(g3-.5)*near);
  /* nieve: un velo que va y viene, sin bordes. sf es cuánta hay en cada sitio, y deja asomar la hierba */
  float sf=n(w*.018+3.)*.42+n(w*.06+11.)*.30+g2*.17+g3*.11,sw=xm*(.14+.82*smoothstep(.34,.56,sf+(n(w*.45+5.)-.5)*.16+(g3-.5)*.10)),sl_=xm*(.10+.82*smoothstep(.34,.60,sf*.8+.1+(n(w*.45+5.)-.5)*.24+(g3-.5)*.12));c=mix(c,mix(c,vec3(.72,.80,.78),.18),xm);c=mix(c,SN,sw);""")
rep("c=mix(v*(1.+.10*(g3-.5)),SN,xm);}","c=mix(v*(1.+.10*(g3-.5)),SN,sw);}")
rep("vec3(.62,.62,.44),g2),SN*.98,xm);if(va","vec3(.62,.62,.44),g2),SN*.98,min(1.,sw*1.15));if(va")
rep("SR=mix(SR,SN,xm*smoothstep(.46,.58,n(w*.32)*.6+g2*.4));","SR=mix(SR,SN,sl_);")
rep("c=mix(c,mix(c,SN,.14),xm*in_(a.x,0.));c=mix(c,SN,xm*in_(a.x,0.)*.85*smoothstep(.54,.64,n(w*.09)*.6+n(w*.45)*.4));","c=mix(c,SN,in_(a.x,0.)*xm*(.04+.24*smoothstep(.50,.74,sf+(n(w*.45+5.)-.5)*.2)));")
rep("c=mix(c,SN*.97,xm*smoothstep(0.,45.,length(oo)));","c=mix(c,SN*.97,xm*(.22+.56*smoothstep(.34,.66,sf))*smoothstep(0.,45.,length(oo)));")
rep("c=mix(c,SN,xm*.95*(1.-smoothstep(.6,.7,n(w*.06)*.6+n(w*.27)*.4)));c=mix(c,mix(mix(rough,rough*1.12,step(.5,n(w*.16))),SN,xm),rr);","float sf=n(w*.018+3.)*.42+n(w*.06+11.)*.30+n(w*.21)*.17+n(w*1.3)*.11,sw=xm*(.14+.82*smoothstep(.34,.56,sf+(n(w*.45+5.)-.5)*.16+(n(w*3.1)-.5)*.10));c=mix(c,SN,xm*(.05+.24*smoothstep(.46,.74,sf)));c=mix(c,mix(mix(rough,rough*1.12,step(.5,n(w*.16))),SN,sw),rr);")
rep("step(.5,n(w*.16))),SN,xm),SE=mix(RO,B,.5),FW=mix(mix(vec3(.56,.87,.39),vec3(.48,.80,.32),st(w.y,2.8)),SN,xm*.9);","step(.5,n(w*.16))),SN,sw),SE=mix(RO,B,.5),FW=mix(mix(vec3(.56,.87,.39),vec3(.48,.80,.32),st(w.y,2.8)),SN,xm*(.05+.24*smoothstep(.46,.74,sf)));")
exec(open('/home/claude/golf/patch80b.py').read()) if __import__('os').path.exists('/home/claude/golf/patch80b.py') else None
open('/home/claude/golf/index.html','w').write(s);print('ok',len(s))
