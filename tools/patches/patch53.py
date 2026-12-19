s=open('v39.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90])
    s=s.replace(a,b)

# ================= 1. bosque: denso desde el primer árbol =================
rep("const FOR=230; /* donde empieza el bosque: a partir de aquí, la bola que llegue a los árboles te expulsa */\n{const N=900,","const FOR=230; /* donde empieza el bosque: a partir de aquí, la bola que llegue a los árboles te expulsa */\n{const N=1500,")
a=s.index(" /* el bosque del fondo: manchas")
b=s.index(" tr.count=i;cn.count=i*3;trees.add(tr,cn)}",a)
s=s[:a]+""" /* el bosque del fondo: muro denso desde el borde, con manchas y claros más adentro */
 {const fd=(x,z)=>.5+.25*Math.sin(x*.047*1.7+Math.sin(z*.06*1.3)*2)+.25*Math.sin(z*.06*2.1-x*.047*.8+1.3),no=(x,z)=>-z<238&&Math.abs(x+2)<22;
  for(let j=0,t=0;j<14000&&t<980;j++){const x=(rnd()-.5)*580,d=Math.pow(rnd(),1.75)*240,z=-(FOR-3+d),p=Math.min(1,(.5+.5*fd(x,z))*(d<26?1.5:1));if(rnd()<p&&!no(x,z)){put(x,z,(1.35+rnd()*1.2)*(1+Math.min(.5,d/200)));t++}}
  for(let j=0,t=0;j<3000&&t<150;j++){const x=(rnd()-.5)*560,z=-(FOR-2+rnd()*9);if(!no(x,z)){put(x,z,1.5+rnd()*1.1);t++}}}
"""+s[b:]

# ================= 2. chuletas: en fila, pero casi pegadas =================
rep("const RG={n:0,l:0,sx:0,sf:0,dv:null,gap:.24,step:.3,","const RG={n:0,l:0,sx:0,sf:0,dv:null,gap:.07,step:.24,")
rep("function rgNext(){RG.dv=null;if(RG.balls<=0&&!RG.fill){RG.fill=1e-4;rattle()}}",
"""function rgNext(){if(RG.dv!==null){const a=P.a,hd=cfg.hand;let x,f;RG.n++;if(RG.n>=5){RG.n=0;RG.l++;if(RG.l>=9){RG.l=0;RG.sx=RG.sf=0;for(const m of marks)if(m&&m.c&&/^(divot|scuff)$/.test(m.c[5]))m.visible=false}else{RG.sx-=Math.cos(a)*RG.step*hd;RG.sf+=Math.sin(a)*RG.step*hd}x=RG.sx;f=RG.sf}else{const k=Math.max(.025,RG.gap+RG.dv);x=P.x-Math.sin(a)*k;f=P.f-Math.cos(a)*k}RG.dv=null;RG.tw={x0:P.x,f0:P.f,x1:x,f1:f,t:0,d:RG.n?.32:.75}}if(RG.balls<=0&&!RG.fill){RG.fill=1e-4;rattle()}}""")
rep("at('divot',w,l,z0);puff('bandpass'","if(zone==='range'){RG.dv=z0;if(RG.n>0)l=Math.max(.16,RG.gap+z0+.1)}at('divot',w,l,z0);puff('bandpass'")

# ================= 3. cámara: transición suave + botones =================
# el mapa cenital se deshace despacio al golpear (antes se cortaba en seco)
rep("else if(S.ph==='fly')kMap=kPk=0,kCam=Math.min(1,kCam+dt/(putt()?.65:.62));",
    "else if(S.ph==='fly'){kPk=0;kMap=Math.max(0,kMap-dt/(cfg.fix?1.3:.9));kCam=Math.min(1,kCam+dt/(putt()?.65:cfg.fix?1.0:.62))}")
rep(" if(kMap>0&&I){ /* mapa: desde arriba"," if(kMap>0&&(I||S.ph==='fly')){ /* mapa: desde arriba")
rep("const k=I?clamp(kCam):1-Math.pow(1-clamp(kCam),2.4)*(1+1.4*clamp(kCam));","const k=I?clamp(kCam):fxC?ease(clamp(kCam)):1-Math.pow(1-clamp(kCam),2.4)*(1+1.4*clamp(kCam));")
rep("const kl=1-Math.pow(1-clamp(kCam*2.1),2),ku=clamp(kCam*1.5);","const kl=1-Math.pow(1-clamp(kCam*(fxC?1.15:2.1)),2),ku=clamp(kCam*(fxC?1.05:1.5));")
# botones en el vuelo
rep('<div id="wipe"></div>','<div id="flyB"><button id="fxB" class="pill ic" aria-label="Cambiar de cámara"></button><button id="skB" class="pill ic" aria-label="Saltar el golpe"><svg width="26" height="26" viewBox="0 0 24 24" fill="#16324a" stroke="#16324a" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><path d="M4 5.5l8 6.5-8 6.5zM13 5.5l8 6.5-8 6.5z"/></svg></button></div>\n<div id="wipe"></div>')
rep("body.aim #aimB,body:not([data-z=hole])","#flyB{position:fixed;right:12px;bottom:calc(16px + env(safe-area-inset-bottom));z-index:2;display:none;flex-direction:column;gap:10px}body.fly #flyB{display:flex}body.fly[data-z=putt] #fxB{display:none}#flyB .pill{pointer-events:auto;opacity:.88}body.aim #aimB,body:not([data-z=hole])")
rep("$('mapB').onclick=()=>{audio();","""function fxUI(){const f=!!cfg.fix,e=$('fxB');e.setAttribute('aria-pressed',String(f));e.setAttribute('aria-label',f?'Cámara fija en ti: cambiar a seguir la bola':'Cámara siguiendo la bola: cambiar a fija en ti');e.innerHTML=f?'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#16324a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="7" r="3.4"/><path d="M5 21c0-5 3-8 7-8s7 3 7 8"/></svg>':'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#16324a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3.2"/><path d="M12 2.6v3.4M12 18v3.4M2.6 12H6M18 12h3.4"/><path d="M7 7l-2-2M17 7l2-2" opacity=".0"/></svg>';document.querySelectorAll('.seg[data-k=fix] button').forEach(q=>q.setAttribute('aria-pressed',String(+q.value===+!!cfg.fix)))}
$('fxB').onclick=e=>{e.stopPropagation();tock();cfg.fix=cfg.fix?0:1;save();fxUI()};
$('skB').onclick=e=>{e.stopPropagation();if(EX)return;tock();if(!idle())finish()};fxUI();
$('mapB').onclick=()=>{audio();""")
rep("hint();save()}","hint();save();fxUI()}")


# ================= 4. menú Jugar nuevo =================
rep('''<button id="bJug" class="pill one"><span><b class="big">Jugar</b><small>Centro Nacional y Pedreña</small></span></button>
  </nav>''','''<button id="bJug" class="pill one"><span><b class="big">Jugar</b><small>Centro Nacional y Pedreña</small></span></button>
    <div class="fw"><div class="fire" aria-hidden="true"></div><button id="bImp" class="pill one imp"><span><b class="big">El reto imposible</b><small>Cuenta para la clasificación mundial</small></span></button></div>
  </nav>''')
rep('''<div id="b3"><button id="bBack3" class="pill">Volver</button><button id="bLast" class="pill" hidden>Última tarjeta</button></div>
  </nav>''','''<div id="b3"><button id="bBack3" class="pill">Volver</button></div>
  </nav>
  <nav class="nav" id="m4" hidden>
    <button class="pill crs" data-c="n"><span class="ch"><span id="e4n"></span><b class="big">Centro Nacional</b></span><span class="ci"><img src="campos/nacional.webp" alt="" width="400" height="222" decoding="async"></span></button>
    <button class="pill crs" data-c="p"><span class="ch"><span id="e4p"></span><b class="big">Pedreña</b></span><span class="ci"><img src="campos/pedrena.webp" alt="" width="400" height="222" decoding="async"></span></button>
    <div class="bb"><button id="bBack4" class="pill">Volver</button><button id="bLast" class="pill" hidden>Última tarjeta</button></div>
  </nav>
  <nav class="nav" id="m5" hidden>
    <div class="c5h"><span id="c5e"></span><b class="big" id="c5n"></b></div>
    <div id="c5g"><button class="pill" data-r="18"><b class="big">18</b><span class="big">hoyos</span><small id="s18"></small></button><button class="pill" data-r="9"><b class="big">9</b><span class="big">hoyos</span><small id="s9"></small></button></div>
    <div class="fw"><div class="fire" aria-hidden="true"></div><button id="bImp2" class="pill one imp"><span><b class="big">El reto imposible</b><small>Cuenta para la clasificación mundial</small></span></button></div>
    <button id="bOne" class="pill md"><b class="big">Juega un hoyo</b></button>
    <div class="bb"><button id="bBack5" class="pill">Volver</button></div>
  </nav>
  <nav class="nav" id="m6" hidden>
    <div class="c5h"><span id="c6e"></span><div><b class="big" id="c6n"></b><small id="c6c"></small></div></div>
    <div class="op6" id="o9" hidden><span>Hoyos</span><div class="seg" id="sH"><button type="button" value="a">1 a 9</button><button type="button" value="b">10 a 18</button></div></div>
    <div class="op6"><span>Salidas</span><div class="seg" id="sT"><button type="button" value="rojas"><i style="background:#ff4030"></i>Rojas</button><button type="button" value="amarillas"><i style="background:#ffc93c"></i>Amarillas</button><button type="button" value="blancas"><i style="background:#fff"></i>Blancas</button><button type="button" value="negras"><i style="background:#16324a"></i>Negras</button></div></div>
    <div class="op6"><span>Viento</span><div class="seg" id="sW"><button type="button" value="0">Sin viento</button><button type="button" value="0.5">Flojo</button><button type="button" value="1">Real</button><button type="button" value="r">Aleatorio</button></div><small id="wN"></small></div>
    <div class="bb"><button id="bBack6" class="pill">Volver</button><button id="bGo6" class="pill big">Jugar</button></div><small id="l6" class="l6"></small>
  </nav>''')
rep('<div id="wipe"></div>','<div id="impB"><b class="big">El reto imposible</b> · cuenta para la clasificación mundial</div>\n<div id="wipe"></div>')

rep("</style>\n<div id=\"menu\">","""#m3 #cv,#m3 #vs{display:none}
.fw{position:relative;isolation:isolate;margin-top:58px}
.fire{position:absolute;left:3%;right:3%;bottom:48%;height:112px;z-index:0;pointer-events:none;filter:drop-shadow(0 0 7px #ff7a0099)}
.fire i{position:absolute;bottom:0;width:18%;background:linear-gradient(0deg,#e8210a 0%,#ff7a00 50%,#ffd23f 90%);clip-path:polygon(50% 0,60% 20%,76% 36%,90% 62%,84% 88%,50% 100%,16% 88%,10% 62%,26% 38%,40% 20%);transform-origin:50% 100%;animation:fk .9s ease-in-out infinite}
.fire i::after{content:"";position:absolute;inset:42% 27% 0;background:linear-gradient(0deg,#ffe46b,#fff7c2);clip-path:polygon(50% 0,64% 28%,88% 60%,76% 92%,50% 100%,24% 92%,12% 60%,36% 28%)}
.fire i:nth-child(2n){animation-duration:.72s}.fire i:nth-child(3n){animation-duration:1.1s}.fire i:nth-child(5n){animation-duration:.6s}
@keyframes fk{0%,100%{transform:scale(1,.8) skewX(0)}25%{transform:scale(.92,1.08) skewX(5deg)}50%{transform:scale(1.05,.9) skewX(-4deg)}75%{transform:scale(.95,1.14) skewX(3deg)}}
.fw::after{content:"";position:absolute;left:6%;right:6%;bottom:-8px;height:16px;background:radial-gradient(ellipse at center,#ff7a0099,transparent 70%);z-index:-1;pointer-events:none}
.nav .imp{position:relative;z-index:1;background:#0b0b10;color:#fff;border-color:#000;box-shadow:0 4px 0 #000;justify-content:center;text-align:center;min-height:78px;width:100%}.nav .imp b{font-size:30px;-webkit-text-stroke:0}.nav .imp small{color:#ffd9a8;font-size:13.5px;font-weight:800}
.nav .imp:active{box-shadow:0 0 0 #000}
.nav .crs{display:grid;gap:8px;padding:10px 10px 12px;min-height:0;text-align:left;justify-items:stretch;align-items:start}.crs .ch{display:flex;align-items:center;gap:12px}.crs .ch b{font-size:29px;line-height:1}.crs .em svg,.c5h .em svg{width:44px;height:44px}.crs .em,.c5h .em{margin:0;vertical-align:0}
.crs .ci{display:block;position:relative;border-radius:12px;overflow:hidden;border:2.5px solid var(--ink);aspect-ratio:400/150;background:linear-gradient(#bfe6ff,#8fe06a)}.crs .ci img{width:100%;height:100%;object-fit:cover;display:block}
.bb{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:10px}.nav .bb button{min-height:48px;justify-content:center;font-size:17px}.nav .bb [hidden]{display:none}
.c5h{display:flex;align-items:center;justify-content:center;gap:12px;text-align:left}.c5h b{font-size:32px;line-height:1;display:block}.c5h small{display:block;font-size:15px;font-weight:800;opacity:.7}
#c5g{display:grid;grid-template-columns:1fr 1fr;gap:12px}.nav #c5g button{display:grid;justify-items:center;align-content:center;gap:0;text-align:center;min-height:clamp(112px,17vh,150px);background:var(--hot);color:#fff;padding:6px}#c5g b{font-size:clamp(60px,10vh,84px);line-height:.95;display:block;-webkit-text-stroke:0}#c5g span{font-size:22px;line-height:1}#c5g small{font-size:13px;font-weight:800;margin-top:4px}
.nav .md{min-height:58px;justify-content:center;text-align:center}.nav .md b{font-size:24px}
.op6{display:grid;gap:6px}.op6>span{font-size:19px;font-family:"Lilita One",Signos,Nunito,sans-serif}.op6 .seg{background:var(--paper)}.op6 .seg button{height:46px;font-size:15px;padding:0 2px;font-weight:800}.op6 .seg button i{display:inline-block;width:13px;height:13px;border-radius:50%;border:2.5px solid var(--ink);margin-right:5px;vertical-align:-1px}.op6 .seg button[hidden]{display:none}.op6 small{font-size:13.5px;font-weight:700;opacity:.75;min-height:1.3em}
#bGo6{background:var(--hot);color:#fff;font-size:22px;justify-content:center}.l6{display:block;text-align:center;font-weight:800;min-height:1.2em;color:#fffdf6}
#impB{position:fixed;top:calc(10px + env(safe-area-inset-top));left:50%;transform:translateX(-50%);z-index:4;display:none;background:#0b0b10;color:#fff;border:3px solid var(--ink);border-radius:14px;padding:6px 12px;font-size:12.5px;font-weight:800;text-align:center;white-space:nowrap;max-width:98vw;box-shadow:0 3px 0 var(--ink);pointer-events:none}#impB b{color:#ffb347;font-size:15px}body.imp.intro #impB,body.imp.end #impB{display:block}
body.lockI .seg[data-k=assist],body.lockI .seg[data-k=wind]{opacity:.45;pointer-events:none}body.imp #iT button:not([aria-pressed=true]){opacity:.35;pointer-events:none}
.ip{display:grid;gap:10px}.ip button{display:flex;align-items:center;gap:12px;padding:10px 14px;text-align:left}.ip b{font-size:24px}.ip .em{margin:0;vertical-align:0}.ip .em svg{width:40px;height:40px}
#bJug,#c5g{position:relative;z-index:2}
@media(max-height:720px) and (min-height:521px){.crs .ci{aspect-ratio:400/100}.nav .crs{padding:8px 10px 10px}.fw{margin-top:46px}.nav #c5g button{min-height:96px}#c5g b{font-size:54px}.nav .md{min-height:50px}.nav .imp{min-height:68px}.nav .imp b{font-size:26px}.c5h b{font-size:28px}}
@media(max-height:700px) and (min-height:521px){.nav #c5g button{min-height:84px}#c5g b{font-size:46px}.nav .md{min-height:44px}.nav .bb button{min-height:42px}.nav .imp{min-height:60px}.fw{margin-top:36px}.c5h .em svg{width:36px;height:36px}}
@media(prefers-reduced-motion:reduce){.fire i{animation:none!important}}
@media(max-height:520px){.nav .imp{min-height:52px}.nav .imp b{font-size:23px}.nav .imp small{font-size:12px}.fw{margin-top:28px}.fire{height:84px}.c5h{gap:8px}.c5h b{font-size:25px}.c5h small{font-size:12px}.crs .em svg,.c5h .em svg{width:34px;height:34px}#c5g{gap:9px}.nav #c5g button{min-height:70px}#c5g b{font-size:42px}#c5g span{font-size:16px}#c5g small{display:none}.nav .md{min-height:42px}.nav .md b{font-size:20px}.nav .bb button{min-height:40px}.nav .crs{padding:6px 10px}.crs .ci{display:none}.crs .ch b{font-size:24px}.op6{grid-template-columns:62px 1fr;align-items:center;gap:8px}.op6>span{font-size:15px}.op6 .seg button{height:36px;font-size:11.5px}.op6 .seg button i{width:8px;height:8px;margin-right:2px;border-width:2px}.op6 small,.l6{display:none}#bGo6{font-size:19px}}
</style>
<div id="menu">""")

# lógica de páginas
rep("const page=n=>{for(const i of [1,2,3])$('m'+i).hidden=n!==i;if(n===3)bests()}","""const PG={1:'m1',2:'m2',3:'m5',4:'m4',5:'m3',6:'m6'},PN_={n:'Centro Nacional',p:'Pedreña'},OPT={r:18,wr:0};
function c5(){const p=cfg.campo==='p',k=p?'r':'c',b=cfg[CO[k].k+(cfg.tee||'amarillas')];$('c5e').innerHTML=emb(p?'p':'n');$('c5n').textContent=PN_[p?'p':'n'];$('s18').textContent=b?'Mejor: '+b:'Par '+parC(k);$('s9').textContent='Par '+parC(p?'p':'a')}
const page=n=>{if(n>2)bests();for(const i in PG)$(PG[i]).hidden=+i!==n;if(n===3)c5();if(n===4){$('e4n').innerHTML=emb('n');$('e4p').innerHTML=emb('p')}}""")
rep("$('bJug').onclick=()=>{tock();page(3)};$('bBack3').onclick=()=>{tock();page(1)};","""$('bJug').onclick=()=>{tock();page(4)};$('bBack3').onclick=()=>{tock();page(3)};$('bBack4').onclick=()=>{tock();page(1)};$('bBack5').onclick=()=>{tock();page(4)};$('bBack6').onclick=()=>{tock();page(3)};
document.querySelectorAll('.crs').forEach(q=>q.onclick=()=>{tock();cfg.campo=q.dataset.c;save();page(3)});
$('bOne').onclick=()=>{tock();page(5)};
document.querySelectorAll('#c5g [data-r]').forEach(q=>q.onclick=()=>{tock();o6(+q.dataset.r)});
function o6(r){OPT.r=r;const p=cfg.campo==='p';if(p&&cfg.tee==='negras')cfg.tee='blancas';$('c6e').innerHTML=emb(p?'p':'n');$('c6n').textContent=r+' hoyos';$('c6c').textContent=PN_[p?'p':'n'];$('o9').hidden=r!==9;$('sT').querySelectorAll('button').forEach(q=>q.hidden=p&&q.value==='negras');$('l6').textContent='';o6u();page(6)}
function o6u(){$('sH').querySelectorAll('button').forEach(q=>q.setAttribute('aria-pressed',String((cfg.half==='b')===(q.value==='b'))));$('sT').querySelectorAll('button').forEach(q=>q.setAttribute('aria-pressed',String(cfg.tee===q.value)));$('sW').querySelectorAll('button').forEach(q=>q.setAttribute('aria-pressed',String(q.value==='r'?!!OPT.wr:!OPT.wr&&+q.value===+cfg.wind)));$('wN').textContent=OPT.wr?'Cada partida sale con un viento distinto.':+cfg.wind===1?'Con el viento Real tus resultados entran en las tablas.':'Solo con el viento Real tus resultados entran en las tablas.'}
$('sH').onclick=e=>{const q=e.target.closest('button');if(!q)return;tock();cfg.half=q.value;save();o6u()};
$('sT').onclick=e=>{const q=e.target.closest('button');if(!q)return;tock();cfg.tee=q.value;save();o6u()};
$('sW').onclick=e=>{const q=e.target.closest('button');if(!q)return;tock();OPT.wr=q.value==='r'?1:0;if(!OPT.wr)cfg.wind=+q.value;apply();o6u()};
$('bGo6').onclick=()=>{if(wiping)return;tock();const p=cfg.campo==='p',b=cfg.half==='b';RND.imp=0;if(OPT.wr)cfg.wind=[0,.5,1][Math.random()*3|0];apply();RND.all=1;RND.c=OPT.r===18?(p?'r':'c'):p?(b?'q':'p'):b?'b':'a';RND.sc=[];RND.st=[];go(RH()[0],$('l6'))};
/* El reto imposible: 18 hoyos, negras, viento Real y swing Real; es el único que cuenta para la clasificación mundial */
const fireH=()=>{let h='';for(let i=0;i<11;i++)h+=`<i style="left:${i*8.6}%;height:${58+((i*37)%5)*9+(i%2?10:0)}px;animation-delay:${-((i*.23)%1).toFixed(2)}s"></i>`;return h};document.querySelectorAll('.fire').forEach(e=>e.innerHTML=fireH());
function endImp(){RND.imp=0;body.remove('lockI');body.remove('imp');restore()}
function startImp(c){if(wiping)return;if(!ME()){askName('Para que el reto cuente en la clasificación mundial, primero ponte un nombre.',()=>startImp(c));return}tock();if(!cfg.keep)cfg.keep={tee:cfg.tee,assist:cfg.assist,wind:cfg.wind};cfg.tee='negras';cfg.assist='real';cfg.wind=1;OPT.wr=0;cfg.campo=c==='r'?'p':'n';apply();RND.all=1;RND.c=c;RND.sc=[];RND.st=[];RND.imp=1;body.add('lockI');body.add('imp');go(RH()[0],null)}
function impPick(){tock();box(`<h2 class="big">El reto imposible</h2><p class="mt">18 hoyos, salidas negras, viento a tope y swing Real. Es el único modo que cuenta para la clasificación mundial.</p><div class="ip"><button type="button" class="pill" data-c="c">${emb('n')}<b class="big">Centro Nacional</b></button><button type="button" class="pill" data-c="r">${emb('p')}<b class="big">Pedreña</b></button></div><div class="cta"><button type="button" class="pill x">Ahora no</button></div>`,q=>{q.querySelectorAll('[data-c]').forEach(e=>e.onclick=()=>{unbox();startImp(e.dataset.c)});q.querySelector('.x').onclick=()=>{tock();unbox()}})}
$('bImp').onclick=impPick;$('bImp2').onclick=()=>startImp(cfg.campo==='p'?'r':'c');""")
rep("tock();const h=q.dataset.h;RND.all=CO[h]?1:0;","tock();const h=q.dataset.h;RND.imp=0;RND.all=CO[h]?1:0;")
# bloqueos del reto
rep("$('iT').onclick=e=>{const q=e.target.closest('button');if(!q||MT)return;","$('iT').onclick=e=>{const q=e.target.closest('button');if(!q||MT||RND.imp)return;")
rep("function menu(){endMatch();","function menu(){endMatch();if(RND.imp)endImp();")
rep("const restore=()=>{if(!cfg.keep)return;cfg.tee=cfg.keep.tee;cfg.assist=cfg.keep.assist;cfg.keep=null;save();apply()};","const restore=()=>{if(!cfg.keep)return;cfg.tee=cfg.keep.tee;cfg.assist=cfg.keep.assist;if(cfg.keep.wind!=null)cfg.wind=cfg.keep.wind;cfg.keep=null;save();apply()};")
rep("if(cfg.keep){cfg.tee=cfg.keep.tee;cfg.assist=cfg.keep.assist;cfg.keep=null;save()}menu();apply();","if(cfg.keep){cfg.tee=cfg.keep.tee;cfg.assist=cfg.keep.assist;if(cfg.keep.wind!=null)cfg.wind=cfg.keep.wind;cfg.keep=null;save()}menu();apply();")

# pruebas
rep("window.lab={get EX(){return EX},","window.lab={get EX(){return EX},get RND2(){return RND},page,startImp,o6,OPT,fxUI,get RG(){return RG},")
open('index.html','w',encoding='utf-8').write(s)
print('ok',len(s))
