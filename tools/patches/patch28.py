# v1.5 (parte 2): opciones de partida
from patch27 import P27 as s
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("let MT=null,FR=[],frK='';","""let MT=null,FR=[],frK='';
/* ---------- Formatos ----------
   side: pareja (stroke) o equipo (1 rojos, 2 azules); slot: puesto dentro del equipo. En match y Ryder cada cruce se decide a hoyos ganados; por parejas cuenta la mejor bola */
const TCOL={1:'#ff5a3c',2:'#3f8fe0'},TNAM={1:'Rojos',2:'Azules'},WIND={1:['Flojo',2,7],2:['Medio',11,8],3:['Fuerte',22,10]},SWING={easy:'Fácil',mid:'Normal',real:'Real'},FMT={stroke:'Stroke',match:'Match',ryder:'Ryder'};
const teamed=m=>m.fmt&&(m.fmt!=='stroke'||m.pairs),mLen=m=>m.hole?1:CO[m.course||'b'].hs.length,whoN=e=>e.me?'Tú':e.name,sideN=E=>{const n=[...E].sort((a,b)=>b.me-a.me).map(whoN);return n.length>1?n.join(' y '):n[0]||'Libre'},ofS=(m,s)=>m.entries.filter(e=>e.side===s).sort((a,b)=>a.slot-b.slot);
const bestB=(E,i)=>E.length&&E.every(e=>e.sc.length>i)?Math.min(...E.map(e=>e.sc[i])):null;
/* estado de un cruce: d > 0 gana el primero; n hoyos jugados; fin si está decidido */
function duel(m,A,B){const L=mLen(m);let d=0,n=0,fin=0;if(!A.length||!B.length)return{d,n,fin,no:1};for(let i=0;i<L;i++){const a=bestB(A,i),b=bestB(B,i);if(a===null||b===null)break;d+=Math.sign(b-a);n++;if(Math.abs(d)>L-n){fin=1;break}}if(n===L)fin=1;return{d,n,fin,left:L-n}}
function duelT(m,A,B){const q=duel(m,A,B);if(q.no)return'Falta rival';if(!q.n)return[...A,...B].some(e=>e.sc.length)?'Esperando a los demás':'Sin empezar';const w=sideN(q.d>0?A:B),k=Math.abs(q.d),yo=/^Tú$/.test(w);if(q.fin)return!q.d?'Empate':`${w} ${yo?'ganas':/ y /.test(w)?'ganan':'gana'} ${q.left?k+' y '+q.left:'por '+k}`;return(q.d?`${w}, ${k} arriba`:'Empatados')+' tras '+q.n}
const crosses=m=>{const a=ofS(m,1),b=ofS(m,2),k=m.pairs?2:1,n=Math.ceil(Math.max(0,...[...a,...b].map(e=>e.slot))/k),o=[];for(let i=0;i<n;i++){const f=E=>E.filter(e=>Math.ceil(e.slot/k)===i+1);o.push([f(a),f(b)])}return o};
const half=v=>v%1?(v>1?Math.floor(v):'')+'½':String(v);
function ryderP(m){let a=0,b=0;for(const[A,B]of crosses(m)){const q=duel(m,A,B);if(q.no||!q.n)continue;if(q.d>0)a++;else if(q.d<0)b++;else{a+=.5;b+=.5}}return[a,b]}
/* parejas a golpes: suma de la mejor bola en los hoyos que ya han jugado los dos */
const pairsOf=m=>[...new Set(m.entries.map(e=>e.side))].map(s=>{const E=ofS(m,s);let t=0,n=0;for(let i=0;i<mLen(m);i++){const v=bestB(E,i);if(v===null)break;t+=v;n++}return{s,E,t,n,fin:n===mLen(m)}}).sort((a,b)=>b.fin-a.fin||(a.fin?a.t-b.t:b.n-a.n)||a.s-b.s);
const myX=m=>{const e=m.entries.find(q=>q.me);return e&&crosses(m).find(c=>c.some(E=>E.includes(e)))};
/* una línea con cómo va la partida, para la presentación y el final de cada hoyo */
function mLine(m){if(!teamed(m))return'';if(m.fmt==='stroke')return pairsOf(m).filter(p=>p.n).map((p,i)=>`${sideN(p.E)} ${p.t}${p.fin?'':' tras '+p.n}`).join('  ·  ');const x=myX(m),t=x?duelT(m,...x):'';if(m.fmt==='match')return t;const[a,b]=ryderP(m);return`Rojos ${half(a)}, Azules ${half(b)}. ${t}`}
const mInfo=m=>[teamed(m)||m.fmt!=='stroke'?FMT[m.fmt||'stroke']+(m.pairs?' por parejas':''):'Stroke',m.wind?'viento '+WIND[m.wind][0].toLowerCase():'',m.swing?'swing '+SWING[m.swing].toLowerCase():''].filter(Boolean).join(', ');
const HELP={stroke:['Gana quien haga menos golpes.','En cada hoyo cuenta la mejor bola de la pareja. Gana la pareja que menos sume.'],match:['Uno contra uno. Gana quien se lleve más hoyos.','Dos contra dos, a mejor bola. Gana la pareja que se lleve más hoyos.'],ryder:['Rojos contra azules. Cada uno se cruza con un rival y cada cruce vale un punto.','Rojos contra azules, en cruces de dos contra dos a mejor bola. Cada cruce vale un punto.']};""")
# ver a los demás con el color de su equipo
r("return{...q,col:FCOLS[i%8],at:a?a.at:0}});frK=k;frBalls()","const col=MT.fmt==='match'||MT.fmt==='ryder'?TCOL[q.side]||FCOLS[i%8]:FCOLS[i%8];const mt=frB[i].children[0].material;mt.color.set(col);mt.emissive.set(col);frT[i].style.background=col;return{...q,col,at:a?a.at:0}});frK=k;frBalls()")
# jugar: recorrido, viento y dificultad de la partida
a=s.index("let keepTee=null;");b=s.index("const standing=m=>")
s=s[:a]+"""const restore=()=>{if(!cfg.keep)return;cfg.tee=cfg.keep.tee;cfg.assist=cfg.keep.assist;cfg.keep=null;save();apply()};
async function playMatch(code){const j=await api('match_join',{p_code:ME(),p_match:code,p_rid:uid(),p_assist:cfg.assist});if(j.total!=null){cpOpen(j.group?'g':'d',j.group&&j.group.code);return}
 if(!cfg.keep)cfg.keep={tee:cfg.tee,assist:cfg.assist};cfg.tee=j.tee;if(j.swing)cfg.assist=j.swing;apply();const{rid,sc,total,st,sth,shots,...m}=j;MT={...m,course:m.course||'b',st:st&&sth?{...st,hole:sth,rec:shots}:null};body.toggle('lockA',!!j.swing);
 FR=[];frK='';RND.all=j.hole?0:1;RND.c=MT.course;RND.sc=[...sc];RND.st=sc.map((_,i)=>(cfg.mst&&cfg.mst.c===j.code&&cfg.mst.st[i])||{p:0,g:0,d:0,u:0});RND.recs={};RND.rid=rid;RND.real=1;RND.seed=j.seed;RND.w=seeded(j.seed+'w',()=>Golf.windNew());if(j.wind)RND.w.v=WIND[j.wind][1]+WIND[j.wind][2]*clamp((RND.w.v-3)/29);RND.pre=1;cpClose();go(j.hole||RH()[sc.length])}
const endMatch=()=>{if(!MT)return;CP.tee=MT.tee;CP.hole=MT.hole||CP.hole;CP.m=MT.hole?'h':MT.course;MT=null;FR=[];frBalls();frTags();body.remove('lockA');restore()};
"""+s[b:]
r("let t=last?standing(m)","let t=last?standing(m)") if 0 else None
r("const t=last?standing(m):m.entries.filter(","const t=teamed(m)?mLine(m):last?standing(m):m.entries.filter(")
r("const all=RND.all&&RND.sc.length===9;m=await api('match_new',{p_code:ME(),p_group:null,p_hole:all?null:HN,","const all=RND.all&&RND.sc.length===RH().length;m=await api('match_new',{p_code:ME(),p_group:null,p_course:RND.c,p_hole:all?null:HN,")
r("`Te reto en Golfinger: ${t} golpes en los segundos nueve del Centro Nacional. ¿Me ganas?`","`Te reto en Golfinger: ${t} golpes en ${CO[m.course||RND.c].l} del Centro Nacional. ¿Me ganas?`")
r("m={code:MT.code,hole:MT.hole}","m={code:MT.code,hole:MT.hole,course:MT.course}")
# presentación del hoyo
r("if(MT){const e=MT.entries.filter(","if(MT&&teamed(MT)){const x=MT.fmt!=='stroke'&&myX(MT),me=MT.entries.find(e=>e.me),op=x?x.find(E=>!E.includes(me)):[];$('iX').textContent=FMT[MT.fmt]+(MT.pairs?' por parejas':'')+(MT.fmt==='ryder'?', con los '+TNAM[me.side]:'')+(op&&op.length?', contra '+sideN(op):'')+'. '+(MT.entries.some(e=>e.sc.length)?mLine(MT):HO.txt)}else if(MT){const e=MT.entries.filter(")
# tablas: 1-9, 10-18, los 18 o un hoyo
r("const CP={tab:'g',g:null,v:'p',m:'r',hole:16,","const CP={tab:'g',g:null,v:'p',m:cfg.last?cfg.last.c||'b':'a',hole:1,")
r("mName=m=>m.hole?'Hoyo '+m.hole:'Los nueve';","mName=m=>m.hole?'Hoyo '+m.hole:CO[m.course||'b'].n;")
r("const parOf=h=>h?HOLES[h].par:PAR,score=(v,h)=>`<b class=\"big\">${v}</b><small>${toPar(v-parOf(h))}</small>`;","const parOf=(h,c)=>h?HOLES[h].par:parC(c||'b'),score=(v,h)=>`<b class=\"big\">${v}</b><small>${toPar(v-parOf(h,CP.m))}</small>`,chipsH=o=>`<div class=\"hl\">${HL.map(h=>btn(`data-h=\"${h}\"`,o===h,h)).join('')}</div>`;")
r("<div class=\"fl\"><div class=\"sg\">${btn('data-m=\"r\"',CP.m==='r','Vuelta')}${btn('data-m=\"h\"',CP.m==='h','Por hoyo')}</div><div class=\"sg\">","<div class=\"sg\">${[['a','1 a 9'],['b','10 a 18'],['c','Los 18'],['h','Un hoyo']].map(([k,t])=>btn(`data-m=\"${k}\"`,CP.m===k,t)).join('')}</div>${CP.m==='h'?chipsH(CP.hole):''}<div class=\"fl\"><div class=\"sg\">")
a=s.index("</div></div>${CP.m==='h'?`<div class=\"hl\">");b=s.index("const rows=(b,h)=>")
s=s[:a]+"</div></div>`;\n"+s[b:]
r("h?'Juega el hoyo '+h:'Juega los nueve seguidos'","h?'Juega el hoyo '+h:'Juega '+CO[CP.m].l+' seguidos'")
r("p_tee:tee,p_days:c.days||null})","p_tee:tee,p_days:c.days||null,p_course:hole?'b':c.m})")
# ficha de cada partida
a=s.index("const matchCard=m=>");b=s.index("function cpOpen(tab,g)")
s=s[:a]+r"""const started=e=>e.sc.length>0||e.total!=null,joinB=(m,s,t,c='')=>btn(`data-side="${s}" data-mc="${m.code}"`,0,t,'jb '+c);
/* equipos, cruces y resultado de la partida */
function teamCard(m){const me=m.entries.find(e=>e.me),can=!me||!started(me),cap=m.fmt==='ryder'?12:m.pairs?2:1;
 const li=(E,c)=>E.map(e=>`<span class="${e.me?'me':''}">${hx(whoN(e))}${e.total!=null?'':e.sc.length?`<small>lleva ${e.sc.length}</small>`:''}</span>`).join('');
 if(m.fmt==='stroke'){const P_=pairsOf(m),used=P_.map(p=>p.s);let f=1;while(used.includes(f))f++;return`<ol class="en">${P_.map(p=>`<li class="${p.E.some(e=>e.me)?'me':''}"><span>${hx(sideN(p.E))}</span><span>${p.n?`<b>${p.t}</b> <small>${p.fin?toPar(p.t-parOf(m.hole,m.course)):'tras '+p.n}</small>`:p.E.length<2&&can&&!p.E.some(e=>e.me)?joinB(m,p.s,'Unirme'):'<small>'+(p.E.length<2?'falta uno':'sin empezar')+'</small>'}</span></li>`).join('')}</ol>${can&&(!me||ofS(m,me.side).length>1)&&f<=12?joinB(m,f,'+ Nueva pareja','w'):''}`}
 const box_=s=>{const E=ofS(m,s);return`<div class="tm" style="--c:${TCOL[s]}"><b>${TNAM[s]}</b>${li(E)}${can&&E.length<cap&&(!me||me.side!==s)?joinB(m,s,me?'Cambiarme':'Unirme'):!E.length?'<small>Nadie todavía</small>':''}</div>`};
 const X=crosses(m),[pa,pb]=m.fmt==='ryder'?ryderP(m):[0,0];
 return(m.fmt==='ryder'&&X.length?`<div class="ry"><b class="big" style="color:${TCOL[1]}">${half(pa)}</b><span>${X.every(x=>{const q=duel(m,...x);return q.no||q.fin})?'Final':'Puntos'}</span><b class="big" style="color:${TCOL[2]}">${half(pb)}</b></div>`:'')+`<div class="ts2">${box_(1)}${box_(2)}</div>`+(X.length?`<ul class="xs">${X.map(x=>`<li>${m.fmt==='ryder'?`<span>${hx(sideN(x[0]))} <i>contra</i> ${hx(sideN(x[1]))}</span>`:''}<b>${hx(duelT(m,...x))}</b></li>`).join('')}</ul>`:'')}
const matchCard=m=>{const me=m.entries.find(e=>e.me),fin=me&&me.total!=null,tm=teamed(m),go_=tm&&!me?'':!me?'Jugar':fin?'':started(me)?'Seguir':'Jugar';return`<div class="mc"><div class="mh"><b>${mName(m)}</b>${dot(m.tee)}<small>${m.group?'':'Reto de '+hx(m.by||'alguien')+', '}${ago(m.at)}</small></div>${m.group&&(tm||m.wind||m.swing)?`<p class="mi">${mInfo(m)}</p>`:''}${tm?teamCard(m):m.entries.length?`<ol class="en">${m.entries.map(e=>`<li class="${e.me?'me':''}"><span>${hx(whoN(e))}</span><span>${e.total!=null?`<b>${e.total}</b> <small>${toPar(e.total-parOf(m.hole,m.course))}</small>`:e.sc.length?`<small>lleva ${e.sc.length} ${e.sc.length===1?'hoyo':'hoyos'}</small>`:'<small>jugando</small>'}</span></li>`).join('')}</ol>`:'<p class="mt">Nadie la ha jugado aún.</p>'}<div class="ma">${btn(`data-inv="${m.code}" data-t="${hx(mName(m)+', '+mInfo(m))}"`,0,'Enviar enlace','lnk')}${tm&&me&&!started(me)?btn(`data-out="${m.code}"`,0,'Borrarme','lnk'):''}${go_?btn(`data-play="${m.code}"`,0,go_,'pill pl'):''}</div></div>`};
"""+s[b:]
# crear partida
a=s.index("function newMatch(g){");b=s.index("function newGroup(){")
s=s[:a]+r"""function newMatch(g){const o=Object.assign({c:'a',hole:1,fmt:'stroke',pairs:false,wind:2,swing:'mid'},cfg.nm,{tee:cfg.tee}),sg=(k,L,v)=>`<div class="sg">${L.map(([a,t])=>btn(`data-o="${k}" data-x="${a}"`,String(v)===String(a),t)).join('')}</div>`,row=(t,h)=>`<div class="or2"><span>${t}</span>${h}</div>`,
 dr=()=>{const y=$('bxI').scrollTop;box(`<h2 class="big">Nueva partida</h2><div class="op">${row('Recorrido',sg('c',[['a','1 a 9'],['b','10 a 18'],['c','Los 18'],['h','Un hoyo']],o.c))}${o.c==='h'?chipsH(o.hole):''}${row('Formato',sg('fmt',[['stroke','Stroke'],['match','Match'],['ryder','Ryder']],o.fmt)+sg('pairs',[[false,'Individual'],[true,'Por parejas']],o.pairs))}<p class="hp">${HELP[o.fmt][+o.pairs]}</p>${row('Viento',sg('wind',[[1,'Flojo'],[2,'Medio'],[3,'Fuerte']],o.wind))}${row('Dificultad del swing',sg('swing',[['easy','Fácil'],['mid','Normal'],['real','Real']],o.swing))}<div class="ts"><span>Barras</span><div class="dots">${TEES.map(t=>`<button type="button" data-t="${t}" style="background:${CARD[t]}" aria-label="Barras ${t}" aria-pressed="${o.tee===t}"></button>`).join('')}</div></div></div><p class="er" role="alert"></p><div class="cta"><button class="pill x">Cancelar</button><button class="pill big go">Crear</button></div>`,q=>{q.scrollTop=y;q.onclick=async e=>{const z=e.target.closest('button');if(!z)return;const d=z.dataset;tock();if(z.classList.contains('x')){q.onclick=null;unbox()}else if(d.o){o[d.o]=d.o==='pairs'?d.x==='true':d.o==='wind'?+d.x:d.x;dr()}else if(d.h){o.hole=+d.h;dr()}else if(d.t){o.tee=d.t;dr()}else if(z.classList.contains('go')){busy(1);try{const{tee,...k}=o;cfg.nm=k;save();await api('match_new',{p_code:ME(),p_group:g,p_hole:o.c==='h'?o.hole:null,p_course:o.c==='h'?'b':o.c,p_tee:o.tee,p_fmt:o.fmt,p_pairs:o.pairs,p_wind:o.wind,p_swing:o.swing});q.onclick=null;unbox();CP.v='p';cpDraw()}catch(x){q.querySelector('.er').textContent=x.message}busy(0)}}})};dr()}
"""+s[b:]
r("d.hole?`Juega conmigo en Golfinger: hoyo ${d.hole}, mismo viento y mismas banderas.`:'Juega conmigo en Golfinger: los segundos nueve del Centro Nacional, mismo viento y mismas banderas.'","`Juega conmigo en Golfinger. ${d.t}. Mismo viento y mismas banderas para todos.`")
r(" if(has('tab')){"," if(has('side')){busy(1);try{await api('match_join',{p_code:ME(),p_match:d.mc,p_rid:uid(),p_assist:cfg.assist,p_side:+d.side});cpDraw()}catch(x){note(x.message);cpDraw()}busy(0)}else if(has('out')){busy(1);try{await api('match_leave',{p_code:ME(),p_match:d.out});cpDraw()}catch(x){note(x.message)}busy(0)}else if(has('inv'))shareBox('Enviar partida','Quien abra el enlace juega esta misma partida.',`Juega conmigo en Golfinger. ${d.t}. Mismo viento y mismas banderas para todos.`,WEB+'?d='+d.inv);\n else if(has('tab')){")
import re
i=s.index("\n else if(has('inv'))shareBox('Enviar partida'",s.index("else if(has('tab')){"));j=s.index("\n else if(has('ginv'))",i);s=s[:i]+s[j:]
# enlaces
r("play=async()=>{busy(1);try{await playMatch(m.code);unbox()}","play=async()=>{busy(1);try{if(teamed(m)&&m.group){await api('group_join',{p_code:ME(),p_group:m.group.code});unbox();CP.v='p';cpOpen('g',m.group.code)}else{await playMatch(m.code);unbox()}}")
r("<p>${mName(m)} del Centro Nacional, barras ${m.tee}.","<p>${mName(m)} del Centro Nacional, barras ${m.tee}.${m.group&&(teamed(m)||m.wind)?' '+mInfo(m)+'.':''}")
r("autocomplete=\"off\"","autocomplete=\"off\"",s.count("autocomplete=\"off\""))
r("menu();apply();fonts.then(layout);openLink();flush();","if(cfg.keep){cfg.tee=cfg.keep.tee;cfg.assist=cfg.keep.assist;cfg.keep=null;save()}menu();apply();fonts.then(layout);openLink();flush();")
# estilos
r(".hl{display:grid;","""#bxI:has(.op){width:min(440px,100%)}.op{display:grid;gap:11px;text-align:left}.or2{display:grid;gap:5px;font-size:15px}.or2 .sg+.sg{margin-top:1px}#bxI .hp{font-size:14.500px;text-align:center;min-height:2.7em;display:grid;align-content:center}#bxI .ts{font-size:15px}#bx .sg button{font-size:14.500px;min-height:38px;padding:0 3px}
.mi{margin:-3px 0 0;font-size:14px;line-height:1.3}.ts2{display:grid;grid-template-columns:1fr 1fr;gap:8px}.tm{border:2.5px solid var(--ink);border-radius:12px;padding:6px 8px 8px;display:grid;gap:3px;align-content:start;border-top:9px solid var(--c);min-width:0}.tm>b{font-size:14px}.tm>span{font-size:16px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:6px;min-width:0;overflow-wrap:anywhere;border-radius:7px;padding:1px 5px;margin:0 -5px}.tm>span.me{background:#dff3ff}.tm small{font-size:13px;white-space:nowrap}
#cmp .jb{border:2.5px solid var(--ink);border-radius:11px;background:#8fe06a;min-height:40px;font-size:15px;padding:0 12px}#cmp .jb:active{background:var(--sun)}.tm .jb{margin-top:4px}#cmp .jb.w{width:100%}.en li{align-items:center}
.ry{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;text-align:center;gap:8px}.ry b{font-size:40px;line-height:1;font-weight:400}.ry span{font-size:14px}.xs{list-style:none;margin:0;padding:0;display:grid;gap:6px;font-size:15px;text-align:center}.xs li{display:grid;line-height:1.3}.xs li+li{border-top:2px solid #16324a18;padding-top:6px}.xs i{font-style:normal;font-size:13px}
body.lockA .seg[data-k=assist]{opacity:.45;pointer-events:none}
.hl{display:grid;""")
r(".fl .dots{grid-column:1/-1;justify-content:center;gap:16px}",".fl{align-items:center}.fl .dots{justify-content:center;gap:11px}")
r(".nav #hv button{display:block;",".nav #hv button{display:block;background:#fffdf6;")
r(".nav #hv button{display:block;background:#fffdf6;min-height:40px;padding:0 4px;text-align:center;transform:none;box-shadow:none;font-size:14px}",".nav #hv button{display:block;background:#fffdf6;min-height:40px;padding:0 4px;text-align:center;transform:none;box-shadow:none;font-size:14px}.nav #hv [aria-pressed=true]{background:var(--sun)}@media(max-height:760px) and (min-height:521px){#menu:has(#m3:not([hidden])) #logo>svg{display:none}}@media(max-height:520px){#menu:has(#m3:not([hidden])) #mNow{left:26%}}")
r("querySelectorAll('.seg').forEach","querySelectorAll('.seg[data-k]').forEach",2)
r("S.ph='rp';body.remove('aim','fly','sw');","S.ph='rp';$('word').classList.remove('go');body.remove('aim','fly','sw');")
r('Juega un hoyo o los nueve y, al acabar,','Juega un hoyo o una vuelta y, al acabar,')
open('index.html','w').write(s);print(len(s))
