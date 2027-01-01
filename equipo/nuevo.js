/* Equipo nuevo: RING (fácil), FingerMade (medio) y Feetleist (pro), y bolsa de hasta 14 palos. Publicado para todos en la web; en la app de iPhone, apagado (PRU_OK.eq).
   index.html le pasa sus piezas con EQNinit(k) y desde ahí usa window.EQN. La pantalla y el fitting están en pantalla.js. Los modelos y dibujos van por marca: {ring,finger,feet}.bin y .webp
   (salen de equipo/arma.py, fuera del repo). Los números de cada palo están explicados en docs/FISICAS.md */
window.EQNinit=k=>{
const {T,V,Golf,MOD,CLUBS,MC,steel,paint,tex,part,hull,PIV,D0,REST,FAM,cfg,LX,ZC,listo}=k,VER='3',S=1.7/1000;
/* ---------- Cómo juega cada palo ---------- */
const N0={...Golf.GEAR.wood.std},P={
 wood:{
  f410:{marca:'ring',son:'max',carry:.95,la:2,spin:1.13,sweet:.24,miss:.5,hi:.5,work:.8},
  freezer:{marca:'finger'},
  gta6:{marca:'feet',son:'low',carry:1.022,la:-1,spin:.8,sweet:.21,miss:3.8,cap:.28,hi:.7,mh:.5,work:.9,ex:.8,core:1}},
 iron:{
  nail:{marca:'ring',son:'pd',carry:.98,la:2.2,spin:.77,sweet:.23,miss:.5,hi:1.1,mh:1.3,work:.74,bp:.8},
  p67:{marca:'finger',sc:.12},
  b420:{marca:'feet',son:'blade',carry:1,la:-.4,spin:1.06,sc:.16,sweet:.2,miss:3.4,cap:.28,hi:.35,mh:.2,work:1.2,ex:.4,bp:1.3,core:1}},
 wedge:{
  f69:{marca:'ring',spin:.74,top:6400,sweet:.22,miss:.5,rd:1.1,rw:1.05,hi:1.4,mh:1.4},
  pulgar:{marca:'finger',son:'rust',cara:'#8a6a50',spin:.95,top:6900},
  nokey:{marca:'feet',cara:'#aab3b9',aro:8,spin:1.03,top:7300,sweet:.24,miss:4.2,cap:.32,rd:.9,rw:.72,hi:.3,mh:.2,ex:.3,core:1}},
 putt:{
  answer:{marca:'ring',son:'blade',hoja:1,line:.72,sweet:.18,miss:.7,rw:.75,rd:1.2,jit:.018},
  hormiga:{marca:'finger',son:'mallet',line:.6,sweet:.12,miss:1.2,rw:.9,rd:1.05,jit:.012},
  camaron:{marca:'feet',son:'blade',hoja:1,line:1.05,miss:.8,rw:.5,rd:1.35}}};
for(const f in P)for(const n in P[f])Golf.GEAR[f][n]={...N0,...P[f][n],id:n};
/* lo que llevaba cada uno pasa a su equivalente; se guarda aparte y no toca lo de siempre */
const DE={wood:{max:'f410',std:'freezer',low:'gta6'},iron:{pd:'nail',cav:'p67',blade:'b420'},wedge:{chrome:'pulgar',rust:'nokey'},putt:{mallet:'hormiga',blade:'camaron'}};
cfg.eqn={...Object.fromEntries(Object.keys(DE).map(f=>[f,DE[f][cfg.eq[f]]||Object.keys(P[f])[1]])),...cfg.eqn};for(const f in P)if(!P[f][cfg.eqn[f]])cfg.eqn[f]=Object.keys(P[f])[1];
/* ---------- La bolsa ----------
   Los diez palos de siempre conservan su número y los nuevos van detrás, así las repeticiones guardadas siguen valiendo.
   id, familia, grupo, nombre es/en, etiqueta, yardas, ángulo, spin, curva (sl), sitio en la bolsa (x: 0 driver, 1 sand), modelo que lleva */
const CAT=[
 ['DR','wood','m','Driver','Driver','D',,,,,0,['',{}]],
 ['3W','wood','m','Madera 3','3-wood','3W',,,,,.125,['m',{num:0}]],
 ['5W','wood','m','Madera 5','5-wood','5W',196,14,4300,16,.19,['m',{num:1,loft:18,kx:.95,ky:.96,kz:.88}]],
 ['7W','wood','m','Madera 7','7-wood','7W',185,16,4900,17.5,.24,['m',{num:2,loft:21,kx:.92,ky:.95,kz:.80}]],
 ['HY','wood','h','Híbrido 3','3-hybrid','3H',186,14.8,4700,18.5,.30,['m',{num:3,loft:19,kx:.86,ky:.92,kz:.70}]],
 ['4H','wood','h','Híbrido 4','4-hybrid','4H',176,15.8,5200,20,.36,['m',{num:4,loft:22,kx:.85,ky:.93,kz:.68}]],
 ['2I','iron','i','Hierro 2','2-iron','2',194,11.8,3700,19.5,.26,['',{loft:19,num:0,kx:1.04,ky:.92}]],
 ['3I','iron','i','Hierro 3','3-iron','3',185,12.6,4250,20,.29,['',{loft:20.5,num:1,kx:1.03,ky:.93}]],
 ['4I','iron','i','Hierro 4','4-iron','4',176,13.6,4950,20.5,.33,['',{loft:22,num:2,kx:1.025,ky:.94}]],
 ['5I','iron','i','Hierro 5','5-iron','5',,,,,.375,['',{loft:24,num:3,kx:1.02,ky:.95}]],
 ['6I','iron','i','Hierro 6','6-iron','6',156,16.4,6800,23.5,.44,['',{loft:28,num:4,kx:1.01,ky:.975}]],
 ['7I','iron','i','Hierro 7','7-iron','7',,,,,.5,['',{loft:32,num:5}]],
 ['8I','iron','i','Hierro 8','8-iron','8',,,,,.625,['',{loft:36,num:6,kx:.99,ky:1.02}]],
 ['9I','iron','i','Hierro 9','9-iron','9',,,,,.75,['',{loft:40,num:7,kx:.98,ky:1.04}]],
 ['PW','wedge','w','Pitching 46°','Pitching 46°','46°',,,,,.875,['',{loft:50,num:0,kx:.98,ky:.97}]],
 ['W50','wedge','w','Gap 50°','Gap 50°','50°',91,30.5,9750,40,.92,['',{loft:51.5,num:1,kx:.985,ky:.98}]],
 ['W52','wedge','w','Gap 52°','Gap 52°','52°',83,32,9750,41,.94,['',{loft:52.5,num:2,kx:.99,ky:.985}]],
 ['W54','wedge','w','Sand 54°','Sand 54°','54°',72,33.5,9700,43,.97,['',{loft:53.3,num:3}]],
 ['SW','wedge','w','Sand 56°','Sand 56°','56°',,,,,1,['',{num:4}]],
 ['W58','wedge','w','Lob 58°','Lob 58°','58°',52,36.8,9500,46,1,['',{loft:56,num:5}]],
 ['W60','wedge','w','Lob 60°','Lob 60°','60°',44,38.5,9400,48,1,['',{loft:58,num:6}]],
 ['PT','putt','p','Putter','Putter','P',,,,,1,['',{}]]].map(([id,kind,gr,es,en,et,carry,la,spin,sl,x,mod])=>({id,kind,gr,es,en,et,carry,la,spin,sl,x,mod})),
 Q=Object.fromEntries(CAT.map(q=>[q.id,q])),SERIE=['DR','3W','HY','4I','5I','6I','7I','8I','9I','PW','W52','SW','W60','PT'],MAX=14,BASE=CLUBS.map(c=>c.id),FAM0={...FAM},viejo={},eq=cfg.eqn,EXT=CAT.filter(q=>!BASE.includes(q.id));
if(!Array.isArray(cfg.eqb)||!cfg.eqb.includes('PT')||cfg.eqb.length>MAX||cfg.eqb.length<2||cfg.eqb.some(i=>!Q[i]))cfg.eqb=[...SERIE];cfg.eqm=cfg.eqm||{};
let act=0,neu=0,CL={};
const ci=id=>CLUBS.findIndex(c=>c.id===id),yd=i=>CLUBS[i].b.carry,/* en el Reto de Reyes la bolsa la ponen los Reyes (window.GFP) */lleva=i=>(window.GFP||cfg.eqb).includes(i),bolsa=()=>CAT.filter(q=>lleva(q.id)).map(q=>ci(q.id)).sort((a,b)=>a===9?1:b===9?-1:yd(b)-yd(a)),
 /* qué modelo lleva cada palo: el suyo, o el de su familia. En el fitting, todos el del medio */
 modelo=id=>{const f=Q[id].kind;if(neu)return Object.keys(P[f])[1];const m=cfg.eqm[id];return m&&P[f][m]?m:eq[f]},
 hole=()=>bolsa(),cortos=()=>bolsa().filter(i=>i!==9).reverse(),
 cerca=(i,l)=>{const y=yd(i);return l.reduce((a,j)=>Math.abs(yd(j)-y)<Math.abs(yd(a)-y)?j:a,l[0])},
 zonas=()=>{const b=bolsa(),n=b.filter(i=>i!==9),c=n.filter(i=>CLUBS[i].x>=.75);ZC.range=n;ZC.chip=k.pru('tg')&&n.length>1?n.filter(i=>i):c.length>1?c:n.slice(-2);ZC.putt=[9];ZC.hole=b};
/* al encender: entran los palos nuevos y los de siempre cogen su nombre y sus datos; al apagar, todo vuelve a su sitio */
function pon(){if(act)return;act=1;for(const q of EXT){const c={id:q.id,kind:q.kind,carry:q.carry,la:q.la,spin:q.spin,sl:q.sl};c.b={carry:q.carry,la:q.la,spin:q.spin};c.vm={};CLUBS.push(c)}
 for(const c of CLUBS){const q=Q[c.id];if(BASE.includes(c.id))viejo[c.id]={name:c.name,b:c.b,sl:c.sl};if(q.carry&&viejo[c.id]){c.b={carry:q.carry,la:q.la,spin:q.spin};c.sl=q.sl;c.vm={}}c.x=q.x;if(q.x>=.97&&c.kind==='wedge')c.sw=1;Object.defineProperty(c,'name',{get:()=>LX(q.es,q.en),configurable:true,enumerable:true})}
 for(const f in FAM)FAM[f]=CAT.filter(q=>q.kind===f).map(q=>q.id);zonas()}
function quita(){if(!act)return;act=0;neu=0;for(const f in FAM)for(const i of FAM[f])if(!BASE.includes(i)&&MOD[i]){k.head.remove(MOD[i].g);delete MOD[i]}CLUBS.length=BASE.length;
 for(const c of CLUBS){const v=viejo[c.id];Object.defineProperty(c,'name',{value:v.name,writable:true,configurable:true,enumerable:true});if(c.b!==v.b){c.b=v.b;c.sl=v.sl;c.vm={}}delete c.x;delete c.sw}
 document.body.classList.remove('eqN');if(cfg.club>9)cfg.club=9;if(cfg.cl.range>8)cfg.cl.range=4;if(cfg.cl.chip>8)cfg.cl.chip=8;Object.assign(FAM,FAM0);const n=[0,1,2,3,4,5,6,7,8];ZC.range=n;ZC.chip=[6,7,8];ZC.putt=[9];ZC.hole=k.ZH}
const viste=()=>{for(const c of CLUBS)Golf.viste(c,modelo(c.id))},firma=()=>{const o={};for(const f in P)o[f]=FAM[f].filter(i=>BASE.includes(i)||cfg.eqb.includes(i)).map(i=>i+':'+modelo(i)).join();return o};
/* ---------- Modelos ---------- */
const L={},baja=m=>{if(L[m])return L[m];const o=L[m]={ok:0},im=new Image();
 Promise.all([fetch(`equipo/${m}.bin?v=${VER}`).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}),new Promise((a,b)=>{im.onload=a;im.onerror=b;im.src=`equipo/${m}.webp?v=${VER}`})]).then(([b])=>{
  const n=new Uint32Array(b,0,1)[0];o.j=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n)));o.b=b;o.o=4+n;const t=o.t=new T.Texture(im);t.flipY=false;t.anisotropy=8;t.needsUpdate=true;o.ok=1;listo()}).catch(()=>{delete L[m];setTimeout(()=>EQN.on()&&baja(m),4000)});return o};
const ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)},ds=(a,b,x)=>{const t=(x-a)/(b-a);return t<=0||t>=1?0:6*t*(1-t)/(b-a)};
/* reflejos propios: bronce y pintura mate para los dibujos */
const degr=(q,r)=>tex(128,128,(x,w,h)=>{const g=x.createLinearGradient(w*.2,0,w*.8,h);q.forEach(a=>g.addColorStop(...a));x.fillStyle=g;x.fillRect(0,0,w,h);const e=x.createRadialGradient(w/2,h/2,w*.28,w/2,h/2,w*.52);e.addColorStop(0,r+'00');e.addColorStop(1,r);x.fillStyle=e;x.fillRect(0,0,w,h)});
Object.assign(MC,{bron:degr([[0,'#f0c79c'],[.28,'#b98a63'],[.52,'#7d5638'],[.62,'#a37551'],[1,'#4d3322']],'#3c2718'),mang:degr([[0,'#d9cbb4'],[.30,'#a89a83'],[.55,'#776a57'],[.64,'#93866f'],[1,'#4a4135']],'#3a3329'),crudo:degr([[0,'#e6ecef'],[.28,'#b4bec5'],[.52,'#87929a'],[.60,'#a5b0b7'],[1,'#5b656c']],'#4d565d'),tinta:degr([[0,'#ffffff'],[.45,'#f6f8fa'],[1,'#c2cbd2']],'#b3bec6'),
 negro:degr([[0,'#e4edf3'],[.13,'#7d8a94'],[.24,'#39424a'],[.50,'#1d2227'],[.72,'#15191d'],[1,'#2d353c']],'#0c0e10'),mate:degr([[0,'#8c979f'],[.25,'#4a535b'],[.55,'#2b3137'],[1,'#1b1f23']],'#111417')});
const MT={f410:{corona:'mate',suela:'negro',cara:'mate'},f410m:{corona:'mate',suela:'negro',cara:'mate'},freezer:{corona:'negro',suela:'negro',cara:'gun'},freezerm:{corona:'negro',suela:'satin',cara:'satin'},gta6:{corona:'negro',suela:'negro',cara:'mate'},gta6m:{corona:'negro',suela:'negro',cara:'mate'},
 nail:{cuerpo:'satin',placa:'mate',chapa:'crudo'},p67:{cuerpo:'satin'},'420':{cuerpo:'mirror'},f69:{cuerpo:'satin'},pulgar:{cuerpo:'bron'},nokey:{cuerpo:'crudo'},answer:{cuerpo:'mang'},hormiga:{cuerpo:'gun',placa:'mate',pesas:'satin'},camaron:{cuerpo:'satin'}};
const z0J=(l,mad)=>mad?-.0335-.036*Math.tan(l)*.6:.036*(1-Math.sin(l))/Math.cos(l)-.0705;
/* monta una cabeza. loft en grados; kx, ky, kz: medidas respecto al modelo; num: qué número lleva pintado */
function cabeza(id,marca,n,{loft,kx=1,ky=1,kz=1,num=0}={}){const o=L[marca],e=o.j[n],B=o.b,O=o.o,g=new T.Group(),m=MOD[id]={g},l0=e.L/57.29578,l1=(loft??e.L)/57.29578,zc=e.top[2],K=y=>kz+(1-kz)*ss(36,50,y),dK=y=>(1-kz)*ds(36,50,y),tt=kz*Math.tan(l0),za=zc+(e.za-zc)*kz,D=e.put?0:ky*Math.tan(l1)-tt,x0=e.xA+(e.mad?4:7),x1=x0+(e.mad?20:e.L>50?26:18),tz=e.put?e.tz:z0J(l1,e.mad)-S*za;
 /* el loft se cambia inclinando la cara hacia atrás; el cuello y la varilla no se mueven */
 const geo=(q,nv)=>{const p=new Int16Array(B,O+q.p,nv*3),r=new Int8Array(B,O+q.n,nv*3),a=new Float32Array(nv*3),b=new Float32Array(nv*3);for(let i=0;i<nv;i++){const x=p[i*3]/200,y=p[i*3+1]/200,z=p[i*3+2]/200,M=e.mad?1-ss(36,50,y):ss(x0,x1,x),dM=e.mad?0:ds(x0,x1,x),k_=K(y),yy=Math.min(y,e.mad?50:99);
   a[i*3]=x*kx*S;a[i*3+1]=y*ky*S;a[i*3+2]=(zc+(z-zc)*k_+yy*D*M)*S+tz;const nz=r[i*3+2]/127/k_,ax=yy*D*dM,ay=(z-zc)*dK(y)+(yy<y?0:D*M)-(e.mad?yy*D*ds(36,50,y):0),nx=(r[i*3]/127-ax*nz)/kx,ny=(r[i*3+1]/127-ay*nz)/ky,l=Math.hypot(nx,ny,nz)||1;b[i*3]=nx/l;b[i*3+1]=ny/l;b[i*3+2]=nz/l}
  const G=new T.BufferGeometry();G.setAttribute('position',new T.BufferAttribute(a,3));G.setAttribute('normal',new T.BufferAttribute(b,3));return G},ix=(q,c)=>new T.BufferAttribute(new Uint16Array(B,O+q,c),1);
 const Q=geo(e,e.nv),HN=geo({p:e.p,n:e.ns},e.nb).attributes.normal.array,QP=Q.attributes.position.array,QN=Q.attributes.normal.array,QI=e.g.flatMap(q=>[...new Uint16Array(B,O+q[1],q[2])]),s=new Uint8Array(B,O+e.s,e.nv),c=new Uint8Array(e.nv*3);for(let i=0;i<e.nv;i++)c[i*3]=c[i*3+1]=c[i*3+2]=s[i];Q.setAttribute('color',new T.BufferAttribute(c,3,true));
 for(const[nm,a,b]of e.g){const G=new T.BufferGeometry();for(const t in Q.attributes)G.setAttribute(t,Q.attributes[t]);G.setIndex(ix(a,b));g.add(new T.Mesh(G,new T.MeshMatcapMaterial({matcap:MC[MT[n][nm]||'satin'],vertexColors:true})))}
 /* contorno: en los huecos estrechos se afina, para que no tape lo que hay dentro */
 const H=new T.BufferGeometry(),hn=new Float32Array(e.nv*3),W=new Uint8Array(B,O+e.w,e.nb);for(let i=0;i<e.nb;i++){const w=W[i]/255;for(let d=0;d<3;d++)hn[i*3+d]=HN[i*3+d]*w}H.setAttribute('position',Q.attributes.position);H.setAttribute('normal',new T.BufferAttribute(hn,3));H.setIndex(ix(...e.h));g.add(new T.Mesh(H,hull(e.mad?.0040:.0033)));
 /* dibujos: todos los de la cabeza en una o dos mallas, con la hoja de dibujos de la marca */
 for(const me of[0,1]){const C=e.c.filter(q=>q.m===me);if(!C.length)continue;let N=0,I=0;C.forEach(q=>{N+=q.nv;I+=q.ni});const p=new Float32Array(N*3),r=new Float32Array(N*3),u=new Float32Array(N*2),x=new Uint16Array(I);let a=0,b=0;for(const q of C){const w=new Uint16Array(B,O+q.u,q.nv*2),t=new Uint16Array(B,O+q.b,q.nv*3),R=q.r[Math.min(num,q.r.length-1)],j=new Uint16Array(B,O+q.i,q.ni);for(let i=0;i<q.nv;i++){const A=QI[t[i*3]*3]*3,E=QI[t[i*3]*3+1]*3,F=QI[t[i*3]*3+2]*3,f=t[i*3+1]/65535,h=t[i*3+2]/65535,l=1-f-h;for(let d=0;d<3;d++){const y=r[(a+i)*3+d]=f*QN[A+d]+h*QN[E+d]+l*QN[F+d];p[(a+i)*3+d]=f*QP[A+d]+h*QP[E+d]+l*QP[F+d]+y*.00018}u[(a+i)*2]=R[0]+w[i*2]/65535*R[2];u[(a+i)*2+1]=R[1]+w[i*2+1]/65535*R[3]}for(let i=0;i<q.ni;i++)x[b+i]=j[i]+a;a+=q.nv;b+=q.ni}
  const G=new T.BufferGeometry();G.setAttribute('position',new T.BufferAttribute(p,3));G.setAttribute('normal',new T.BufferAttribute(r,3));G.setAttribute('uv',new T.BufferAttribute(u,2));G.setIndex(new T.BufferAttribute(x,1));const M=new T.Mesh(G,new T.MeshMatcapMaterial({matcap:me?MC.satin:MC.tinta,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-4}));M.material.uniMap=1;M.material.map=o.t;M.renderOrder=1;g.add(M)}
 /* virola, aros y arranque de la varilla */
 const ax=m.ax=V(...e.ax),t=V(e.top[0]*kx*S,e.top[1]*ky*S,(zc+(e.top[2]-zc))*S+tz),v=e.var,r0=(e.r+.12)*S,vl=v.vl*S*.9,rs=.0082,cil=(a,b,r,q,mt,ol)=>{const c=part(new T.CylinderGeometry(q,r,1,28,1,true),mt,g,ol);k.between(c,t.clone().addScaledVector(ax,a),t.clone().addScaledVector(ax,b));return c};
 cil(-.0004,vl,r0,Math.max(rs+.0002,r0*.78),paint(null,{color:v.vir,specular:'#9aa4ad',shininess:60}),.0030);let y=vl*.12;for(const c of[v.anillo,v.aro2])if(c){const q=r0*(1-.2*y/vl);cil(y,y+.0018,q*1.03,q*1.02,c,0);y+=.0042}
 m.neck=t.clone().addScaledVector(ax,vl);m.sh=v.tipo==='acero'?'steel':'v'+v.col;const Z=k.shaftT();if(!Z[m.sh]){const c=v.col;Z[m.sh]=paint(tex(8,256,(x,w,h)=>{x.fillStyle=c;x.fillRect(0,0,w,h);x.fillStyle='#e9eef1';x.fillRect(0,h*.17,w,h*.012);x.fillRect(0,h*.28,w,h*.006)}),{shininess:80,specular:'#c9d4dc'})}
 if(e.mad){m.W=(e.cm[1][0]-Math.max(e.cm[0][0],-62))/2*kx*S;m.B=e.cm[1][2]*kz*S;m.H=(n.endsWith('m')?44:62)*S*ky}
 return m}
/* monta los palos de la bolsa y los de siempre; el resto, solo cuando hace falta enseñarlo */
const asegura=id=>{if(MOD[id])return;const q=Q[id],n=modelo(id);cabeza(id,P[q.kind][n].marca,(n==='b420'?'420':n)+q.mod[0],q.mod[1]);MOD[id].g.visible=false;k.head.add(MOD[id].g)},
 monta=F=>{for(const f of F)for(const id of FAM[f])if(BASE.includes(id)||cfg.eqb.includes(id)||id===E.vista)asegura(id);return[]},
 /* para jugar basta con las marcas que lleva cada uno; listo(1): las tres, para entrar en Equipo */
 TRES=['ring','finger','feet'],mias=()=>[...new Set([...Object.keys(P).map(f=>P[f][eq[f]].marca),...Object.entries(cfg.eqm).map(([i,m])=>Q[i]&&P[Q[i].kind][m]&&P[Q[i].kind][m].marca)])].filter(Boolean),listo_=t=>(t?TRES:mias()).map(baja).every(o=>o.ok);listo_();
const E=window.EQN={on:()=>!!act,listo:listo_,pon,quita,get eq(){return firma()},monta,asegura,viste,hole,cortos,cerca,zonas,bolsa,modelo,tecla:n=>{const l=ZC[k.zone()],b=hole();return n?b[Math.min(n-1,b.length-1)]:l.includes(9)?9:l[l.length-1]},
 P,Q,CAT,SERIE,MAX,eqn:eq,ci,neutro:v=>{neu=v?1:0},L,EXT};
EQNropa(k,E);EQNpant(k,E)};
