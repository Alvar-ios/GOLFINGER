# patch95: vuelta a medias, repeticiones, marcador de Match/Ryder, burbujas, ajustes, menú Jugar y arreglos
import re
s=open('/home/claude/golf/v95.html').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:120])
    s=s.replace(a,b)

# ---------- 1. Vuelta a medias ----------
rep("if(MT&&RND.all)cfg.mst={c:MT.code,st:RND.st};save();afterHole(fin||last);",
    "if(MT&&RND.all)cfg.mst={c:MT.code,st:RND.st};curSave(last);save();afterHole(fin||last);")
rep("const again=()=>{",
r"""/* vuelta a medias: se guarda al acabar cada hoyo; si el móvil cierra la web, se sigue desde el hoyo siguiente */
function curSave(last){if(!RND.all||last||MT||RND.duel){if(last||MT)cfg.cur=null;return}cfg.cur={c:RND.c,sc:[...RND.sc],st:[...RND.st],rid:RND.rid,seed:RND.seed,w:RND.w,real:RND.real?1:0,xr:RND.xr?1:0,imp:RND.imp?1:0,tee:cfg.tee,d:Date.now()}}
function curOk(q){return q&&Date.now()-q.d<7*864e5&&CO[q.c]&&q.sc.length&&q.sc.length<CO[q.c].hs.length&&!(q.xr&&!retoOn())}
function curUI(){const q=cfg.cur,w=$('curW');if(!w)return;const ok=curOk(q);if(q&&!ok){cfg.cur=null;save()}w.hidden=!ok;if(!ok)return;const L=(a,b)=>cfg.lang==='es'?a:b,hs=CO[q.c].hs,par=q.sc.reduce((a,b,i)=>a+b-HOLES[hs[i]].par,0);
 $('curT').textContent=L('Sigue tu vuelta','Resume your round');$('curS').textContent=(q.xr?L('Reto Navideño','Christmas Challenge'):q.imp?'The Challenge':PED(q.c)?'Pedreña':VAL(q.c)?'Valderrama':'Centro Nacional')+' · '+L('hoyo ','hole ')+hn(hs[q.sc.length])+' · '+(par?(par>0?'+':'−')+Math.abs(par):L('al par','level'))}
function curGo(){const q=cfg.cur;if(!curOk(q)||wiping)return;tock();if(q.imp||q.xr){if(!cfg.keep)cfg.keep={tee:cfg.tee,assist:cfg.assist,wind:cfg.wind}}
 cfg.tee=q.tee;if(q.imp){cfg.assist='real';cfg.wind=1;cfg.campo=q.c==='r'?'p':'n'}else if(q.xr){cfg.assist='mid';cfg.wind=1}OPT.wr=0;apply();endMatch();
 Object.assign(RND,{all:1,c:q.c,sc:[...q.sc],st:[...q.st],rid:q.rid,seed:q.seed,w:q.w,real:q.real,xr:q.xr,imp:q.imp,recs:{},pre:1,duel:null});
 if(q.imp){body.add('lockI');body.add('imp');duskSet(1)}if(q.xr){body.add('lockI','xr');iceSky(1);try{gritoLoad()}catch(e){}}
 go(RH()[RND.sc.length],$('curS'))}
const again=()=>{""")
rep("C16.set(HN);setZone('hole');if(!CARD[cfg.tee])cfg.tee='amarillas';RD={n:0,h:[],rec:[]};",
    "C16.set(HN);setZone('hole');if(!CARD[cfg.tee])cfg.tee='amarillas';if(RND.all&&!RND.sc.length)cfg.cur=null;RD={n:0,h:[],rec:[]};")
rep('    <button id="bJug" class="pill one">',
    '    <div id="curW" hidden><button id="bCur" class="pill"><span class="ctx"><b class="big" id="curT"></b><small id="curS"></small></span><span class="pl" aria-hidden="true">▶</span></button><button id="bCurX" class="pill" aria-label="Dejar la vuelta">✕</button></div>\n    <button id="bJug" class="pill one"><i class="bub" id="jgR" hidden></i>')
rep("$('bJug').onclick=()=>{tock();page(4)};",
    "$('bJug').onclick=()=>{tock();page(4)};$('bCur').onclick=curGo;$('bCurX').onclick=()=>{tock();const L=(a,b)=>cfg.lang==='es'?a:b;box(`<h2 class=\"big\">${L('¿Dejar la vuelta?','Drop the round?')}</h2><p>${L('Se borra la vuelta que llevas a medias.','The round you had going is deleted.')}</p><div class=\"cta\"><button class=\"pill x\">${L('Volver','Back')}</button><button class=\"pill big go\">${L('Dejarla','Drop it')}</button></div>`,q=>{q.querySelector('.x').onclick=()=>{tock();unbox()};q.querySelector('.go').onclick=()=>{tock();cfg.cur=null;save();curUI();unbox()}})};")

# ---------- 7. Reto imposible: viento fuerte y cielo de ocaso que no se cuela ----------
rep("RND.seed=Math.random()*2147483646|0;RND.w=seeded(RND.seed+'w',()=>Golf.windNew());",
    "RND.seed=Math.random()*2147483646|0;RND.w=seeded(RND.seed+'w',()=>Golf.windNew());if(RND.imp)RND.w.v=24+8*clamp((RND.w.v-3)/29);")
rep("function startHole(n){Golf.freeze(RND.xr?1:0);",
    "function startHole(n){if(!RND.imp&&SS.value)duskSet(0);if(RND.imp&&!SS.value)duskSet(1);if(!RND.imp&&!RND.xr)body.remove('lockI','imp','xr');Golf.freeze(RND.xr?1:0);")

# ---------- 4. Al terminar, al menú principal ----------
rep("$('iB').onclick=$('eM').onclick=()=>{tock();wipe(()=>{menu();page(3)})};",
    "$('iB').onclick=()=>{tock();wipe(()=>{menu();page(3)})};$('eM').onclick=()=>{tock();wipe(()=>{menu();page(1)})};")
rep("wipe(()=>{closeCard();menu();page(3)})","wipe(()=>{closeCard();menu();page(1)})")
rep("const p=zone==='hole'?3:2;b=null;menu();page(p)","const p=zone==='hole'?1:2;b=null;menu();page(p)")

# menú: vuelta a medias, burbujas y marcador
rep("if(XM){iceSky(1);if(cup.lt)cup.lt.visible=true}}","if(XM){iceSky(1);if(cup.lt)cup.lt.visible=true}curUI();mbUI();setTimeout(()=>pend(),900)}")

# ---------- 2. Repeticiones ----------
# 2.1 la subida del palo: se guardan los últimos 2,4 s antes del golpe
a=s.index("function srTick(dt){if(!SR.on)return;")
i1=s.index(" SR.t+=dt;const rv=rig.visible,a=new Float32Array(",a)
i2=s.index(" SR.f.push(a);\n",a)
body_=s[i1:i2]
assert "a[i++]=SR.t;" in body_
snap=body_.replace(" SR.t+=dt;const rv=","function srSnap(t){const rv=").replace("a[i++]=SR.t;","a[i++]=t;")+" return a}\n"
s=s[:a]+snap+"""function srPre(){const P=SR.pre||(SR.pre=[]);if(GE||RP||!rig.visible||!(S.ph==='addr'||S.ph==='aim')||body.contains('menu')){P.length=0;return}if(P.length&&SR.clk-P[P.length-1][0]<1/31)return;P.push(srSnap(SR.clk));while(P.length&&SR.clk-P[0][0]>2.4)P.shift()}
function srTick(dt){SR.clk=(SR.clk||0)+dt;if(!SR.on){srPre();return}if(!b||SR.f.length>=SR.mx){srStop();return}
 SR.t+=dt;SR.f.push(srSnap(SR.t));
"""+s[i2+len(" SR.f.push(a);\n"):]
rep("function srStart(){const pv={f:SR.f,m:SR.m,r:SR.r,w:SR.w,au:SR.au,key:SR.key,ok:SR.ok};SR.f=[];SR.t=0;SR.on=1;SR.ok=0;srTap(1);",
    "function srStart(){const pv={f:SR.f,m:SR.m,r:SR.r,w:SR.w,au:SR.au,key:SR.key,ok:SR.ok,c0:SR.c0};SR.f=[];SR.t=0;SR.on=1;SR.ok=0;{const pr=(SR.pre||[]).filter(q=>SR.clk-q[0]<=2.4);SR.pre=[];if(pr.length>3){const c0=pr[0][0];for(const q of pr)q[0]-=c0;SR.f=pr;SR.t=SR.clk-c0}}SR.c0=(SR.clk||0)-SR.t;srTap(1);")
# audio: una toma continua con los últimos 3 s, para que entre también el ruido del golpe
a=s.index("function srTap(v){");b_=s.index("function srStop(){",a)
s=s[:a]+r"""function srTap(v){if(!AM||!AC)return;try{
 if(!SPN){const p=AC.createScriptProcessor(4096,2,2),z=AC.createGain();z.gain.value=0;SR.rg=[];
  p.onaudioprocess=e=>{const I=e.inputBuffer,L0=I.getChannelData(0).slice(),R0=I.getChannelData(I.numberOfChannels>1?1:0).slice(),t=e.playbackTime,rg=SR.rg;rg.push([t,L0,R0]);while(rg.length&&rg[0][0]<t-3)rg.shift();const A=SR.au;if(A&&A.live&&A.n<=24*A.sr){if(A.p0==null)A.p0=t;A.L.push(L0);A.R.push(R0);A.n+=L0.length}};
  AM.connect(p);p.connect(z);ACO.call(z,AC.destination);SPN=p;SPZ=z}
 if(!v){if(SR.au)SR.au.live=0;return}
 const sr=AC.sampleRate,a0=AC.currentTime-(SR.t||0),A={sr,L:[],R:[],a0,p0:null,n:0,live:1};
 for(const[t,L0,R0]of SR.rg||[]){const o=t<a0?Math.round((a0-t)*sr):0;if(o>=L0.length)continue;if(A.p0==null)A.p0=o?a0:t;A.L.push(o?L0.subarray(o):L0);A.R.push(o?R0.subarray(o):R0);A.n+=L0.length-o}
 SR.au=A}catch(e){}}
"""+s[b_:]
rep("const pad=Math.round(Math.max(0,Math.min(.35,A.p0!=null?A.p0-A.a0:0))*sr0)","const pad=Math.round(Math.max(0,Math.min(3,A.p0!=null?A.p0-A.a0:0))*sr0)")
# 2.2 iPhone: Safari da mal la cabecera del AAC; se pone la buena (AAC-LC, estéreo)
rep("const c={codec:cd,sampleRate:sr,numberOfChannels:2,bitrate:128000};","const c={codec:cd,sampleRate:sr,numberOfChannels:2,bitrate:128000,...(m==='aac'?{aac:{format:'aac'}}:{})};")
rep("AE=new AudioEncoder({output:(c,m)=>mux.addAudioChunk(c,m),",
    "AE=new AudioEncoder({output:(c,m)=>{if(AP.aud.m==='aac'&&m&&m.decoderConfig){const fi=[96000,88200,64000,48000,44100,32000,24000,22050,16000,12000,11025,8000].indexOf(AP.aud.sr);if(fi>=0){const v=(2<<11)|(fi<<7)|(2<<3);m={...m,decoderConfig:{...m.decoderConfig,description:new Uint8Array([v>>8,v&255])}}}}mux.addAudioChunk(c,m)},")
# 2.3 chuletas y piques: aparecen cuando pasan en el vídeo
rep("function mark(k,x,z,a,w,l){let m=marks[mkI];","const MKT=new Map();\nfunction mark(k,x,z,a,w,l){let m=marks[mkI];")
rep("mkI=(mkI+1)%MKN;","mkI=(mkI+1)%MKN;MKT.set(m,SR.clk||0);")
rep("const cur={f:SR.f,m:SR.m,r:SR.r,w:SR.w,au:SR.au,key:SR.key},","const cur={f:SR.f,m:SR.m,r:SR.r,w:SR.w,au:SR.au,key:SR.key,c0:SR.c0},")
rep("const wasRun=run;let url=null,okEnd=0;","const wasRun=run;let url=null,okEnd=0,mkS=[];")
rep("  run=false;for(const o of hid)o[0].visible=false;",
    "  run=false;for(const o of hid)o[0].visible=false;\n  for(const mk of marks){if(!mk||!mk.visible)continue;const tm=MKT.get(mk);if(tm==null)continue;for(let q=0;q<shots.length;q++){const c=shots[q].c0,F_=shots[q].f;if(c!=null&&tm>=c-.05&&tm<=c+F_[F_.length-1][0]+.6){mkS.push([mk,q,tm-c]);break}}}")
rep("    qa.fromArray(A,25);qb.fromArray(B,25);spinN.quaternion.slerpQuaternions(qa,qb,u);",
    "    qa.fromArray(A,25);qb.fromArray(B,25);spinN.quaternion.slerpQuaternions(qa,qb,u);for(const[mk,q,tm]of mkS)mk.visible=q<si||q===si&&t>=tm;")
rep(" }finally{\n  world.rotation.y=svW.ry;"," }finally{\n  for(const[mk]of mkS)mk.visible=true;\n  world.rotation.y=svW.ry;")

# ---------- 6. El botón de la cámara no sale en menús ----------
rep("body.srx #rcB{display:grid}","body.srx #rcB{display:grid}body.menu #rcB,body.intro #rcB,body.end #rcB,body.cmp #rcB{display:none!important}")

# ---------- 3. Match y Ryder: marcador ----------
rep("const crosses=m=>{",r"""/* estado de un cruce para el marcador: t grande (2 UP, AS, 3&2), s pequeño, w quién va delante (1 rojos, 2 azules) */
function sbSt(m,A,B){const q=duel(m,A,B),L=(a,b)=>cfg.lang==='es'?a:b;if(q.no)return{t:'—',s:L('Falta rival','No opponent'),w:0};
 if(!q.n){const P=[...A,...B].some(e=>e.sc.length);return{t:'—',s:P?L('Empezado','Started'):L('Sin empezar','Not started'),w:0}}
 const k=Math.abs(q.d),w=q.d>0?1:q.d<0?2:0;if(q.fin)return{t:!k?'AS':q.left?String(k):k+' UP',x:k&&q.left?'&'+q.left:'',s:'Final',w,f:1};
 return{t:k?k+' UP':'AS',s:L('Tras ','Thru ')+q.n+(q.miss&&q.miss.length?' · '+L('falta ','waiting: ')+q.miss.map(whoN).join(L(' y ',' & ')):''),w}}
const sbN=E=>E.length?E.map(e=>`<span class="${e.me?'me':''}">${hx(whoN(e))}</span>`).join(''):'<span class="no">—</span>';
function sbHtml(m){const X=crosses(m).filter(x=>x[0].length||x[1].length);if(!X.length)return'';const L=(a,b)=>cfg.lang==='es'?a:b,ry=m.fmt==='ryder';let h='';
 if(ry){const[a,b]=ryderP(m),need=X.length/2+.5,fin=X.every(x=>{const q=duel(m,...x);return q.no||q.fin}),win=a>=need?1:b>=need?2:0;
  h+=`<div class="sbh"><div class="s1"><b class="big">${half(a)}</b><span>${TNAM[1]}</span></div><div class="sm"><small>Ryder</small><em>${win?L('¡Ganan los ','')+TNAM[win]+L('!',' win!'):fin?L('Empate','Tie'):L('Gana el primero a ','First to ')+half(need)}</em></div><div class="s2"><span>${TNAM[2]}</span><b class="big">${half(b)}</b></div></div>`}
 return`<div class="sb">${h}<ol class="sbx">${X.map((x,i)=>{const t=sbSt(m,...x),mine=x.some(E=>E.some(e=>e.me));return`<li class="w${t.w}${mine?' mine':''}"><div class="p1">${sbN(x[0])}</div><div class="st"><small>${X.length>1?L('Cruce ','Match ')+(i+1)+' · ':''}${hx(t.s)}</small><b class="big">${t.t}${t.x?`<i>${t.x}</i>`:''}</b></div><div class="p2">${sbN(x[1])}</div></li>`}).join('')}</ol></div>`}
/* marcador pequeño arriba mientras juegas un Match o una Ryder; se esconde durante el swing y el vuelo */
function mbUI(pop){const e=$('mb');if(!e)return;const x=MT&&teamed(MT)&&MT.fmt!=='stroke'&&myX(MT);if(!x){e.dataset.h='';e.innerHTML='';body.remove('mbx');return}
 const t=sbSt(MT,...x),sd=(E,k)=>`<span class="m${k}">${E.length?E.map(q=>hx(whoN(q))).join('<br>'):'—'}</span>`,[a,b]=MT.fmt==='ryder'?ryderP(MT):[0,0];
 const h=`<div class="mbr">${sd(x[0],1)}<b class="big w${t.w}">${t.t}${t.x?'<i>'+t.x+'</i>':''}</b>${sd(x[1],2)}</div>`+(MT.fmt==='ryder'?`<small><i class="c1"></i>${half(a)} – ${half(b)}<i class="c2"></i></small>`:'');
 if(e.dataset.h!==h){e.innerHTML=h;e.dataset.h=h;if(pop){e.classList.remove('pop');void e.offsetWidth;e.classList.add('pop')}}body.add('mbx')}
const crosses=m=>{""")
# tarjeta de la partida en Competir
rep("""const X=crosses(m),[pa,pb]=m.fmt==='ryder'?ryderP(m):[0,0];
 return(m.fmt==='ryder'&&X.length?`<div class="ry"><b class="big" style="color:${TCOL[1]}">${half(pa)}</b><span>${X.every(x=>{const q=duel(m,...x);return q.no||q.fin})?'Final':'Puntos ganados'}</span><b class="big" style="color:${TCOL[2]}">${half(pb)}</b></div>`:'')+`<div class="ts2">${box_(1)}${box_(2)}</div>`+(X.length?`<ul class="xs">${X.map(x=>`<li>${m.fmt==='ryder'?`<span class="vs">${hx(sideN(x[0]))} <i>vs</i> ${hx(sideN(x[1]))}</span>`:''}<b>${hx(duelT(m,...x))}</b></li>`).join('')}</ul>`:'')}""",
"""const X=crosses(m),full=X.length&&X.every(x=>x[0].length&&x[1].length);
 return sbHtml(m)+(can||!full?`<div class="ts2">${box_(1)}${box_(2)}</div>`:'')}""")
# presentación del hoyo: quién contra quién y cómo vas
rep("""if(MT&&teamed(MT)){const x=MT.fmt!=='stroke'&&myX(MT),me=MT.entries.find(e=>e.me),op=x?x.find(E=>!E.includes(me)):[];$('iX').textContent=""",
"""if(MT&&teamed(MT)&&MT.fmt!=='stroke'&&myX(MT)){const x=myX(MT),t=sbSt(MT,...x),L=(a,b)=>cfg.lang==='es'?a:b,[a,b]=MT.fmt==='ryder'?ryderP(MT):[0,0];$('iX').innerHTML=`<span class="ixh">${FMT[MT.fmt]}${MT.pairs?L(' por parejas',' in pairs'):''}${MT.fmt==='ryder'?` · <i class="c1"></i>${half(a)} – ${half(b)}<i class="c2"></i>`:''}</span><span class="vsx"><span class="m1">${hx(sideN(x[0]))}</span><b class="big w${t.w}">${t.t}${t.x?'<i>'+t.x+'</i>':''}</b><span class="m2">${hx(sideN(x[1]))}</span></span>`;api('match',{p_match:MT.code,p_code:ME()}).then(m=>{if(MT&&m.code===MT.code){MT.entries=m.entries;mbUI()}}).catch(()=>{})}else if(MT&&teamed(MT)){const x=MT.fmt!=='stroke'&&myX(MT),me=MT.entries.find(e=>e.me),op=x?x.find(E=>!E.includes(me)):[];$('iX').textContent=""")
rep("$('iT').style.display=MT?'none':'';","mbUI();$('iT').style.display=MT?'none':'';")
# final del hoyo: quién se lleva el hoyo
rep("if(S.ph!=='end'||HN!==hn||!MT)return;MT.entries=m.entries;const t=teamed(m)?mLine(m):",
    "if(S.ph!=='end'||HN!==hn||!MT)return;MT.entries=m.entries;mbUI(1);if(teamed(m)&&m.fmt!=='stroke'){const x=myX(m),i=m.hole?0:RND.sc.length-1,bb=E=>{const v=E.filter(q=>q.sc.length>i).map(q=>q.sc[i]);return v.length===E.length&&v.length?Math.min(...v):null};if(x){const me=m.entries.find(q=>q.me),my=x[0].includes(me)?0:1,A=bb(x[0]),B=bb(x[1]),L=(p,q)=>cfg.lang==='es'?p:q;if(A!=null&&B!=null){const w=A===B?-1:(A<B?0:1);e.innerHTML=`<b class=\"hv ${w<0?'eq':w===my?'wn':'ls'}\">${w<0?L('Hoyo empatado','Hole halved'):w===my?L('¡Hoyo para vosotros!','Your hole!'):L('Hoyo para ellos','Their hole')}</b><span>${hx(mLine(m))}</span>`;e.hidden=false;return}}}const t=teamed(m)?mLine(m):")
rep('<div id="end" class="ov">','<div id="mb" aria-live="polite"></div>\n<div id="end" class="ov">')

# ---------- 5. Burbujas: te han retado o hay partida nueva en tu grupo ----------
rep("function cpClose(){",r"""const PND={t:0,L:[],busy:0};
async function pend(force){if(!ME()||PND.busy||!force&&Date.now()-PND.t<9e4)return;PND.busy=1;PND.t=Date.now();try{const o=await api('home',{p_code:ME()}),L=[],me_=cfg.me&&cfg.me.name,fr=m=>Date.now()-new Date(m.at)<4*864e5,done=m=>m.entries.length>1&&m.entries.every(x=>x.total!=null);
 for(const d of o.duels||[]){const e=d.entries.find(q=>q.me);if(e&&!started(e)&&fr(d)&&d.by!==me_&&!done(d))L.push({c:d.code,k:'d'})}
 for(const g of(o.groups||[]).slice(0,6)){try{const q=await api('group',{p_code:ME(),p_group:g.code});for(const m of q.matches||[]){const e=m.entries.find(x=>x.me);if((!e||!started(e))&&fr(m)&&m.by!==me_&&!done(m))L.push({c:m.code,k:'g',g:g.code})}}catch(e){}}
 PND.L=L}catch(e){}PND.busy=0;pndUI()}
const pndN=k=>PND.L.filter(q=>!(cfg.seen||{})[q.c]&&(!k||q.k===k||q.g===k)).length;
function pndUI(){const n=pndN();for(const id of['jgR','coR']){const e=$(id);if(e){e.hidden=!n;e.textContent=n}}
 document.querySelectorAll('#cpT [data-tab]').forEach(q=>{const k=q.dataset.tab,c=k==='g'||k==='d'?pndN(k):0;let i=q.querySelector('.bub');if(!c){if(i)i.remove();return}if(!i){i=document.createElement('i');i.className='bub';q.appendChild(i)}i.textContent=c})}
function pndSeen(f){cfg.seen=cfg.seen||{};let ch=0;for(const q of PND.L)if(f(q)&&!cfg.seen[q.c]){cfg.seen[q.c]=1;ch=1}if(ch){const k=Object.keys(cfg.seen);for(const x of k.slice(0,Math.max(0,k.length-80)))delete cfg.seen[x];save();setTimeout(pndUI,1500)}}
function cpClose(){""")
rep("$('cpT').innerHTML=(c.me?[['y','Perfil'],['f','Amigos']]:[['g','Grupos'],['w','Mundial'],['d','Duelos']]).map(([k,t])=>btn(`data-tab=\"${k}\"`,c.tab===k,t)).join('');",
    "$('cpT').innerHTML=(c.me?[['y','Perfil'],['f','Amigos']]:[['g','Grupos'],['w','Mundial'],['d','Duelos']]).map(([k,t])=>btn(`data-tab=\"${k}\"`,c.tab===k,t)).join('');pndUI();if(!PND.t)pend(1);")
rep("btn(`data-grp=\"${g.code}\"`,c.g===g.code,hx(g.name))","btn(`data-grp=\"${g.code}\"`,c.g===g.code,hx(g.name)+(pndN(g.code)?`<i class=\"bub\">${pndN(g.code)}</i>`:''))")
rep("const g=await api('group',{p_code:ME(),p_group:c.g}),","pndSeen(q=>q.g===c.g);const g=await api('group',{p_code:ME(),p_group:c.g}),")
rep("  if(c.tab==='d'){put(`","  if(c.tab==='d'){pndSeen(q=>q.k==='d');put(`")

# ---------- 8. Ajustes ordenados y rueda dentada ----------
rep('<circle cx="12" cy="12" r="3.4"/><path d="M12 2.6v3M12 18.4v3M2.6 12h3M18.4 12h3M5.35 5.35l2.12 2.12M16.53 16.53l2.12 2.12M5.35 18.65l2.12-2.12M16.53 7.47l2.12-2.12"/>',
    '<path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/><circle cx="12" cy="12" r="3"/>')
a=s.index('  <label>Movimiento del palo<input id="sGain"');b_=s.index('  <p id="keys">',a)
old=s[a:b_]
def grab(start):
    i=old.index(start);j=old.index('\n',i);return old[i:j].strip()
L_gain=grab('<label>Movimiento del palo');L_full=grab('<label>Velocidad para golpe completo')
def seg(k):
    i=old.index('data-k="%s"'%k);st=old.rfind('<div><span>',0,i);en=old.index('</div></div>',i)+len('</div></div>');return old[st:en]
song=old[old.rfind('<div><span>',0,old.index('id="mSet"')):old.index('</button></div>',old.index('id="mSet"'))+len('</button></div>')]
new=('  <h3 class="sx">Cómo juegas</h3>\n  '+seg('assist')+'\n  '+seg('wind')+'\n  <div class="g2">'+seg('hand')+seg('unit')+'</div>\n'
     '  <h3 class="sx">Tu swing</h3>\n  '+L_gain+'\n  '+L_full+'\n'
     '  <h3 class="sx">Pantalla y cámara</h3>\n  '+seg('hud')+'\n  '+seg('fix')+'\n  '+seg('juice')+'\n  <div class="g2">'+seg('guide')+'</div>\n'
     '  <h3 class="sx">Sonido</h3>\n  <div class="g2">'+seg('mus')+seg('snd')+'</div>\n  '+song+'\n'
     '  <h3 class="sx">Idioma</h3>\n  '+seg('lang')+'\n')
for k in ['assist','wind','hand','unit','hud','fix','juice','guide','mus','snd','lang']:assert new.count('data-k="%s"'%k)==1,k
s=s[:a]+new+s[b_:]
assert s.count('id="sGain"')==1 and s.count('id="mSet"')==1

# ---------- 9. Menú Jugar compacto y Competir destacado ----------
a=s.index('    <button class="pill crs" data-c="n">');b_=s.index('    <div class="bb"><button id="bBack4"',a)
crs=s[a:s.index('    <div id="m1r">',a)]
s=s[:a]+'    <div id="crw">\n'+crs+'    </div>\n    <button id="bCo" class="pill cmpB"><span class="cI big">VS</span><span class="ctx"><b class="big">Competir</b><small>Grupos, duelos, Match y Ryder</small></span><i class="bub" id="coR" hidden></i></button>\n'+s[b_:]
rep('<div class="bb"><button id="bBack4" class="pill">Volver</button><button id="bLast" class="pill" hidden>Última tarjeta</button></div>',
    '<div class="bb"><button id="bBack4" class="pill">Volver</button><button id="bPra" class="pill">Práctica</button><button id="bLast" class="pill" hidden>Última tarjeta</button></div>')

# acceso directo (instalar) visible en la home salvo si ya juegas desde el icono
rep("const ui=()=>{bt.hidden=SA||!(window.BIP||iOS||AND)};","const ui=()=>{bt.hidden=SA};")

# para probar el marcador en local
rep("window.lab={","window.lab={setMT:m=>{MT=m;mbUI();teeUI()},sbHtml,mbUI,curUI,curGo,pndUI,PND,")

# ---------- CSS ----------
css=r"""
#curW{display:grid;grid-template-columns:1fr auto;gap:8px}#curW[hidden]{display:none}
#bCur{display:flex;align-items:center;gap:10px;justify-content:space-between;text-align:left;background:#8fe06a;padding:8px 14px;min-height:58px}#bCur .ctx{display:grid;gap:1px}#bCur b{font-size:22px;line-height:1}#bCur small{font:800 13px/1.15 Nunito,sans-serif}#bCur .pl{font-size:20px}
#bCurX{min-width:52px;font-size:18px;padding:0}
.bub{position:absolute;top:-8px;right:-6px;min-width:24px;height:24px;border-radius:12px;background:var(--hot);color:#fff;border:2.5px solid var(--ink);font:900 13px/19px Nunito,sans-serif;font-style:normal;text-align:center;padding:0 4px;z-index:3;animation:bubP 1.6s ease-in-out infinite}.bub[hidden]{display:none}
#bJug .bub{right:auto;left:-6px}#cpT button,.gs button{position:relative}#cpT .bub,.gs .bub{top:-9px;right:-7px}
@keyframes bubP{0%,100%{transform:scale(1)}50%{transform:scale(1.16)}}
#crw{display:grid;grid-template-columns:1fr 1fr;gap:10px}
#crw .crs{padding:8px 8px 9px;gap:6px}#crw .crs .ch{gap:6px;justify-content:center}#crw .crs .ch b{font-size:clamp(17px,5vw,23px)}#crw .crs .em svg{width:28px;height:28px}#crw .crs .ci{aspect-ratio:16/11;border-radius:10px}
#bCo.cmpB{position:relative;display:grid;grid-template-columns:auto 1fr;align-items:center;gap:14px;padding:12px 16px;text-align:left;min-height:86px;color:#fff;background:linear-gradient(115deg,#ff5a3c 0 50%,#3f8fe0 50% 100%)}
#bCo .cI{width:54px;height:54px;border-radius:50%;background:#fffdf6;border:3px solid var(--ink);display:grid;place-items:center;color:var(--ink);font-size:22px;box-shadow:0 3px 0 var(--ink)}
#bCo .ctx{display:grid;gap:2px}#bCo b{font-size:32px;line-height:1;color:#fff;-webkit-text-stroke:5px var(--ink);paint-order:stroke fill}#bCo small{font:900 14px/1.15 Nunito,sans-serif;color:#fff;text-shadow:0 1.5px 0 #16324a,0 -1px 0 #16324a,1px 0 0 #16324a,-1px 0 0 #16324a}
#m4 #bPra{background:var(--hot);color:#fff}
@media(max-height:720px){#bCo.cmpB{min-height:70px;padding:8px 14px}#bCo .cI{width:44px;height:44px;font-size:18px}#bCo b{font-size:27px}}
#set .sx{margin:16px 0 -2px;font:900 12px/1 Nunito,sans-serif;letter-spacing:.8px;text-transform:uppercase;color:#16324a;opacity:.55;display:flex;align-items:center;gap:8px}#set .sx::after{content:"";flex:1;height:2px;background:#16324a;opacity:.25}#set .sh+.sx,#sh+.sx{margin-top:4px}
#set .g2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.sb{border:3px solid var(--ink);border-radius:14px;overflow:hidden;background:#fffdf6}
.sbh{display:grid;grid-template-columns:1fr auto 1fr;border-bottom:3px solid var(--ink)}
.sbh .s1,.sbh .s2{display:flex;align-items:center;gap:8px;padding:6px 12px;color:#fff;font:900 13px/1 Nunito,sans-serif;text-transform:uppercase;letter-spacing:.5px}
.sbh .s1{background:#ff5a3c}.sbh .s2{background:#3f8fe0;justify-content:flex-end}
.sbh b{font-size:42px;line-height:1;font-weight:400;-webkit-text-stroke:5px var(--ink);paint-order:stroke fill}
.sbh .sm{display:grid;place-content:center;text-align:center;padding:4px 8px;gap:2px}.sbh .sm small{font:900 11px/1 Nunito,sans-serif;text-transform:uppercase;opacity:.6}.sbh .sm em{font:800 12px/1.1 Nunito,sans-serif;font-style:normal;max-width:96px}
.sbx{list-style:none;margin:0;padding:0}
.sbx li{display:grid;grid-template-columns:1fr minmax(84px,auto) 1fr;align-items:stretch;min-height:60px}
.sbx li+li{border-top:2.5px solid var(--ink)}
.sbx .p1,.sbx .p2{display:grid;align-content:center;gap:1px;padding:6px 10px;font:900 13.5px/1.15 Nunito,sans-serif;text-transform:uppercase;min-width:0;overflow-wrap:anywhere}
.sbx .p1{border-left:7px solid #ff5a3c}.sbx .p2{text-align:right;border-right:7px solid #3f8fe0}
.sbx li.w1 .p1{background:#ff5a3c;color:#fff;clip-path:polygon(0 0,100% 0,calc(100% - 14px) 100%,0 100%);padding-right:22px}
.sbx li.w2 .p2{background:#3f8fe0;color:#fff;clip-path:polygon(14px 0,100% 0,100% 100%,0 100%);padding-left:22px}
.sbx .me{text-decoration:underline 2.5px;text-underline-offset:2px}.sbx .no{opacity:.4}
.sbx .st{display:grid;align-content:center;text-align:center;gap:3px;padding:4px 2px}
.sbx .st small{font:800 11px/1.1 Nunito,sans-serif;opacity:.65}
.sbx .st b{font-size:30px;line-height:1;font-weight:400}.sbx .st b i,.mbr b i,.vsx b i{font-style:normal;font-size:.55em}
.sbx li.w1 .st b,.mbr b.w1,.vsx b.w1{color:#ff5a3c}.sbx li.w2 .st b,.mbr b.w2,.vsx b.w2{color:#3f8fe0}
.sbx li.mine{box-shadow:inset 0 0 0 3px var(--sun)}
#mb{position:fixed;left:50%;top:calc(max(10px,env(safe-area-inset-top)) + 56px);transform:translateX(-50%);z-index:2;display:none;pointer-events:none;justify-items:center;gap:4px;max-width:calc(100% - 150px)}
body.mbx #mb{display:grid}body.sw #mb,body.fly #mb,body.menu #mb,body.intro #mb,body.cmp #mb,body.map #mb,body.rp #mb{display:none!important}
.mbr,.vsx{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);align-items:stretch;border:3px solid var(--ink);border-radius:12px;overflow:hidden;background:#fffdf6}
.mbr{box-shadow:0 4px 0 var(--ink)}
.mbr span,.vsx span{display:grid;place-content:center;padding:3px 8px;color:#fff;font:900 11.5px/1.15 Nunito,sans-serif;text-transform:uppercase;overflow:hidden;text-overflow:ellipsis}
.mbr .m1,.vsx .m1{background:#ff5a3c}.mbr .m2,.vsx .m2{background:#3f8fe0}
.mbr b{display:grid;place-content:center;padding:0 10px;font-size:24px;line-height:1;font-weight:400;min-width:56px}
#mb small,.ixh{display:inline-flex;gap:5px;align-items:center;justify-content:center}#mb small{background:var(--ink);color:#fff;border-radius:9px;padding:2px 9px;font:900 12px Nunito,sans-serif}
#mb small i,.ixh i{width:10px;height:10px;border-radius:50%;border:1.5px solid #fff}.c1{background:#ff5a3c}.c2{background:#3f8fe0}
#mb.pop .mbr{animation:mbp .7s cubic-bezier(.3,1.7,.5,1)}@keyframes mbp{0%{transform:scale(.55)}100%{transform:none}}
#iX .ixh{display:flex;font:900 13px/1 Nunito,sans-serif;text-transform:uppercase;letter-spacing:.4px;margin-bottom:7px}#iX .ixh i{border-color:var(--ink)}
.vsx{margin:0 0 4px}.vsx span{font-size:13.5px;padding:8px 8px;white-space:normal}.vsx b{display:grid;place-content:center;padding:0 12px;font-size:30px;line-height:1;font-weight:400;min-width:70px}
#eC .hv{display:block;font:400 26px/1.05 "Lilita One",Nunito,sans-serif;margin-bottom:3px}#eC .hv.wn{color:#2f8f4a}#eC .hv.ls{color:#ff5a3c}#eC .hv.eq{color:var(--ink)}
"""
rep("</style>\n<div id=\"set\">", css+"</style>\n<div id=\"set\">")

# ---------- Inglés ----------
NEWD={"Cómo juegas":"How you play","Tu swing":"Your swing","Pantalla y cámara":"Screen and camera","Sonido":"Sound","Idioma":"Language","Grupos, duelos, Match y Ryder":"Groups, duels, Match and Ryder","Dejar la vuelta":"Drop the round"}
add=''.join('%s: %s, '%(__import__('json').dumps(k,ensure_ascii=False),__import__('json').dumps(v,ensure_ascii=False)) for k,v in NEWD.items() if ('"%s":'%k) not in s[:s.index('var lang=')])
rep('var D={"Calle estrecha','var D={'+add+'"Calle estrecha')

open('/home/claude/golf/index.html','w').write(s)
