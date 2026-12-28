/* Equipo nuevo: RING (fácil), FingerMade (medio) y Feetleist (pro). Solo se baja y se usa con el interruptor «eq» del modo pruebas.
   index.html le pasa sus piezas con EQNinit(k) y desde ahí usa window.EQN. Los modelos y dibujos van por marca: {ring,finger,feet}.bin y .webp
   (salen de equipo/arma.py, fuera del repo). Los números de cada palo están explicados en docs/FISICAS.md */
window.EQNinit=k=>{
const {T,V,Golf,MOD,CLUBS,MC,steel,paint,tex,part,hull,PIV,D0,REST,FAM,cfg,LX,listo}=k,VER='1',S=1.7/1000;
/* ---------- Cómo juega cada palo ---------- */
const N0={...Golf.GEAR.wood.std},P={
 wood:{
  f410:{marca:'ring',son:'max',carry:.955,la:2,spin:1.12,sweet:.24,miss:.5,hi:.5,work:.74},
  freezer:{marca:'finger'},
  gta6:{marca:'feet',son:'low',carry:1.022,la:-1,spin:.8,sweet:.18,miss:4.2,cap:.28,hi:.7,mh:.5,work:1.05,ex:.5,core:1}},
 iron:{
  nail:{marca:'ring',son:'pd',carry:.98,la:2.2,spin:.77,sweet:.23,miss:.5,hi:1.1,mh:1.3,work:.74,bp:.8},
  p67:{marca:'finger',sc:.12},
  b420:{marca:'feet',son:'blade',carry:1,la:-.4,spin:1.06,sc:.16,sweet:.2,miss:3.4,cap:.28,hi:.35,mh:.2,work:1.2,ex:.4,bp:1.3,core:1}},
 wedge:{
  f69:{marca:'ring',spin:.74,top:6400,sweet:.22,miss:.5,rd:1.1,rw:1.05,hi:1.4,mh:1.4},
  pulgar:{marca:'finger',son:'rust',cara:'#8a6a50',spin:.95,top:6900},
  nokey:{marca:'feet',cara:'#aab3b9',aro:8,spin:1.03,top:7300,sweet:.24,miss:4.2,cap:.32,rd:.9,rw:.72,hi:.3,mh:.2,ex:.3,core:1}},
 putt:{
  answer:{marca:'ring',son:'blade',hoja:1,line:.8,sweet:.15,miss:.8,rw:.75,rd:1.2,jit:.022},
  hormiga:{marca:'finger',son:'mallet',line:.6,sweet:.12,miss:1.2,rw:1.15,rd:.95,jit:.012},
  camaron:{marca:'feet',son:'blade',hoja:1,line:1.05,miss:.8,rw:.55,rd:1.3}}};
for(const f in P)for(const n in P[f])Golf.GEAR[f][n]={...N0,...P[f][n],id:n};
/* lo que llevaba cada uno pasa a su equivalente; se guarda aparte y no toca lo de siempre */
const DE={wood:{max:'f410',std:'freezer',low:'gta6'},iron:{pd:'nail',cav:'p67',blade:'b420'},wedge:{chrome:'pulgar',rust:'nokey'},putt:{mallet:'hormiga',blade:'camaron'}};
cfg.eqn={...Object.fromEntries(Object.keys(DE).map(f=>[f,DE[f][cfg.eq[f]]||Object.keys(P[f])[1]])),...cfg.eqn};for(const f in P)if(!P[f][cfg.eqn[f]])cfg.eqn[f]=Object.keys(P[f])[1];
const eq=cfg.eqn,MA={ring:['RING',['Fácil','Easy']],finger:['FingerMade',['Medio','Medium']],feet:['Feetleist',['Pro','Pro']]};
/* ---------- Pantalla de Equipo ---------- */
const EQ=()=>{const b=(m,n)=>`<span class="eqM">${MA[m][0]}</span>${n}`,q=(f,n,t,...r)=>[b(P[f][n].marca,t),...r];return{
 wood:{n:'Maderas',i:0,w:'driver',t:'Driver, madera 3 e híbrido.',o:{
  f410:q('wood','f410','F410',LX('La que más perdona: centro enorme, sale alta y casi recta. A cambio, unos metros menos.','The most forgiving: huge sweet spot, launches high and almost straight. A few metres shorter in return.'),5),
  freezer:q('wood','freezer','Freezer',LX('Equilibrada. Ni castiga ni regala.','Balanced. No punishment, no freebies.'),3),
  gta6:q('wood','gta6','GTa6',LX('La más larga si la coges en el centro. Fuera de él pierde muchos metros.','The longest if you find the middle. Miss it and you lose a lot of distance.'),1)}},
 iron:{n:'Hierros',i:4,w:'hierro 7',t:'Hierros 5, 7, 8 y 9.',o:{
  nail:q('iron','nail','Nail',LX('Gordos y fáciles: rectos y altos aunque no le des bien. Vuelan algo menos y la bola rueda más en el green.','Chunky and easy: straight and high even on a poor strike. A bit shorter, and the ball rolls out more on the green.'),5),
  p67:q('iron','p67','P·67',LX('Equilibrio entre control y perdón. Los hierros cortos paran sin retroceder.','A balance of control and forgiveness. The short irons stop without spinning back.'),3),
  b420:q('iron','b420','420',LX('Finos y precisos: en el centro clavan la distancia y muerden antes. Responden más al efecto y castigan el fallo.','Thin and precise: from the middle they nail the distance and bite sooner. They curve more and punish misses.'),1)}},
 wedge:{n:'Wedges',i:8,w:'sand',t:'Pitching y sand.',o:{
  f69:q('wedge','f69','F69',LX('Perdonan el golpe y el ritmo. Poco spin: bota y rueda, sin sorpresas.','They forgive strike and tempo. Low spin: it lands and rolls out, no surprises.'),5),
  pulgar:q('wedge','pulgar','High-Thumb',LX('Spin justo: la bola para cerca de donde cae.','Just enough spin: the ball stops near where it lands.'),3),
  nokey:q('wedge','nokey','NoKey',LX('Las que más muerden y las más exactas si le das bien. Con el golpe entero retrocede un poco, no metros.','The most bite and the most exact when struck well. A full shot spins back a little, not metres.'),2)}},
 putt:{n:'Putter',i:9,w:'putter',t:'',o:{
  answer:q('putt','answer','Answer',LX('Perdona un poco de todo: línea y fuerza.','Forgives a bit of everything: line and pace.'),4,4),
  hormiga:q('putt','hormiga','Ant',LX('Los putts salen más rectos. La fuerza la pones tú.','Putts start straighter. The pace is up to you.'),5,2),
  camaron:q('putt','camaron','Scrotty Camarón',LX('El mejor para medir la fuerza. La línea la tienes que clavar.','The best for judging pace. You have to nail the line.'),2,5)}}}};
const pie=()=>{const g=k.GE(),m=P[g][eq[g]].marca;return`<b>${MA[m][0]}</b> · ${LX('Nivel','Level')}: ${LX(...MA[m][1])}<br><button type="button" class="eqS" data-set="${m}">${LX('Ponerme todo','Wear full')} ${MA[m][0]}</button>`},
 todo=m=>{for(const f in P)eq[f]=Object.keys(P[f]).find(n=>P[f][n].marca===m)};
document.head.insertAdjacentHTML('beforeend','<style>.eqM{display:block;font:800 11px/1.1 Nunito,sans-serif;opacity:.75;margin-bottom:2px}#eqC .eqS{border:0;background:none;padding:6px 0;font:800 13px/1.2 Nunito,sans-serif;text-decoration:underline;color:inherit;min-height:32px}#eqO button{font-size:17px}</style>');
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
/* medidas de cada palo. num: orden de los números en la hoja de dibujos */
const PZ={wood:[['DR','',{}],['3W','m',{num:0}],['HY','m',{num:1,loft:19,kx:.86,ky:.92,kz:.70}]],iron:[['5I','',{loft:24,num:0,kx:1.02,ky:.95}],['7I','',{loft:32,num:1}],['8I','',{loft:36,num:2,kx:.99,ky:1.02}],['9I','',{loft:40,num:3,kx:.98,ky:1.04}]],wedge:[['PW','',{loft:50,num:0,kx:.98,ky:.97}],['SW','',{num:1}]],putt:[['PT','',{}]]};
/* monta las familias que ya se han bajado y devuelve las que faltan (salen con el modelo de siempre mientras tanto) */
const monta=F=>F.filter(f=>{const n=eq[f],m=P[f][n].marca;if(!baja(m).ok)return true;for(const[id,x,q]of PZ[f])cabeza(id,m,(n==='b420'?'420':n)+x,q);return false});
window.EQN={on:()=>k.pru('eq'),eq,EQ,monta,pie,todo,P,L,baja,falta:()=>Object.keys(P).some(f=>!baja(P[f][eq[f]].marca).ok)}};
