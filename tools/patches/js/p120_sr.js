/* ---------- Repeticiones: cada golpe se guarda y se puede sacar como vídeo mp4 ----------
   Del jugador se guarda la postura (pz: subida, desvío y retraso del palo), no las piezas: al repetir se vuelve a colocar con poseClub y el palo siempre se mueve */
const SR={H:[],f:[],t:0,on:0,ok:0,busy:0,key:'',m:null,w:null,r:null,mx:2400,cancel:0},SRV=['f','m','r','w','au','key','ok','c0','th','syn'],srCopy=()=>{const o={};for(const k of SRV)o[k]=SR[k];return o};
const srKey=()=>zone+'|'+HN+'|'+cfg.campo;
/* lo que se aprovecha de antes del golpe: desde medio segundo antes de empezar a subir el palo. Si no hay subida (syn), se inventa una */
function srSube(){const pr=(SR.pre||[]).filter(q=>SR.clk-q[0]<=5);SR.pre=[];let j=pr.length-1,mx=0;while(j>0&&pr[j][30]<=.05&&SR.clk-pr[j][0]<.4)j--;while(j>0&&pr[j][30]>.03){mx=Math.max(mx,pr[j][30]);j--}SR.syn=mx<.08||pr.length<4?1:0;if(SR.syn)return pr.filter(q=>SR.clk-q[0]<=1.5);const t0=pr[Math.max(0,j)][0]-.5;return pr.filter(q=>q[0]>=t0)}
function srStart(){const pv=srCopy();SR.f=[];SR.t=0;SR.on=1;SR.ok=0;{const pr=srSube();if(pr.length>3){const c0=pr[0][0];for(const q of pr)q[0]-=c0;SR.f=pr;SR.t=SR.clk-c0}else{SR.syn=1;SR.f=[srSnap(0)];SR.t=1.35}}SR.th=SR.t;SR.c0=(SR.clk||0)-SR.t;srTap(1);SR.key=srKey();SR.r=null;
 SR.m={name:(cfg.me&&cfg.me.name)||'',club:club().name,ci:cfg.club,pw:res.power,zone,hole:zone==='hole'?HN:0,n:zone==='hole'?RD.n:0,camp:HN>300?'Club de Campo':HN>200?'Valderrama':HN>100?'Pedreña':'Centro Nacional'};
 {const cont=pv.m&&zone==='hole'&&pv.m.zone==='hole'&&pv.key===SR.key&&SR.m.n>pv.m.n;if(cont){if(pv.ok)SR.H.push(pv)}else SR.H=[]}
 SR.w={P:{...P},H0,lie,p:world.position.clone(),ry:world.rotation.y,cs:cup.p.scale.clone(),cy:cup.p.position.y,fs:cup.f.scale.clone(),fy:cup.f.position.y,fr:cup.f.rotation.y,cv:cup.p.visible,fv:cup.f.visible,tc:trU.c.value.clone(),fn:scene.fog?scene.fog.near:0,ff:scene.fog?scene.fog.far:0}}
function srRes(){const d=Math.hypot(b.p[0],b.p[2]),pt=putt();let big,sm=[];
 if(b.mode==='hole'||b.in)big='¡Dentro!';else if(res.out)big=res.out==='ob'?'Fuera de límites':'Al agua';else big=num(D(d),pt?1:0)+' '+U();
 sm.push(num(res.v*MPH,pt?1:0)+' mph');if(!pt&&b.apex>1)sm.push('altura '+num(D(b.apex),0)+' '+U());if(res.word&&!/^(Recta)$/.test(res.word))sm.unshift(res.word);
 return{big,sm}}
/* 0 tiempo · 1 bola (sitio, giro, tamaño, visible) · 12 sombra · 17 cámara · 25 giro · 29 jugador a la vista · 30 postura · 33 posición de la bola · 34 altura de la bola sin agrandar */
function srSnap(t){const a=new Float32Array(35);let i=0;
 a[i++]=t;ball.position.toArray(a,i);i+=3;ball.quaternion.toArray(a,i);i+=4;ball.scale.toArray(a,i);i+=3;a[i++]=ball.visible?1:0;
 blob.position.toArray(a,i);i+=3;a[i++]=blob.scale.x;a[i++]=blob.material.opacity;
 cam.position.toArray(a,i);i+=3;cam.quaternion.toArray(a,i);i+=4;a[i++]=cam.fov;spinN.quaternion.toArray(a,i);i+=4;a[i++]=rig.visible?1:0;
 a[30]=pz[0];a[31]=pz[1];a[32]=pz[2];a[33]=bpV;a[34]=b&&(b.mode==='cup'||b.mode==='hole')?ball.position.y:bpos().y;return a}
function srPre(){const P=SR.pre||(SR.pre=[]);if(GE||RP||TV||!rig.visible||!(S.ph==='addr'||S.ph==='aim')||body.contains('menu')){P.length=0;return}if(P.length&&SR.clk-P[P.length-1][0]<1/31)return;P.push(srSnap(SR.clk));while(P.length&&SR.clk-P[0][0]>5)P.shift()}
function srTick(dt){SR.clk=(SR.clk||0)+dt;if(!SR.on){srPre();return}if(!b||SR.f.length>=SR.mx){srStop();return}
 SR.t+=dt;SR.f.push(srSnap(SR.t));
 if(Golf.over(b)){if(!SR.ok&&res&&res.shown&&SR.f.length>8){SR.ok=1;SR.r=srRes()}if(doneT>1.15)srStop()}}
