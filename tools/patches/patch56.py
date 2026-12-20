s=open('v55.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90])
    s=s.replace(a,b)

# ---- HTML + CSS del botón ----
rep('<button id="eRt" type="button" class="pill">Retar a un amigo</button>','<button id="eRt" type="button" class="pill">Retar a un amigo</button><button id="eRc" type="button" class="pill" hidden>Guardar la repetición del último golpe</button>')
rep('<div id="flyB">','<button id="rcB" class="pill ic" aria-label="Guardar la repetición de este golpe"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#16324a" stroke-width="2.3" stroke-linejoin="round" stroke-linecap="round"><rect x="2.5" y="6.5" width="13" height="11" rx="2.6"/><path d="M15.5 10.6l6-3.4v9.6l-6-3.4z" fill="#16324a"/><circle cx="7" cy="12" r="1.7" fill="#ff5a3c" stroke="none"/></svg></button><div id="flyB">')
rep('#flyB{position:fixed;','#eRc{font-weight:800;font-size:15px;padding:9px 12px}#rcB{position:fixed;left:12px;top:calc(118px + env(safe-area-inset-top));z-index:2;display:none;pointer-events:auto;opacity:.9}body.srx #rcB{display:grid}body.sw #rcB,body.rp #rcB{display:none}.rcp{height:14px;border:3px solid var(--ink);border-radius:9px;background:#fff;overflow:hidden}.rcp i{display:block;height:100%;width:0;background:var(--hot)}video.rcv{width:100%;max-height:52vh;border:3px solid var(--ink);border-radius:14px;background:#000;object-fit:contain}.rcs{font-size:14px;opacity:.8;margin:0}#flyB{position:fixed;')

CODE=r'''
/* ---------- Repeticiones: cada golpe se guarda y se puede sacar como vídeo mp4 ---------- */
const SR={f:[],t:0,on:0,ok:0,busy:0,key:'',m:null,w:null,r:null,mx:2400,cancel:0};
const SRO=[];rig.traverse(o=>SRO.push(o));
const srKey=()=>zone+'|'+HN+'|'+cfg.campo;
function srStart(){SR.f=[];SR.t=0;SR.on=1;SR.ok=0;SR.key=srKey();SR.r=null;
 SR.m={name:(cfg.me&&cfg.me.name)||'',club:club().name,zone,hole:zone==='hole'?HN:0,n:zone==='hole'?RD.n:0,camp:cfg.campo==='p'?'Pedreña':'Centro Nacional'};
 SR.w={p:world.position.clone(),ry:world.rotation.y,cs:cup.p.scale.clone(),cy:cup.p.position.y,fs:cup.f.scale.clone(),fy:cup.f.position.y,fr:cup.f.rotation.y,cv:cup.p.visible,fv:cup.f.visible,tc:trU.c.value.clone(),fn:scene.fog?scene.fog.near:0,ff:scene.fog?scene.fog.far:0}}
function srRes(){const d=Math.hypot(b.p[0],b.p[2]),pt=putt();let big,sm=[];
 if(b.mode==='hole'||b.in)big='¡Dentro!';else if(res.out)big=res.out==='ob'?'Fuera de límites':'Al agua';else big=num(D(d),pt?1:0)+' '+U();
 sm.push(num(res.v*MPH,pt?1:0)+' mph');if(!pt&&b.apex>1)sm.push('altura '+num(D(b.apex),0)+' '+U());if(res.word&&!/^(Recta)$/.test(res.word))sm.unshift(res.word);
 return{big,sm}}
function srTick(dt){if(!SR.on)return;if(!b||SR.f.length>=SR.mx){SR.on=0;return}
 SR.t+=dt;const rv=rig.visible,a=new Float32Array(30+(rv?SRO.length*11:0));let i=0;
 a[i++]=SR.t;ball.position.toArray(a,i);i+=3;ball.quaternion.toArray(a,i);i+=4;ball.scale.toArray(a,i);i+=3;a[i++]=ball.visible?1:0;
 blob.position.toArray(a,i);i+=3;a[i++]=blob.scale.x;a[i++]=blob.material.opacity;
 cam.position.toArray(a,i);i+=3;cam.quaternion.toArray(a,i);i+=4;a[i++]=cam.fov;spinN.quaternion.toArray(a,i);i+=4;a[i++]=rv?1:0;
 if(rv)for(const o of SRO){o.position.toArray(a,i);i+=3;o.quaternion.toArray(a,i);i+=4;o.scale.toArray(a,i);i+=3;a[i++]=o.visible?1:0}
 SR.f.push(a);
 if(Golf.over(b)){if(!SR.ok&&res&&res.shown&&SR.f.length>8){SR.ok=1;SR.r=srRes()}if(doneT>1.15)SR.on=0}}
let srV=0,srO=0,srC=0;function srUI(){const ok=SR.ok&&!SR.busy&&srKey()===SR.key;srO=body.contains('end')||body.contains('menu')||$('bx').classList.contains('on')?1:0;const v=ok&&!srO&&!GE&&!RP&&(S.ph==='aim'||S.ph==='addr'||(S.ph==='fly'&&res&&res.shown))?1:0;if(v!==srV){srV=v;body.toggle('srx',!!v)}const e=$('eRc');if(e)e.hidden=!ok}
const srLib=()=>window.Mp4Muxer?Promise.resolve():new Promise((ok,ko)=>{const q=document.createElement('script');q.src='lib/mp4-muxer.min.js';q.onload=ok;q.onerror=()=>ko(new Error('lib'));document.head.appendChild(q)});
const srImg=src=>new Promise(ok=>{const i=new Image();i.onload=()=>ok(i);i.onerror=()=>ok(null);i.src=src});
const srRR=(x,X,Y,w,h,r)=>{x.beginPath();x.moveTo(X+r,Y);x.arcTo(X+w,Y,X+w,Y+h,r);x.arcTo(X+w,Y+h,X,Y+h,r);x.arcTo(X,Y+h,X,Y,r);x.arcTo(X,Y,X+w,Y,r);x.closePath()};
function srOver(x,OW,OH,t,Tt,logo,fam,sp){const u=OW/720,m=SR.m,r=SR.r,ink='#16324a',paper='#fffdf6',pill=(X,Y,w,h,fill)=>{x.save();srRR(x,X,Y+7*u,w,h,22*u);x.fillStyle=ink;x.fill();srRR(x,X,Y,w,h,22*u);x.fillStyle=fill||paper;x.fill();x.lineWidth=6*u;x.strokeStyle=ink;x.stroke();x.restore()};
 const where=m.zone==='hole'?m.camp+' · Hoyo '+m.hole:(SRZ[m.zone]||'Golfinger'),l2=(m.zone==='hole'&&m.n?'Golpe '+m.n+' · ':'')+m.club;
 const nm=m.name||'Golfinger';x.textBaseline='alphabetic';
 x.font=`${54*u}px ${fam}`;const w1=x.measureText(nm).width;x.font=`${32*u}px ${fam}`;const w2=Math.max(x.measureText(l2).width,x.measureText(where).width);
 const pw=Math.min(OW-60*u,Math.max(w1,w2)+56*u),ph=176*u,a=Math.min(1,t/.35),ox=-(1-a)*(pw+60*u);
 x.save();x.translate(ox,0);pill(30*u,44*u,pw,ph);x.fillStyle=ink;x.font=`${54*u}px ${fam}`;x.fillText(nm,58*u,112*u);x.font=`${32*u}px ${fam}`;x.fillStyle='#ff5a3c';x.fillText(l2,58*u,152*u);x.fillStyle=ink;x.globalAlpha=.8;x.fillText(where,58*u,196*u);x.restore();
 if(r){const k=Math.min(1,Math.max(0,(t-(Tt-1.9))/.45));if(k>0){const e=1-Math.pow(1-k,3),big=r.big,sm=r.sm.join('  ·  ');x.font=`${88*u}px ${fam}`;const bw=x.measureText(big).width;x.font=`${30*u}px ${fam}`;const sw=x.measureText(sm).width,cw=Math.min(OW-60*u,Math.max(bw,sw)+70*u),ch=186*u,cy=OH-(logo?330*u:140*u)-ch+(1-e)*(ch+60*u);
   x.save();x.globalAlpha=e;pill((OW-cw)/2,cy,cw,ch,'#ffc93c');x.textAlign='center';x.fillStyle=ink;x.font=`${88*u}px ${fam}`;x.fillText(big,OW/2,cy+104*u);x.font=`${30*u}px ${fam}`;x.fillText(sm,OW/2,cy+152*u);x.restore()}}
 if(logo){const lw=OW*.27,lh=lw*logo.naturalHeight/logo.naturalWidth;x.save();x.shadowColor='rgba(0,0,0,.35)';x.shadowBlur=18*u;x.drawImage(logo,34*u,OH-lh-34*u,lw,lh);x.restore()}
 if(sp){const pw=OW*.43,ph=pw*sp.naturalHeight/sp.naturalWidth*1.0,pad=22*u,bw=pw+pad*2,bh=ph+pad*2,X=OW-bw-34*u,Y=OH-bh-52*u;x.save();x.shadowColor='rgba(0,0,0,.35)';x.shadowBlur=16*u;srRR(x,X,Y,bw,bh,bh/2.4);x.fillStyle='#000';x.fill();x.restore();x.drawImage(sp,X+pad,Y+pad,pw,ph);x.save();x.textAlign='center';x.fillStyle='#fff';x.globalAlpha=.9;x.font=`${22*u}px ${fam}`;x.shadowColor='rgba(0,0,0,.7)';x.shadowBlur=8*u;x.fillText('PATROCINA',X+bw/2,Y-12*u);x.restore()}}
const SRZ={range:'Campo de prácticas',chip:'Chip',putt:'Putt'};
async function srExport(){
 if(SR.busy||!SR.ok||srKey()!==SR.key)return;SR.busy=1;SR.cancel=0;srUI();tock();
 const wasRun=run;let url=null,okEnd=0;
 const hid=[aimL,aimR,aimC,aimA,guide,lastM,arM,flow,hBlob,stM,bkM,tee].filter(Boolean).map(o=>[o,o.visible]),svW={p:world.position.clone(),ry:world.rotation.y},svC={cs:cup.p.scale.clone(),cy:cup.p.position.y,fs:cup.f.scale.clone(),fy:cup.f.position.y,fr:cup.f.rotation.y,cv:cup.p.visible,fv:cup.f.visible},svT={tc:trU.c.value.clone(),to:trU.o.value,tv:trail.visible,pts,fn:scene.fog?scene.fog.near:0,ff:scene.fog?scene.fog.far:0,h1:hB.fg.value,h2:gU.fg.value};
 box(`<h2 class="big">Creando tu repetición</h2><p>Un momento…</p><div class="rcp"><i id="rcI"></i></div><button class="lnk x">Cancelar</button>`,q=>{q.querySelector('.x').onclick=()=>{SR.cancel=1}});
 try{
  await srLib();if(!window.VideoEncoder)throw new Error('nosup');
  const L=cv.width>cv.height,OW=L?1280:720,OH=L?720:1280,FPS=30,F=SR.f,TT=F[F.length-1][0],hold=1.9,tot=Math.min(24,TT+hold),N=Math.ceil(tot*FPS);
  let cfgE=null,mc='avc';for(const [cd,m] of [['avc1.640028','avc'],['avc1.4d0028','avc'],['avc1.42001f','avc'],['vp09.00.10.08','vp9']]){const c={codec:cd,width:OW,height:OH,bitrate:5e6,framerate:FPS};try{const r=await VideoEncoder.isConfigSupported(c);if(r&&r.supported){cfgE=c;mc=m;break}}catch(e){}}
  if(!cfgE)throw new Error('nosup');
  const mux=new Mp4Muxer.Muxer({target:new Mp4Muxer.ArrayBufferTarget(),video:{codec:mc,width:OW,height:OH},fastStart:'in-memory'});let eErr=null;
  const enc=new VideoEncoder({output:(c,m)=>mux.addVideoChunk(c,m),error:e=>{eErr=e}});enc.configure(cfgE);
  const oc=document.createElement('canvas');oc.width=OW;oc.height=OH;const x=oc.getContext('2d');
  const fam=getComputedStyle($('word')).fontFamily||'sans-serif';try{await document.fonts.load('40px '+fam.split(',')[0])}catch(e){}
  const logo=await srImg('brand/svg/golfinger-logo.svg'),sp=await srImg('brand/traced-logo.png');
  /* la escena tal y como estaba en el golpe */
  run=false;for(const o of hid)o[0].visible=false;
  const W0=SR.w;world.rotation.y=W0.ry;world.position.copy(W0.p);world.updateMatrix();world.updateMatrixWorld(true);
  cup.p.scale.copy(W0.cs);cup.p.position.y=W0.cy;cup.f.scale.copy(W0.fs);cup.f.position.y=W0.fy;cup.f.rotation.y=W0.fr;cup.p.visible=W0.cv;cup.f.visible=W0.fv;
  trU.c.value.copy(W0.tc);trU.o.value=.9;if(scene.fog){scene.fog.near=W0.fn;scene.fog.far=W0.ff}hB.fg.value=gU.fg.value=1;
  const qa=new T.Quaternion(),qb=new T.Quaternion(),pt=SR.m.zone==='putt'||putt(),ch=SR.m.zone==='chip';let tp=[],j=0;
  const cw=cv.width,chh=cv.height,ta=OW/OH,sa=cw/chh,sw=sa>ta?chh*ta:cw,sh=sa>ta?chh:cw/ta,sx=(cw-sw)/2,sy=(chh-sh)/2;
  for(let k=0;k<N;k++){
   if(SR.cancel)throw new Error('cancel');if(eErr)throw eErr;
   const t=Math.min(k/FPS,TT);while(j<F.length-2&&F[j+1][0]<=t)j++;const A=F[j],B=F[Math.min(F.length-1,j+1)],u=B[0]>A[0]?Math.min(1,Math.max(0,(t-A[0])/(B[0]-A[0]))):0,li=(i)=>A[i]+(B[i]-A[i])*u;
   ball.position.set(li(1),li(2),li(3));qa.fromArray(A,4);qb.fromArray(B,4);ball.quaternion.slerpQuaternions(qa,qb,u);ball.scale.set(li(8),li(9),li(10));ball.visible=!!A[11];
   blob.position.set(li(12),li(13),li(14));blob.scale.setScalar(li(15));blob.material.opacity=li(16);
   cam.position.set(li(17),li(18),li(19));qa.fromArray(A,20);qb.fromArray(B,20);cam.quaternion.slerpQuaternions(qa,qb,u);cam.fov=li(24);cam.updateProjectionMatrix();
   qa.fromArray(A,25);qb.fromArray(B,25);spinN.quaternion.slerpQuaternions(qa,qb,u);
   const rv=A[29]&&A.length>30;rig.visible=!!rv;if(rv){let i=30;for(const o of SRO){o.position.fromArray(A,i);i+=3;o.quaternion.fromArray(A,i);i+=4;o.scale.fromArray(A,i);i+=3;o.visible=!!A[i++]}}
   /* estela */
   if(t<TT||k===0){if(!tp.length||ball.position.distanceToSquared(tp[tp.length-1])>(pt?.0016:ch?.01:.16)){tp.push(ball.position.clone());if(tp.length>TN-1)tp=tp.filter((_,i)=>i%2||i>tp.length-60)}}
   const q=tp.concat([ball.position.clone()]),n=q.length,s2=V(0,0,0),d2=V(0,0,0);trail.visible=n>2;if(trail.visible){for(let i=0;i<TN;i++){const jj=Math.min(i,n-1),p=q[jj];d2.copy(q[Math.min(n-1,jj+1)]).sub(q[Math.max(0,jj-1)]);s2.copy(cam.position).sub(p);const l=s2.length();s2.cross(d2).normalize().multiplyScalar((cfg.fix&&!pt?.0056:.0034)*l*(.25+.75*jj/n));trP.set([p.x-s2.x,p.y-s2.y,p.z-s2.z,p.x+s2.x,p.y+s2.y,p.z+s2.z],i*6);trA[i*2]=trA[i*2+1]=i>=n?0:Math.pow(jj/n,.7)*clamp(l/3)}trG.attributes.position.needsUpdate=trG.attributes.a.needsUpdate=true}
   ren.render(scene,cam);x.drawImage(cv,sx,sy,sw,sh,0,0,OW,OH);srOver(x,OW,OH,k/FPS,tot,logo,fam,sp);
   const fr=new VideoFrame(oc,{timestamp:Math.round(k*1e6/FPS),duration:Math.round(1e6/FPS)});enc.encode(fr,{keyFrame:k%FPS===0});fr.close();
   if(k%3===2){const pr=$('rcI');if(pr)pr.style.width=Math.round(k/N*100)+'%';while(enc.encodeQueueSize>6)await new Promise(r=>setTimeout(r,4));await new Promise(r=>setTimeout(r,0))}}
  await enc.flush();enc.close();mux.finalize();
  const blob_=new Blob([mux.target.buffer],{type:'video/mp4'});url=URL.createObjectURL(blob_);okEnd=1;
  const file=new File([blob_],'Golfinger-repeticion.mp4',{type:'video/mp4'}),txt='Mi golpe en Golfinger · golfinger.vercel.app';
  const dl=()=>{const a=document.createElement('a');a.href=url;a.download='Golfinger-repeticion.mp4';document.body.appendChild(a);a.click();a.remove()};
  box(`<h2 class="big">Tu repetición</h2><video class="rcv" src="${url}" playsinline muted loop autoplay controls></video><p class="rcs">Compártela por WhatsApp, Instagram (reel, historia o mensaje), TikTok o correo.</p><div class="cta"><button class="pill cp">Guardar</button><button class="pill big go">Compartir</button></div><button class="lnk x">Cerrar</button>`,q=>{
   const v=q.querySelector('video');try{v.play()}catch(e){}
   q.querySelector('.cp').onclick=()=>{tock();dl()};
   q.querySelector('.go').onclick=async()=>{tock();if(navigator.canShare&&navigator.canShare({files:[file]})){try{await navigator.share({files:[file],title:'Golfinger',text:txt})}catch(e){if(e.name!=='AbortError')dl()}}else dl()};
   q.querySelector('.x').onclick=()=>{tock();unbox();setTimeout(()=>{try{URL.revokeObjectURL(url)}catch(e){}},400)}})
 }catch(e){
  if(e&&e.message==='cancel')unbox();else box(`<h2 class="big">No se ha podido crear el vídeo</h2><p>${e&&e.message==='nosup'?'Este navegador no sabe crear vídeos mp4. Prueba con Chrome o Safari actualizados.':'Ha fallado la creación del vídeo. Prueba otra vez.'}</p><button class="lnk x">Cerrar</button>`,q=>{q.querySelector('.x').onclick=()=>{tock();unbox()}});
  try{console.warn('replay',e)}catch(x){}
 }finally{
  world.rotation.y=svW.ry;world.position.copy(svW.p);world.updateMatrix();world.updateMatrixWorld(true);
  cup.p.scale.copy(svC.cs);cup.p.position.y=svC.cy;cup.f.scale.copy(svC.fs);cup.f.position.y=svC.fy;cup.f.rotation.y=svC.fr;cup.p.visible=svC.cv;cup.f.visible=svC.fv;
  trU.c.value.copy(svT.tc);trU.o.value=svT.to;trail.visible=svT.tv;pts=svT.pts;if(scene.fog){scene.fog.near=svT.fn;scene.fog.far=svT.ff}hB.fg.value=svT.h1;gU.fg.value=svT.h2;
  for(const o of hid)o[0].visible=o[1];run=wasRun;SR.busy=0}}
$('rcB').onclick=()=>srExport();$('eRc').onclick=()=>srExport();
'''
rep(" ren.render(scene,cam)}\n/* telemetria ligera de rendimiento (anonima) */"," srTick(dt);srUI();ren.render(scene,cam)}\n"+CODE+"/* telemetria ligera de rendimiento (anonima) */")
rep(" recStart();wP_=MT?watch():null;"," srStart();recStart();wP_=MT?watch():null;")
rep('window.lab={get EX(){return EX},','window.lab={SR,srExport,get srV(){return srV},get EX(){return EX},')
open('index.html','w',encoding='utf-8').write(s)
