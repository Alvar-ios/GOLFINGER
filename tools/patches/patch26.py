s=open('v13.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ---------- azar con semilla: mismas banderas y mismo viento para todos
r("/* ---------- Viento ---------- */\n","""/* azar repetible: la misma semilla da las mismas banderas y el mismo viento en cualquier móvil */
const rngOf=t=>{let h=2166136261;for(const c of String(t)){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}return()=>{h=h+0x6D2B79F5|0;let x=Math.imul(h^h>>>15,1|h);x=x+Math.imul(x^x>>>7,61|x)^x;return((x^x>>>14)>>>0)/4294967296}};
const seeded=(t,f)=>{const o=Math.random;Math.random=rngOf(t);try{return f()}finally{Math.random=o}};
/* ---------- Viento ---------- */
""")
r("wKey=k;WN=Golf.windShot(RND.w)}","wKey=k;const w={v:RND.w.v,d:RND.w.d,dv:0,dd:0};seeded(RND.seed+'b'+HN,()=>{for(let i=0;i<=RD.n;i++)WN=Golf.windShot(w)})}")
r("const windy=()=>zone==='hole'&&cfg.wind>0&&WN?WN.v*cfg.wind:0;","const windy=()=>zone==='hole'&&WN?WN.v*(MT?1:cfg.wind):0;")
r("RD={n:0,h:[]};if(!RND.all||!RND.sc.length||!RND.w)RND.w=Golf.windNew();wKey='';","RD={n:0,h:[],rec:[]};if(RND.pre)RND.pre=0;else if(!RND.all||!RND.sc.length||!RND.w){RND.seed=Math.random()*2147483646|0;RND.w=seeded(RND.seed+'w',()=>Golf.windNew());RND.rid=uid();RND.real=1;RND.recs={}}wKey='';FR=[];frK='';frBalls();watch();")
r("let c=HO.gc;for(let i=0;i<500;i++){const X=cx+(Math.random()-.5)*36,F=cf+(Math.random()-.5)*36;","let c=HO.gc;const rn=rngOf(RND.seed+'p'+HN);for(let i=0;i<500;i++){const X=cx+(rn()-.5)*36,F=cf+(rn()-.5)*36;")
# ---------- estado nuevo: viendo a los demás
r("S.ph==='menu'||S.ph==='intro'||S.ph==='end',still=","S.ph==='menu'||S.ph==='intro'||S.ph==='end'||S.ph==='rp',still=")
r("function teeOff(){body.remove('intro');atTee();","function teeOff(){body.remove('intro');atTee();if(MT&&MT.st&&MT.st.hole===HN){const q=MT.st;RD.n=q.n;RD.h=q.h||[];RD.rec=q.rec||[];setSpot(q.x,q.f,q.plug);FR.forEach(z=>z.at=Math.max(z.at,RD.rec.length));frBalls()}if(MT)MT.st=null;")
r(" if(was.mode==='hole'){endHole();return}"," const after=(all,fn)=>{if(!MT){fn();return}S.ph='rp';body.add('rp0');Promise.race([wP_||watch(),new Promise(y=>setTimeout(y,900))]).then(()=>{body.remove('rp0');if(S.ph==='rp')replay(all,fn)})};\n if(was.mode==='hole'){RD.in=1;sendLive(1);after(1,endHole);return}")
r("setSpot(t[0],t[1],o?0:res.plug);toAim();show2()}","setSpot(t[0],t[1],o?0:res.plug);if(MT){sendLive();after(0,()=>{kCam=kCam0=0;back=1;toAim();kAim=1;show2()})}else{toAim();show2()}}")
# ---------- grabar el golpe
r(" const a=Math.abs(path),side="," recStart();wP_=MT?watch():null;if(zone==='hole'){if(cfg.wind<1&&!MT)RND.real=0;const R_=['easy','mid','real'];if(!RD.as||R_.indexOf(cfg.assist)<R_.indexOf(RD.as))RD.as=cfg.assist}\n const a=Math.abs(path),side=")
r("acc-=1/240;Golf.step(b,1/240);events()}","acc-=1/240;Golf.step(b,1/240);recStep();events()}")
r(" if(b){if(!Golf.over(b))Golf.run(b);verdict();"," if(b){if(!Golf.over(b)){let n=0;while(!Golf.over(b)&&n++<12000){Golf.step(b,1/240);recStep()}if(!Golf.over(b))b.mode='stop'}verdict();")
r("if(zone==='hole'){res.told=1;holeVerdict();return}","if(zone==='hole'){res.told=1;holeVerdict();recEnd();return}")
# ---------- fin de hoyo
r("const last=RND.all&&HN===18;","const last=RND.all&&HN===18,fin=MT&&(last||!RND.all);sendHole(n);$('eRt').hidden=RND.all&&!last;$('eRt').textContent=MT?'Enviar enlace':'Retar a un amigo';$('tjR').textContent=MT?'Enviar':'Retar';")
r("$('eA').textContent=RND.all?last?'Otra vuelta':'Al '+(HN+1):'Otra vez';save();","$('eA').textContent=fin?'Ver partida':RND.all?last?'Otra vuelta':'Al '+(HN+1):'Otra vez';$('tjA').textContent=fin?'Ver partida':'Otra vuelta';if(MT&&RND.all)cfg.mst={c:MT.code,st:RND.st};save();afterHole(fin||last);")
r("const again=()=>{if(!RND.all)","const again=()=>{if(MT&&(!RND.all||HN===18)){const g=MT.group;cpOpen(g?'g':'d',g&&g.code);return}if(!RND.all)")
r("function menu(){","function menu(){endMatch();")
r("$('iT').onclick=e=>{const q=e.target.closest('button');if(!q)return;","$('iT').onclick=e=>{const q=e.target.closest('button');if(!q||MT)return;")
r("$('iX').textContent=HO.txt;","if(MT){const e=MT.entries.filter(e=>e.total!=null&&!e.me).slice(0,3).map(e=>e.name+' '+e.total).join(', ');$('iX').textContent=(MT.group?'Partida de '+MT.group.name:'Duelo')+' desde '+cfg.tee+'. '+(e?'Por ahora: '+e+'.':HO.txt)}else $('iX').textContent=HO.txt;")
r("$('iT').innerHTML=ORD.map((k,i)=>`","$('iT').style.display=MT?'none':'';$('iW').style.marginBottom=MT?'12px':'';$('iT').innerHTML=ORD.map((k,i)=>`")
# ---------- cuadro a cuadro
r(" clock+=dt;bU.time.value=clock;"," clock+=dt;bU.time.value=clock;if(MT)frTags();")
r("rig.visible=!!GE||!mn&&kAim<.3;","rig.visible=!!GE||!mn&&kAim<.3&&S.ph!=='rp';")
r("guide.visible=!!cfg.guide&&!mn&&S.ph!=='aim';lastM.visible=lastM.visible&&!mn&&S.ph!=='aim';","guide.visible=!!cfg.guide&&!mn&&S.ph!=='aim'&&S.ph!=='rp';lastM.visible=lastM.visible&&!mn&&S.ph!=='aim'&&S.ph!=='rp';")
r(" else if(I)trU.o.value=Math.max("," else if(I&&S.ph!=='rp')trU.o.value=Math.max(")
r("&&S.ph!=='end';if(S.map&&kMap>.5)","&&S.ph!=='end'&&!(S.ph==='rp'&&RD.in);if(S.map&&kMap>.5)")
r(" if(GE){now_=dt;"," if(S.ph==='rp'){if(RP)rpTick(dt);else{cam.up.copy(up);cam.position.copy(fP);cam.lookAt(fL)}ren.render(scene,cam);return}\n if(GE){now_=dt;")
r("if(still())return;const k=e.key.toLowerCase()","if(still()||S.ph==='rp'||$('bx').classList.contains('on'))return;const k=e.key.toLowerCase()")
# ---------- módulo
r("/* ---------- Equipo ---------- */",open('net.js').read()+"\n/* ---------- Equipo ---------- */")
r("menu();apply();fonts.then(layout);","menu();apply();fonts.then(layout);openLink();flush();")
r("window.lab={","window.lab={api,playMatch,challenge,cpOpen,cpDraw,CP,flush,watch,get MT(){return MT},get FR(){return FR},get RP(){return RP},seeded,")
# ---------- pantalla
r('<button id="bEq" class="pill one"><b class="big">Equipo</b></button></div>','<button id="bEq" class="pill one"><b class="big">Equipo</b></button><button id="bCo" class="pill one"><b class="big">Competir</b></button></div>')
r("#m1r{display:grid;grid-template-columns:1fr 1fr;gap:12px}#m1r .one{padding:8px 4px}#m1r b{font-size:27px}","#m1r{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}#m1r .one{padding:8px 2px}#m1r b{font-size:clamp(19px,5.5vw,24px)}#bCo{background:#8fe06a}")
r('<ol id="eL"></ol><div class="cta">','<ol id="eL"></ol><p id="eC" hidden></p><button id="eRt" type="button" class="pill">Retar a un amigo</button><div class="cta">')
r('<div><button id="tjM" class="pill">Menú</button><button id="tjA" class="pill">Otra vuelta</button></div>','<div><button id="tjM" class="pill">Menú</button><button id="tjR" class="pill">Retar</button><button id="tjA" class="pill">Otra vuelta</button></div>')
r('<div id="eqp"><div id="eqT">',"""<div id="cmp"><div id="cpH"><button type="button" id="cpX" class="pill ic" aria-label="Volver"><svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="#16324a" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3 5 11l9 8"/></svg></button><h2 class="out">Competir</h2></div><div id="cpP" class="pill"><div id="cpT"></div><div id="cpB"></div></div></div>
<div id="rp"><div id="rpI" class="pill"><i id="rpD"></i><b class="big" id="rpN"></b><span id="rpS"></span></div><div id="rpF"><button type="button" id="rpA" class="pill">Saltar todos</button><button type="button" id="rpJ" class="pill big">Saltar</button></div></div>
<div id="bx" role="dialog" aria-modal="true"><div id="bxI" class="pill"></div></div>
<style>
#cmp{position:fixed;inset:0;z-index:3;display:none;padding:12px;grid-template-rows:auto 1fr;gap:12px;justify-items:center}body.cmp #cmp{display:grid}body.cmp #menu{display:none}
#cpH{display:flex;align-items:center;gap:12px;width:min(480px,100%)}#cpH h2{margin:0;font-size:34px;line-height:1;-webkit-text-stroke-width:7px}
#cpP{width:min(480px,100%);min-height:0;max-height:100%;align-self:start;display:grid;grid-template-rows:auto minmax(0,1fr);overflow:hidden}
#cpT{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;border-bottom:2.5px solid #16324a22;padding:4px 8px 0}#cpT button{border:0;background:none;min-height:44px;padding:4px 2px 6px;font-size:16px;opacity:.6;border-bottom:4px solid transparent;margin-bottom:-2.5px}#cpT button[aria-pressed=true]{opacity:1;border-color:var(--hot)}
#cpB{overflow:auto;padding:12px 12px 16px;display:grid;gap:12px;align-content:start;grid-auto-rows:max-content;min-height:min(200px,50vh);-webkit-overflow-scrolling:touch;transition:opacity .15s}#cpB.ld{opacity:.45;pointer-events:none}#cpB>*{min-width:0}
#cmp .sg,#bx .sg{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;border:3px solid var(--ink);border-radius:13px;overflow:hidden}#cmp .sg button,#bx .sg button{border:0;background:#fff;min-height:38px;font-size:15px;padding:0 6px}.sg button+button{border-left:3px solid var(--ink)!important}#cmp .sg button[aria-pressed=true],#bx .sg button[aria-pressed=true]{background:var(--sun)}
.fl{display:grid;grid-template-columns:1fr 1fr;gap:10px}.fl .dots{grid-column:1/-1;justify-content:center;gap:16px}.ts{display:flex;align-items:center;justify-content:space-between;gap:12px}.ts .dots{gap:14px}
.hl{display:grid;grid-template-columns:repeat(9,1fr);gap:4px}.hl button{border:2.5px solid var(--ink);border-radius:10px;background:#fff;height:38px;padding:0;font-size:15px}.hl button[aria-pressed=true]{background:var(--sun)}
.gs{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px;scrollbar-width:none}.gs::-webkit-scrollbar{display:none}.gs button{flex:none;border:2.5px solid var(--ink);border-radius:13px;background:#fff;min-height:40px;padding:0 13px;font-size:15px}.gs button[aria-pressed=true]{background:var(--sun)}
.gh{display:flex;align-items:center;justify-content:space-between;gap:10px}.gh b{font-size:26px;line-height:1.05;overflow-wrap:anywhere}
#cmp .sm{min-height:40px;padding:0 14px;font-size:15px;flex:none}#cmp .go{min-height:52px;background:var(--hot);color:#fff;font-size:22px}
.bd,.en{list-style:none;margin:0;padding:0;display:grid}.bd li{display:grid;grid-template-columns:34px 1fr auto;gap:8px;align-items:center;min-height:46px;padding:2px 8px;border-radius:12px}.bd li+li{border-top:2px solid #16324a18}.bd .me,.en .me{background:#dff3ff}.bd .r{font-size:20px;text-align:center}.bd .n{font-size:17px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.bd .v{display:flex;align-items:baseline;gap:6px}.bd .v b{font-size:24px;font-weight:400}.bd .v small{font-size:14px;min-width:32px}.bd em{font-style:normal;font-size:12px;border:2px solid var(--ink);border-radius:8px;padding:0 5px;margin-left:7px;background:#fff}.bd .gap{display:block;text-align:center;min-height:24px}
.mt{margin:0;font-size:15px;line-height:1.35;text-align:center}
.mc{border:3px solid var(--ink);border-radius:16px;background:#fff;padding:10px 12px;display:grid;gap:8px}.mh{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.mh b{font-size:18px}.mh small{font-size:14px;margin-left:auto}.dt{width:15px;height:15px;border-radius:50%;border:2.5px solid var(--ink);flex:none}.en li{display:flex;justify-content:space-between;gap:10px;padding:4px 8px;border-radius:9px;font-size:16px}.en small{font-size:14px}.ma{display:flex;justify-content:space-between;align-items:center;gap:10px;min-height:42px}#cmp .pl{min-height:42px;padding:0 24px;background:var(--hot);color:#fff;font-size:17px}
.lnk{border:0;background:none;font-size:15px;text-decoration:underline;text-underline-offset:3px;min-height:40px;padding:0 4px}
.jn{display:grid;gap:12px}.jn p{margin:0;text-align:center;font-size:16px}.jn label{display:grid;gap:5px;font-size:15px}
.in{-webkit-appearance:none;appearance:none;width:100%;height:50px;margin:0;padding:0 16px;font-size:18px;box-shadow:none;background:#fff;-webkit-user-select:text;user-select:text}
#cmp .ck,#bx .ck{display:flex;align-items:center;gap:10px;font-size:15px;line-height:1.25;text-align:left}.ck input{width:26px;height:26px;flex:none;accent-color:var(--hot);margin:0}
.er{color:#c22d14;min-height:0;margin:0}.er:empty{display:none}.cod{display:grid;gap:8px;justify-items:center;text-align:center;border-top:2.5px solid #16324a22;padding-top:14px}.cod b{font-size:19px;letter-spacing:.5px;-webkit-user-select:text;user-select:text}.cod small{font-size:14px;line-height:1.35}
#bx{position:fixed;inset:0;z-index:8;display:none;place-items:center;padding:16px;background:#16324ab0}#bx.on{display:grid}#bxI{width:min(400px,100%);max-height:100%;overflow:auto;padding:18px;display:grid;gap:13px;text-align:center}#bxI h2{margin:0;font-size:28px;line-height:1.05;overflow-wrap:anywhere}#bxI p{margin:0;font-size:16px;line-height:1.35}#bxI .lk{font-size:14px;background:#dff3ff;border-radius:10px;padding:9px;-webkit-user-select:text;user-select:text;overflow-wrap:anywhere}#bxI .or{font-size:14px;opacity:.75}
#bxI .cta{display:grid;grid-template-columns:1fr 1.3fr;gap:10px}#bxI .cta:has(>:only-child){grid-template-columns:1fr}#bxI .pill:not(.in){min-height:50px;font-size:16px}#bxI .go{background:var(--hot);color:#fff;font-size:22px!important}
body.busy #bx,body.busy #cmp{pointer-events:none}body.busy #bxI>*,body.busy #cpB>*{opacity:.5}
#eC{font-size:15px;text-align:center;background:#dff3ff;border-radius:11px;padding:8px 10px;margin:10px 0 0!important}#eC[hidden]{display:none}#eRt{display:block;width:100%;height:46px;margin-top:10px;font-size:16px;background:#8fe06a}#eRt[hidden]{display:none}#tjP #tjR{background:#8fe06a}
#rp{position:fixed;inset:0;z-index:2;display:none;pointer-events:none;padding:12px}body.rp #rp{display:grid;grid-template-rows:auto 1fr auto;justify-items:center}body.rp #hud,body.rp #bot,body.rp #aimP,body.rp0 #hud,body.rp0 #bot,body.rp0 #aimP,body.rp #big,body.rp #imp{display:none!important}
#rpI{display:flex;align-items:center;gap:9px;padding:8px 16px;max-width:100%;flex-wrap:wrap;justify-content:center}#rpD{width:20px;height:20px;border-radius:50%;border:3px solid var(--ink);flex:none}#rpN{font-size:21px;line-height:1.1}#rpS{font-size:16px}
#rpF{grid-row:3;display:flex;gap:10px;pointer-events:auto;margin-bottom:8px}#rpF button{height:54px;padding:0 22px;font-size:17px}#rpF #rpJ{background:var(--sun);font-size:23px;padding:0 32px}#rpF [hidden]{display:none}
.frt{color:#fff;font-size:14px;text-shadow:0 1px 0 #16324a,0 -1px 0 #16324a,1px 0 0 #16324a,-1px 0 0 #16324a}
@media(max-height:520px){#cmp{grid-template-rows:1fr;grid-template-columns:auto minmax(0,1fr)}#cpH{flex-direction:column;width:auto;align-items:flex-start}#cpH h2{display:none}}
</style>
<div id="eqp"><div id="eqT">""")
open('index.html','w').write(s)
