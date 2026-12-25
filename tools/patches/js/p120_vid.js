/* ---------- Fábrica de vídeos ----------
   o: {FN nombre, h título, p texto, h2 título final, txt, N fotogramas, audio(), frame(k,x,OW,OH,C), fin()} · C: cómo se recorta la pantalla del juego para el vídeo */
async function vidGo(o){SR.busy=1;SR.cancel=0;srUI();tock();const wasRun=run;let url=null;const FN=o.FN;
 box(`<h2 class="big">${o.h}</h2><p>${o.p}</p><div class="rcp"><i id="rcI"></i></div><button class="lnk x">Cancelar</button>`,q=>{q.querySelector('.x').onclick=()=>{SR.cancel=1}});
 try{
  await srLib();if(!window.VideoEncoder)throw new Error('nosup');
  const L=cv.width>cv.height,OW=L?1280:720,OH=L?720:1280,FPS=30,N=o.N,tot=N/FPS;
  let cfgE=null,mc='avc';for(const [cd,m] of [['avc1.640028','avc'],['avc1.4d0028','avc'],['avc1.42001f','avc'],['vp09.00.10.08','vp9']]){const c={codec:cd,width:OW,height:OH,bitrate:o.br||5e6,framerate:FPS};try{const r=await VideoEncoder.isConfigSupported(c);if(r&&r.supported){cfgE=c;mc=m;break}}catch(e){}}
  if(!cfgE)throw new Error('nosup');
  const AP=await o.audio(tot),mux=new Mp4Muxer.Muxer({target:new Mp4Muxer.ArrayBufferTarget(),video:{codec:mc,width:OW,height:OH},...(AP?{audio:{codec:AP.aud.m,numberOfChannels:2,sampleRate:AP.aud.sr}}:{}),fastStart:'in-memory'});let eErr=null,aErr=null,AE=null,aPos=0;
  const feedA=ts=>{if(!AE)return;const lim=Math.min(AP.n,Math.floor(ts*AP.aud.sr));while(aPos<lim){const m=Math.min(2048,lim-aPos),d=new Float32Array(m*2);d.set(AP.L.subarray(aPos,aPos+m),0);d.set(AP.R.subarray(aPos,aPos+m),m);const ad=new AudioData({format:'f32-planar',sampleRate:AP.aud.sr,numberOfFrames:m,numberOfChannels:2,timestamp:Math.round(aPos/AP.aud.sr*1e6),data:d});AE.encode(ad);ad.close();aPos+=m}};
  const enc=new VideoEncoder({output:(c,m)=>mux.addVideoChunk(c,m),error:e=>{eErr=e}});enc.configure(cfgE);if(AP){AE=new AudioEncoder({output:(c,m)=>{if(AP.aud.m==='aac'&&m&&m.decoderConfig){const fi=[96000,88200,64000,48000,44100,32000,24000,22050,16000,12000,11025,8000].indexOf(AP.aud.sr);if(fi>=0){const v=(2<<11)|(fi<<7)|(2<<3);m={...m,decoderConfig:{...m.decoderConfig,description:new Uint8Array([v>>8,v&255])}}}}mux.addAudioChunk(c,m)},error:e=>{aErr=e}});AE.configure(AP.aud.cfg)}
  const oc=document.createElement('canvas');oc.width=OW;oc.height=OH;const x=oc.getContext('2d');
  await tvFam();
  run=false;const cw=cv.width,chh=cv.height,ta=OW/OH,sa=cw/chh,sw=sa>ta?chh*ta:cw,sh=sa>ta?chh:cw/ta,C={cw,ch:chh,sw,sh,sx:(cw-sw)/2,sy:(chh-sh)/2};
  for(let k=0;k<N;k++){if(SR.cancel)throw new Error('cancel');if(eErr)throw eErr;
   await o.frame(k,()=>{ren.render(scene,cam);x.drawImage(cv,C.sx,C.sy,sw,sh,0,0,OW,OH)},x,OW,OH,C);
   feedA((k+1)/FPS);if(aErr)throw aErr;
   const fr=new VideoFrame(oc,{timestamp:Math.round(k*1e6/FPS),duration:Math.round(1e6/FPS)});enc.encode(fr,{keyFrame:k%FPS===0});fr.close();
   if(k%3===2){const pr=$('rcI');if(pr)pr.style.width=Math.round(k/N*100)+'%';while(enc.encodeQueueSize>6)await new Promise(r=>setTimeout(r,4));await new Promise(r=>setTimeout(r,0))}}
  feedA(1e9);await enc.flush();enc.close();if(AE){await AE.flush();AE.close()}if(aErr)throw aErr;mux.finalize();
  const blob_=new Blob([mux.target.buffer],{type:'video/mp4'});SR.last=blob_;url=URL.createObjectURL(blob_);
  vidBox(o,blob_,url)
 }catch(e){
  if(e&&e.message==='cancel')unbox();else box(`<h2 class="big">No se ha podido crear el vídeo</h2><p>${e&&e.message==='nosup'?'Este navegador no sabe crear vídeos mp4. Prueba con Chrome o Safari actualizados.':'Ha fallado la creación del vídeo. Prueba otra vez.'}</p><button class="lnk x">Cerrar</button>`,q=>{q.querySelector('.x').onclick=()=>{tock();unbox()}});
  try{console.warn('replay',e)}catch(x){}
 }finally{try{o.fin()}catch(e){console.warn('fin',e)}run=wasRun;SR.busy=0}}
function vidBox(o,blob_,url){const FN=o.FN,file=new File([blob_],FN,{type:'video/mp4'}),txt=o.txt||'Mi golpe en Golfinger · golfinger.vercel.app';
  const dl=()=>{const a=document.createElement('a');a.href=url;a.download=FN;document.body.appendChild(a);a.click();a.remove()};
  const APPW=/Instagram|FBAN|FBAV|FB_IAB|TikTok|musical_ly|BytedanceWebview|Line\//.test(navigator.userAgent),LG=LX;
  box(`<h2 class="big">${o.h2}</h2><video class="rcv" src="${url}" playsinline loop controls controlslist="nodownload noremoteplayback" disablepictureinpicture disableremoteplayback></video>${o.otra?`<button class="lnk tvb">${o.otra[0]}</button>`:''}${APPW?`<p class="rcs">${LG('Desde el navegador de Instagram o TikTok no se puede guardar el vídeo, pero sí mandarlo con un enlace que dura 7 días.','Inside the Instagram or TikTok browser the video can\'t be saved, but you can send it with a link that lasts 7 days.')}</p><div class="cta"><button class="pill big ln">${LG('Crear enlace','Create link')}</button></div><div class="lnk2" hidden></div><button class="lnk x">Cerrar</button>`:`<p class="rcs">Compártelo por WhatsApp, Instagram (reel, historia o mensaje), TikTok o correo.</p><div class="cta"><button class="pill cp">Guardar</button><button class="pill big go">Compartir</button></div><button class="lnk ln">${LG('Mandar con un enlace (dura 7 días)','Send as a link (lasts 7 days)')}</button><div class="lnk2" hidden></div><button class="lnk x">Cerrar</button>`}`,q=>{
   const lnB=q.querySelector('.ln'),lnD=q.querySelector('.lnk2'),bye=()=>{tock();unbox();setTimeout(()=>{try{URL.revokeObjectURL(url)}catch(e){}},400)};let lnU=null;
   {const t=q.querySelector('.tvb');if(t)t.onclick=()=>{bye();o.otra[1]()}}
   const lnShow=u=>{lnD.hidden=false;lnD.innerHTML=`<input readonly value="${u}"><button class="pill">${LG('Copiar','Copy')}</button><small>${LG('El vídeo se borra a los 7 días.','The video is deleted after 7 days.')}</small>`;const i=lnD.querySelector('input'),c=lnD.querySelector('button');i.onclick=()=>i.select();c.onclick=async()=>{tock();try{await navigator.clipboard.writeText(u);c.textContent=LG('¡Copiado!','Copied!')}catch(e){i.select();try{document.execCommand('copy');c.textContent=LG('¡Copiado!','Copied!')}catch(e2){}}}};
   const lnGo=async()=>{tock();if(lnU){try{await navigator.share({url:lnU,title:'Golfinger',text:txt})}catch(e){}return}lnB.disabled=true;const t0=lnB.textContent;lnB.textContent=LG('Subiendo el vídeo…','Uploading the video…');
    try{lnU=await clipUp(file);lnB.textContent=LG('Compartir el enlace','Share the link');lnB.disabled=false;lnShow(lnU);if(navigator.share){try{await navigator.share({url:lnU,title:'Golfinger',text:txt})}catch(e){}}}
    catch(e){lnB.disabled=false;lnB.textContent=t0;lnD.hidden=false;lnD.innerHTML=`<small>${LG('No se ha podido subir. Prueba otra vez con buena conexión.','Upload failed. Try again with a good connection.')}</small>`}};
   lnB.onclick=lnGo;
   const v=q.querySelector('video');v.oncontextmenu=e=>e.preventDefault();v.play().catch(()=>{v.muted=true;v.play().catch(()=>{})});
   q.querySelector('.x').onclick=bye;if(APPW){lnB.className='pill big ln';return}
   q.querySelector('.cp').onclick=()=>{tock();dl()};
   q.querySelector('.go').onclick=async()=>{tock();if(navigator.canShare&&navigator.canShare({files:[file]})){try{await navigator.share({files:[file],title:'Golfinger',text:txt})}catch(e){if(e.name!=='AbortError')lnGo()}}else lnGo()}})}
/* all: el hoyo entero, siempre con cámaras de televisión · tv: el último golpe, también con ellas */
async function srExport(all,tv){
 if(SR.busy||!SR.ok||srKey()!==SR.key||TV)return;
 const cur=srCopy(),shots=all&&SR.H.length&&SR.H.every(h=>h.key===SR.key)?[...SR.H,cur]:[cur],many=shots.length>1;tv=tv||all?1:0;
 const FPS=30,CL=shots.map((sh,i)=>tvSR(sh,i)),durs=CL.map((c,i)=>Math.ceil(Math.min(24,c.T+(i===shots.length-1?1.9:1))*FPS)/FPS),Ns=durs.map(d=>Math.round(d*FPS)),mkS=[],sv=tvSave();let si=-1,kB=0,logo,sp;
 const hid=[aimL,aimR,aimC,aimA,guide,lastM,arM,flow,hBlob,stM,bkM,tee].filter(Boolean).map(o=>[o,o.visible]);
 const f0=()=>{for(const o of hid)o[0].visible=false;
  for(const mk of marks){if(!mk||!mk.visible)continue;const tm=MKT.get(mk);if(tm==null)continue;for(let q=0;q<shots.length;q++){const c=shots[q].c0,F_=shots[q].f;if(c!=null&&tm>=c-.05&&tm<=c+F_[F_.length-1][0]+.6){mkS.push([mk,q,tm-c]);break}}}};
 await vidGo({FN:many?'Golfinger-hoyo.mp4':'Golfinger-repeticion.mp4',h:many?'Creando el vídeo del hoyo':'Creando tu repetición',p:many?'Son '+shots.length+' golpes, puede tardar un poco…':'Un momento…',h2:many?'Tu hoyo':'Tu repetición',N:Ns.reduce((a,b)=>a+b,0),
  otra:many?null:tv?[LX('Verlo como lo jugaste','See it as you played it'),()=>srExport(0,0)]:[LX('Verlo con cámaras de televisión','See it with TV cameras'),()=>srExport(0,1)],
  audio:async tot=>{logo=await srImg('brand/svg/golfinger-logo.svg');sp=await srImg('brand/traced-logo.png');return srAudPrep(shots,durs,tot)},
  frame:async(k,draw,x,OW,OH)=>{
   while(si<0||k>=kB+Ns[si]){if(si<0)f0();else kB+=Ns[si];si++;tvShot(CL[si],tv)}
   const c=CL[si],t=(k-kB)/FPS;SRC=shots[si];for(const[mk,q,tm]of mkS)mk.visible=q<si||q===si&&t>=tm;
   tv?tvDraw(c,t):tvOjo(c,t);draw();srOver(x,OW,OH,t,durs[si],logo,TVF,sp)},
  fin:()=>{for(const[mk]of mkS)mk.visible=true;tvBack(sv);for(const o of hid)o[0].visible=o[1];SRC=null}})}
$('rcB').onclick=()=>srExport();$('eRc').onclick=()=>srExport();$('eRh').onclick=()=>srExport(1);
