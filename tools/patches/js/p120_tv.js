/* ---------- Realización de televisión ----------
   Un clip es un golpe con su trayectoria (pos), el momento del impacto (th) y el final (T). tvCortes elige las cámaras y tvDraw pinta un instante cualquiera,
   así que sirve igual para verlo en directo (TV) que para grabarlo. Sale de lo grabado al jugar (tvSR) o del recorrido guardado de cada golpe (tvRec) */
var TV=null,TVF='"Lilita One"';const tvFam=async()=>{try{TVF=getComputedStyle($('word')).fontFamily||TVF;await document.fonts.load('40px '+TVF.split(',')[0])}catch(e){}};
/* el jugador visto desde fuera: torso, cabeza con gorra y su sombra */
const tvH=new T.Group(),tvS=flat(new T.CircleGeometry(1,24),'#16324a',.3);tvH.visible=tvS.visible=false;rig.add(tvH);scene.add(tvS);let tvHk='';
function tvCara(){const M=cfg.ch,k=JSON.stringify(M)+(XM?1:0);if(k===tvHk)return;tvHk=k;empty(tvH);const sk=M.s,o=.006,ball_=(r,c,x,y,z,sx=1,sy=1,sz=1,ol=o)=>{const m=part(new T.SphereGeometry(r,22,18),c,tvH,ol);m.position.set(x,y,z);m.scale.set(sx,sy,sz);return m};
 /* la cara mira a +x */
 ball_(.118,sk,0,0,0,.98,1.08,.94);ball_(.024,sk,.118,-.012,0,1,.9,.9,.004);for(const s of[-1,1]){ball_(.027,sk,-.006,-.008,s*.112,.8,1.1,.6,.004);ball_(.0145,'#16324a',.104,.026,s*.040,.5,1.35,.9,0);const c=part(new T.CapsuleGeometry(.0055,.026,3,6),'#5b3a26',tvH);c.position.set(.103,.058,s*.041);c.rotation.x=Math.PI/2}
 const mo=part(new T.TorusGeometry(.026,.0052,6,14,Math.PI*.8),'#8c3b32',tvH);mo.position.set(.101,-.040,0);mo.rotation.set(0,Math.PI/2,Math.PI*1.1);
 ball_(.119,'#5b3a26',-.022,.010,0,.98,1.02,.99,.004);
 if(XM){const c=part(new T.ConeGeometry(.122,.22,20),'#e23b3f',tvH,o);c.position.set(-.028,.165,0);c.rotation.z=.32;const b=part(new T.TorusGeometry(.112,.026,10,24),'#fffdf6',tvH,.005);b.position.set(-.004,.066,0);b.rotation.set(Math.PI/2,-.16,0);ball_(.034,'#fffdf6',-.064,.272,0,1,1,1,.005)}
 else{const c=lum(M.tc)>.62?K.a:'#fffdf6',d=part(new T.SphereGeometry(.127,24,12,0,6.284,0,1.5),c,tvH,o);d.position.set(-.006,.034,0);d.rotation.z=-.10;const v=part(new T.CylinderGeometry(.105,.105,.013,24,1,false,0,Math.PI),c,tvH,.005);v.position.set(.070,.046,0);v.scale.set(1,1,1.05);v.rotation.z=-.14;ball_(.013,c,-.02,.163,0,1,.6,1,.004)}}
/* giro de hombros sobre el eje de la espalda; brazos y cabeza van con él */
const tvX=V(.16,.52,0).normalize(),tvC=V(-.83,.97,0),tvQ=new T.Quaternion(),tvM=new T.Matrix4(),tvN=V(-.615,1.605,0);
function tvGiro(t){tvQ.setFromAxisAngle(tvX,-clamp(t,-1.7,1.6)*.52);torso.quaternion.copy(tvQ);torso.position.copy(tvC).sub(tvC.clone().applyQuaternion(tvQ));tvM.compose(torso.position,tvQ,V(1,1,1))}
function tvMira(k,pt){const f=V(.60,-1.05,0).lerp(pt?V(.35,-.75,-1):V(.12,.02,-1),k).normalize(),z=V(0,0,1).lerp(V(1,0,0),k),y=z.clone().cross(f).normalize();z.crossVectors(f,y);tvH.position.copy(tvN);tvH.quaternion.setFromRotationMatrix(M4.makeBasis(f,y,z))}
/* subida y bajada inventadas, con el ritmo de un golpe de verdad; t en segundos desde el impacto */
function tvSwing(c,t){if(t>=0){const V0=2.6+6.5*c.pw;return-Math.min(2.3,V0/3.1*(1-Math.exp(-3.1*t)))}if(t<-1.15)return 0;const top=c.pt?clamp(.16+c.D/16*.7,.16,1):c.D<45?clamp(.3+c.D/70*.7,.3,1):1;return t<-.36?top*ease((t+1.15)/.79):top*(1-Math.pow((t+.36)/.36,2))}
function tvPalo(i){cfg.club=i;const id=CLUBS[i].id;for(const k in MOD)MOD[k].g.visible=k===id;shaft.material=shaftT[MOD[id].sh]}
/* escena guardada y devuelta: golpe, palo, cámara, bandera y estela */
function tvSave(){return{P:{...P},H0,lie,cl:cfg.club,bp:bpV,w:world.position.clone(),ry:world.rotation.y,cs:cup.p.scale.clone(),cy:cup.p.position.y,fs:cup.f.scale.clone(),fy:cup.f.position.y,fr:cup.f.rotation.y,cv:cup.p.visible,fv:cup.f.visible,cL:cupL.clone(),tc:trU.c.value.clone(),to:trU.o.value,tk:trU.k.value,tv:trail.visible,pts,fn:scene.fog.near,ff:scene.fog.far,h1:hB.fg.value,h2:gU.fg.value,rv:rig.visible,fov:cam.fov}}
function tvBack(v){TVP=0;torso.visible=tvH.visible=tvS.visible=false;torso.quaternion.identity();torso.position.set(0,0,0);P=v.P;H0=v.H0;lie=v.lie;bpV=v.bp;tvPalo(v.cl);world.rotation.y=v.ry;world.position.copy(v.w);world.updateMatrix();world.updateMatrixWorld(true);
 cup.p.scale.copy(v.cs);cup.p.position.y=v.cy;cup.f.scale.copy(v.fs);cup.f.position.y=v.fy;cup.f.rotation.y=v.fr;cup.p.visible=v.cv;cup.f.visible=v.fv;cupL.copy(v.cL);
 trU.c.value.copy(v.tc);trU.o.value=v.to;trU.k.value=v.tk;trail.visible=v.tv;pts=v.pts;scene.fog.near=v.fn;scene.fog.far=v.ff;hB.fg.value=v.h1;gU.fg.value=v.h2;rig.visible=v.rv;cam.fov=v.fov;cam.up.copy(up);cam.updateProjectionMatrix()}
/* ---------- Clips ---------- */
const tvPos=(L,t)=>{let a=0,z=L.length-1;if(t<=L[0][0])return L[0][1].clone();if(t>=L[z][0])return L[z][1].clone();while(z-a>1){const m=a+z>>1;L[m][0]<=t?a=m:z=m}return L[a][1].clone().lerp(L[z][1],(t-L[a][0])/(L[z][0]-L[a][0]||1))};
function tvFin(c){const O=c.pos(c.th),E=c.pos(c.T);c.O=O;c.E=E;c.D=Math.hypot(E.x-O.x,E.z-O.z);const K_=CLUBS[c.ci].kind;c.pt=K_==='putt';let up_=0;c.tL=c.T;c.ap=0;
 for(let i=1;i<=90;i++){const t=lerp(c.th,c.T,i/90),q=c.pos(t),h=q.y-c.gy(q);c.ap=Math.max(c.ap,h);if(h>.5)up_=1;if(up_&&h<.12){c.tL=t;break}}return c}
/* golpe grabado al jugar */
function tvSR(sh,i){const F=sh.f,W=sh.w,inv=world.matrix.clone(),c={sh,F,th:sh.th,T:F[F.length-1][0],ci:sh.m.ci,pw:clamp(sh.m.pw||0),in:sh.r&&sh.r.big==='¡Dentro!',v:(sh.m.hole*7+(sh.m.n||i)*5)%3,syn:sh.syn};
 const L=F.map(q=>[q[0],V(q[1],q[34],q[3])]);c.pos=t=>tvPos(L,t);
 const cs=Math.cos(W.P.a),sn=Math.sin(W.P.a);c.gy=q=>G?Golf.H(G,W.P.x+q.x*cs-q.z*sn,W.P.f-q.x*sn-q.z*cs)-W.H0:0;return tvFin(c)}
/* recorrido guardado: el jugador se coloca hacia donde sale la bola. s.p = [centésimas de segundo, x, avance, altura]… en centímetros */
function tvRec(s,o){const n=s.p.length/4,L0=[...Array(n)].map((_,i)=>ptOf(s.p,i)),A=L0[0],Z=L0[n-1],T0=s.p[(n-1)*4]/100,K_=CLUBS[s.c].kind,dd=Math.hypot(Z.x-A.x,Z.z-A.z);let q=L0.find(p=>Math.hypot(p.x-A.x,p.z-A.z)>Math.max(.25,dd*.12))||Z;if(q===A||dd<.05)q=V(o.pin[0],0,-o.pin[1]);
 const a=Math.atan2(q.x-A.x,-(q.z-A.z)),W={P:{x:A.x,f:-A.z,a,c:o.pin},H0:Golf.H(G,A.x,-A.z),lie:s.k},M=new T.Matrix4().makeRotationY(a);M.setPosition(V(A.x,W.H0,A.z).applyAxisAngle(up,a).negate());
 const rt=Math.max(1,T0/5.4),th=1.3,L=L0.map((p,i)=>[th+s.p[i*4]/100/rt,p.applyMatrix4(M)]),h0=L[0][1].y;for(const p of L)p[1].y+=K_==='putt'?BR-Math.min(BR,h0):Math.max(0,.03-h0);
 const c={s,W,th,T:th+T0/rt,ci:s.c,in:!!s.in,out:s.out,syn:1,v:(o.hn*5+(o.i||0)*7)%3,...o};c.pos=t=>tvPos(L,t);const cs=Math.cos(a),sn=Math.sin(a);c.gy=p=>Golf.H(G,W.P.x+p.x*cs-p.z*sn,W.P.f-p.x*sn-p.z*cs)-W.H0;tvFin(c);c.pw=c.pt?clamp(c.D/30):clamp(c.D/Math.max(60,Golf.lejos(CLUBS[s.c])),.12,1);c.dur=c.T+(c.in?1.7:1.5);return c}
/* deja el mundo como estaba en ese golpe y coloca al jugador */
function tvShot(c,tv){const W=c.sh?c.sh.w:c.W;P=W.P;H0=W.H0;lie=W.lie;world.rotation.y=P.a;if(W.p)world.position.copy(W.p);else world.position.copy(V(P.x,H0,-P.f).applyAxisAngle(up,P.a).negate());world.updateMatrix();world.updateMatrixWorld(true);
 if(P.c){cup.position.set(P.c[0],Golf.H(G,P.c[0],P.c[1]),-P.c[1]);cup.rotation.y=-P.a;cupL.copy(cup.position).applyMatrix4(world.matrix)}
 if(W.cs){cup.p.scale.copy(W.cs);cup.p.position.y=W.cy;cup.f.scale.copy(W.fs);cup.f.position.y=W.fy;cup.f.rotation.y=W.fr;cup.p.visible=W.cv;cup.f.visible=W.fv;trU.c.value.copy(W.tc);scene.fog.near=W.fn;scene.fog.far=W.ff}else trU.c.value.set(c.in||c.top?'#ffc93c':'#ffffff');
 trU.k.value=0;trU.o.value=.9;hB.fg.value=gU.fg.value=1;kMap=0;tvPalo(c.ci);rig.scale.x=cfg.hand;TVP=tv?1:0;torso.visible=tvH.visible=tvS.visible=!!tv;if(tv){tvCara();c.cut=c.cut||tvCortes(c)}else{torso.quaternion.identity();torso.position.set(0,0,0)}}
/* ---------- Dónde poner las cámaras ---------- */
/* cuánto estorba lo que hay entre la cámara y lo que mira: terreno y árboles */
function tvEstorbo(c,p,tg){const W=(c.sh?c.sh.w:c.W).P,cs=Math.cos(W.a),sn=Math.sin(W.a),TR=G&&G.f&&G.f.trees,H_=c.sh?c.sh.w.H0:c.W.H0;let n=0;const q=V(0,0,0);
 for(const z of tg){const l=p.distanceTo(z),N=Math.min(26,Math.max(5,l/2.2|0));for(let i=0;i<N;i++){q.copy(p).lerp(z,i/N);const y=q.y+H_,X=W.x+q.x*cs-q.z*sn,F=W.f-q.x*sn-q.z*cs;if(G&&Golf.H(G,X,F)>y-.12)n+=i<2?4:1;const L=TR&&TR.near(X,F);if(L)for(const t of L){if(y<t.top&&Math.hypot(t.X-X,t.F-F)<t.rt+.15){n+=2;break}if(t.cr.some(k=>((X-k[0])/k[3])**2+((y-k[1])/k[4])**2+((F-k[2])/k[3])**2<(i<4?1.7:1.05))){n+=i<4?5:1.4;break}}const B_=G&&G.f&&G.f.matas,m=B_&&B_.get(Math.floor(X/5)*4096+Math.floor(F/5));if(m)for(const k of m)if(Math.hypot(k[0]-X,k[1]-F)<k[2]*(i<3?1.5:1)&&y<k[3]+k[2]*1.1){n+=i<3?7:2;break}}}return n/tg.length}
function tvMejor(c,l,tg){let m=1e9,r=l[0];l.forEach((p,i)=>{p.y=Math.max(p.y,c.gy(p)+.45);const e=tvEstorbo(c,p,tg)+i*.12;if(e<m){m=e;r=p}});return r}
function tvCortes(c){const h=cfg.hand,O=c.O,E=c.E,hc=!!(G&&(c.sh?c.sh.w:c.W).P.c),C=hc?cupL.clone():E.clone(),dir=E.clone().sub(O).setY(0);if(dir.length()<.3)dir.copy(C).sub(O).setY(0);if(dir.length()<.3)dir.set(0,0,-1);dir.normalize();const N=V(-dir.z,0,dir.x),R=[],T_=c.T+9,s=(c.v&1?1:-1),
  at=(p,a,n,y)=>{const q=p.clone().addScaledVector(dir,a).addScaledVector(N,n);q.y=c.gy(q)+y;return q},cG=Math.hypot(E.x-C.x,E.z-C.z),
  /* detrás de la bandera, en línea con la bola: en vertical caben las dos */
  dz=cG>.6&&cG<34?C.clone().sub(E).setY(0).normalize():dir,Nz=V(-dz.z,0,dz.x),atz=(p,a,n,y)=>{const q=p.clone().addScaledVector(dz,a).addScaledVector(Nz,n);q.y=c.gy(q)+y;return q},
  B=t=>c.pos(t-.05).add(c.pos(t)).add(c.pos(t+.05)).multiplyScalar(1/3),cam_=(p,l,f)=>{cam.position.copy(p);cam.up.copy(up);cam.lookAt(l);cam.fov=f},
  /* sigue la bola sin perder de vista el suelo: si va muy alta, abre el plano y la deja en la parte de arriba */
  suelo=(p,l,f)=>{const d=Math.hypot(l.x-p.x,l.z-p.z)||.01,e=Math.atan2(l.y-p.y,d);if(e<.05){cam_(p,l,f);return}const F=clamp(Math.max(f,e*57.3*1.42),f,66),a=Math.max(Math.min(e,.05),e-F/57.3*.37);cam_(p,V(l.x,p.y+Math.tan(a)*d,l.z),F)},
  /* plano final donde caben la bola y la bandera */
  dos=(p,q)=>{const a=q.clone().sub(p),b_=C.clone().sub(p);return clamp(a.angleTo(b_)*57.3*1.6+13,20,54)},
  body_=V(-.36*h,.90,0),chest=[V(-.5*h,1.2,0),V(-.3*h,.5,0)];
 /* 1. el golpe, con el jugador entero */
 const G1=[[V(3.7*h,1.0,-.75),47],[V(2.9*h,.55,-3.1),46],[V(.75*h,1.25,4.3),45]],o1=[0,1,2].map(i=>G1[(i+c.v)%3]),p1=tvMejor(c,o1.map(q=>q[0].clone()),chest),f1=o1.find(q=>Math.hypot(q[0].x-p1.x,q[0].z-p1.z)<.01)[1],back_=p1.z>3;
 const swing=(b_)=>R.push({b:b_,f:t=>{const k=clamp(t/Math.max(.1,b_)),l=body_.clone(),u=smooth(.05,.9,t-c.th);if(back_)l.lerp(B(t),u*.8);cam_(p1.clone().lerp(l,.07*k),l,(back_?lerp(f1,40,u):f1)-2*k)}});
 if(c.pt&&c.D<1.6){swing(T_);return R}
 if(c.pt){const short=c.D<2.6,L=Math.max(c.D,Math.hypot(C.x-O.x,C.z-O.z));if(!short)swing(c.th+Math.min(.55,(c.T-c.th)*.22));
  /* 2. a ras de green, detrás del hoyo */
  const p=tvMejor(c,[at(C,1.7+L*.07,s*.75,.55),at(C,1.7+L*.07,-s*.75,.55),at(C,2.6+L*.05,s*1.5,.8),at(C,2.6+L*.05,-s*1.5,.8)],[O.clone().setY(O.y+.3),C]);
  R.push({b:T_,f:t=>{const q=B(t),l=q.clone().lerp(C,.42);l.y+=.12+.25*clamp((L-2)/10)*(1-clamp((t-c.th)/(c.T-c.th)));const u=smooth(c.T-.5,c.T+.6,t);cam_(p.clone().lerp(C,.16*u),l.lerp(C,u*.6),clamp(50-L*.9,30,50)-u*4)}});return R}
 if(c.D<7&&!c.ap){swing(T_);return R}
 if(c.D<62){ /* chip o golpe corto: el segundo plano espera al otro lado de la bandera */
  swing(c.th+.42);const far_=cG<16?C:E,p=tvMejor(c,[[4.6,.9,1.6],[4.6,-.9,1.6],[4.4,2.4,1.9],[4.4,-2.4,1.9],[8,1.2,3],[9,-3,4.2]].map(([a,n,y])=>atz(far_,a,n*s,y)),[O.clone().setY(O.y+.6),far_,c.pos((c.th+c.T)/2)]);
  R.push({b:T_,f:t=>{const q=B(t),u=smooth(c.tL,c.T+.4,t),l=q.clone().lerp(cG<16?C:q,.10+(cG<2.5?.36:.24)*u);l.y+=.1;const pp=p.clone().lerp(l,.2*u);suelo(pp,l,lerp(44,cG<16?dos(pp,q):34,u))}});return R}
 /* golpe largo: vuelo desde una torre o desde el aire, y caída desde el otro lado */
 const f0=c.th+(back_?1.05:.62),tV=c.tL-c.th,f2=Math.max(f0+1,c.tL-Math.min(1.25,tV*.34));swing(f0);const md=c.pos(lerp(c.th,c.tL,.5)),tg=[.35,.55,.75].map(k=>c.pos(lerp(c.th,c.tL,k)));
 if(c.v===1)R.push({b:f2,f:t=>{const q=B(t),k=clamp((t-f0)/(f2-f0)),b_=9+c.D*.03,p=q.clone().addScaledVector(dir,-b_).addScaledVector(N,s*lerp(5,1.5,k));p.y=Math.max(q.y+3.4,c.gy(p)+4);const l=q.clone().addScaledVector(dir,16);l.y=Math.min(l.y-3.2,lerp(q.y,c.gy(l),.35));cam_(p,l,56)}});
 else{const w=clamp(c.D*.24,20,44),l=[];for(const k of[.42,.58,.3])for(const z of[s,-s])l.push(at(O,c.D*k,z*w,8),at(O,c.D*k,z*w*.7,14));for(const p of l)p.y=Math.max(p.y,c.ap*.82+4);const p=tvMejor(c,l,tg);
  R.push({b:f2,f:t=>{const q=B(t),d=p.distanceTo(q);suelo(p,q,clamp(2*Math.atan((9+c.D*.03)/d)*57.3,24,56))}})}
 const nr=cG<34&&hc,Q=nr?C:E,r=nr?[[6,1.6],[6,-1.6],[8,4],[8,-4],[12,0]]:[[13,6],[13,-6],[18,12],[18,-12],[22,2]],p3=tvMejor(c,r.map(([a,n],i)=>(nr?atz:at)(Q,a,n*s,(nr?2.3:3.2)+i*.25)),[c.pos(lerp(c.th,c.tL,.9)),E.clone().setY(E.y+.3),Q.clone().setY(Q.y+.4)]);
 R.push({b:T_,f:t=>{const q=B(t),u=smooth(c.tL-.15,c.T+.3,t),l=q.clone();if(nr)l.lerp(C.clone().setY(C.y+.3),(cG<3?.42:.26)*u);l.y+=.25*(1-u);const pp=p3.clone().lerp(l,.3*u);suelo(pp,l,lerp(46,nr?dos(pp,q):clamp(2*Math.atan(3.6/Math.max(3,pp.distanceTo(E)))*57.3,16,44),u))}});
 return R}
/* ---------- Pintar un instante ---------- */
function tvBola(c,t,big){const q=c.pos(t),d=cam.position.distanceTo(q),hr=P.c?Math.hypot(q.x-cupL.x,q.z-cupL.z):9,g=c.gy(q),dn=q.y<g+BR*.7&&hr<.2&&c.in;let r=Math.max(BR,d*Math.tan(cam.fov/114.59)*(big||.0112));if(hr<.6)r=Math.min(r,lerp(Golf.RC,Math.max(BR,r),clamp((hr-.08)/.5)));if(dn)r=Golf.RC;ball.position.copy(q);if(!dn)ball.position.y+=(r-BR)*.9;ball.scale.setScalar(r);ball.visible=!(c.out==='water'&&t>=c.T);
 const h=Math.max(0,q.y-g);blob.visible=true;blob.position.set(q.x+.008,g+.02,q.z+.012);blob.scale.setScalar(r*1.15*(1+h*.05));blob.material.opacity=dn||!ball.visible?0:.34*clamp(1.2-h/30,.25,1);
 if(c.F){const f=tvF(c,t);cuQ.fromArray(f,4);ball.quaternion.copy(cuQ);spinN.quaternion.fromArray(f,25)}else if(t>c.th&&t<c.T)spinN.rotation.x=-(t-c.th)*(c.pt?c.D*9:26);return q}
const tvF=(c,t)=>{const F=c.F;let a=0,z=F.length-1;while(z-a>1){const m=a+z>>1;F[m][0]<=t?a=m:z=m}return F[t>=F[z][0]?z:a]};
/* estela: siempre la misma para el mismo instante */
function tvEstela(c,t){const a=c.th,z=Math.min(t,c.T);trail.visible=z>a+.03&&!(c.in&&t>c.T+.8);if(!trail.visible)return;trU.o.value=.9;const n=Math.min(TN,Math.max(3,Math.min(130,(z-a)*42|0))),s=V(0,0,0),d=V(0,0,0),q=[];for(let i=0;i<n;i++){const p=i===n-1?ball.position.clone():c.pos(lerp(a,z,i/(n-1)));if(i<n-1)p.y+=.02;q.push(p)}const kf=Math.tan(cam.fov/114.59)/.45;
 for(let i=0;i<TN;i++){const j=Math.min(i,n-1),p=q[j];d.copy(q[Math.min(n-1,j+1)]).sub(q[Math.max(0,j-1)]);s.copy(cam.position).sub(p);const l=s.length();s.cross(d);const L=s.length();if(L>1e-6)s.multiplyScalar(1/L);s.multiplyScalar((c.pt?.0034:.0048)*l*kf*(.25+.75*j/n));trP.set([p.x-s.x,p.y-s.y,p.z-s.z,p.x+s.x,p.y+s.y,p.z+s.z],i*6);trA[i*2]=trA[i*2+1]=i>=n?0:Math.pow(j/n,.7)*clamp(l/3)}trG.attributes.position.needsUpdate=trG.attributes.a.needsUpdate=true}
function tvPostura(c,t){let x,la=0,lg=0;if(c.F&&!(c.syn&&t<c.th)){const F=c.F;let a=0,z=F.length-1;while(z-a>1){const m=a+z>>1;F[m][0]<=t?a=m:z=m}const A=F[a],B=F[z],u=B[0]>A[0]?clamp((t-A[0])/(B[0]-A[0])):0;x=A[30]>.12&&B[30]<=0?(u<.5?A[30]:B[30]):lerp(A[30],B[30],u);la=lerp(A[31],B[31],u);lg=lerp(A[32],B[32],u);bpV=B[33];if(t>=c.th&&x>0)x=0}else{x=tvSwing(c,t-c.th);if(!c.F)bpV=0}return[x,la,lg]}
function tvDraw(c,t){let i=0;while(i<c.cut.length-1&&t>=c.cut[i].b)i++;c.i=i;c.cut[i].f(t);cam.updateProjectionMatrix();cam.updateMatrixWorld();tvBola(c,t);tvEstela(c,t);
 const[x,la,lg]=tvPostura(c,t);rig.visible=true;tvMira(smooth(c.pt?.15:.28,c.pt?.8:.85,t-c.th),c.pt);poseClub(x,la,lg);const y=c.gy(V(-.66*cfg.hand,0,0));tvS.position.set(-.62*cfg.hand,Math.max(.012,y+.015),.02);tvS.scale.set(.42,.34,1);hBlob.visible=false;
 if(P.c){const d=cam.position.distanceTo(cupL),k=Math.min(3.2,Math.max(1,d*.018*Math.tan(cam.fov/114.59)/.45));cup.p.visible=cup.f.visible=!(c.pt&&c.D<1.6);cup.p.scale.set(k,k,k);cup.p.position.y=.95*k;cup.f.scale.setScalar(.36*k);cup.f.position.y=1.36*k;if(!TV)flagWave(cup.f,.6,t)}}
/* como lo vio el jugador */
function tvOjo(c,t){const F=c.F;let a=0,z=F.length-1;t=Math.min(t,F[z][0]);while(z-a>1){const m=a+z>>1;F[m][0]<=t?a=m:z=m}const A=F[a],B=F[z],u=B[0]>A[0]?clamp((t-A[0])/(B[0]-A[0])):0,li=i=>A[i]+(B[i]-A[i])*u,qa=cuQ,qb=cuR;
 ball.position.set(li(1),li(2),li(3));qa.fromArray(A,4);qb.fromArray(B,4);ball.quaternion.slerpQuaternions(qa,qb,u);ball.scale.set(li(8),li(9),li(10));ball.visible=!!A[11];blob.position.set(li(12),li(13),li(14));blob.scale.setScalar(li(15));blob.material.opacity=li(16);
 cam.position.set(li(17),li(18),li(19));qa.fromArray(A,20);qb.fromArray(B,20);cam.quaternion.slerpQuaternions(qa,qb,u);cam.fov=li(24);cam.updateProjectionMatrix();qa.fromArray(A,25);qb.fromArray(B,25);spinN.quaternion.slerpQuaternions(qa,qb,u);
 rig.visible=!!A[29];if(rig.visible)poseClub(...tvPostura(c,t));tvEstela(c,t)}
