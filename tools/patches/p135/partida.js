/* ---------- Clasificación de una partida (29 dic, parche 135) ----------
   Una sola forma de ordenar y pintar cómo va una partida: en el grupo, en la ficha del hoyo, arriba mientras juegas, al acabar cada hoyo y en la hoja «Cómo va».
   A golpes se ordena por el resultado respecto al par de los hoyos que lleva cada uno, como en la tele; en Match y Ryder mandan los hoyos ganados (sbHtml) */
const mHs=m=>m.hole?[m.hole]:CO[m.course||'b'].hs,parAt=(m,n)=>mHs(m).slice(0,n).reduce((a,h)=>a+HOLES[h].par,0),tp=d=>d?(d>0?'+':'−')+Math.abs(d):'Par',tpc=d=>d<0?'pB':d>0?'pS':'pP',
 ordN=n=>LX(n+'.º',n+(n%100>10&&n%100<14?'th':['th','st','nd','rd'][n%10]||'th')),whoL=e=>e.me?LX('Tú','You'):e.name,paN=E=>[...E].sort((a,b)=>b.me-a.me).map(whoL).join(LX(' y ',' and ')),aG=m=>!teamed(m)||m.fmt==='stroke';
function lbR(m){const L=mLen(m),P=teamed(m)?pairsOf(m).map(p=>({E:p.E,t:p.t,n:p.n})):m.entries.map(e=>({E:[e],t:e.sc.reduce((a,b)=>a+b,0),n:e.sc.length}));
 P.forEach((p,i)=>{p.i=i;p.d=p.t-parAt(m,p.n);p.fin=p.n===L;p.me=p.E.some(e=>e.me)});
 P.sort((a,b)=>(b.n>0)-(a.n>0)||(a.n&&b.n?a.d-b.d||b.n-a.n:0)||a.i-b.i);P.forEach(p=>p.pos=p.n?1+P.filter(q=>q.n&&q.d<p.d).length:0);return P}
const thru=(p,m)=>p.fin?p.t+' '+(p.t===1?LX('golpe','stroke'):LX('golpes','strokes')):p.n?LX('tras ','thru ')+p.n:p.E.length&&p.E.some(e=>e.sc.length)?LX('falta la pareja','waiting for partner'):LX('sin empezar','not started');
/* max: cuántas filas; si tú no entras, la última es la tuya */
function lbHtml(m,max){let R=lbR(m);if(max&&R.length>max){const y=R.find(p=>p.me);R=R.slice(0,max);if(y&&!R.includes(y))R[max-1]=y}const w=mFin(m);
 return`<ol class="lb">${R.map(p=>`<li class="${p.me?'me':''}${p.n?'':' nz'}"><span class="r big">${w&&p.pos===1?icoS('copa',24):p.pos||'–'}</span><span class="n"><span>${hx(paN(p.E))}</span>${p.E.length===1&&p.E[0].hi!=null?`<i class="hi">${String(p.E[0].hi).replace('.',',')}</i>`:''}</span><small>${thru(p,m)}</small><b class="big ${tpc(p.d)}">${p.n?tp(p.d):''}</b></li>`).join('')}</ol>`}
/* acabada: a golpes, cuando han terminado todos (dos o más); en Match y Ryder, en cuanto está decidida */
function mFin(m){if(aG(m)){const R=lbR(m);return R.length>1&&R.every(p=>p.fin)}const X=crosses(m).filter(x=>x[0].length&&x[1].length);if(!X.length)return false;if(m.fmt==='match')return!!duel(m,...X[0]).fin;const[a,b]=ryderP(m),need=X.length/2+.5;return a>=need||b>=need||X.every(x=>duel(m,...x).fin)}
/* el resultado en una frase; g: 1 ganas, 0 empate, -1 pierdes, null no juegas */
function mRes(m){if(!mFin(m))return null;const plu=E=>E.length>1,gana=(E,x)=>{const y=E.some(e=>e.me);return y?(plu(E)?LX('¡Ganáis','You win'):LX('¡Ganas','You win'))+x+'!':paN(E)+' '+(plu(E)?LX('ganan','win'):LX('gana','wins'))+x};
 if(aG(m)){const R=lbR(m),W=R.filter(p=>p.pos===1),y=R.find(p=>p.me);if(W.length>1)return{t:LX('Empate entre ','Tie between ')+W.map(p=>paN(p.E)).join(', '),g:y?(W.includes(y)?0:-1):null};const k=R[1].d-R[0].d;return{t:gana(W[0].E,LX(' por ',' by ')+k),g:y?(W[0]===y?1:-1):null}}
 const me=m.entries.find(e=>e.me);if(m.fmt==='match'){const x=crosses(m)[0],q=duel(m,...x);if(!q.d)return{t:LX('Empate','All square'),g:me?0:null};const s=q.d>0?0:1,k=Math.abs(q.d);return{t:gana(x[s],' '+(q.left?k+'&'+q.left:LX('por ','by ')+k)),g:me?(x[s].includes(me)?1:-1):null}}
 const[a,b]=ryderP(m);if(a===b)return{t:LX('Empate a ','Tied at ')+half(a),g:me?0:null};const s=a>b?1:2;return{t:LX('¡Ganan los '+TNAM[s].toLowerCase(),(s===1?'Reds':'Blues')+' win')+' '+half(Math.max(a,b))+'–'+half(Math.min(a,b))+LX('!',''),g:me?(me.side===s?1:-1):null}}
/* cómo vas tú, en una frase (a golpes) */
function mPos(m){const R=lbR(m),y=R.find(p=>p.me),o=R.filter(p=>!p.me&&p.n);if(!o.length)return'';const l=o[0],N=paN(l.E);const va=y&&y.E.length>1?'Vais':'Vas';if(!y||!y.n){const M=l.E.length>1,q=l.d?tp(l.d):LX('al par','level par');if(m.hole)return LX(`${N} lo ${M?'hicieron':'hizo'} en ${l.t}`,`${N} made it in ${l.t}`);
  return l.fin?LX(`${N} ${M?'han':'ha'} acabado ${l.d?'con '+q:q}`,`${N} finished at ${q}`):LX(`${N} ${M?'van':'va'} ${q} tras ${l.n} hoyo${l.n>1?'s':''}`,`${N} ${M?'are':'is'} ${q} after ${l.n} hole${l.n>1?'s':''}`)}
 const k=Math.abs(y.d-l.d);return y.d===l.d?LX(va+(va==='Vais'?' empatados con ':' empatado con '),'Tied with ')+N:y.d<l.d?LX(`${va} 1.º, con ${k} de ventaja sobre ${N}`,`You lead ${N} by ${k}`):LX(`${va} ${y.pos}.º, a ${k} de ${N}`,`You are ${ordN(y.pos)}, ${k} behind ${N}`)}
/* tarjetas de todos, hoyo a hoyo. A golpes, el color es respecto al par; en Match y Ryder, además, quién se lleva el hoyo */
function mTab(m){const H=mHs(m),aM=!aG(m),X=aM?crosses(m):null,filas=aM?X.flatMap(x=>[...x[0],...x[1]]):lbR(m).flatMap(p=>p.E),gan={};if(!filas.some(e=>e.sc.length))return'';
 if(aM)for(const x of X)for(let i=0;i<H.length;i++){const f=E=>{const v=E.filter(e=>e.sc.length>i).map(e=>e.sc[i]);return v.length===E.length&&v.length?Math.min(...v):null},a=f(x[0]),b=f(x[1]);if(a==null||b==null)continue;const w=a<b?x[0]:b<a?x[1]:[],v=Math.min(a,b);for(const e of w)if(e.sc[i]===v)gan[e.tag+':'+i]=1}
 const dos=H.length>9,suma=(e,a,b)=>e.sc.slice(a,b).reduce((x,y)=>x+y,0)||'',par9=ix=>ix.reduce((a,i)=>a+HOLES[H[i]].par,0),
 tr=(ix,k)=>`<table class="tjs${k?' t2':''}"><thead><tr><th></th>${ix.map(i=>`<th>${hn(H[i])}</th>`).join('')}${H.length>1?`<th class="tt">${dos?k?LX('Vuelta','In'):LX('Ida','Out'):'Total'}</th>`:''}${k?'<th class="tt">Total</th>':''}</tr></thead><tbody><tr class="pr"><td>Par</td>${ix.map(i=>`<td>${HOLES[H[i]].par}</td>`).join('')}${H.length>1?`<td class="tt">${par9(ix)}</td>`:''}${k?`<td class="tt">${par9(I)}</td>`:''}</tr>${filas.map(e=>`<tr class="${e.me?'me':''}${aM?' s'+e.side:''}"><td><span>${hx(whoL(e))}</span></td>${ix.map(i=>{const v=e.sc[i],k=v==null?0:v-HOLES[H[i]].par;return v==null?'<td class="no">·</td>':`<td><i class="${k<-1?'k2':k<0?'k1':k>1?'k4':k>0?'k3':''}${gan[e.tag+':'+i]?' pH':''}">${v}</i></td>`}).join('')}${H.length>1?`<td class="tt"><b>${suma(e,ix[0],ix[ix.length-1]+1)}</b></td>`:''}${k?`<td class="tt"><b>${suma(e,0)}</b></td>`:''}</tr>`).join('')}</tbody></table>`,
 I=H.map((_,i)=>i);return`<div class="tjw">${dos?tr(I.slice(0,9),0)+tr(I.slice(9),1):tr(I,0)}</div>`}
/* hoja «Cómo va»: se abre desde el grupo o tocando el marcador de arriba, y se pone al día sola mientras está abierta */
let mbT=0;
function mHoja(m){const r=mRes(m);return`<h2 class="big">${r?hx(r.t):LX('Cómo va','Standings')}</h2><p class="mhs">${emb(m.hole?CAMP(m.hole):m.course)}<span>${mName(m)}</span> · <span>${LX('Barras '+m.tee,{rojas:'Red',amarillas:'Yellow',blancas:'White',negras:'Black'}[m.tee]+' tees')}</span>${m.hcp?' · <span>'+LX('con hándicap','net scores')+'</span>':''}</p>${aG(m)?lbHtml(m):sbHtml(m)}${mTab(m)}`}
function mBox(m,jug){tock();clearInterval(mbT);const code=m.code,pinta=()=>{const q=$('bxI').querySelector('#mhB');if(q){const h=mHoja(m);if(q._h!==h){q.innerHTML=h;q._h=h}}};
 box(`<div id="mhB"></div><div class="cta"><button type="button" class="pill big go">${jug?LX('Seguir jugando','Keep playing'):LX('Cerrar','Close')}</button></div>`,q=>{q.querySelector('.go').onclick=()=>{tock();clearInterval(mbT);unbox()};pinta()});
 const ve=async()=>{if(!$('bxI').querySelector('#mhB')||!$('bx').classList.contains('on')){clearInterval(mbT);return}if(document.hidden)return;if(MT&&MT.code===code){await mtVe(1);if(MT)m={...m,entries:MT.entries};pinta();return}try{m=await api('match',{p_match:code,p_code:ME()||null});pinta()}catch(e){}};
 if(!mFin(m)){mbT=setInterval(ve,20000);ve()}}
/* mientras se juega: cada 40 s se mira cómo van los demás. No se pregunta si ya han acabado todos ni con la pantalla apagada; durante el swing y el vuelo tampoco */
let mtT=0,mtP=0,mtN='',mtNT=0,mtW='';const NOMR={'-4':['cóndor','condor'],'-3':['albatros','albatross'],'-2':['eagle','eagle'],'-1':['birdie','birdie'],0:['par','par'],1:['bogey','bogey'],2:['doble bogey','double bogey'],3:['triple bogey','triple bogey']};
async function mtVe(f){if(!MT||!ME()||document.hidden||Date.now()<mtP||!f&&(Date.now()-mtT<4e4||MT.entries.every(e=>e.me||e.total!=null)))return;mtT=Date.now();const c=MT.code;try{const m=await api('match',{p_match:c,p_code:ME()});if(MT&&MT.code===c)mtPon(m.entries)}catch(e){mtP=Date.now()+(e.net?3e4:6e5)}}
function mtPon(E){if(!MT)return;const V=MT.entries,yo=E.find(e=>e.me),v=V.find(e=>e.me);/* lo tuyo puede estar aún en camino */if(yo&&v&&v.sc.length>yo.sc.length){yo.sc=v.sc;yo.total=v.total}
 const H=mHs(MT);for(const e of E){const a=V.find(q=>q.tag===e.tag);if(e.me||!a||e.sc.length<=a.sc.length)continue;const i=e.sc.length-1,k=e.sc[i]-HOLES[H[i]].par,n=e.sc[i]===1?LX('hoyo en uno','hole in one'):(NOMR[k]?LX(...NOMR[k]):'+'+k);mtN=e.name+': '+n+LX(' en el ',' on ')+hn(H[i]);clearTimeout(mtNT);mtNT=setTimeout(()=>{mtN='';mbUI()},9000)}
 MT.entries=E;mbUI(1);if(S.ph==='end'&&!$('eC').hidden&&!RND.xr)mtFin()}
setInterval(()=>{if(MT&&['aim','addr','intro','end'].includes(S.ph))mtVe()},5000);
/* lo tuyo, al momento y sin esperar al servidor */
function mtYo(){const e=MT&&MT.entries.find(q=>q.me);if(!e||MT.hcp)return;e.sc=MT.hole?[RD.n]:[...RND.sc];e.total=e.sc.length>=mLen(MT)?e.sc.reduce((a,b)=>a+b,0):null}
/* al acabar un hoyo: cómo queda la partida */
function mtFin(){const e=$('eC');if(!MT||S.ph!=='end')return;const m=MT,r=mRes(m),me=m.entries.find(q=>q.me),b=(c,t)=>`<b class="hv ${c}">${hx(t)}</b>`;let h='';
 if(r)h=b(r.g>0?'wn':r.g<0?'ls':'eq',r.t);
 if(aG(m)){if(m.entries.length>1){const t=r?'':mPos(m);h+=(t?`<span class="mps">${hx(t)}</span>`:'')+lbHtml(m,4)}else h=`<span class="mps">${LX('Eres el primero. Cuando jueguen los demás, aquí saldrá cómo vais.','You are the first one. Once the others play, the standings show up here.')}</span>`}
 else{const x=myX(m),i=m.hole?0:RND.sc.length-1,bb=E=>{const v=E.filter(q=>q.sc.length>i).map(q=>q.sc[i]);return v.length===E.length&&v.length?Math.min(...v):null};
  if(x&&!r){const y=x[0].includes(me)?0:1,A=bb(x[0]),B=bb(x[1]),v=x[1-y];if(A!=null&&B!=null){const w=A===B?-1:A<B?0:1;h+=w<0?b('eq',LX('Hoyo empatado','Hole halved')):w===y?b('wn',x[y].length>1?LX('¡Hoyo para vosotros!','Your hole!'):LX('¡Te llevas el hoyo!','You win the hole!')):b('ls',LX('Hoyo para ','Hole to ')+paN(v))}}
  h+=x?`<span class="mps">${hx(m.fmt==='match'&&r?LX('Puedes seguir: la vuelta cuenta para el hándicap.','You can play on: the round still counts for your handicap.'):mLine(m))}</span>`:''}
 if(m.fmt==='match'&&r&&lastH())h=h.replace(/<span class="mps">[^<]*<\/span>/,'');
 if(m.entries.length>1&&h&&!m.hole){h+=`<button type="button" class="lnk" id="eCv">${LX('Hoyo a hoyo','Hole by hole')}</button>`;$('eR').hidden=true}
 if(r)$('eRt').hidden=true;e.innerHTML=h;e.hidden=!h;const cv=$('eCv');if(cv)cv.onclick=()=>mBox(MT||m,0);if(r&&r.g>0&&mtW!==m.code){mtW=m.code;[659,784,988,1319].forEach((f,i)=>tone(f,f,.5,.07,'triangle',.12*i))}}
/* partida a medias: se puede seguir desde la portada, igual que una vuelta */
const mcOk=()=>{const q=cfg.mcur;return!!q&&!!ME()&&Date.now()-q.d<4*864e5&&!pruOn()};
function mcSave(fin){if(!MT)return;if(fin){if(cfg.mcur&&cfg.mcur.c===MT.code)cfg.mcur=null;return}cfg.mcur={c:MT.code,g:MT.group?MT.group.name:'',k:MT.course,o:MT.entries.filter(e=>!e.me).map(e=>e.name).slice(0,3),h:MT.hole||RH()[RND.sc.length],p:MT.hole?0:RND.sc.reduce((a,b,i)=>a+b-HOLES[RH()[i]].par,0),n:RND.sc.length,d:Date.now()}}
