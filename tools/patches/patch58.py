s=open('v57.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90])
    s=s.replace(a,b)

# ---- pantalla de opciones del campo: botones centrados y el punto de color ya no se aplasta ----
# ---- panel de fin de hoyo: dos botones de repeticion (ultimo golpe / hoyo entero) ----
rep('<button id="eRc" type="button" class="pill" hidden>Guardar la repetición del último golpe</button>','<div id="eRw" hidden><button id="eRc" type="button" class="pill">Guardar último golpe</button><button id="eRh" type="button" class="pill">Guardar hoyo entero</button></div>')
rep('#flyB{position:fixed;','#m6 .seg button{display:flex;align-items:center;justify-content:center;gap:4px;min-width:0;padding:0 3px;white-space:nowrap;text-align:center;font-size:clamp(11px,3.7vw,15px)}#m6 .seg button i{flex:none;margin:0;width:11px;height:11px}#eRw{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:8px;margin:10px 0 14px}#eRw[hidden],#eRh[hidden]{display:none}#eRw .pill{display:grid;place-items:center;width:100%;height:50px;margin:0;padding:4px 8px;font-size:14px;line-height:1.1;font-weight:800;text-align:center}#flyB{position:fixed;')

# ---- guardar tambien los golpes anteriores del hoyo ----
rep("const SR={f:[],","const SR={H:[],f:[],")
rep("function srStart(){SR.f=[];","function srStart(){const pv={f:SR.f,m:SR.m,r:SR.r,w:SR.w,au:SR.au,key:SR.key,ok:SR.ok};SR.f=[];")
rep("SR.w={p:world.position.clone(),","{const cont=pv.m&&zone==='hole'&&pv.m.zone==='hole'&&pv.key===SR.key&&SR.m.n>pv.m.n;if(cont){if(pv.ok)SR.H.push(pv)}else SR.H=[]}\n SR.w={p:world.position.clone(),")
rep("const e=$('eRc');if(e)e.hidden=!ok}","const e=$('eRw');if(e){e.hidden=!ok;$('eRh').hidden=!(SR.H.length&&SR.H.every(h=>h.key===SR.key))}}")
rep("m=SR.m,r=SR.r,","m=SRC.m,r=SRC.r,")
rep("var AM=null,","var SRC=null,AM=null,")

# ---- audio de varios golpes en una sola linea de tiempo ----
i=s.index("async function srAudPrep(tot){");j=s.index("let srV=0,srO=0,srC=0;")
s=s[:i]+r'''async function srAudPrep(shots,durs,tot){try{if(!window.AudioEncoder||!window.AudioData)return null;
 let pk=0,sr0=0;for(const sh of shots){const A=sh.au;if(!A||!A.L.length)continue;sr0=A.sr;for(const c of A.L)for(let i=0;i<c.length;i+=5){const v=Math.abs(c[i]);if(v>pk)pk=v}}
 if(pk<.002||!sr0)return null;
 let aud=null;for(const [cd,m,sr] of [['mp4a.40.2','aac',sr0],['opus','opus',48000]]){const c={codec:cd,sampleRate:sr,numberOfChannels:2,bitrate:128000};try{const r=await AudioEncoder.isConfigSupported(c);if(r&&r.supported){aud={cfg:c,m,sr};break}}catch(e){}}
 if(!aud)return null;
 const T=Math.floor(tot*sr0)+1;let L=new Float32Array(T),R=new Float32Array(T),off=0;
 shots.forEach((sh,i)=>{const A=sh.au,len=Math.round(durs[i]*sr0);if(A&&A.L.length){const pad=Math.round(Math.max(0,Math.min(.35,A.p0!=null?A.p0-A.a0:0))*sr0),end=Math.min(off+len,T);let p=off+pad;
  for(let c=0;c<A.L.length&&p<end;c++){const m=Math.min(A.L[c].length,end-p);L.set(A.L[c].subarray(0,m),p);R.set(A.R[c].subarray(0,m),p);p+=m}
  const fo=Math.round(.12*sr0);for(let q=0;q<fo&&p-1-q>=off;q++){const g=q/fo;L[p-1-q]*=g;R[p-1-q]*=g}}off+=len});
 if(aud.sr!==sr0){const k=sr0/aud.sr,n=Math.floor(L.length/k),rs=a=>{const o=new Float32Array(n);for(let i=0;i<n;i++){const p=i*k,j=p|0,f=p-j;o[i]=a[j]*(1-f)+a[Math.min(a.length-1,j+1)]*f}return o};L=rs(L);R=rs(R)}
 return{aud,L,R,n:Math.min(L.length,Math.floor(tot*aud.sr))}}catch(e){return null}}
'''+s[j:]

# ---- exportacion: un golpe o el hoyo entero ----
i=s.index("async function srExport(){");j=s.index("$('rcB').onclick=()=>srExport();$('eRc').onclick=()=>srExport();")
s=s[:i]+r'''async function srExport(all){
 if(SR.busy||!SR.ok||srKey()!==SR.key)return;
 const cur={f:SR.f,m:SR.m,r:SR.r,w:SR.w,au:SR.au,key:SR.key},shots=all&&SR.H.length&&SR.H.every(h=>h.key===SR.key)?[...SR.H,cur]:[cur],many=shots.length>1,FN=many?'Golfinger-hoyo.mp4':'Golfinger-repeticion.mp4';
 SR.busy=1;SR.cancel=0;srUI();tock();
 const wasRun=run;let url=null,okEnd=0;
 const hid=[aimL,aimR,aimC,aimA,guide,lastM,arM,flow,hBlob,stM,bkM,tee].filter(Boolean).map(o=>[o,o.visible]),svW={p:world.position.clone(),ry:world.rotation.y},svC={cs:cup.p.scale.clone(),cy:cup.p.position.y,fs:cup.f.scale.clone(),fy:cup.f.position.y,fr:cup.f.rotation.y,cv:cup.p.visible,fv:cup.f.visible},svT={tc:trU.c.value.clone(),to:trU.o.value,tv:trail.visible,pts,fn:scene.fog?scene.fog.near:0,ff:scene.fog?scene.fog.far:0,h1:hB.fg.value,h2:gU.fg.value};
 box(`<h2 class="big">${many?'Creando el vídeo del hoyo':'Creando tu repetición'}</h2><p>${many?'Son '+shots.length+' golpes, puede tardar un poco…':'Un momento…'}</p><div class="rcp"><i id="rcI"></i></div><button class="lnk x">Cancelar</button>`,q=>{q.querySelector('.x').onclick=()=>{SR.cancel=1}});
 try{
  await srLib();if(!window.VideoEncoder)throw new Error('nosup');
  const L=cv.width>cv.height,OW=L?1280:720,OH=L?720:1280,FPS=30,durs=shots.map((sh,i)=>Math.ceil(Math.min(24,sh.f[sh.f.length-1][0]+(i===shots.length-1?1.9:1))*FPS)/FPS),Ns=durs.map(d=>Math.round(d*FPS)),tot=durs.reduce((a,b)=>a+b,0),NN=Ns.reduce((a,b)=>a+b,0);
  let cfgE=null,mc='avc';for(const [cd,m] of [['avc1.640028','avc'],['avc1.4d0028','avc'],['avc1.42001f','avc'],['vp09.00.10.08','vp9']]){const c={codec:cd,width:OW,height:OH,bitrate:5e6,framerate:FPS};try{const r=await VideoEncoder.isConfigSupported(c);if(r&&r.supported){cfgE=c;mc=m;break}}catch(e){}}
  if(!cfgE)throw new Error('nosup');
  const AP=await srAudPrep(shots,durs,tot),mux=new Mp4Muxer.Muxer({target:new Mp4Muxer.ArrayBufferTarget(),video:{codec:mc,width:OW,height:OH},...(AP?{audio:{codec:AP.aud.m,numberOfChannels:2,sampleRate:AP.aud.sr}}:{}),fastStart:'in-memory'});let eErr=null,aErr=null,AE=null,aPos=0;
  const feedA=ts=>{if(!AE)return;const lim=Math.min(AP.n,Math.floor(ts*AP.aud.sr));while(aPos<lim){const m=Math.min(2048,lim-aPos),d=new Float32Array(m*2);d.set(AP.L.subarray(aPos,aPos+m),0);d.set(AP.R.subarray(aPos,aPos+m),m);const ad=new AudioData({format:'f32-planar',sampleRate:AP.aud.sr,numberOfFrames:m,numberOfChannels:2,timestamp:Math.round(aPos/AP.aud.sr*1e6),data:d});AE.encode(ad);ad.close();aPos+=m}};
  const enc=new VideoEncoder({output:(c,m)=>mux.addVideoChunk(c,m),error:e=>{eErr=e}});enc.configure(cfgE);if(AP){AE=new AudioEncoder({output:(c,m)=>mux.addAudioChunk(c,m),error:e=>{aErr=e}});AE.configure(AP.aud.cfg)}
  const oc=document.createElement('canvas');oc.width=OW;oc.height=OH;const x=oc.getContext('2d');
  const fam=getComputedStyle($('word')).fontFamily||'sans-serif';try{await document.fonts.load('40px '+fam.split(',')[0])}catch(e){}
  const logo=await srImg('brand/svg/golfinger-logo.svg'),sp=await srImg('brand/traced-logo.png');
  run=false;for(const o of hid)o[0].visible=false;
  const qa=new T.Quaternion(),qb=new T.Quaternion(),cw=cv.width,chh=cv.height,ta=OW/OH,sa=cw/chh,sw=sa>ta?chh*ta:cw,sh_=sa>ta?chh:cw/ta,sx=(cw-sw)/2,sy=(chh-sh_)/2;let kB=0;
  for(let si=0;si<shots.length;si++){
   const sh=shots[si],F=sh.f,TT=F[F.length-1][0],N=Ns[si],W0=sh.w,pt=sh.m.zone==='putt'||sh.m.club==='Putter',ch=sh.m.zone==='chip';let tp=[],j=0;SRC=sh;
   /* la escena tal y como estaba en ese golpe */
   world.rotation.y=W0.ry;world.position.copy(W0.p);world.updateMatrix();world.updateMatrixWorld(true);
   cup.p.scale.copy(W0.cs);cup.p.position.y=W0.cy;cup.f.scale.copy(W0.fs);cup.f.position.y=W0.fy;cup.f.rotation.y=W0.fr;cup.p.visible=W0.cv;cup.f.visible=W0.fv;
   trU.c.value.copy(W0.tc);trU.o.value=.9;if(scene.fog){scene.fog.near=W0.fn;scene.fog.far=W0.ff}hB.fg.value=gU.fg.value=1;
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
    ren.render(scene,cam);x.drawImage(cv,sx,sy,sw,sh_,0,0,OW,OH);srOver(x,OW,OH,k/FPS,durs[si],logo,fam,sp);
    feedA((kB+k+1)/FPS);if(aErr)throw aErr;
    const fr=new VideoFrame(oc,{timestamp:Math.round((kB+k)*1e6/FPS),duration:Math.round(1e6/FPS)});enc.encode(fr,{keyFrame:(kB+k)%FPS===0});fr.close();
    if(k%3===2){const pr=$('rcI');if(pr)pr.style.width=Math.round((kB+k)/NN*100)+'%';while(enc.encodeQueueSize>6)await new Promise(r=>setTimeout(r,4));await new Promise(r=>setTimeout(r,0))}}
   kB+=N}
  feedA(1e9);await enc.flush();enc.close();if(AE){await AE.flush();AE.close()}if(aErr)throw aErr;mux.finalize();
  const blob_=new Blob([mux.target.buffer],{type:'video/mp4'});url=URL.createObjectURL(blob_);okEnd=1;
  const file=new File([blob_],FN,{type:'video/mp4'}),txt='Mi golpe en Golfinger · golfinger.vercel.app';
  const dl=()=>{const a=document.createElement('a');a.href=url;a.download=FN;document.body.appendChild(a);a.click();a.remove()};
  box(`<h2 class="big">${many?'Tu hoyo':'Tu repetición'}</h2><video class="rcv" src="${url}" playsinline loop controls></video><p class="rcs">Compártelo por WhatsApp, Instagram (reel, historia o mensaje), TikTok o correo.</p><div class="cta"><button class="pill cp">Guardar</button><button class="pill big go">Compartir</button></div><button class="lnk x">Cerrar</button>`,q=>{
   const v=q.querySelector('video');v.play().catch(()=>{v.muted=true;v.play().catch(()=>{})});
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
  for(const o of hid)o[0].visible=o[1];run=wasRun;SRC=null;SR.busy=0}}
'''+s[j:]
rep("$('rcB').onclick=()=>srExport();$('eRc').onclick=()=>srExport();","$('rcB').onclick=()=>srExport();$('eRc').onclick=()=>srExport();$('eRh').onclick=()=>srExport(1);")
rep('window.lab={finish,','window.lab={endHole,finish,')
open('index.html','w',encoding='utf-8').write(s)
