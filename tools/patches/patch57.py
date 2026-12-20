s=open('v56.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90])
    s=s.replace(a,b)

# 1) el audio de los efectos pasa por una salida maestra que se puede grabar (la musica no)
rep("const on=()=>AC&&cfg.snd&&AC.state==='running';","var SRG=0;const on=()=>!SRG&&AC&&cfg.snd&&AC.state==='running';")
rep("AC=new(window.AudioContext||webkitAudioContext)();","AC=new(window.AudioContext||webkitAudioContext)();srAu();")

# 2) se graba el audio mientras dura el golpe
rep("SR.f=[];SR.t=0;SR.on=1;SR.ok=0;","SR.f=[];SR.t=0;SR.on=1;SR.ok=0;srTap(1);")
rep("if(!b||SR.f.length>=SR.mx){SR.on=0;return}","if(!b||SR.f.length>=SR.mx){srStop();return}")
rep("if(doneT>1.15)SR.on=0}}","if(doneT>1.15)srStop()}}")

# 3) si se salta el golpe, la repeticion se completa por detras (sin dibujar ni sonar)
rep("function finish(){ /* resolver lo que falte y volver a la bola */\n if(b){","function finish(){ /* resolver lo que falte y volver a la bola */\n srGhost();if(b){")

NEW=r'''
/* audio de la repeticion: todo lo que suena (menos la musica) pasa por AM; mientras se graba, se copia */
var AM=null,SPN=null,SPZ=null,ACO=null;
function srAu(){try{ACO=AudioNode.prototype.connect;AM=AC.createGain();ACO.call(AM,AC.destination);AudioNode.prototype.connect=function(t,...a){if(AM&&t===AC.destination&&this!==AM&&this!==mG)t=AM;return ACO.call(this,t,...a)}}catch(e){AM=null}}
function srTap(v){if(!AM||!AC)return;try{
 if(!v){if(SPN){try{SPN.onaudioprocess=null;AM.disconnect(SPN);SPN.disconnect();SPZ.disconnect()}catch(e){}SPN=SPZ=null}return}
 srTap(0);SR.au={sr:AC.sampleRate,L:[],R:[],a0:AC.currentTime,p0:null,n:0};
 const p=AC.createScriptProcessor(4096,2,2),z=AC.createGain();z.gain.value=0;
 p.onaudioprocess=e=>{const A=SR.au;if(!A||SPN!==p||A.n>24*A.sr)return;const I=e.inputBuffer;if(A.p0==null)A.p0=e.playbackTime;A.L.push(I.getChannelData(0).slice());A.R.push(I.getChannelData(I.numberOfChannels>1?1:0).slice());A.n+=I.length};
 AM.connect(p);p.connect(z);ACO.call(z,AC.destination);SPN=p;SPZ=z}catch(e){SPN=SPZ=null}}
function srStop(){SR.on=0;srTap(0)}
/* saltar el golpe: se termina la simulacion con los mismos fotogramas del juego, sin dibujar y sin sonidos, para que la repeticion salga completa */
function srGhost(){if(!SR.on||SR.ok||!b||GE||RP||Golf.over(b)&&res.shown)return;if(S.ph!=='fly'&&S.ph!=='hit')return;
 const r0=ren.render;SRG=1;ren.render=()=>{};try{let n=0;while(SR.on&&b&&n++<900)frame(.05)}catch(e){try{console.warn('srGhost',e)}catch(x){}}finally{ren.render=r0;SRG=0}srStop()}
async function srAudPrep(tot){try{const A=SR.au;if(!A||!A.L.length||!window.AudioEncoder||!window.AudioData)return null;
 let pk=0;for(const c of A.L)for(let i=0;i<c.length;i+=5){const v=Math.abs(c[i]);if(v>pk)pk=v}if(pk<.002)return null;
 let aud=null;for(const [cd,m,sr] of [['mp4a.40.2','aac',A.sr],['opus','opus',48000]]){const c={codec:cd,sampleRate:sr,numberOfChannels:2,bitrate:128000};try{const r=await AudioEncoder.isConfigSupported(c);if(r&&r.supported){aud={cfg:c,m,sr};break}}catch(e){}}
 if(!aud)return null;
 const cat=ch=>{let n=0;for(const c of ch)n+=c.length;const o=new Float32Array(n);let p=0;for(const c of ch){o.set(c,p);p+=c.length}return o};
 let L=cat(A.L),R=cat(A.R);const pad=Math.round(Math.max(0,Math.min(.35,A.p0!=null?A.p0-A.a0:0))*A.sr);
 if(pad){const L2=new Float32Array(pad+L.length),R2=new Float32Array(pad+R.length);L2.set(L,pad);R2.set(R,pad);L=L2;R=R2}
 if(aud.sr!==A.sr){const k=A.sr/aud.sr,n=Math.floor(L.length/k),rs=a=>{const o=new Float32Array(n);for(let i=0;i<n;i++){const p=i*k,j=p|0,f=p-j;o[i]=a[j]*(1-f)+a[Math.min(a.length-1,j+1)]*f}return o};L=rs(L);R=rs(R)}
 const n=Math.min(L.length,Math.floor(tot*aud.sr)),fo=Math.min(n,Math.round(.12*aud.sr));for(let i=0;i<fo;i++){const g=i/fo;L[n-1-i]*=g;R[n-1-i]*=g}
 return{aud,L,R,n}}catch(e){return null}}
'''
rep("let srV=0,srO=0,srC=0;function srUI(){",NEW+"let srV=0,srO=0,srC=0;function srUI(){")

# 4) exportacion con pista de audio
rep("const mux=new Mp4Muxer.Muxer({target:new Mp4Muxer.ArrayBufferTarget(),video:{codec:mc,width:OW,height:OH},fastStart:'in-memory'});let eErr=null;",
 "const AP=await srAudPrep(tot),mux=new Mp4Muxer.Muxer({target:new Mp4Muxer.ArrayBufferTarget(),video:{codec:mc,width:OW,height:OH},...(AP?{audio:{codec:AP.aud.m,numberOfChannels:2,sampleRate:AP.aud.sr}}:{}),fastStart:'in-memory'});let eErr=null,aErr=null,AE=null,aPos=0;\n"
 "  const feedA=ts=>{if(!AE)return;const lim=Math.min(AP.n,Math.floor(ts*AP.aud.sr));while(aPos<lim){const m=Math.min(2048,lim-aPos),d=new Float32Array(m*2);d.set(AP.L.subarray(aPos,aPos+m),0);d.set(AP.R.subarray(aPos,aPos+m),m);const ad=new AudioData({format:'f32-planar',sampleRate:AP.aud.sr,numberOfFrames:m,numberOfChannels:2,timestamp:Math.round(aPos/AP.aud.sr*1e6),data:d});AE.encode(ad);ad.close();aPos+=m}};")
rep("enc.configure(cfgE);","enc.configure(cfgE);if(AP){AE=new AudioEncoder({output:(c,m)=>mux.addAudioChunk(c,m),error:e=>{aErr=e}});AE.configure(AP.aud.cfg)}")
rep("const fr=new VideoFrame(oc,{timestamp:","feedA((k+1)/FPS);if(aErr)throw aErr;const fr=new VideoFrame(oc,{timestamp:")
rep("await enc.flush();enc.close();mux.finalize();","feedA(1e9);await enc.flush();enc.close();if(AE){await AE.flush();AE.close()}if(aErr)throw aErr;mux.finalize();")

# 5) la vista previa suena (si el navegador no deja, arranca en silencio)
rep('playsinline muted loop autoplay controls>','playsinline loop controls>')
rep("const v=q.querySelector('video');try{v.play()}catch(e){}","const v=q.querySelector('video');v.play().catch(()=>{v.muted=true;v.play().catch(()=>{})})")

rep("window.lab={SR,srExport,","window.lab={finish,audio,cfg,get AC(){return AC},SR,srExport,")
open('index.html','w',encoding='utf-8').write(s)
