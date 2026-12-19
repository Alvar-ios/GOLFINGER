s=open('v38.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90])
    s=s.replace(a,b)

# ---------- audio de elBokeron, incrustado ----------
b64=open('bk/bokeron.b64').read().strip()
rep('<script type="text/plain" id="golpesD">','<script type="text/plain" id="bokD">'+b64+'</script>\n<script type="text/plain" id="golpesD">')

# ---------- HTML y CSS ----------
rep('<div id="tm" role="dialog"','<div id="bkF"></div><div id="bkn" role="alert"><div class="pill"><b class="big">¡elBokeron te ha expulsado del Range!</b><small>Toca para seguir</small></div></div>\n<div id="tm" role="dialog"')
rep('#tm{position:fixed;inset:0;z-index:80;','''#bkn{position:fixed;inset:0;z-index:90;display:none;place-items:center;background:rgba(10,22,32,.55);padding:20px}
#bkn.on{display:grid;animation:tmIn .25s ease-out}
#bkn .pill{max-width:min(92vw,380px);padding:22px 22px 18px;text-align:center}
#bkn b{display:block;font-size:30px;line-height:1.1}
#bkn small{display:block;margin-top:10px;font-size:16px;color:var(--ink)}
#bkF{position:fixed;inset:0;z-index:85;pointer-events:none;opacity:0;background:radial-gradient(circle at 50% 45%,#fff 0,#ffe08a 30%,#ff7a3c 65%,rgba(255,90,60,0) 100%)}
#bkF.on{animation:bkF 1.1s ease-out}
@keyframes bkF{0%{opacity:.95}100%{opacity:0}}
#tm{position:fixed;inset:0;z-index:80;''')
rep('  <div id="two">','  <div><span>Cámara en el vuelo</span><div class="seg" data-k="fix"><button type="button" value="0">Sigue la bola</button><button type="button" value="1">Fija en ti</button></div></div>\n  <div id="two">')

# ---------- ajustes ----------
rep("club:0,shots:0,tee:'amarillas',wind:1,","club:0,shots:0,fix:0,tee:'amarillas',wind:1,")

# ---------- 1. chuletas: se pisan sin problema ----------
a=s.index('/* la bola siguiente va justo detrás de la última chuleta')
b=s.index(' if(RG.balls<=0&&!RG.fill){RG.fill=1e-4;rattle()}}',a)+len(' if(RG.balls<=0&&!RG.fill){RG.fill=1e-4;rattle()}}')
s=s[:a]+'/* la bola vuelve al mismo sitio: las chuletas se pisan unas a otras */\nfunction rgNext(){RG.dv=null;if(RG.balls<=0&&!RG.fill){RG.fill=1e-4;rattle()}}'+s[b:]
rep("if(zone==='range'){RG.dv=z0;if(RG.n>0)l=Math.max(.1,RG.gap+z0)}at('divot'","at('divot'")

# ---------- 3. el bosque del fondo ----------
rep('{const N=440,tr=new T.InstancedMesh(','const FOR=230; /* donde empieza el bosque: a partir de aquí, la bola que llegue a los árboles te expulsa */\n{const N=900,tr=new T.InstancedMesh(')
rep(' for(let j=0;j<90;j++)put((rnd()-.5)*380,-(350+Math.pow(rnd(),1.6)*60),1.5+rnd()*1.3);',''' /* el bosque del fondo: manchas de arbolado denso y claros, más ralo al borde y más alto cuanto más adentro */
 {const fd=(x,z)=>.5+.25*Math.sin(x*.047*1.7+Math.sin(z*.06*1.3)*2)+.25*Math.sin(z*.06*2.1-x*.047*.8+1.3);
  for(let j=0,t=0;j<5200&&t<540;j++){const x=(rnd()-.5)*560,d=rnd()*240,z=-(FOR-6+d),p=fd(x,z)*(.22+.78*Math.min(1,d/46))*1.2;if(rnd()<p*p&&!(-z<238&&Math.abs(x+2)<22)){put(x,z,(1.3+rnd()*1.25)*(1+Math.min(.55,d/190)));t++}}}''')

rep('const TG=[[50,-3,9],[90,4,11],[130,-5,13],[175,3,15],[225,-2,17]];','const TG=[[50,-3,9],[90,4,11],[130,-5,13],[175,3,15],[212,-2,15]];')
# ---------- 2. scope del range y cenital ----------
rep("mapAim=e=>{ray.setFromCamera(new T.Vector2(e.clientX/W*2-1,1-e.clientY/H*2),cam);const o=ray.ray,t=(-o.origin.y)/o.direction.y,q=o.at(t,V(0,0,0));if(Math.hypot(q.x,q.z)>3)turn(Math.atan2(q.x,-q.z))};",
"""mapAim=e=>{ray.setFromCamera(new T.Vector2(e.clientX/W*2-1,1-e.clientY/H*2),cam);const o=ray.ray,t=(-o.origin.y)/o.direction.y,q=o.at(t,V(0,0,0));
 if(zone==='range'){ /* el mapa no gira: el punto tocado es un punto del campo y la mira se acerca a él poco a poco */
  if(!(t>0))return;const w=q.applyMatrix4(world.matrix.clone().invert()),dx=w.x-P.x,df=-w.z-P.f;if(Math.hypot(dx,df)>8)S.mT=clamp(Math.atan2(dx,df),-AIML,AIML);return}
 if(Math.hypot(q.x,q.z)>3)turn(Math.atan2(q.x,-q.z))};""")
rep("const turn=d=>{P.a+=d;pose()},SENS=","const AIML=.49,turn=d=>{P.a+=d;if(zone==='range')P.a=clamp(P.a,-AIML,AIML);pose()},SENS=")
rep("S.map=on?1:0;body.toggle('map',on);","S.map=on?1:0;S.mT=null;body.toggle('map',on);")
rep("function toAddr(){S.map=0;","function toAddr(){S.map=0;S.mT=null;")
rep("const rg=zone==='range',e=ease(kMap),c=rg?V(0,0,-118):V(cupL.x/2,0,cupL.z/2),dr=rg?V(0,0,-1):V(cupL.x,0,cupL.z).normalize(),pt=W<H,D=rg?262:pinD()+26,",
    "const rg=zone==='range',e=ease(kMap),c=rg?V(0,0,-126).applyMatrix4(world.matrix).setY(0):V(cupL.x/2,0,cupL.z/2),dr=rg?V(0,0,-1).applyQuaternion(world.quaternion):V(cupL.x,0,cupL.z).normalize(),pt=W<H,D=rg?290:pinD()+26,")

# ---------- 3. expulsión de elBokeron ----------
rep("const RG={n:0,","""let EX=null,BK=null,BKP=0,bkT=0;
const RG={n:0,""")
rep("/* qué hay bajo la bola en el range: greens, sus búnkeres y calle */","""/* El bosque del fondo: si la bola llega a los árboles suena el audio, y al acabar explota y te echa al menú */
async function bkLoad(){if(BK||!AC||BKP)return;BKP=1;try{const t=atob($('bokD').textContent.trim()),u=new Uint8Array(t.length);for(let i=0;i<t.length;i++)u[i]=t.charCodeAt(i);BK=await AC.decodeAudioData(u.buffer)}catch(e){BKP=0}}
function bkCheck(){if(EX||!b||zone!=='range'||b.mode==='hole')return;const c=Math.cos(P.a),q=Math.sin(P.a),f=b.p[0],e=b.p[2],X=P.x+e*c+f*q,F=P.f+f*c-e*q;if(F>FOR&&Math.abs(X)<250&&b.p[1]<9)bkHit()}
function bkHit(){if(EX)return;EX={t:0,dur:2.4,src:null,end:0,boom:0,bt:0,out:0};
 try{if(on()&&BK){const s=AC.createBufferSource();s.buffer=BK;s.connect(AC.destination);s.start();EX.src=s;EX.dur=BK.duration;s.onended=()=>{if(EX&&EX.src===s)EX.end=1}}}catch(x){}
 try{if(mG&&AC)mG.gain.setTargetAtTime(0,AC.currentTime,.05)}catch(x){}$('toast').classList.remove('on')}
function bkBoom(){EX.boom=1;EX.bt=0;const Q=ball.position.clone(),d=Math.max(4,cam.position.distanceTo(Q));
 burst(Q,40,['#ffc93c','#ff7a3c','#fffdf6','#ff5a3c'],d*.05+3,d*.05+3,Math.max(.18,d*.012),V(0,0,0));burst(Q,34,['#4a4a52','#2c2c33','#8a8a94'],d*.035+2,d*.06+2,Math.max(.25,d*.016),V(0,0,0));
 tone(90,26,1.1,.5);tone(200,45,.6,.28,'sawtooth');puff('lowpass',1500,1.0,.55);puff('highpass',3200,.45,.2);shake=1.8;const f=$('bkF');f.classList.remove('on');void f.offsetWidth;f.classList.add('on');try{navigator.vibrate&&navigator.vibrate([0,90,20,60])}catch(x){}}
function bkStop(){if(!EX)return;const s=EX.src;EX=null;if(s){try{s.onended=null;s.stop()}catch(x){}}mLv=-1}
function bkTick(dt){if(!EX)return;EX.t+=dt;if(S.ph==='menu'){bkStop();return}
 if(!EX.boom){if(EX.t>=EX.dur+.1||EX.end&&EX.t>.5)bkBoom();return}
 EX.bt+=dt;if(EX.bt>1.15&&!EX.out){EX.out=1;const go=()=>{b=null;bkStop();menu();page(2);const e=$('bkn');e.classList.add('on');clearTimeout(bkT);bkT=setTimeout(()=>e.classList.remove('on'),6500)};wiping?go():wipe(go)}}
/* qué hay bajo la bola en el range: greens, sus búnkeres y calle */""")
rep("function setZone(z){clearMarks();","function setZone(z){bkStop();clearMarks();")
rep("if(z==='range'){rgReset();tmDraw()}","if(z==='range'){rgReset();tmDraw();bkLoad()}")
rep("$('bkn')" if False else "$('tm').onpointerdown=$('tm').onclick=","$('bkn').onclick=()=>$('bkn').classList.remove('on');$('tm').onpointerdown=$('tm').onclick=")
rep("if(zone==='range'){rgTick(dt);tgtTick()}","if(zone==='range'){rgTick(dt);tgtTick();bkTick(dt);if(S.mT!=null&&S.map&&S.ph==='aim'){const d=S.mT-P.a;if(Math.abs(d)<.0006)S.mT=null;else turn(d*damp(4.5,dt))}}")
rep("if(b&&!I&&!Golf.over(b)){const p0=zone==='range'","if(b&&!I&&!Golf.over(b)&&!EX){const p0=zone==='range'")
rep("if(p0)tgtCheck(p0,V(b.p[2],b.p[1]+BR,-b.p[0]));","if(p0)tgtCheck(p0,V(b.p[2],b.p[1]+BR,-b.p[0]));if(zone==='range')bkCheck();")
rep("ball.visible=!(b&&b.mode==='water')&&","ball.visible=!(b&&b.mode==='water')&&!(EX&&EX.boom)&&")
rep("if(zone==='range'&&!S.map&&(S.ph==='addr'||S.ph==='aim')&&tmAt(e.clientX,e.clientY)){tmOpen();return}","if(EX)return;if(zone==='range'&&!S.map&&(S.ph==='addr'||S.ph==='aim')&&tmAt(e.clientX,e.clientY)){tmOpen();return}")
rep("if(still()||S.ph==='rp'||$('bx').classList.contains('on'))return;const k=e.key.toLowerCase()","if(still()||EX||S.ph==='rp'||$('bx').classList.contains('on'))return;const k=e.key.toLowerCase()")

# ---------- 4. cámara fija en el jugador ----------
rep("else if(!I)fP.ok=0;\n","else if(!I)fP.ok=0;\n const fxC=!!cfg.fix&&!!b&&!I&&!putt()&&!res.whiff;if(fxC){const kd=club().kind;fP.set(0,1.62,.35);fL.set(0,1.62+Math.tan(kd==='wood'?.13:kd==='wedge'?.27:.19)*140,-140);fP.ok=1}\n")
rep("cam.fov=lerp(lerp(fovA,fovF,ka),fovF,k)+punch;","cam.fov=lerp(lerp(fovA,fovF,ka),fovF,k)+punch+(fxC?10*k:0);")
rep("multiplyScalar(.0034*l*(.25+.75*j/n))","multiplyScalar((cfg.fix&&!putt()?.0056:.0034)*l*(.25+.75*j/n))")

# ---------- pruebas ----------
rep("window.lab={get RG(){return RG},","window.lab={get EX(){return EX},bkCheck,bkHit,bkTick,FOR,get BK(){return BK},bkLoad,get S2(){return S},get cfg2(){return cfg},mapAim,get RG(){return RG},")
open('index.html','w',encoding='utf-8').write(s)
print('ok',len(s))
