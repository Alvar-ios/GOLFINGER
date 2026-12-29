const CHM=()=>window.EQN&&EQN.on()?EQN.ropa():cfg.ch;
/* ---------- Cuerpo (29 dic, parche 137) ----------
   Brazos, piernas y coleta son tubos continuos que siguen una curva (con codo y rodilla de verdad) y se recalculan con la postura;
   tronco, caderas y falda son una pila de secciones. M.x: 0 chico, 1 chica. M.t: 0 jersey, 1 polo, 2 sin mangas. M.p: 0 largo, 1 corto, 2 falda.
   M.h: peinado (chico: corto, rizado, rapado; chica: coleta, moño, melena) y M.hc, su color */
const CHD=[{x:0,h:0,z:0,zc:'#fffdf6',p:0,pc:'#2c5a86',t:0,tc:'#3f8fe0',g:1,gc:'#fffdf6'},{x:1,h:0,z:1,zc:'#fffdf6',p:2,pc:'#fffdf6',t:2,tc:'#ff7d6b',g:1,gc:'#fffdf6'}],PELO='#5b3a26';
/* al pasar de chico a chica (o al revés) cada uno conserva su ropa; la piel y el color del pelo son los mismos */
function chCambia(x){const c=cfg.ch,a=c.x?1:0;if(a===x)return;const s=cfg.chs=cfg.chs||{},e=cfg.eqr||{};s[a]={c:{...c},e:{...e}};const n=s[x],K_={s:c.s,hc:c.hc||PELO};for(const k in c)delete c[k];Object.assign(c,CHD[x],n?n.c:{},K_,{x});
 const ne=n?n.e:Object.fromEntries(Object.entries(e).map(([q,v])=>[q,v.replace(/\d$/,d=>x?+d%3+3:+d%3)]));for(const q in e)delete e[q];Object.assign(e,ne)}
const tvX=V(.16,.52,0).normalize(),tvC=V(-.83,.97,0),tvQ=new T.Quaternion(),tvM=new T.Matrix4(),tvN=V(-.615,1.612,0),pel=new T.Group(),fal=new T.Group(),pelQ=new T.Quaternion(),pelM=new T.Matrix4();rig.add(pel,fal);pel.visible=false;
const tjA_=V(0,0,0),tjB_=V(0,0,0),tjC_=V(0,0,0),tjD_=V(0,0,0),tjE_=V(0,0,0);
/* tubo: R=[t, radio, radio de lado]; se cierra poniendo un radio 0. u=0 mira hacia la referencia */
function tubo(mat,g,R,o={}){const k=o.k||16,n=R.length,N=n*(k+1),p=new Float32Array(N*3),q=new Float32Array(N*3),uv=new Float32Array(N*2),ix=[],G_=new T.BufferGeometry(),t0=R[0][0],t1=R[n-1][0],cs=[],sn=[];for(let j=0;j<=k;j++){cs.push(Math.cos(j/k*6.2831853));sn.push(Math.sin(j/k*6.2831853))}
 for(let i=0;i<n;i++)for(let j=0;j<=k;j++){const a=i*(k+1)+j;uv[a*2]=j/k;uv[a*2+1]=(R[i][0]-t0)/(t1-t0||1);if(i<n-1&&j<k)ix.push(a,a+1,a+k+1,a+1,a+k+2,a+k+1)}
 G_.setAttribute('position',new T.BufferAttribute(p,3).setUsage(T.DynamicDrawUsage));G_.setAttribute('normal',new T.BufferAttribute(q,3).setUsage(T.DynamicDrawUsage));G_.setAttribute('uv',new T.BufferAttribute(uv,2));G_.setIndex(ix);
 const m=part(G_,mat,g,o.ol===undefined?.005:o.ol),C_=R.map(()=>V(0,0,0)),S_=[];m.frustumCulled=false;m.children.forEach(c=>c.frustumCulled=false);
 m.pon=(cu,ref)=>{for(let i=0;i<n;i++){cu(R[i][0],C_[i]);S_[i]=i?S_[i-1]+C_[i].distanceTo(C_[i-1]):0}
  for(let i=0;i<n;i++){const t=R[i][0];cu(Math.min(1,t+.02),tjA_);cu(Math.max(0,t-.02),tjB_);tjA_.sub(tjB_).normalize();tjB_.copy(ref).addScaledVector(tjA_,-ref.dot(tjA_)).normalize();tjC_.crossVectors(tjA_,tjB_);
   const a=Math.max(0,i-1),b=Math.min(n-1,i+1);let ds=S_[b]-S_[a],dr=R[b][1]-R[a][1];const l=Math.hypot(ds,dr)||1;ds/=l;dr/=l;const r1=R[i][1],r2=R[i][2]===undefined?r1:R[i][2],c=C_[i];
   for(let j=0;j<=k;j++){const x=cs[j],y=sn[j],w=(i*(k+1)+j)*3,nx=tjB_.x*x+tjC_.x*y,ny=tjB_.y*x+tjC_.y*y,nz=tjB_.z*x+tjC_.z*y;p[w]=c.x+tjB_.x*x*r1+tjC_.x*y*r2;p[w+1]=c.y+tjB_.y*x*r1+tjC_.y*y*r2;p[w+2]=c.z+tjB_.z*x*r1+tjC_.z*y*r2;q[w]=nx*ds-tjA_.x*dr;q[w+1]=ny*ds-tjA_.y*dr;q[w+2]=nz*ds-tjA_.z*dr}}
  G_.attributes.position.needsUpdate=G_.attributes.normal.needsUpdate=true};return m}
/* articulación: dónde queda el codo o la rodilla entre a y b, doblando hacia «pol» */
function dobla(a,b,l1,l2,pol,o){tjD_.copy(b).sub(a);let d=tjD_.length();tjD_.divideScalar(d||1);const s=l1+l2;if(d>=s*.9995){o.copy(a).addScaledVector(tjD_,d*l1/s);return o}d=Math.max(d,.05);const u=(l1*l1-l2*l2+d*d)/(2*d),h=Math.sqrt(Math.max(0,l1*l1-u*u));tjE_.copy(pol).addScaledVector(tjD_,-pol.dot(tjD_)).normalize();return o.copy(a).addScaledVector(tjD_,u).addScaledVector(tjE_,h)}
/* curva con el codo redondeado */
const curva=(a,e,b,q=.13)=>(t,o)=>{if(t<=.5-q)return o.copy(a).lerp(e,t/.5);if(t>=.5+q)return o.copy(e).lerp(b,(t-.5)/.5);const u=(t-.5+q)/(2*q),A=1-2*q,w0=(1-u)*(1-u),w1=2*u*(1-u),w2=u*u,f=2*q;return o.set((a.x*f+e.x*A)*w0+e.x*w1+(b.x*f+e.x*A)*w2,(a.y*f+e.y*A)*w0+e.y*w1+(b.y*f+e.y*A)*w2,(a.z*f+e.z*A)*w0+e.z*w1+(b.z*f+e.z*A)*w2)};
/* une la costura de una malla de filas y columnas con la última columna repetida */
const cose=(G_,n,k)=>{G_.computeVertexNormals();const q=G_.attributes.normal;for(let i=0;i<n;i++){const a=i*(k+1),b=a+k,x=q.getX(a)+q.getX(b),y=q.getY(a)+q.getY(b),z=q.getZ(a)+q.getZ(b),l=Math.hypot(x,y,z)||1;q.setXYZ(a,x/l,y/l,z/l);q.setXYZ(b,x/l,y/l,z/l)}return G_};
const malla=(f,n,k,inv)=>{const p=[],uv=[],ix=[];for(let i=0;i<n;i++)for(let j=0;j<=k;j++){const q=f(i,j);p.push(q[0],q[1],q[2]);uv.push(j/k,q[3]);const a=i*(k+1)+j;if(i<n-1&&j<k)inv?ix.push(a,a+k+1,a+1,a+1,a+k+1,a+k+2):ix.push(a,a+1,a+k+1,a+1,a+k+2,a+k+1)}const G_=new T.BufferGeometry();G_.setAttribute('position',new T.Float32BufferAttribute(p,3));G_.setAttribute('uv',new T.Float32BufferAttribute(uv,2));G_.setIndex(ix);return cose(G_,n,k)};
/* tronco: secciones de abajo arriba [x, y, fondo, ancho, pecho]. La espalda queda en u=0 y el frente en u=.5; tab: tablas de la falda */
function cuerpo(R,mat,g,ol=.005,tab){const k=tab?tab*8:36,n=R.length,L=[0];for(let i=1;i<n;i++)L[i]=L[i-1]+Math.hypot(R[i][0]-R[i-1][0],R[i][1]-R[i-1][1])+1e-5;
 const G_=malla((i,j)=>{const[x,y,a,b,e=0,pl=0]=R[i],A=R[Math.max(0,i-1)],B=R[Math.min(n-1,i+1)],dx=B[0]-A[0],dy=B[1]-A[1],l=Math.hypot(dx,dy)||1,nx=dy/l,ny=-dx/l,f=j/k*6.2831853,c=-Math.cos(f),s=Math.sin(f);let r=1;if(pl){const w=(j%8)/8;r+=pl*(w<.72?w/.72:1-(w-.72)/.28)}const h=c*(a+(c>0?e*c*c:0))*r;return[x+nx*h,y+ny*h,s*b*r,L[i]/L[n-1]]},n,k,0);return part(G_,mat,g,ol)}
const osc=(c,a=.86,b=1.3)=>shade(c,lum(c)>.5?a:b);
/* falda lisa: las tablas marcadas y dos rayas en el bajo. v=0 es el bajo (abajo en el lienzo) */
const telaFalda=(M,o={})=>toon('#ffffff',{map:tex(1024,256,(x,w,h)=>{const c=M.pc,l=osc(c,.86,1.45);if(o.f)o.f(x,w,h);else{x.fillStyle=c;x.fillRect(0,0,w,h)}for(let i=0;i<18;i++){const X=(i+.86)*w/18,g=x.createLinearGradient(X-w/18*.34,0,X,0);g.addColorStop(0,l+'00');g.addColorStop(1,l+'c0');x.fillStyle=g;x.fillRect(X-w/18*.34,0,w/18*.34,h);x.fillStyle=l;x.fillRect(X-2,0,4,h)}const a=o.a||(lum(c)>.75?lum(M.tc)>.75?K.a:M.tc:'#fffdf6');x.fillStyle=a;x.fillRect(0,h*.800,w,h*.040);x.fillRect(0,h*.862,w,h*.018)})});
let ARM=[],LEG=[],PIE={};
const piel=M=>({'#ffdcc2':'#f9cdb0'})[M.s]||M.s;
function buildMan(){const M=CHM(),sk=piel(M),X=M.x?1:0;[hands,...arms,...shoes,torso,pel,fal].forEach(empty);ARM=[[],[]];LEG=[[],[]];PIE={};FAL=null;
 /* manos: palma y dedos alrededor de la empuñadura; el guante va en la de arriba */
 [[.012,-.030,-.012,M.g?M.gc:sk],[.028,-.104,.010,sk]].forEach(([x,y,z,c],i)=>{const q=part(new T.SphereGeometry(.047,16,14),c,hands,.0045);q.scale.set(1,1.02,1.08);q.position.set(x,y,z);for(let j=0;j<4;j++){const t=part(new T.TorusGeometry(.0405,.0125,8,20),j%2?c:shade(c,.95),hands,.003);t.rotation.x=Math.PI/2;t.position.set(x+.004,y+.031-j*.0215,z)}
  const th=part(new T.CapsuleGeometry(.0125,.040,4,10),c,hands,.003);th.position.set(x+.038,y+.012,z-.030);th.rotation.set(.5,0,.35);
  if(!i&&M.g){const b=part(new T.BoxGeometry(.030,.018,.034),lum(M.gc)>.5?K.a:'#fffdf6',hands,.002);b.position.set(x+.004,y+.050,z+.010)}});
 /* brazos: de hombro (0) a muñeca (1) */
 const kb=X?.84:1,mk=(m,k)=>{m.userData.k=k;return m},tc=toon(M.tc);
 arms.forEach((g,i)=>{const A=ARM[i],ad=(c,R,ol,k)=>A.push(mk(tubo(c,g,R.map(([t,r])=>[t,r*kb]),{ol}),k));
  if(M.t){const z=M.t===2;ad(sk,z?[[0,0],[0,.036],[.02,.052],[.09,.0575],[.20,.0535],[.36,.047],[.50,.0445],[.62,.047],[.78,.042],[.93,.0335],[.985,.034],[.99,0]]:[[.24,.046],[.36,.047],[.50,.0445],[.62,.047],[.78,.042],[.93,.0335],[.985,.034],[.99,0]],.0045);
   if(!z){ad(M.tc,[[0,0],[0,.046],[.02,.064],[.09,.0715],[.20,.0700],[.32,.0705],[.40,.0735],[.402,.058],[.36,.030]],.005,'manga');ad(osc(M.tc,.82,1.35),[[.372,.0715],[.374,.0745],[.402,.0760],[.404,.062]],.003)}}
  else{ad(sk,[[.90,.034],[.985,.035],[.99,0]],.004);ad(M.tc,[[0,0],[0,.046],[.02,.064],[.09,.0710],[.22,.0660],[.36,.0600],[.50,.0575],[.64,.0560],[.78,.0525],[.90,.0500],[.915,.040]],.005,'manga');ad(osc(M.tc),[[.880,.048],[.884,.0535],[.930,.0520],[.955,.0500],[.958,.034]],.0035)}});
 /* piernas: de la cadera (0) al tobillo (1). Los pies son grupos aparte porque se mueven con la bola y en el final del swing */
 const kl=X?.88:1;shoes.forEach((g,i)=>{shoe(g,M.z,M.zc);const L=LEG[i],ad=(c,R,ol,k,q=kl)=>L.push(mk(tubo(c,fal,R.map(([t,r])=>[t,r*q]),{ol,k:18}),k));
  if(!M.p){ad(M.pc,[[0,0],[0,.060],[.02,.088],[.12,.101],[.26,.094],[.40,.081],[.50,.0755],[.62,.0715],[.78,.0690],[.90,.0700],[.985,.0725],[.987,.054]],.005,'pata');ad(osc(M.pc),[[.950,.070],[.952,.0745],[.988,.0755],[.990,.056]],.0035)}
  else{ad(sk,[[.06,.050],[.10,.080],[.28,.0760],[.40,.0640],[.50,.0560],[.57,.0550],[.68,.0595],[.80,.0480],[.92,.0370],[1,.038]],.0045);ad('#fffdf6',X?[[.905,.036],[.907,.0435],[.930,.0435],[.96,.041],[1,.044]]:[[.835,.040],[.837,.0480],[.862,.0480],[.89,.0415],[1,.045]],.0035);
   if(M.p===1){const f=X?.30:.44;ad(M.pc,[[0,0],[0,.060],[.02,.088],[.12,.103],[f*.65,.103],[f,.1020],[f+.002,.080],[f-.04,.05]],.005,'pata');ad(osc(M.pc),[[f-.030,.1015],[f-.028,.1045],[f+.002,.1050],[f+.004,.086]],.0035)}}});
 /* caderas, cinturón o falda */
 const w=X?[.108,.146]:[.122,.170],hp=X?[.142,.190]:[.138,.187];
 if(M.p===2){const F=[[-.812,1.066,0,0],[-.812,1.066,w[0]-.01,w[1]-.01],[-.813,1.064,w[0]+.004,w[1]+.006],[-.819,1.030,w[0]+.012,w[1]+.018],[-.828,.975,hp[0]+.004,hp[1]+.008,0,.006],[-.825,.900,hp[0]+.014,hp[1]+.022,0,.020],[-.816,.800,hp[0]+.024,hp[1]+.040,0,.034],[-.806,.700,hp[0]+.034,hp[1]+.056,0,.042],[-.806,.696,hp[0]+.014,hp[1]+.034],[-.806,.720,0,0]].reverse();
  {const m=mk(cuerpo(F,telaFalda(M),fal,.005,18),'falda');m.frustumCulled=false;m.children[0].frustumCulled=false;FAL={m,k:144,b:Float32Array.from(m.geometry.attributes.position.array),r:kl}}cuerpo([[-.8165,1.036,0,0],[-.8165,1.036,w[0]+.012,w[1]+.018],[-.8160,1.040,w[0]+.016,w[1]+.022],[-.8115,1.072,w[0]+.010,w[1]+.013],[-.8110,1.074,0,0]],osc(M.pc,.84),fal,.0035)}
 else{mk(cuerpo([[-.850,.858,0,0],[-.850,.858,.050,.060],[-.848,.876,.092,.120],[-.844,.918,.126,.170],[-.837,.970,hp[0],hp[1]],[-.826,1.020,(w[0]+hp[0])/2+.004,(w[1]+hp[1])/2+.004],[-.813,1.064,w[0]+.002,w[1]+.002],[-.811,1.070,0,0]],M.pc,pel),'cadera')}
 /* tronco: la espalda recta, los hombros dentro de la misma pieza */
 const jer=!M.t,y0=jer?1.020:1.052,h0=jer?.016:.003,Tr=X?[[-.822,y0,0,0],[-.822,y0,w[0]+h0-.004,w[1]+h0-.004],[-.820,y0+.006,w[0]+h0+.002,w[1]+h0+.002],[-.803,1.105,.103,.138],[-.784,1.160,.106,.143],[-.763,1.215,.112,.157,.022],[-.748,1.255,.112,.166,.030],[-.732,1.300,.106,.174,.014],[-.718,1.344,.096,.166],[-.705,1.384,.076,.128],[-.695,1.412,.055,.080],[-.689,1.430,.045,.052],[-.686,1.440,0,0]]
  :[[-.822,y0,0,0],[-.822,y0,w[0]+h0-.004,w[1]+h0-.004],[-.820,y0+.006,w[0]+h0+.002,w[1]+h0+.002],[-.797,1.120,.124,.173],[-.776,1.185,.130,.184],[-.755,1.250,.134,.196],[-.737,1.305,.130,.202],[-.721,1.350,.115,.192],[-.707,1.390,.088,.148],[-.696,1.420,.063,.092],[-.689,1.440,.052,.060],[-.686,1.450,0,0]];
 mk(cuerpo(Tr,tc,torso),'tronco');
 if(jer)cuerpo([[-.8235,1.014,0,0],[-.8235,1.014,w[0]+.012,w[1]+.012],[-.8230,1.018,w[0]+.020,w[1]+.021],[-.8130,1.058,w[0]+.020,w[1]+.021],[-.8125,1.062,w[0]+.010,w[1]+.010],[-.812,1.062,0,0]],osc(M.tc),torso,.0035);
 else if(M.p<2){cuerpo([[-.8190,1.036,0,0],[-.8190,1.036,w[0]+.006,w[1]+.007],[-.8185,1.039,w[0]+.0115,w[1]+.0125],[-.8125,1.066,w[0]+.0095,w[1]+.0105],[-.8120,1.069,w[0]+.002,w[1]+.003],[-.8118,1.069,0,0]],X?'#7a4a2b':'#23282e',torso,.0035);const b=part(new T.BoxGeometry(.014,.028,.040),'#ffc93c',torso,.003);b.position.set(-.813+w[0]+.012,1.026,0);b.rotation.z=-.22}
 /* cuello: redondo en el jersey; en el polo, dos picos y la tapeta con sus botones */
 const nk=X?.040:.050,nq=part(new T.CylinderGeometry(nk*.96,nk*1.06,.17,18),sk,torso,.004);nq.position.set(-.668,1.492,0);nq.rotation.z=-.36;
 if(jer){const c=part(new T.TorusGeometry(nk+.012,.0155,10,26),osc(M.tc),torso,.003);c.position.set(-.692,1.438,0);c.rotation.set(Math.PI/2,-.35,0)}
 else{const cl=osc(M.tc,.88),g=new T.Group();torso.add(g);g.position.set(-.690,1.441,0);g.rotation.z=-.36;const R1=nk+.010,R2=nk+.030,H=.040,f0=.34,G_=malla((i,j)=>{const q=[[R1-.004,H*.5],[R1,H*.55],[R2,-H*.5],[R2-.005,-H*.5],[R1-.006,H*.3]][i],k=20,f=f0+(6.2832-2*f0)*j/k,s=Math.min(1,Math.min(j,k-j)/3),dn=(i===2||i===3)?(1-s)*.022:0;return[Math.cos(f)*(q[0]+dn*.9),q[1]-dn,Math.sin(f)*(q[0]+dn*.2),i/4]},5,20,0);part(G_,toon(cl,{side:T.DoubleSide}),g,.003);
  const pc=X?[[-.652,1.402],[-.626,1.360],[-.612,1.312]]:[[-.645,1.408],[-.612,1.352],[-.603,1.300]];for(let i=0;i<2;i++){const A=pc[i],B=pc[i+1],m=part(new T.BoxGeometry(.008,Math.hypot(B[0]-A[0],B[1]-A[1])+.004,.026),cl,torso,.0025);m.position.set((A[0]+B[0])/2,(A[1]+B[1])/2,0);m.rotation.z=Math.atan2(B[0]-A[0],A[1]-B[1]);const q=part(new T.SphereGeometry(.0058,8,8),lum(M.tc)>.7?'#16324a':'#fffdf6',torso,.0015);q.position.copy(m.position);q.position.x+=.005}}
 if(M.b)EQN.marca(M,{hands,arms,shoes,torso,pel,fal});cPose='';postura(0,0)}
/* pone brazos y piernas: f, cuánto va el final del swing (0 a 1); zo, lo que se corre el jugador con la posición de la bola */
let cPose='';const AH=[-1,1].map(()=>V(0,0,0)),RFA=V(.926,.377,0),RFL=V(1,0,0);
function brazos(ha,dir){const X=CHM_X;arms.forEach((g,i)=>{const s=i?1:-1,S_=V(-.672,1.322,s*(X?.160:.190)).applyMatrix4(tvM),H_=AH[i].copy(ha).addScaledVector(dir,i?-.080:-.008);if(i){H_.x-=.010;H_.z+=.016}S_.z+=ZO;const E_=dobla(S_,H_,.325,.318,V(-.25,-1,s*.30),V(0,0,0)),c=curva(S_,E_,H_);g.position.set(0,0,0);g.quaternion.identity();g.scale.set(1,1,1);for(const m of ARM[i])m.pon(c,RFA)})}
let ZO=0,CHM_X=0;
function postura(f,zo){ZO=zo;CHM_X=CHM().x?1:0;const k=f.toFixed(3)+zo.toFixed(3)+pelQ.y.toFixed(3);if(k===cPose)return;cPose=k;
 shoes.forEach((g,i)=>{const s=i?1:-1,q=i?f:0;g.rotation.order='YXZ';g.rotation.set(0,s*-.16+q*1.05,-q*.95);g.position.set(-.66-q*.02,q*.115,s*.19+zo-q*.045);g.updateMatrix();
  const A=V(-.095,.055,0).applyMatrix4(g.matrix),H_=V(-.822,.955,s*.092).applyMatrix4(pelM);H_.z+=zo;const kn=dobla(H_,A,.456,.456,V(1,0,q*-.9+s*.10),V(0,0,0)),c=curva(H_,kn,A,.11);PIE[i]=c;for(const m of LEG[i])m.pon(c,RFL)});if(FAL)vuelo(zo);
 fal.children.forEach(m=>{if(!m.pon){m.quaternion.copy(pelQ);m.position.copy(tvC).sub(tvC.clone().applyQuaternion(pelQ));m.position.z+=zo}});pel.quaternion.copy(pelQ);pel.position.copy(tvC).sub(tvC.clone().applyQuaternion(pelQ));pel.position.z+=zo}
/* la falda se aparta por donde empuja el muslo, para que nunca la atraviese */
let FAL=null;const vuQ=new T.Quaternion();
function vuelo(zo){const p=FAL.m.geometry.attributes.position,b=FAL.b,k=FAL.k+1,n=p.count/k,cx=-.815;vuQ.copy(pelQ).invert();const L=[0,1].map(i=>{const l=[];for(let j=0;j<=14;j++){const t=.02+j*.034,c=PIE[i](t,V(0,0,0));c.z-=zo;c.sub(tvC).applyQuaternion(vuQ).add(tvC);l.push([c,t])}return l});
 for(let i=0;i<n;i++){const y=b[i*k*3+1];if(y>.955){for(let j=0;j<k;j++){const a=(i*k+j)*3;p.setXYZ(i*k+j,b[a],b[a+1],b[a+2])}continue}
  const C=L.map(l=>{let q=l.findIndex(e=>e[0].y<y);if(q<1)q=q<0?l.length-1:1;const A=l[q-1],B=l[q],u=clamp((A[0].y-y)/(A[0].y-B[0].y||1)),t=lerp(A[1],B[1],u);return[lerp(A[0].x,B[0].x,u)-cx,lerp(A[0].z,B[0].z,u),(t<.28?.083:.083-(t-.28)*.09)*FAL.r+.010]});
  for(let j=0;j<k;j++){const a=(i*k+j)*3;let x=b[a]-cx,z=b[a+2],r=Math.hypot(x,z);if(r<.02){p.setXYZ(i*k+j,b[a],b[a+1],b[a+2]);continue}const dx=x/r,dz=z/r;let m=r;for(const[X,Z,R]of C){const e=dx*X+dz*Z,h=R*R-(X*X+Z*Z-e*e);if(h>0&&e+Math.sqrt(h)>0)m=Math.max(m,e+Math.sqrt(h))}m=r+(m-r)*sl_(.955,.90,y);p.setXYZ(i*k+j,cx+dx*m,b[a+1],dz*m)}}p.needsUpdate=true}
/* hombros girados t; las caderas acompañan a la mitad. Sin t, recto */
function tvGiro(t){const A=t?-clamp(t,-1.75,1.55)*.62:0;tvQ.setFromAxisAngle(tvX,A);torso.quaternion.copy(tvQ);torso.position.copy(tvC).sub(tvC.clone().applyQuaternion(tvQ));tvM.compose(torso.position,tvQ,V(1,1,1));pelQ.setFromAxisAngle(tvX,A*(t<0?.80:.45));pelM.compose(tjA_.copy(tvC).sub(tjB_.copy(tvC).applyQuaternion(pelQ)),pelQ,tjC_.set(1,1,1))}
