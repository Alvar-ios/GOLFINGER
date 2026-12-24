# patch115: Club de Campo Villa de Madrid, Recorrido Negro (hoyos 301-318). SIN PUBLICAR: solo sale con el interruptor «cc» del modo pruebas.
# Lee v115.html (copia del index.html publicado) y escribe index.html. Datos: ref/ccv (tools/clubdecampo en el repo).
import json
R='/home/claude/golf/';s=open(R+'v115.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:110]);s=s.replace(a,b)
# --- teselas y hoyos
i=s.index('<script type="application/json" id="campoVV">')
s=s[:i]+'\n'.join(f'<script type="application/json" id="campoK{t}">'+json.dumps(json.load(open(f'{R}ref/ccv/cc{t}.json')),separators=(',',':'))+'</script>' for t in 'KLMN')+'\n'+s[i:]
H=json.load(open(R+'hoyosK.json'))
rep('const HOLES={\n','const HOLES={\n'+',\n'.join(f'{k}:'+json.dumps(H[k],ensure_ascii=False,separators=(',',':')) for k in sorted(H))+',\n')
# --- física: el arroyo tiene la orilla estrecha
rep("sd('water',X,F)>-3.6?'stone'","sd('water',X,F)>-(d.rm||3.6)?'stone'")
# --- terreno
rep("VV:203,VW:201,VX:210,VY:211,VZ:212}[d.id]","VV:203,VW:201,VX:210,VY:211,VZ:212,KK:301,KL:303,KM:310,KN:313}[d.id]")
rep("va:{value:eV?1:0},ex:","va:{value:eV?1:0},cc:{value:d.cc?1:0},rm:{value:d.rm||3.6},sd:{value:new T.Vector2(.94,-.34)},ex:")
rep("uniform float fg,ih,sm,ex,xm,va,iz,cr,ng;","uniform float fg,ih,sm,ex,xm,va,cc,rm,iz,cr,ng;uniform vec2 sd;")
rep("  float q=in_(b.y,0.);vec3 ob=mix(mix(","""  /* Club de Campo en primavera: hierba clara bajo las encinas, con rodales de pasto dorado y de tierra */
  if(cc>.5){float s1=g1*.60+g3*.14+g2*.28;vec3 v=mix(vec3(.52,.69,.30),vec3(.63,.74,.35),smoothstep(.32,.62,g2));v=mix(v,vec3(.82,.77,.46),smoothstep(.50,.64,s1)*.85);v=mix(v,vec3(.74,.61,.40),smoothstep(.60,.72,s1)*.8);v=mix(v,vec3(.90,.84,.52),step(.80,n(w*2.9))*.5*(1.-smoothstep(30.,95.,d)));v=mix(v,vec3(.45,.47,.22),step(.85,n(w*4.1+7.))*.40*(1.-smoothstep(20.,70.,d)));c=mix(v*(1.+.10*(g3-.5)),SN,sw);}
  float q=in_(b.y,0.);vec3 ob=mix(mix(""")
rep("fw=mix(vec3(.38,.75,.28),vec3(.53,.86,.35),(k1+k2)*.5);}","fw=mix(vec3(.38,.75,.28),vec3(.53,.86,.35),(k1+k2)*.5);if(cc>.5)fw=mix(vec3(.42,.76,.28),vec3(.56,.86,.34),st(dot(w,sd),12.));}")
rep("float rim=in_(a.z,-3.6);","float rim=in_(a.z,-rm);")
rep("vec3(.93,.90,.81)*stone","mix(vec3(.93,.90,.81),vec3(.80,.72,.55),cc)*stone",s.count("vec3(.93,.90,.81)*stone"))
rep("ln(a.z,-4.3,.06)*q*(1.-iz)","ln(a.z,-rm-.7,.06)*q*(1.-iz)")
rep("mix(vec3(.40,.56,.29),vec3(.62,.58,.36),smoothstep(.45,.7,n(w*.015))),va)","mix(mix(vec3(.40,.56,.29),vec3(.62,.58,.36),smoothstep(.45,.7,n(w*.015))),mix(vec3(.54,.67,.35),vec3(.74,.71,.43),smoothstep(.46,.70,n(w*.017))),cc),va)")
rep("const zones=n=>{const h=HOLES[n],zx=[],zf=[],add=(x,y,q)=>{zx.push([x-q,x+q]);zf.push([y-q,y+q])};add(...h.gc,25);","const zones=n=>{const h=HOLES[n],zx=[],zf=[],add=(x,y,q)=>{zx.push([x-q,x+q]);zf.push([y-q,y+q])};add(...h.gc,25);if(d.ar)for(const a of d.ar)for(const q of a)if(h.CL.some(c=>Math.hypot(c[0]-q[0],c[1]-q[1])<14)||h.par===3&&Math.abs((h.gc[0]-h.tees[2][0])*(q[1]-h.tees[2][1])-(h.gc[1]-h.tees[2][1])*(q[0]-h.tees[2][0]))<12*Math.hypot(h.gc[0]-h.tees[2][0],h.gc[1]-h.tees[2][1])&&Math.hypot(q[0]-h.gc[0],q[1]-h.gc[1])<150)add(q[0],q[1],5);")
# estacas rojas a los dos lados del arroyo
rep(" const O=new T.Object3D(),pole=(l,c)=>{"," for(const A of d.ar||[]){acc=6;for(let i=0;i<A.length-1;i++){const a=A[i],b=A[i+1],L=Math.hypot(b[0]-a[0],b[1]-a[1])||1;for(;acc<L;acc+=13)for(const e of[-1,1]){const X=lerp(a[0],b[0],acc/L)-(b[1]-a[1])/L*4.1*e,F=lerp(a[1],b[1],acc/L)+(b[0]-a[0])/L*4.1*e;if(X>d.x0+4&&X<d.x0+d.w-4&&F>d.f0+4&&F<d.f0+d.h-4&&f.sd('path',X,F)<-1&&f.sd('inb',X,F)>1&&f.sd('green',X,F)<-3)red.push([X,F])}acc-=L}}\n const O=new T.Object3D(),pole=(l,c)=>{")
# rayas de siega en la dirección del hoyo que se juega
rep("g.set=n=>{if(eD&&woven!==n){","g.set=n=>{if(d.cc){const h=HOLES[n],a=h.CL.length>4?h.CL[h.CL.length*.45|0]:h.tees[2],b=h.CL.length>4?h.CL[h.CL.length*.9|0]:h.gc,l=Math.hypot(b[0]-a[0],b[1]-a[1])||1;hU.sd.value.set((b[1]-a[1])/l,-(b[0]-a[0])/l)}if(eD&&woven!==n){")
rep("(eV?['#7fae45','#96bf52','#c9c062','#6b9c3f','#d8c874']:","(d.cc?['#d9c871','#b9bd5a','#e4d183','#9cb24e','#cdbd66']:eV?['#7fae45','#96bf52','#c9c062','#6b9c3f','#d8c874']:")
# dos casas del hoyo 13-15 del Nacional salían también en los campos con especies (Valderrama y este)
rep(" if(eD&&!eV){const L=eP?"," if(eV);else if(eD){const L=eP?")
# --- árboles nuevos: cedro, chopo y árbol del amor
a="'#2f4d33','#6d8b57',.18)]),\n   J([[cy(.12,.17,.8,5),'#6b6156'],...crown([[0,1.32,0,.98,.68,.96]],'#2f4d33','#6d8b57',.18)])]];";assert s.count(a)==1
s=s.replace(a,a[:-2]+""",
  /* cedro: pisos anchos y planos, verde azulado */
  [J([[cy(.055,.13,3.6,7),'#5b4a3c','#7b6654'],...[[.72,1.02,.62],[1.28,.92,.62],[1.84,.76,.60],[2.40,.58,.58],[2.94,.40,.56],[3.44,.23,.62]].map(([y,r,h],i)=>[new T.ConeGeometry(1,1,9,2),'#2b5a4d','#7fae95',[.04*(i%2),y+h*.5,.03*(i%3)],[r,h,r],[.05*(i%2?1:-1),i*.7,.04],.12,1])]),
   J([[cy(.05,.12,1.2,5),'#6b5746'],...[[.72,.98,1.15],[1.75,.74,1.15],[2.75,.44,1.25]].map(([y,r,h],i)=>[new T.ConeGeometry(1,1,7),'#2b5a4d','#7fae95',[0,y+h*.5,0],[r,h,r],[0,i*.7,0],.10,1])])],
  /* chopo: alto y estrecho, junto al agua */
  [J([[cy(.07,.13,1.6,6),'#a59a86','#c9bea9'],...crown([[0,2.3,0,.50,1.10,.50],[.10,3.7,.05,.56,1.35,.54],[-.07,5.2,-.05,.46,1.30,.46],[.02,6.5,0,.26,.95,.26]],'#5f9c36','#c5e26c',.22)]),
   J([[cy(.07,.13,1.4,5),'#b3a892'],...crown([[0,2.9,0,.54,1.8,.54],[0,5.3,0,.42,2.0,.42]],'#5f9c36','#c5e26c',.22)])],
  /* árbol del amor, en flor */
  [J([[cy(.07,.11,.6,6),'#4c3a36','#6b5450'],up_(.26,.08,.5,.6,.05,'#5b4641'),up_(-.25,-.1,.5,.6,.05,'#5b4641'),up_(.02,.26,.55,.5,.045,'#5b4641'),...crown([[0,1.28,0,.66,.44,.66],[.46,1.06,.16,.46,.34,.44],[-.44,1.10,-.12,.48,.36,.46],[.05,1.56,.05,.44,.30,.42]],'#c23a83','#f59ac6',.26)]),
   J([[cy(.07,.11,.7,5),'#5b4641'],...crown([[0,1.22,0,.84,.54,.82]],'#c23a83','#f59ac6',.26)])]];""")
rep("12:[.16,.8,[[1.33,.96,.68]]]};","12:[.16,.8,[[1.33,.96,.68]]],13:[.11,1.2,[[1.35,.86,.70],[2.75,.46,.95,1.1]]],14:[.11,1.4,[[2.6,.55,1.5,1.2],[5.2,.45,2.0,1.2]]],15:[.10,.7,[[1.2,.84,.52,.8]]]};")
# las encinas de aquí, más doradas; los pinos, algo más oscuros
rep("const tn=q=>{const v=q[6]??=rnd(),w=q[7]??=rnd();return ","const tn=q=>{const v=q[6]??=rnd(),w=q[7]??=rnd();if(d.cc&&q[3]===12)return col.setRGB(1.04+.42*w+.12*v,.98+.20*w+.12*v,.84+.14*v-.10*w);if(d.cc&&q[3]===3)return col.setRGB(.90+.16*v,.87+.14*v,.72+.14*w);return ")
rep(" if(d.va){\n /* casas de los alrededores"," if(d.va&&!d.cc){\n /* casas de los alrededores")
rep(" /* en cada imagen: solo las celdas que se ven; de lejos, la versión sencilla */"," if(d.cc)ccDeco(d,f,root,at,V_);\n /* en cada imagen: solo las celdas que se ven; de lejos, la versión sencilla */")
# las casas de alrededor sirven para los dos campos
i=s.index(" /* casas de los alrededores: todas en una sola malla */");j=s.index(" /* arroyos: lámina de agua",i) if s.find(" /* arroyos: lámina de agua",i)>0 else s.index(" const rk=[];for(const s of d.st)",i)
casas=s[i:j];s=s[:i]+s[j:]
rep(" if(d.va&&!d.cc){\n"," if(d.va){\n"+casas+" }\n if(d.va&&!d.cc){\n")
rep("scene.onBeforeRender=(r,s,c)=>{if(zone==='hole'&&C16&&C16.va)C16.va(c)};",open(R+'cc/deco_cc.js',encoding='utf-8').read()+"scene.onBeforeRender=(r,s,c)=>{if(zone==='hole'&&C16&&C16.va)C16.va(c)};")
rep("const v=ho&&HO.tile[0]==='V',hz=","const v=ho&&'VK'.includes(HO.tile[0]),hz=")
exec(open(R+'cc/ui115.py',encoding='utf-8').read())
open(R+'index.html','w',encoding='utf-8').write(s);print('ok',len(s))
