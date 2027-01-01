"""154: errores que salían en el panel (pedido por Álvaro el 1 de enero) y foto del golpe en la vista previa de las repeticiones. Va después del 153. Uso: python3 tools/patches/patch154.py index.html"""
import sys
f=sys.argv[1];s=open(f,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
# 1. «EQNbolas» y «EQN.fit»: una pestaña vieja, recuperada por el navegador, bajaba los archivos nuevos del equipo. La página mira si hay versión nueva (version.json, lo escribe publish.py) y se recarga sola
R("function pfSend(o){","""/* versión: una pestaña de hace días se pone al día sola, solo con el menú delante y sin nada abierto. Una vez por versión: si no cambia, no insiste */
const VFR={t:0,h:0,async mira(){if(window.GAPP||DBO||/^(localhost|127\\.|\\[)/.test(location.hostname)&&!window.VFRT||Date.now()-this.t<6e5)return;this.t=Date.now();try{const r=await fetch('/version.json',{cache:'no-store'});if(!r.ok)return;const v=(await r.json()).v;if(!v||v===PFM.ver||sessionStorage.getItem('gfRl')===v)return;this.v=v;this.ya()}catch(e){}},
 ya(){if(!this.v||document.hidden||visF()!=='menu'||SR.busy)return;try{sessionStorage.setItem('gfRl',this.v)}catch(e){return}this.v='';save();location.reload()}};
if(!CONQ_)setTimeout(()=>VFR.mira(),300);setInterval(()=>VFR.ya(),2000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)VFR.mira()});
function pfSend(o){""")
# 2. «Unable to decode audio data»: decodeAudioData devuelve además una promesa que nadie recogía
R("q.b=await new Promise((y,n)=>AC.decodeAudioData(ab,y,n));","q.b=await new Promise((y,n)=>{const p=AC.decodeAudioData(ab,y,n);if(p&&p.catch)p.catch(()=>{})});")
# 3. «Load failed»: la precarga de una canción, sin recoger el fallo. Y dos descargas de campo que podían dejar el juego parado
R("setTimeout(()=>{try{fetch(IMPM[0].u)}catch(e){}},4000);","setTimeout(()=>{fetch(IMPM[0].u).catch(()=>{})},4000);")
R("nvBaja():0,d=await fetch(","nvBaja():0,d=(q_&&q_.catch(()=>{}),await fetch(");R("(k==='NG'?2:1)).then(r=>{if(!r.ok)throw Error('tesela');return r.json()}),t=atob","(k==='NG'?2:1)).then(r=>{if(!r.ok)throw Error('tesela');return r.json()})),t=atob")
R("if(TL[k])f();else loadTile(k).then(f)}\n$('tvN')","if(TL[k])f();else{const q=n=>loadTile(k).then(f).catch(()=>{if(n)setTimeout(q,1500,n-1);else{note('No se ha podido cargar el campo');menu();page(1)}});q(3)}}\n$('tvN')")
# 4. «Events are overlapping»: en Safari no se puede cambiar el volumen mientras dura la subida de la canción. Cada canción lleva un volumen para entrar y otro para salir
R("o.g.gain.setTargetAtTime(0,AC.currentTime,.12)","o.o.gain.setTargetAtTime(0,AC.currentTime,.12)")
R("c=AC.createBufferSource(),g=AC.createGain(),X=o?","c=AC.createBufferSource(),g=AC.createGain(),sa=AC.createGain(),X=o?")
R("c.connect(g).connect(mG);c.start(n,q.s,q.L);","c.connect(g).connect(sa).connect(mG);c.start(n,q.s,q.L);")
R("if(o){const v0=o.g.gain.value,G=o.g.gain;(G.cancelAndHoldAtTime||G.cancelScheduledValues).call(G,n);G.setValueCurveAtTime(cvF(0).map(x=>x*v0),n,fast?.45:XF);","if(o){o.o.gain.setValueCurveAtTime(cvF(0),n,fast?.45:XF);")
R("mS_={s:c,g,end:","mS_={s:c,o:sa,end:")
# ---------- la foto del golpe para la vista previa: apaisada, con el logo y el botón de ver
R("async function clipUp(file,mt){","""async function fotoV(cw,ch){try{const v=cam.view&&{...cam.view},a=cam.aspect;cam.clearViewOffset();cam.aspect=1200/630;cam.updateProjectionMatrix();ren.render(scene,cam);const c=document.createElement('canvas');c.width=1200;c.height=630;const x=c.getContext('2d');x.drawImage(cv,0,0,cw,ch,0,0,1200,630);
 cam.aspect=a;if(v&&v.enabled)cam.setViewOffset(v.fullWidth,v.fullHeight,v.offsetX,v.offsetY,v.width,v.height);cam.updateProjectionMatrix();
 const g=x.createLinearGradient(0,330,0,630);g.addColorStop(0,'#0d1c4a00');g.addColorStop(1,'#0d1c4acc');x.fillStyle=g;x.fillRect(0,330,1200,300);const l=await srImg(lgV());if(l){const h=215,w=h*l.naturalWidth/l.naturalHeight;x.drawImage(l,292,630-h-18,w,h)}
 const cr=(X,Y,r,f)=>{x.beginPath();x.arc(X,Y,r,0,7);x.fillStyle=f;x.fill()};cr(830,508,82,'#16324a');cr(830,500,82,'#16324a');cr(830,500,71,'#ffc93c');x.fillStyle=x.strokeStyle='#16324a';x.lineWidth=12;x.lineJoin='round';x.beginPath();x.moveTo(812,470);x.lineTo(860,500);x.lineTo(812,530);x.closePath();x.fill();x.stroke();
 return await new Promise(y=>c.toBlob(y,'image/jpeg',.82))}catch(e){return null}}
async function clipUp(file,mt,foto){""")
R("""if(!r.ok)throw new Error('subida '+r.status);return enl('v',id,mt)}""","""if(!r.ok)throw new Error('subida '+r.status);
 let f=0;if(foto)try{f=(await fetch(SBU+'/storage/v1/object/golf-clips/c/'+id+'.jpg',{method:'POST',headers:{apikey:KEY,Authorization:'Bearer '+KEY,'Content-Type':'image/jpeg','x-upsert':'false'},body:foto})).ok}catch(e){}
 return enl('v',id,{...mt,f:f?1:''})}""")
R("lnU=await clipUp(file,o.mt);","lnU=await clipUp(file,o.mt,o.foto);")
R("await o.frame(k,()=>{ren.render(scene,cam);x.drawImage(cv,C.sx,C.sy,sw,sh,0,0,OW,OH)},x,OW,OH,C);","await o.frame(k,()=>{ren.render(scene,cam);x.drawImage(cv,C.sx,C.sy,sw,sh,0,0,OW,OH)},x,OW,OH,C);if(k===(o.posa?N-1:N*.4|0)){if(o.posa)o.posa();o.foto=await fotoV(cw,chh)}")
R("mt:{k:many?'h':'g',h:cur.m.hole","posa:()=>{const c=CL[CL.length-1];tvShot(c,1);tvDraw(c,Math.min(c.T,c.th+.42));const q=V(.15,0,4.6);q.y=Math.max(0,c.gy(q))+1.75;cam.position.copy(q);cam.up.copy(up);cam.lookAt(V(-.62,.95,-1));cam.fov=44},mt:{k:many?'h':'g',h:cur.m.hole")
open(f,'w',encoding='utf-8').write(s);print('ok 154',len(s))
