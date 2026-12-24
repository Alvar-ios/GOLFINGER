# patch108: trofeos (con premios nuevos), mini retos del range y, en modo pruebas, el evento de la semana. Código nuevo en retos108.js
s=open('/home/claude/golf/v108.html',encoding='utf-8').read();js=open('/home/claude/golf/retos108.js',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:160]);s=s.replace(a,b)
# ---------- físicas: normas del evento ----------
rep("const YD=.9144,MPH=2.23694,G=9.81,R=.02135","let G=9.81;const MD={b:0,g:1,c:{}},YD=.9144,MPH=2.23694,R=.02135")
rep("const CR=.075,FLAT","let CR=.075;const FLAT")
rep("b.v=b.v.map((x,i)=>x+z[i]*(u-up));up=u}return{vn:v0","b.v=b.v.map((x,i)=>x+z[i]*(u-up));up=u}\n if(MD.b&&up>0&&g.k!=='sand'){const u=Math.max(up,v0*MD.b*(b.bounces?.92:1));b.v=b.v.map((x,i)=>x+z[i]*(u-up));up=u} /* bola de goma */\n return{vn:v0")
rep("const j=Math.min(2/7*C,m.mu*(b.bounces?1:1-.28*hot)*(1+e)*vn)","const j=Math.min(2/7*C,m.mu*(MD.b?.4:1)*(b.bounces?1:1-.28*hot)*(1+e)*vn)")
rep("const solveV=c=>{let lo=10,hi=95;","const solveV=c=>{const g_=G;G=9.81;try{return solveV_(c)}finally{G=g_}},solveV_=c=>{let lo=10,hi=95;")
rep("const WMAX=38,gauss","let WMAX=38;const gauss")
rep("const terrain=(g,x,f,a)=>","""/* ---------- Normas del evento de la semana ----------
   g: gravedad (1 = la de siempre) · cr: veces el radio del hoyo · b: bote de goma, 0 = apagado · w: tope del viento. mod({}) lo deja todo como estaba.
   lejos(c): vuelo del golpe completo con la gravedad que haya, que es lo que marca la flecha */
const mod=o=>{G=9.81*(o.g||1);CR=.075*(o.cr||1);MD.b=o.b||0;MD.g=o.g||1;MD.c={};WMAX=o.w||38;for(const k in PC)delete PC[k]};
const lejos=c=>MD.g===1?c.carry*YD:MD.c[c.id+c.g.id]??=run(newBall(c.vmax,c.la,0,c.spin,0)).carry;
const terrain=(g,x,f,a)=>""")
rep("return{freeze,FZ,","return{freeze,FZ,mod,MD,lejos,CRV:()=>CR,")
rep("const reachOf=c=>c.carry*YD*","const reachOf=c=>Golf.lejos(c)*")
rep("E+=2*9.81*Golf.SURF[q.k].roll*.25;hi=Math.max(hi,E+2*9.81*q.h);","E+=2*9.81*Golf.MD.g*Golf.SURF[q.k].roll*.25;hi=Math.max(hi,E+2*9.81*Golf.MD.g*q.h);")
# el agujero del suelo, del tamaño que toque
rep("const cpU={value:new T.Vector2(1e5,1e5)};","const cpU={value:new T.Vector2(1e5,1e5)},crU={value:.075},NG={value:0},NLZ={value:new T.Vector2(1e5,1e5)}; /* NG, NLZ: noche cerrada del evento, con un foco en la bola y otro en la bandera */")
rep("hs:{value:0},cp:cpU,haze:","hs:{value:0},cp:cpU,cr:crU,haze:")
rep("hU={cp:cpU,...hB,","hU={cp:cpU,cr:crU,...hB,")
rep("uniform vec2 cp;uniform float xm,hs,nz;","uniform vec2 cp;uniform float xm,hs,nz,cr;")
rep("if(distance(w,cp)<.075)discard;for(int i=0;i<5;i++)","if(distance(w,cp)<cr)discard;for(int i=0;i<5;i++)")
rep("uniform vec2 cp;uniform float fg,ih,sm,ex,xm,va,iz;","uniform vec2 cp;uniform float fg,ih,sm,ex,xm,va,iz,cr;")
rep("void main(){if(distance(w,cp)<.075)discard;vec2 uv","void main(){if(distance(w,cp)<cr)discard;vec2 uv")
rep("xm:{value:window.NAVIDAD?1:0},iz:hB_iz};","xm:{value:window.NAVIDAD?1:0},iz:hB_iz,ng:NG,lz:NLZ};")
rep("c*=vec3(.86,.91,1.);}\n  ${HFOG}gl_FragColor=vec4(c,1.);}`}));land.frustumCulled=false;","c*=vec3(.86,.91,1.);}\n  if(ng>.5){float L=exp(-pow(distance(w,lz)/10.,2.))+exp(-pow(distance(w,cp)/8.,2.));c=mix(c*vec3(.10,.15,.30),c*vec3(1.06,1.,.82),min(1.,L));}\n  ${HFOG}gl_FragColor=vec4(c,1.);}`}));land.frustumCulled=false;")
rep("uniform float fg,ih,sm,ex,xm,va,iz,cr;","uniform float fg,ih,sm,ex,xm,va,iz,cr,ng;uniform vec2 lz;")
rep("uniform sampler2D tA;uniform vec4 o;uniform vec3 haze;uniform float fg,time,iz;","uniform sampler2D tA;uniform vec4 o;uniform vec3 haze;uniform float fg,time,iz,ng;")
rep("   ${HFOG}gl_FragColor=vec4(c,smoothstep(-.3,-.1,s));}`}));m.position.set(x,y+.03,-F);","   if(ng>.5)c*=vec3(.13,.19,.34);\n   ${HFOG}gl_FragColor=vec4(c,smoothstep(-.3,-.1,s));}`}));m.position.set(x,y+.03,-F);")
# en la Luna la bola tarda: el vuelo va algo más deprisa
rep(" const gt=dt*ts;"," const gt=dt*ts*(RND.ev&&Golf.MD.g<1&&b&&b.mode==='air'?1.6:1);")
# ---------- estela: color elegido, arcoíris o fuego; oro y rojo siguen diciendo cómo ha sido el golpe ----------
rep("const trU={c:{value:new T.Color('#fff')},o:{value:1}}","const trU={c:{value:new T.Color('#fff')},o:{value:1},k:{value:0},t:{value:0}}")
rep("fragmentShader:'uniform vec3 c;uniform float o;varying float q;void main(){gl_FragColor=vec4(c,q*o);}'","fragmentShader:'uniform vec3 c;uniform float o,k,t;varying float q;void main(){vec3 d=k>3.5?mix(vec3(1.,.16,.04),vec3(1.,.88,.3),smoothstep(.45,1.,q+.12*sin(q*60.-t*22.))):k>2.5?.56+.44*cos(6.283*(q*1.7-t*.5+vec3(0.,.33,.67))):c;gl_FragColor=vec4(d,q*o);}'")
rep("trU.c.value.set(pure?'#ffc93c':res.shank||q>.75?'#ff5a3c':'#ffffff');","trU.c.value.set(pure?'#ffc93c':res.shank||q>.75?'#ff5a3c':EST.c);trU.k.value=pure||res.shank||q>.75?0:EST.i;")
rep(" trU.c.value.set(o.col);trU.o.value=.9;const q=W_.clone();"," trU.c.value.set(o.col);trU.k.value=0;trU.o.value=.9;const q=W_.clone();")
rep("bU.time.value=clock;NT.value=clock;","bU.time.value=clock;NT.value=clock;trU.t.value=clock;trTick();evTick();")
# ---------- HTML ----------
CREST='<svg viewBox="0 0 26 26" width="28" height="28" fill="none" stroke="#16324a" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"><circle cx="13" cy="14" r="9" fill="#ff5a3c"/><circle cx="13" cy="14" r="5" fill="#fffdf6"/><circle cx="13" cy="14" r="1.300" fill="#16324a"/><path d="M14 13 23 4M19.500 3.500v3.500H23"/></svg>'
rep('<div id="wnd" role="img">','<button id="mrB" class="pill ic" aria-label="Retos del range">'+CREST+'</button>\n    <div id="wnd" role="img">')
rep('<div id="word" class="big" aria-live="polite"></div>','<div id="word" class="big" aria-live="polite"></div>\n<div id="mrH" class="pill" hidden></div><div id="trAv" role="status"></div>')
rep('    <button class="pill" data-go="chip">','    <button class="pill" id="bMr"><svg width="66" height="48" viewBox="0 0 66 48" fill="none" stroke="#16324a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><circle cx="40" cy="24" r="19" fill="#ff5a3c"/><circle cx="40" cy="24" r="12" fill="#fffdf6"/><circle cx="40" cy="24" r="5" fill="#ff5a3c"/><path d="M4 34C12 14 22 14 36 23" stroke="#16324a" stroke-dasharray="1 8"/><circle cx="6" cy="38" r="4" fill="#fffdf6" stroke-width="3"/></svg><span><b class="big" id="mrT"></b><small id="mrC"></small></span></button>\n    <button class="pill" data-go="chip">')
rep('    <button id="bCo" class="pill cmpB">','    <button id="bEv" class="pill" hidden></button>\n    <button id="bCo" class="pill cmpB">')
CSS="""
/* trofeos, mini retos y evento de la semana */
#trAv{position:fixed;left:50%;width:max-content;top:calc(10px + env(safe-area-inset-top));z-index:12;display:flex;align-items:center;gap:11px;max-width:calc(100% - 24px);padding:7px 20px 8px 9px;border-radius:40px;background:#16324a;border:3px solid #ffc93c;color:#fff;box-shadow:0 5px 0 #0a1a28;pointer-events:none;opacity:0;transform:translate(-50%,-90px);transition:transform .38s cubic-bezier(.3,1.5,.5,1),opacity .2s}#trAv.on{opacity:1;transform:translate(-50%,0)}
#trAv span{display:grid;place-items:center;width:46px;height:46px;border-radius:50%;border:2.5px solid #0a1a28;flex:none}#trAv div{display:grid;text-align:left}#trAv small{font:900 12.5px/1.15 Nunito,sans-serif}#trAv b{font-size:21px;line-height:1.05;white-space:nowrap}
body[data-z=range]:not(.menu) #trAv{top:auto;bottom:calc(92px + env(safe-area-inset-bottom));transform:translate(-50%,60px)}body[data-z=range]:not(.menu) #trAv.on{transform:translate(-50%,0)}
#mrB{display:none}body[data-z=range]:not(.menu):not(.fly):not(.sw):not(.tut) #mrB{display:grid}body.mret #mrB{background:var(--sun)}
#mrH{position:fixed;left:66px;right:12px;top:calc(122px + env(safe-area-inset-top));z-index:1;display:flex;align-items:center;gap:8px;padding:6px 4px 7px 13px;transition:opacity .2s}#mrH[hidden],body:not([data-z=range]) #mrH,body.menu #mrH,body.map #mrH{display:none}body.sw #mrH,body.fly #mrH{opacity:0;pointer-events:none}
#mrH div{flex:1;min-width:0;display:grid;text-align:left;gap:1px}#mrH b{font-size:18px;line-height:1.05}#mrH span{font:800 13px/1.2 Nunito,sans-serif}#mrH em{font-size:23px;line-height:1;font-style:normal;text-align:center;display:grid;gap:1px;flex:none}#mrH em small{font:900 11px/1 Nunito,sans-serif}#mrH button{width:38px;height:42px;border:0;background:none;font:900 16px/1 Nunito,sans-serif;color:var(--ink);opacity:.55;flex:none;cursor:pointer}#mrH.mpop{animation:mrp .45s cubic-bezier(.3,1.6,.5,1)}@keyframes mrp{0%{transform:scale(.9)}50%{transform:scale(1.05)}}
body.mret[data-z=range]:not(.fly) #toast{top:calc(186px + env(safe-area-inset-top))}
.mrL{display:grid;gap:7px;max-height:min(52vh,430px);overflow:auto;overscroll-behavior:contain;text-align:left;margin:0 -4px;padding:0 4px 4px}.mrL button{display:flex;align-items:center;gap:11px;width:100%;text-align:left;border:2.5px solid var(--ink);border-radius:14px;background:#fff;padding:7px 11px;color:var(--ink);cursor:pointer;font:inherit}.mrL i{display:grid;place-items:center;width:32px;height:32px;border-radius:50%;border:2.5px solid var(--ink);background:var(--sun);font:400 16px/1 "Lilita One",Nunito,sans-serif;font-style:normal;flex:none}.mrL .si i{background:#8fe06a}.mrL span{display:grid;gap:1px}.mrL b{font:400 17px/1.05 "Lilita One",Nunito,sans-serif}.mrL small{font:700 13px/1.25 Nunito,sans-serif}
.nav #bEv{position:relative;gap:13px;min-height:76px;padding:8px 16px 8px 11px;background:linear-gradient(100deg,#ffe08a,#ffc93c)}.nav #bEv[hidden]{display:none}#bEv .evI{display:grid;place-items:center;width:54px;height:54px;border-radius:15px;background:#fffdf6;border:2.5px solid var(--ink);flex:none}#bEv svg{width:40px;height:40px}#bEv .ctx{flex:1;display:grid;gap:1px}#bEv .ctx b{font-size:26px;line-height:1.02}#bEv .ctx small{font-size:13.5px;font-weight:800;line-height:1.15}#bEv em{font-style:normal;font-size:28px;line-height:1}
.evB{display:grid;place-items:center;width:92px;height:92px;margin:0 auto 2px;border-radius:26px;background:linear-gradient(160deg,#ffe08a,#ffc93c);border:3px solid var(--ink)}.evB svg{width:70px;height:70px}.evS{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}.evS button{border:2.5px solid var(--ink);border-radius:20px;background:#fff;padding:6px 11px;font:800 13px/1.1 Nunito,sans-serif;color:var(--ink);cursor:pointer}.evS button[aria-pressed=true]{background:var(--sun)}
body.ev #iT button:not([aria-pressed=true]){display:none}@media(max-width:380px){body[data-z=range]:not(.aim) #pos{width:246px}}
@media(max-height:520px){.nav #bEv{min-height:52px;padding:4px 12px}#bEv .evI{width:40px;height:40px}#bEv svg{width:30px;height:30px}#bEv .ctx b{font-size:21px}#mrH{left:12px;right:auto;top:auto;bottom:12px;width:min(236px,28%)}#mrH b{font-size:16px}#mrH span{font-size:12px}.mrL{max-height:46vh}#trAv b{font-size:18px}}
.tro{display:grid;gap:11px}.trH{display:grid;grid-template-columns:auto 1fr;gap:15px;align-items:center;background:#16324a;color:#fff;border-radius:18px;padding:12px 16px}.trH>div:first-child{display:grid;justify-items:center;line-height:1}.trH>div:first-child span{display:grid;place-items:center;width:52px;height:52px;border-radius:50%;background:#ffc93c;border:2.5px solid #0a1a28}.trH>div:first-child b{font-size:30px;margin-top:5px}.trH>div:last-child{display:grid;gap:6px;text-align:left}.trH small{font:800 13px/1.25 Nunito,sans-serif}.trH>div:last-child b{font:400 19px/1.1 "Lilita One",Nunito,sans-serif}.trB{height:13px;border-radius:8px;background:#ffffff2e;overflow:hidden}.trB i{display:block;height:100%;border-radius:8px;background:var(--sun)}
.trP{display:grid;grid-template-columns:repeat(5,1fr);gap:6px}.trP button{display:grid;justify-items:center;gap:4px;border:2.5px solid #16324a30;border-radius:14px;background:#fff;padding:8px 2px 6px;color:var(--ink);cursor:pointer;font:inherit;min-width:0}.trP button[aria-pressed=true]{border-color:var(--ink);background:#fff1c9}.trP i{width:32px;height:32px;border-radius:50%;border:2.5px solid var(--ink);box-sizing:border-box}.trP.es i{height:15px;border-radius:9px;width:80%;margin:8px 0}.trP small{font:800 12px/1.1 Nunito,sans-serif}.trP [data-no]{background:#eef0ec}.trP [data-no] i{opacity:.4}
.trL{display:grid;gap:6px}.trL>div{display:flex;align-items:center;gap:11px;text-align:left;border:2.5px solid #16324a26;border-radius:14px;background:#ffffffa0;padding:7px 12px 7px 9px}.trL>.si{border-color:var(--ink);background:#fff}.trL>div>div{flex:1;min-width:0;display:grid;gap:1px}.trL b{font:400 17px/1.08 "Lilita One",Nunito,sans-serif}.trL small{font:700 13px/1.25 Nunito,sans-serif}.trL em{font:900 14px/1 Nunito,sans-serif;font-style:normal}.trL .si em{color:#2f8f4a;font-size:18px}
"""
rep("#pruB{position:fixed;",CSS+"body:not(.menu) #pruB{left:10px;top:calc(63px + env(safe-area-inset-top));transform:none;font-size:9.5px;padding:1px 6px 2px}#pruB{position:fixed;")
# ---------- perfil: pestaña de trofeos, también sin nombre puesto ----------
rep("CP.me=CP.tab==='y'||CP.tab==='f';","CP.me=CP.tab==='y'||CP.tab==='f'||CP.tab==='t';")
rep("(c.me?[['y','Perfil'],['f','Amigos']]:","(c.me?[['y','Perfil'],['t','Trofeos'],['f','Amigos']]:")
rep(" if(c.tab!=='w'&&!ME()){put("," if(c.tab==='t'){put(trHtml());return}\n if(c.tab!=='w'&&!ME()){put(")
rep("const pr=await api('profile',{p_code:ME()});put(profHtml(pr)+","const pr=await api('profile',{p_code:ME()});trPerfil(pr.stats);put(profHtml(pr)+")
# ---------- partida: el evento no cuenta para nada y no pisa la vuelta a medias ----------
rep("||RND.xr||pruOn())RND.real=0;","||RND.xr||RND.ev||pruOn())RND.real=0;")
rep("function setZone(z){if(XM&&!RND.xr){","function setZone(z){if(RND.ev&&z!=='hole')endEv();if(XM&&!RND.xr&&!(RND.ev&&RND.ev.o)){")
rep("if(!RND.imp&&!RND.xr)body.remove('lockI','imp','xr');","if(!RND.imp&&!RND.xr&&!RND.ev)body.remove('lockI','imp','xr','ev');")
rep("if(cup.lt)cup.lt.visible=!!RND.xr;HN=n||HN;","if(cup.lt)cup.lt.visible=!!(RND.xr||RND.ev&&RND.ev.o);HN=n||HN;")
rep("if(RND.all&&!RND.sc.length)cfg.cur=null;","if(RND.all&&!RND.sc.length&&!RND.ev)cfg.cur=null;")
rep("setClub(c)}\nfunction holeNext(){","setClub(c)}\nfunction holeNext(){")
rep(" cfg.club=c;pose();if(c===8&&max<8&&TB&&bsAt(D)>1){"," if(RND.ev&&RND.ev.k!=null)c=RND.ev.k;\n cfg.club=c;pose();if(!RND.ev&&c===8&&max<8&&TB&&bsAt(D)>1){")
rep("}else $('iX').textContent=(HO.name?HO.name+'. ':'')+HO.txt;","}else if(RND.ev)$('iX').textContent=LZ(RND.ev.n)+'. '+LZ(RND.ev.d);else $('iX').textContent=(HO.name?HO.name+'. ':'')+HO.txt;")
rep("bk='b'+HN+cfg.tee,old=cfg[bk];if(!old||n<old)cfg[bk]=n;","bk='b'+HN+cfg.tee,nc=RND.ev||RND.xr||pruOn(),old=nc?0:cfg[bk];if(!nc&&(!old||n<old))cfg[bk]=n;")
rep("$('eRt').hidden=RND.all&&!last||HN>200||!!RND.xr;$('tjR').hidden=HN>200||!!RND.xr;","$('eRt').hidden=RND.all&&!last||HN>200||!!RND.xr||!!RND.ev;$('tjR').hidden=HN>200||!!RND.xr||!!RND.ev;")
rep("$('eR').innerHTML=(HN>209?","$('eR').innerHTML=(RND.ev?CO.e:HN>209?")
rep("  if(last){const rk=RND.xr?'rXR'","  if(last&&RND.ev)t=LX('Se acabó: ','All done: ')+g+(q?', '+(q>0?'+':'−')+Math.abs(q):LX(', al par',', level par'))+'.';else if(last){const rk=RND.xr?'rXR'")
rep("RND.all?last?'Otra vuelta':'Al '+hn(HN+1):'Otra vez';","RND.all?last?'Otra vuelta':'Al '+hn(RND.ev?RH()[RND.sc.length]:HN+1):'Otra vez';")
rep("cfg.mst={c:MT.code,st:RND.st};curSave(last);save();","cfg.mst={c:MT.code,st:RND.st};curSave(last);save();trHoyo(n,last);")
rep("function curSave(last){","function curSave(last){if(RND.ev)return;")
rep("const again=()=>{","const again=()=>{if(RND.ev){if(lastH())evGo();else go(RH()[RND.sc.length]);return}")
rep("if(!q||MT||RND.imp||RND.xr)return;tock();cfg.tee=q.dataset.t;","if(!q||MT||RND.imp||RND.xr||RND.ev)return;tock();cfg.tee=q.dataset.t;")
rep("function menu(){tuEnd();endMatch();if(RND.imp)endImp();if(RND.xr)endReto();","function menu(){tuEnd();endMatch();if(RND.imp)endImp();if(RND.xr)endReto();if(RND.ev)endEv();MRA=null;mrUI();")
rep("if(RND.xr){retoHole(last,e,hn);return}const o=await flush();","if(RND.xr){retoHole(last,e,hn);return}if(RND.ev){evFin(last,e);return}const o=await flush();")
rep("if(n===4){$('e4n').innerHTML=emb('n');","if(n===4||n===2)evUI();if(n===4){$('e4n').innerHTML=emb('n');")
# solo con el sand: a menos de 70 cm se da por buena, que embocar con ese palo desde ahí es una condena
rep("if(was.mode==='hole'){RD.in=1;sendLive(1);after(1,endHole);return}","if(was.mode==='hole'){RD.in=1;sendLive(1);after(1,endHole);return}\n if(RND.ev&&RND.ev.k!=null&&!o){const d=Math.hypot(q[0]-P.c[0],q[1]-P.c[1]);if(d<.7){RD.n++;RD.h.push({c:club().name,k:'green',to:'Dentro',d});RD.in=1;endHole();toast(LX('Dada','Gimme'),LX('Con el sand y a un palmo: un golpe más y a otra cosa.','Sand wedge from a foot away: one more stroke and move on.'),3200);return}}")
# ganchos de cada golpe
rep("rgStat();if(b.mode==='hole'){word('¡Dentro!');toast(","rgStat();mrGolpe();if(b.mode==='hole'){word('¡Dentro!');toast(")
rep("if(zone==='hole'){res.told=1;holeVerdict();recEnd();return}","if(zone==='hole'){res.told=1;holeVerdict();trGolpe();recEnd();return}")
# ---------- modo pruebas: el evento ----------
rep("const PRU_OK={app:0},","const PRU_OK={app:0,ev:0},")
rep("app: approach de swing Real con el ritmo más suave y la chuleta en la barra */","app: approach de swing Real con el ritmo más suave y la chuleta en la barra · ev: evento de la semana (evi: cuál, para probar) */")
rep("${PRUL.map(([k,t,d])=>`<div><b>${t}</b><button type=\"button\" data-pr=\"${k}\" aria-pressed=\"${pru(k)}\">${pru(k)?'Sí':'No'}</button><small>${d}</small></div>`).join('')}","${PRUL.map(([k,t,d,x])=>`<div><b>${t}</b><button type=\"button\" data-pr=\"${k}\" aria-pressed=\"${pru(k)}\">${pru(k)?'Sí':'No'}</button><small>${d}</small>${x&&pru(k)?x():''}</div>`).join('')}")
rep("PRU[k]=PRU[k]?0:1;pruPon();dr()})});dr()}","PRU[k]=PRU[k]?0:1;pruPon();evUI();dr()});PRUL.forEach(l=>l[4]&&pru(l[0])&&l[4](q,dr))});dr()}")
# ---------- manual ----------
rep("""+'<button type="button" class="go" data-a="range">Al Range</button>'}]})();""","""+'<button type="button" class="go" data-a="range">Al Range</button>'},
 {t:'Trofeos y mini retos',h:()=>F(120,`<rect width="340" height="120" fill="#16324a"/>`+['#dd9455','#c3cfda','#ffc93c','#7fe0ff'].map((c,i)=>`<g transform="translate(${24+i*80} 24) scale(1.650)" fill="${c}" stroke="#fff" stroke-width="1.600" stroke-linejoin="round" stroke-linecap="round"><path d="M8 7H3.500c0 5 2 8 6 8.500M24 7h4.500c0 5-2 8-6 8.500" fill="none"/><path d="M8 4h16v8.500a8 8 0 0 1-16 0z"/><path d="M16 20.500V25M10.500 28h11M12.500 25h7"/></g>`).join('')+['Bronce','Plata','Oro','Diamante'].map((t,i)=>`<text x="${50+i*80}" y="100" text-anchor="middle" class="w">${t}</text>`).join(''))+P('Casi todo lo que haces bien en el campo tiene su trofeo. Los ves en tu perfil, con lo que te falta para el siguiente.')+DL([['Puntos','Bronce 15, plata 30, oro 90 y diamante 300.'],['Premios','Con los puntos se abren bolas y estelas de colores. Son adorno: no dan ni un metro.'],['Mini retos','En el Range, el botón de la diana. Diez pruebas, de hacer sonar un gong a clavar cinco bolas seguidas en línea.']])+TI('Si la estela sale dorada, el golpe ha sido puro. Eso no lo cambia ningún color.')}]})();""")
def en(d):
    global s
    import json
    k=s.index('var D={');cab=s[k:s.index('};',k)];n={a:b for a,b in d.items() if json.dumps(a,ensure_ascii=False)+': ' not in cab};print('ya estaban:',[a for a in d if a not in n])
    s=s[:k]+'var D={'+''.join(json.dumps(a,ensure_ascii=False)+': '+json.dumps(b,ensure_ascii=False)+', ' for a,b in n.items())+s[k+len('var D={'):]
en({"Trofeos":"Trophies","Trofeos y mini retos":"Trophies and mini challenges","Bronce":"Bronze","Plata":"Silver","Oro":"Gold","Diamante":"Diamond","Casi todo lo que haces bien en el campo tiene su trofeo. Los ves en tu perfil, con lo que te falta para el siguiente.":"Almost everything you do well on the course has a trophy. They are in your profile, along with what you need for the next one.","Puntos":"Points","Bronce 15, plata 30, oro 90 y diamante 300.":"Bronze 15, silver 30, gold 90 and diamond 300.","Premios":"Prizes","Con los puntos se abren bolas y estelas de colores. Son adorno: no dan ni un metro.":"Points unlock coloured balls and trails. They are just for show: not a single extra yard.","Mini retos":"Mini challenges","En el Range, el botón de la diana. Diez pruebas, de hacer sonar un gong a clavar cinco bolas seguidas en línea.":"On the Range, the target button. Ten challenges, from ringing a gong to hitting five balls in a row dead on line.","Si la estela sale dorada, el golpe ha sido puro. Eso no lo cambia ningún color.":"If the trail comes out gold, the shot was pure. No colour changes that.","Retos del range":"Range challenges","Evento de la semana":"Event of the week","Tres hoyos con una norma rara, distinta cada semana. Sale en Jugar. Aquí eliges cuál quieres probar:":"Three holes with a silly rule, a different one every week. It shows up in Play. Pick the one you want to try:"})
# ---------- código nuevo ----------
i=s.index("/* 3 toques seguidos en Manual: abre el modo pruebas */");s=s[:i]+js+s[i:]
k=s.index("window.lab={newMatch");f=s.index("\n",k);s=s[:f]+"\nObject.assign(window.lab,{TRO,TRV,PREM,MRET,EVS,EST,trHtml,trMira,trPts,trTick,mrLista,mrPon,mrGolpe,evGo,endEv,evE,evUI,premPon,PRU,PRU_OK,pru,pruOpen,pruPon,enter});Object.defineProperty(window.lab,'MRA',{get:()=>MRA});"+s[f:]
open('/home/claude/golf/index.html','w',encoding='utf-8').write(s);print(len(s))
