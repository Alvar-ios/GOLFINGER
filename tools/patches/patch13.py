import base64
s=open('v08.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
b64=lambda f:base64.b64encode(open(f,'rb').read()).decode()
# ================= banda sonora
i=s.index('<script type="application/json" id="campoA">')
s=s[:i]+f'<script type="text/plain" id="mTiger">{b64("mus/tiger_b.mp3")}</script>\n<script type="text/plain" id="mNokie">{b64("mus/nokie_b.mp3")}</script>\n'+s[i:]
r("const cfg={hud:0,","const cfg={mus:1,nom:'',last:null,hud:0,")
r("function audio(){if(!cfg.snd)return;try{if(!AC){","function audio(){if(!cfg.snd&&!cfg.mus)return;try{if(!AC){")
r("if(AC.state!=='running')AC.resume()}catch(e){}}\n","if(AC.state!=='running')AC.resume();music()}catch(e){}}\n")
r("const on=()=>AC&&cfg.snd&&AC.state==='running';","""const on=()=>AC&&cfg.snd&&AC.state==='running';
/* Banda sonora: dos temas en bucle que se van turnando cada dos vueltas. Más presente en el menú y por debajo al jugar */
const SONG=[{id:'mTiger',t:'Tiger on the Woods (crashed)',L:1924363/44100},{id:'mNokie',t:'Nokie Golf Song',L:1899692/44100}];
let mG=null,mN=0,mS_=null,mEnd=0,mBusy=0,mLv=-1;
const songUI=()=>document.querySelectorAll('.song').forEach(q=>{q.textContent='♪ '+SONG[mN].t;q.hidden=!cfg.mus&&q.id==='mNow'});
async function music(skip){songUI();if(!AC||mBusy)return;if(!cfg.mus){if(mS_){const o=mS_;mS_=null;o.g.gain.setTargetAtTime(0,AC.currentTime,.12);o.s.stop(AC.currentTime+.8)}return}if(mS_&&!skip)return;
 mBusy=1;try{const q=SONG[mN];if(!q.b){const t=atob($(q.id).textContent),u=new Uint8Array(t.length);for(let i=0;i<t.length;i++)u[i]=t.charCodeAt(i);q.b=await new Promise((y,n)=>AC.decodeAudioData(u.buffer,y,n))}
  if(!cfg.mus)return;if(!mG){mG=AC.createGain();mG.gain.value=.0001;mG.connect(AC.destination);mLv=-1}
  const n=AC.currentTime,o=mS_,c=AC.createBufferSource(),g=AC.createGain();c.buffer=q.b;c.loop=true;c.loopStart=.08;c.loopEnd=.08+q.L;g.gain.setValueAtTime(.0001,n);g.gain.linearRampToValueAtTime(1,n+(o?1.6:.9));c.connect(g).connect(mG);c.start(n,.08+(o?0:.07));
  if(o){o.g.gain.cancelScheduledValues(n);o.g.gain.setTargetAtTime(0,n,.45);o.s.stop(n+2.5)}mS_={s:c,g};mEnd=n+q.L*2}catch(e){}finally{mBusy=0}}
const nextSong=()=>{mN=(mN+1)%SONG.length;songUI();music(1)};
function musTick(){if(!mS_||!mG||AC.state!=='running')return;const v=S.ph==='menu'||S.ph==='intro'||S.ph==='end'?.50:.24;if(v!==mLv){mLv=v;mG.gain.setTargetAtTime(v,AC.currentTime,.5)}if(AC.currentTime>mEnd&&!mBusy)nextSong()}
document.addEventListener('visibilitychange',()=>{if(!AC)return;document.hidden?AC.suspend():AC.resume()});""")
r("clock+=dt;bU.time.value=clock;","clock+=dt;bU.time.value=clock;musTick();")
r("addEventListener('resize',size);","addEventListener('resize',size);addEventListener('pointerdown',()=>audio(),{passive:true,capture:true});document.querySelectorAll('.song').forEach(q=>q.onclick=()=>{audio();nextSong()});songUI();")
r("if(k==='snd')audio()","if(k==='snd'||k==='mus')audio();if(k==='mus'&&AC)music()")
r("<div><span>Guía del suelo</span>","""<div><span>Música</span><div class="seg" data-k="mus"><button type="button" value="1">Sí</button><button type="button" value="0">No</button></div></div>
    <div><span>Canción</span><button type="button" class="song" id="mSet"></button></div>
    <div><span>Guía del suelo</span>""")
r("<div><span>Sonido</span>","<div><span>Efectos</span>")
r("<div><span>Efectos del impacto</span>","<div><span>Impacto</span>")
r("#two{display:grid;","#mSet{display:block;width:100%;height:48px;border:3px solid var(--ink);border-radius:14px;background:#fff;font-size:13px;line-height:1.1;padding:0 8px}\n#mNow{position:absolute;left:50%;top:max(10px,env(safe-area-inset-top));transform:translateX(-50%);border:0;background:none;font-size:14px;white-space:nowrap;padding:6px 12px;min-height:34px;opacity:.85}\n#two{display:grid;")
r('<div id="menu">\n','<div id="menu">\n  <button type="button" class="song" id="mNow" aria-label="Cambiar de canción"></button>\n')
r("padding:max(5vh,20px) 18px 22px;z-index:3}","padding:max(6vh,44px) 18px 22px;z-index:3}")
r("CC BY 4.0 scne.es</p>","CC BY 4.0 scne.es. Música: Tiger on the Woods (crashed) y Nokie Golf Song.</p>")
# ================= datos de la vuelta
r("const RND={all:0,sc:[]};","const RND={all:0,sc:[],st:[]};")
s=s.replace("RND.sc=[];","RND.sc=[];RND.st=[];")
r("if(RND.all){RND.sc[HL.indexOf(HN)]=n;","if(RND.all){RND.sc[HL.indexOf(HN)]=n;RND.st[HL.indexOf(HN)]=holeStats();")
r("function endHole(){","""/* resumen del hoyo para la tarjeta: putts, green en regulación, drive y putt más largo metido */
function holeStats(){let k=0,g=0;const h=RD.h;h.forEach(q=>{k++;if(!g&&/^(Green|Dentro)/.test(q.to||''))g=k;if(/\\+1$/.test(q.to||''))k++});return{p:h.filter(q=>q.c==='Putter').length,g:g>0&&g<=HO.par-2?1:0,d:Math.max(0,...h.filter(q=>q.c==='Driver').map(q=>q.d||0)),u:h.length&&h[h.length-1].c==='Putter'?h[h.length-1].d||0:0}}
function endHole(){""")
r("{const rk='r9'+cfg.tee,o=cfg[rk];if(!o||g<o)cfg[rk]=g;","{const rk='r9'+cfg.tee,o=cfg[rk];if(!o||g<o)cfg[rk]=g;cfg.last={sc:[...RND.sc],st:[...RND.st],tee:cfg.tee,d:new Date().toISOString(),rec:!!o&&g<o};setTimeout(()=>{if(S.ph==='end'&&RND.all&&RND.sc.length===HL.length)openCard(0)},calm?300:1300);body.add('rd');")
r("const NAMES={","""/* ---------- Tarjeta de la vuelta ---------- */
const KW=1080,KH=1350;let kBlob=null,DL=null,kView=0;try{window.claude&&claude.use&&claude.use('downloads').then(d=>DL=d).catch(()=>{})}catch(e){}
function paintCard(R){const c=document.createElement('canvas');c.width=KW;c.height=KH;const x=c.getContext('2d'),ink='#16324a',pap='#fffdf6',hot='#ff5a3c',sunc='#ffc93c',F=(n,w)=>x.font=n+'px '+(w||'"Lilita One"')+',Nunito,sans-serif';
 const tot=R.sc.reduce((a,b)=>a+b,0),par=R.sc.map((_,i)=>HOLES[HL[i]].par),df=tot-par.reduce((a,b)=>a+b,0),st=R.st||[];
 const txt=(t,X,Y,fill,sw,al='center')=>{x.textAlign=al;x.lineJoin='round';if(sw){x.lineWidth=sw;x.strokeStyle=ink;x.strokeText(t,X,Y)}x.fillStyle=fill;x.fillText(t,X,Y)},box=(X,Y,w,h,q,f,lw=8)=>{x.beginPath();x.roundRect(X,Y,w,h,q);if(f){x.fillStyle=f;x.fill()}if(lw){x.lineWidth=lw;x.strokeStyle=ink;x.stroke()}},circ=(X,Y,q)=>{x.beginPath();x.arc(X,Y,q,0,6.284)};
 /* cielo, rayos y lomas */
 let g=x.createLinearGradient(0,0,0,900);g.addColorStop(0,'#1fa9ea');g.addColorStop(1,'#bdeefb');x.fillStyle=g;x.fillRect(0,0,KW,KH);
 x.save();x.translate(KW/2,505);for(let i=0;i<20;i++){x.rotate(Math.PI/10);x.beginPath();x.moveTo(0,0);x.lineTo(-95,-1250);x.lineTo(95,-1250);x.fillStyle=i%2?'#ffffff30':'#ffffff00';x.fill()}x.restore();
 g=x.createRadialGradient(KW/2,505,40,KW/2,505,430);g.addColorStop(0,'#fff6c8');g.addColorStop(.55,'#ffe58a90');g.addColorStop(1,'#ffe58a00');x.fillStyle=g;x.fillRect(0,0,KW,1000);
 const hill=(f,pts)=>{x.beginPath();x.moveTo(0,KH);x.lineTo(0,pts[0]);x.bezierCurveTo(KW*.3,pts[1],KW*.62,pts[2],KW,pts[3]);x.lineTo(KW,KH);x.fillStyle=f;x.fill()};hill('#8ad79a',[700,560,800,620]);hill('#5fc04a',[800,720,650,790]);hill('#4ca63e',[900,820,900,860]);
 x.save();x.beginPath();x.moveTo(0,KH);x.lineTo(0,800);x.bezierCurveTo(KW*.3,720,KW*.62,650,KW,790);x.lineTo(KW,KH);x.clip();x.fillStyle='#ffffff1c';for(let i=-2;i<16;i++){x.beginPath();x.moveTo(i*150,600);x.lineTo(i*150+75,600);x.lineTo(i*150-260,KH);x.lineTo(i*150-335,KH);x.fill()}x.restore();
 /* bandera y bola con su estela */
 x.lineWidth=20;x.lineCap='round';x.strokeStyle=ink;x.beginPath();x.moveTo(925,742);x.lineTo(925,452);x.stroke();x.lineWidth=9;x.strokeStyle=pap;x.stroke();x.beginPath();x.moveTo(930,456);x.lineTo(1046,500);x.lineTo(930,548);x.closePath();x.fillStyle=hot;x.fill();x.lineWidth=8;x.lineJoin='round';x.strokeStyle=ink;x.stroke();x.beginPath();x.ellipse(925,746,40,11,0,0,6.284);x.fillStyle=ink;x.fill();
 x.setLineDash([3,32]);x.lineWidth=13;x.strokeStyle=pap;x.beginPath();x.moveTo(60,742);x.quadraticCurveTo(70,470,168,392);x.stroke();x.setLineDash([]);circ(184,376,33);x.fillStyle='#fff';x.fill();x.lineWidth=9;x.strokeStyle=ink;x.stroke();x.fillStyle='#c9dbe5';for(const[a,b]of[[-12,-10],[4,-15],[16,-4],[-15,6],[0,2],[11,11],[-4,17]]){circ(184+a,376+b,3.6);x.fill()}
 /* rótulo */
 x.save();x.translate(KW/2,128);x.rotate(-.045);F(142);x.lineJoin='round';x.lineWidth=40;x.strokeStyle=ink;x.textAlign='center';x.strokeText('Golfinger',0,12);x.lineWidth=30;x.strokeText('Golfinger',0,0);x.fillStyle=pap;x.fillText('Golfinger',0,0);x.restore();
 const pillT=(t,Y,f,col)=>{F(34,'900 34px Nunito');x.font='900 34px Nunito,sans-serif';const w=x.measureText(t).width+52;box(KW/2-w/2,Y-40,w,60,30,f,0);txt(t,KW/2,Y+2,col,0)};pillT('Segundos nueve del Centro Nacional, desde '+R.tee,226,ink,pap);
 /* frase, golpes y diferencia con el par */
 const say=df<=-5?'¡Estás que te sales!':df<0?'¡Bajo par!':df===0?'Al par, de libro':df<=4?'Vuelta muy digna':df<=9?'Se ha peleado':'La próxima cae';F(80);txt(say,KW/2,330,sunc,24);
 F(400);x.save();x.translate(0,14);txt(String(tot),KW/2,676,ink,48);x.restore();txt(String(tot),KW/2,662,pap,42);
 {const X=806,Y=474,n=18;x.save();x.translate(X,Y);x.rotate(.14);x.beginPath();for(let i=0;i<n*2;i++){const a=i/n*Math.PI,q=i%2?84:102;x[i?'lineTo':'moveTo'](Math.cos(a)*q,Math.sin(a)*q)}x.closePath();x.fillStyle=df<0?hot:df===0?'#3fa7e0':'#7a94a8';x.fill();x.lineWidth=10;x.lineJoin='round';x.strokeStyle=ink;x.stroke();F(df===0?58:78);txt(df===0?'PAR':(df>0?'+':'−')+Math.abs(df),0,df===0?20:27,pap,14);x.restore()}
 if(R.rec){x.save();x.translate(KW/2,738);x.rotate(-.03);box(-205,-40,410,72,20,sunc,8);F(46);txt('Récord personal',0,13,ink,0);x.restore()}
 /* hoyos: círculo, bajo par; cuadrado, sobre par */
 const X0=40,Y0=806,W0=KW-80,cw=W0/9;box(X0,Y0+8,W0,262,34,ink,8);box(X0,Y0,W0,262,34,pap,8);x.save();x.beginPath();x.roundRect(X0+4,Y0+4,W0-8,254,30);x.clip();x.fillStyle=ink;x.fillRect(X0,Y0,W0,68);x.restore();
 R.sc.forEach((v,i)=>{const X=X0+cw*(i+.5),k=v-par[i];F(42);txt(String(HL[i]),X,Y0+50,pap,0);x.font='800 27px Nunito,sans-serif';txt('Par '+par[i],X,Y0+104,'#5d7587',0);const Y=Y0+184,q=43;if(k<0){circ(X,Y,q);x.fillStyle=k<=-2?sunc:'#ffd9cf';x.fill();x.lineWidth=7;x.strokeStyle=hot;x.stroke();if(k<=-2){circ(X,Y,q-11);x.lineWidth=5;x.stroke()}}else if(k>0){box(X-q+3,Y-q+3,q*2-6,q*2-6,12,k>=2?'#c9d6df':'#e6edf1',0);x.lineWidth=6;x.strokeStyle='#7a94a8';x.stroke();if(k>=2){x.beginPath();x.roundRect(X-q+13,Y-q+13,q*2-26,q*2-26,6);x.lineWidth=4;x.stroke()}}F(60);txt(String(v),X,Y+21,ink,0)});
 /* tres datos */
 const dr=Math.max(0,...st.map(a=>a?.d||0)),gi=st.reduce((a,b)=>a+(b?.g||0),0),pu=st.reduce((a,b)=>a+(b?.p||0),0),T3=[[Math.round(D(dr))+' '+U(),'Drive más largo'],[gi+' de '+R.sc.length,'Greens'],[String(pu),'Putts']];
 T3.forEach((a,i)=>{const w=(W0-40)/3,X=X0+i*(w+20);box(X,1102,w,132,28,['#ffffffee','#ffffffee','#ffffffee'][i],7);F(58);txt(a[0],X+w/2,1166,hot,0);x.font='900 29px Nunito,sans-serif';txt(a[1],X+w/2,1210,ink,0)});
 F(52);const nm=(cfg.nom||'').trim();if(nm){x.font='52px "Lilita One",sans-serif';let z=52;while(x.measureText(nm).width>560&&z>26){z-=2;x.font=z+'px "Lilita One",sans-serif'}txt(nm,44,1307,pap,15,'left')}
 x.font='900 34px Nunito,sans-serif';const dt=new Date(R.d);txt(`${dt.getDate()}/${dt.getMonth()+1}/${dt.getFullYear()}`,KW-44,1303,pap,11,'right');if(!nm){F(52);txt('¿Me ganas?',44,1307,pap,15,'left')}
 return c}
const kTot=R=>{const t=R.sc.reduce((a,b)=>a+b,0),d=t-R.sc.reduce((a,_,i)=>a+HOLES[HL[i]].par,0);return[t,d]};
function drawCard(){const R=cfg.last;if(!R)return;const c=paintCard(R),[t,d]=kTot(R);$('tjI').src=c.toDataURL('image/png');$('tjI').alt=`Tarjeta: ${t} golpes, ${d?toPar(d):'al par'}`;kBlob=null;c.toBlob(q=>kBlob=q,'image/png')}
function openCard(v){if(!cfg.last)return;kView=v;$('tjM').textContent=v?'Cerrar':'Menú';$('tjA').hidden=!!v;$('tjN').value=cfg.nom||'';$('tjT').textContent='';drawCard();body.add('rd','tj');if(!v){$('toast').classList.remove('on');[523,659,784,1047,1319].forEach((f,i)=>tone(f,f,.5,.07,'triangle',.09*i));if(!calm)confetti()}}
const closeCard=()=>body.remove('rd','tj');
/* compartir: hoja del móvil si la hay; si no, guardar la imagen desde Claude o desde el navegador */
async function shareCard(){const R=cfg.last,[t,d]=kTot(R),q=kBlob||await new Promise(y=>paintCard(R).toBlob(y,'image/png')),fn=`golfinger-${t}-golpes.png`,m=`${t} golpes (${d?toPar(d):'par'}) en los segundos nueve del Centro Nacional, en Golfinger. ¿Me ganas?`,say=x=>$('tjT').textContent=x;say('');
 try{const f=new File([q],fn,{type:'image/png'});if(navigator.canShare&&navigator.canShare({files:[f]})){await navigator.share({files:[f],text:m});return}}catch(e){if(e&&e.name==='AbortError')return}
 if(DL){try{await DL.save({filename:fn,data:q});say('Imagen lista. Ya puedes mandarla a quien quieras.');return}catch(e){if(e&&e.code==='declined')return}}
 else if(!window.claude){const a=document.createElement('a');a.href=URL.createObjectURL(q);a.download=fn;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),4000);say('Imagen guardada. Ya puedes mandarla a quien quieras.');return}
 say('Mantén pulsada la tarjeta para guardarla o compartirla.')}
function confetti(){const c=$('tjC'),x=c.getContext('2d'),w=c.width=innerWidth,h=c.height=innerHeight,P_=Array.from({length:110},(_,i)=>({x:w/2+(Math.random()-.5)*w*.5,y:h*.42,a:(Math.random()-.5)*w*1.5,b:-h*(.5+Math.random()*.9),r:Math.random()*6,s:6+Math.random()*8,c:['#ff5a3c','#ffc93c','#fffdf6','#3f8fe0','#8fe06a'][i%5]}));let t0=0;const go=t=>{t0=t0||t;const k=(t-t0)/1000;x.clearRect(0,0,w,h);if(k>3.2||!body.contains('tj'))return;for(const p of P_){const X=p.x+p.a*k*(1-k*.13),Y=p.y+p.b*k+h*.75*k*k;x.save();x.translate(X,Y);x.rotate(p.r+k*7);x.scale(1,Math.cos(p.r+k*9));x.fillStyle=p.c;x.globalAlpha=Math.min(1,(3.2-k)*1.6);x.fillRect(-p.s/2,-p.s/3,p.s,p.s*.66);x.restore()}requestAnimationFrame(go)};requestAnimationFrame(go)}
$('tjS').onclick=()=>{audio();shareCard()};$('tjA').onclick=()=>{tock();closeCard();again()};$('tjM').onclick=()=>{tock();if(kView){closeCard();return}wipe(()=>{closeCard();menu();page(3)})};
{let t=0;$('tjN').oninput=e=>{cfg.nom=e.target.value.slice(0,22);save();clearTimeout(t);t=setTimeout(drawCard,260)};$('tjN').onkeydown=e=>{e.stopPropagation();if(e.key==='Enter')e.target.blur()}}
$('bLast').onclick=()=>{tock();openCard(1)};
const NAMES={""")
r("const bests=()=>{","const bests=()=>{$('bLast').hidden=!cfg.last;")
r('<button id="bBack3" class="pill">Volver</button>','<div id="b3"><button id="bBack3" class="pill">Volver</button><button id="bLast" class="pill" hidden>Última tarjeta</button></div>')
r("$('bBack3').onclick=()=>{tock();page(1)}","$('bBack3').onclick=()=>{tock();page(1)}")
r('<div id="wipe"></div>','''<div id="tj" role="dialog" aria-label="Tarjeta de la vuelta"><canvas id="tjC" aria-hidden="true"></canvas><img id="tjI" alt="Tarjeta de la vuelta" draggable="false"><div id="tjP"><input id="tjN" class="pill" type="text" maxlength="22" placeholder="Pon tu nombre en la tarjeta" autocomplete="nickname" enterkeyhint="done" aria-label="Tu nombre en la tarjeta"><button id="tjS" class="pill big"><svg width="26" height="28" viewBox="0 0 26 28" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 17V3M7 8l6-6 6 6M4 15v10h18V15"/></svg>Compartir</button><div><button id="tjM" class="pill">Menú</button><button id="tjA" class="pill">Otra vuelta</button></div><p id="tjT" role="status"></p></div></div>
<div id="wipe"></div>''')
r("#wipe{position:fixed;","""#b3{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:10px}.nav #b3 button{min-height:48px;justify-content:center;font-size:17px}.nav #b3 [hidden]{display:none}
body.rd #end{display:none!important}
#tj{position:fixed;inset:0;z-index:4;display:none;justify-items:center;align-content:center;gap:14px;padding:14px;background:#16324ae6;overflow:auto}
body.tj #tj{display:grid}
#tjC{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:1}
#tjI{display:block;width:auto;height:auto;max-width:min(100%,520px);max-height:calc(100dvh - 252px);aspect-ratio:4/5;border:4px solid var(--ink);border-radius:26px;box-shadow:0 8px 0 var(--ink);-webkit-touch-callout:default;-webkit-user-select:auto;user-select:auto;pointer-events:auto;animation:tjin .55s cubic-bezier(.2,1.5,.4,1) both}
@keyframes tjin{0%{opacity:0;transform:translateY(60px) rotate(-7deg) scale(.7)}100%{opacity:1;transform:none}}
#tjP{width:min(400px,100%);display:grid;gap:10px;z-index:2}
#tjP>div{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:10px}
#tjP button{height:48px;font-size:16px}#tjP button[hidden]{display:none}
#tjP #tjS{height:60px;background:var(--hot);color:#fff;font-size:27px;display:flex;align-items:center;justify-content:center;gap:12px}
#tjN{height:46px;padding:0 16px;text-align:center;font-size:16px;-webkit-user-select:text;user-select:text}
#tjT{margin:0;min-height:20px;text-align:center;color:#fff;font-size:15px}
@media(max-height:520px){#tj{grid-template-columns:auto min(330px,44%);align-items:center;justify-content:center;gap:22px}#tjI{max-height:calc(100dvh - 36px)}}
#wipe{position:fixed;""")
r("window.lab={","window.lab={openCard,paintCard,closeCard,shareCard,nextSong,get song(){return{n:mN,on:!!mS_,state:AC&&AC.state,lv:mLv,dec:SONG.map(q=>q.b&&q.b.duration)}},get AC(){return AC},")
open('index.html','w').write(s);print(len(s))
