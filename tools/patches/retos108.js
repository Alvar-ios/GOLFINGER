/* ---------- Trofeos, mini retos del range y evento de la semana ----------
   Se guardan en el móvil: cfg.tc (cuentas), cfg.tr (trofeos con su fecha), cfg.mr (mini retos hechos), cfg.ev (mejor de cada semana),
   cfg.bo y cfg.es (bola y estela elegidas). Nada de esto toca las estadísticas, el hándicap ni las tablas.
   El evento cambia las físicas, así que de momento solo sale en modo pruebas: pru('ev') */
const LX=(a,b)=>cfg.lang==='es'?a:b,LZ=a=>(cfg.lang==='es'?a[0]:a[1]).replace(/\{(\d+)\}/g,(_,n)=>num(D(+n))+' '+U());
const TIER={b:{n:['Bronce','Bronze'],p:15,c:'#dd9455'},s:{n:['Plata','Silver'],p:30,c:'#c3cfda'},o:{n:['Oro','Gold'],p:90,c:'#ffc93c'},d:{n:['Diamante','Diamond'],p:300,c:'#7fe0ff'}};
/* id, metal, nombre, qué hay que hacer, cuenta que mira y cuánto */
const TRO=[
['hoyo','b',['Primer hoyo','First hole'],['Termina un hoyo','Finish a hole'],'hoyos',1],
['par','b',['Como manda la tarjeta','By the book'],['Haz un par','Make a par'],'par',1],
['bir','b',['Pajarito','Tweet tweet'],['Haz un birdie','Make a birdie'],'bir',1],
['pura','b',['Mantequilla','Butter'],['Da 10 golpes puros','Hit 10 pure shots'],'pura',10],
['chip','b',['Desde fuera','From off the green'],['Mete un golpe desde fuera del green','Hole a shot from off the green'],'chip',1],
['putt10','b',['Turista','Sightseer'],['Mete un putt de {10}','Hole a putt from {10}'],'putt',10],
['gong','b',['¡Gong!','Gong!'],['Haz sonar un gong en el range','Ring a gong on the range'],'gong',1],
['vuelta','b',['Hasta el bar','To the clubhouse'],['Acaba una vuelta de 18','Finish an 18-hole round'],'vu18',1],
['evento','b',['De evento','Party guest'],['Acaba un evento de la semana','Finish a weekly event'],'ev',1],
['hio','s',['Hoyo en uno','Hole in one'],['Métela del tee al hoyo','From the tee, straight in'],'hio',1],
['eag','s',['Eagle','Eagle'],['Haz un eagle','Make an eagle'],'eag',1],
['drive','s',['Cañonazo','Cannon'],['Pasa de {230} con el driver en el campo','Drive it past {230} on the course'],'drive',230],
['bir25','s',['Bandada','Flock'],['Haz 25 birdies','Make 25 birdies'],'bir',25],
['arena','s',['Croqueta','Sandcastle'],['Salva el par desde un búnker','Save par from a bunker'],'arena',1],
['putt20','s',['Correo certificado','Special delivery'],['Mete un putt de {20}','Hole a putt from {20}'],'putt',20],
['racha','s',['En racha','On fire'],['Tres birdies seguidos','Three birdies in a row'],'racha',3],
['range','s',['Rey del range','King of the range'],['Completa los 10 mini retos del range','Complete all 10 range challenges'],'range',10],
['bajo','o',['Bajo par','Under par'],['Acaba 18 hoyos bajo par','Finish 18 holes under par'],'bajo',1],
['alb','o',['Albatros','Albatross'],['Tres bajo par en un hoyo','Three under on one hole'],'alb',1],
['limpia','o',['Sin una mancha','Spotless'],['18 hoyos sin un solo bogey','18 holes without a bogey'],'limpia',1],
['chal','o',['Superviviente','Survivor'],['Acaba The Challenge','Finish The Challenge'],'chal',1],
['bir100','o',['Pajarera','Aviary'],['Haz 100 birdies','Make 100 birdies'],'bir',100],
['hio5','o',['No era suerte','Not luck'],['Cinco hoyos en uno','Five holes in one'],'hio',5],
['ev4','o',['No me pierdo una','Never miss a party'],['Acaba cuatro eventos distintos','Finish four different events'],'evd',4],
['eag1000','d',['Mil eagles','A thousand eagles'],['Sí, mil','Yes, a thousand'],'eag',1000],
['chalp','d',['Sin piedad','No mercy'],['Acaba The Challenge al par o mejor','Finish The Challenge at par or better'],'chalp',1],
['todo','d',['Golfinger','Golfinger'],['Consigue todos los demás. Los mil eagles, no','Get all the others. The thousand eagles don\'t count'],'todo',0]];
const TRV=()=>TRO.filter(t=>pru('ev')||t[4].slice(0,2)!=='ev'),trMeta=t=>t[5]||TRV().length-2;
/* premios nuevos: nada de lo que ya tenía la gente se cierra */
const PREM=[['bo',0,['Blanca','White'],0,'#ffffff'],['es',0,['Blanca','White'],0,'#ffffff'],['bo',1,['Amarilla','Yellow'],45,'#ffe45c'],['es',1,['Coral','Coral'],105,'#ff8a6b'],['bo',2,['Coral','Coral'],195,'#ff9078'],['es',2,['Azul','Blue'],300,'#5ab8ff'],['bo',3,['Menta','Mint'],450,'#8ff5c0'],['es',3,['Arcoíris','Rainbow'],650,'r'],['bo',4,['De oro','Gold'],900,'#ffc21f'],['es',4,['De fuego','Fire'],1300,'f']];
const cuenta=()=>cfg.tc=cfg.tc||{},ganados=()=>cfg.tr=cfg.tr||{},trPts=()=>TRV().reduce((a,t)=>a+(ganados()[t[0]]?TIER[t[1]].p:0),0);
const copaI=(c,z=30)=>`<svg viewBox="0 0 32 32" width="${z}" height="${z}" fill="${c}" stroke="#16324a" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7H3.500c0 5 2 8 6 8.500M24 7h4.500c0 5-2 8-6 8.500" fill="none"/><path d="M8 4h16v8.500a8 8 0 0 1-16 0z"/><path d="M16 20.500V25M10.500 28h11M12.500 25h7"/></svg>`;
var trQ=[],trT=0,trOn=0;
const suma=(k,n=1)=>{const c=cuenta();c[k]=(c[k]||0)+n},tope=(k,v)=>{const c=cuenta();if(v>(c[k]||0))c[k]=v};
/* mira qué trofeos nuevos hay; callado: sin aviso uno a uno */
function trMira(callado){const c=cuenta(),g=ganados(),n=[],otro=t=>t[0]!=='todo'&&t[0]!=='eag1000',L=TRV();c.todo=L.filter(t=>g[t[0]]&&otro(t)).length;
 for(const t of L)if(!g[t[0]]&&(c[t[4]]||0)>=trMeta(t)){g[t[0]]=Date.now();n.push(t);if(otro(t))c.todo++}
 if(n.length){if(!callado)trQ.push(...n);save()}return n.length}
/* se avisan con el juego parado: en el campo, al acabar el hoyo; en práctica, entre bola y bola. Nunca durante el swing ni con la bola en el aire */
function trTick(){if(!trOn&&!trQ.length)return;const q=S.ph,ok=(q==='menu'||q==='end'||zone!=='hole'&&!b&&(q==='aim'||q==='addr'&&S.x<.03))&&!body.contains('sw')&&!body.contains('tj')&&!$('bx').classList.contains('on')&&!$('set').classList.contains('on');
 if(trOn&&(!ok||clock>trT-.7)){trOn=0;$('trAv').classList.remove('on')}if(!ok||!trQ.length||clock<trT||wiping)return;
 const t=trQ.shift(),e=$('trAv'),k=TIER[t[1]];trT=clock+4.4;
 e.innerHTML=`<span style="background:${k.c}">${copaI('#fffdf6',30)}</span><div><small style="color:${k.c}">${LX('Trofeo de '+k.n[0].toLowerCase(),k.n[1]+' trophy')}</small><b class="big">${LZ(t[2])}</b></div>`;e.style.borderColor=k.c;e.classList.add('on');trOn=1;
 [659,784,988,1319].forEach((f,i)=>tone(f,f,.45,.06,'triangle',.08*i));try{navigator.vibrate&&navigator.vibrate([14,60,22])}catch(x){}}
const trAviso=n=>toast(LX(n===1?'Tienes un trofeo nuevo':`Tienes ${n} trofeos nuevos`,n===1?'You have a new trophy':`You have ${n} new trophies`),LX('Por lo que ya habías jugado. Están en tu perfil.','For what you had already played. They are in your profile.'),5200);
/* lo que ya se había jugado antes de que existieran los trofeos: se cuenta de golpe y con un solo aviso */
function trInicio(){if(cfg.tr0)return;cfg.tr0=1;let h=0,p=0,b=0,g=0,o=0;for(const k in HOLES)for(const t of ORD){const n=cfg['b'+k+t];if(!n||k>200)continue;const d=n-HOLES[k].par;h++;if(n===1)o++;if(d===0)p++;else if(d===-1)b++;else if(d===-2&&n>1)g++;else if(d<-2&&n>1)tope('alb',1)}
 tope('hoyos',h);tope('par',p);tope('bir',b);tope('eag',g);tope('hio',o);for(const q of['c','r'])for(const t of ORD){const n=cfg[CO[q].k+t];if(n){tope('vu18',1);if(n<parC(q))tope('bajo',1)}}
 const n=trMira(1);save();if(n)setTimeout(()=>{if(S.ph==='menu'&&!$('bx').classList.contains('on'))trAviso(n)},2600)}
/* las cuentas del perfil, que suman lo jugado en otros móviles */
function trPerfil(s){if(!s)return;tope('hoyos',s.holes||0);tope('par',s.pares||0);tope('bir',s.birdies||0);tope('eag',s.eagles||0);tope('hio',s.aces||0);tope('alb',s.albatros||0);tope('chip',s.chip_ins||0);tope('putt',s.putt_max||0);tope('drive',s.drive_max||0);const n=trMira(1);if(n)trAviso(n)}
let trR=0;
function trHoyo(n,last){if(HN>200||RND.ev)return;const k=n-HO.par,h=RD.h;suma('hoyos');if(n===1)suma('hio');if(k===0)suma('par');else if(k===-1)suma('bir');else if(k===-2&&n>1)suma('eag');else if(k<-2&&n>1)suma('alb');
 trR=k<0?trR+1:0;tope('racha',trR);const u=h[h.length-1];if(u&&u.to==='Dentro'&&n>1&&u.c!=='Putter')suma('chip');if(u&&u.to==='Dentro'&&u.c==='Putter')tope('putt',Math.round((u.d||0)*10)/10);
 if(k<=0&&h.slice(0,-1).some(q=>/^Búnker/.test(q.to||'')))suma('arena');
 if(last&&RND.all&&RND.sc.length===18){const q=RND.sc.reduce((a,b,i)=>a+b-HOLES[RH()[i]].par,0);suma('vu18');if(q<0)suma('bajo');if(RND.sc.every((v,i)=>v<=HOLES[RH()[i]].par))suma('limpia');if(RND.imp){suma('chal');if(q<=0)suma('chalp')}}trMira();save()}
function trGolpe(){if(!res||!b||res.whiff)return;if(res.word==='¡Pura!')suma('pura');if(!RND.ev&&club().id==='DR'&&b.land)tope('drive',Math.round(Math.hypot(b.p[0],b.p[2])));trMira()}
/* pestaña de trofeos del perfil */
function trHtml(){const g=ganados(),c=cuenta(),pts=trPts(),L=TRV(),n=L.filter(t=>g[t[0]]).length,sg=PREM.filter(q=>q[3]>pts).sort((a,b)=>a[3]-b[3])[0],an=sg?Math.max(...PREM.filter(q=>q[3]<=pts).map(q=>q[3])):0;
 const sw=q=>{const ok=pts>=q[3],on=(cfg[q[0]]||0)===q[1],bg=q[4]==='r'?'conic-gradient(#ff5a5a,#ffd23f,#5fe08a,#6cc4ff,#b48cff,#ff5a5a)':q[4]==='f'?'radial-gradient(circle at 50% 70%,#ffe27a,#ff9d2e 45%,#ff3d1a)':q[4];return`<button type="button" data-pre="${q[0]}${q[1]}" aria-pressed="${on}" ${ok?'':'data-no="1"'}><i style="background:${bg}"></i><small>${ok?LZ(q[2]):q[3]+' '+LX('pts','pts')}</small></button>`};
 return`<div class="tro"><div class="trH"><div><span>${copaI('#fffdf6',34)}</span><b class="big">${num(pts)}</b><small>${LX('puntos','points')}</small></div><div><b>${n} ${LX('de','of')} ${L.length} ${LX('trofeos','trophies')}</b><div class="trB"><i style="width:${sg?Math.max(4,Math.round((pts-an)/(sg[3]-an)*100)):100}%"></i></div><small>${sg?LX(`Con ${sg[3]} puntos, ${sg[0]==='bo'?'bola':'estela'} ${LZ(sg[2]).toLowerCase()}`,`At ${sg[3]} points, ${LZ(sg[2]).toLowerCase()} ${sg[0]==='bo'?'ball':'trail'}`):LX('Tienes todos los premios','You have every prize')}</small></div></div>
 <h3 class="ph">${LX('Tu bola','Your ball')}</h3><div class="trP">${PREM.filter(q=>q[0]==='bo').map(sw).join('')}</div><h3 class="ph">${LX('Tu estela','Your trail')}</h3><div class="trP es">${PREM.filter(q=>q[0]==='es').map(sw).join('')}</div>
 ${['b','s','o','d'].map(m=>`<h3 class="ph">${LZ(TIER[m].n)} <small>${TIER[m].p} ${LX('puntos cada uno','points each')}</small></h3><div class="trL">${L.filter(t=>t[1]===m).map(t=>{const ok=g[t[0]],mt=trMeta(t),v=Math.min(mt,Math.floor(c[t[4]]||0));return`<div class="${ok?'si':''}">${copaI(ok?TIER[m].c:'#e4e6e4',34)}<div><b>${LZ(t[2])}</b><small>${LZ(t[3])}</small></div>${ok?'<em>✓</em>':mt>1?`<em>${num(v)}/${num(mt)}</em>`:''}</div>`}).join('')}</div>`).join('')}</div>`}
const EST={i:0,c:'#ffffff'},bolaM=spinN.children[0].material;
function premPon(){const p=trPts(),q=(k,i)=>PREM.find(x=>x[0]===k&&x[1]===i),ok=(k,i)=>q(k,i)&&q(k,i)[3]<=p?i:0,i=ok('bo',cfg.bo||0),e=ok('es',cfg.es||0);bolaM.color.set(q('bo',i)[4]);bolaM.emissive.set(i===4?'#a86a00':i?q('bo',i)[4]:'#666677');EST.i=e;EST.c=e>2?'#ffffff':q('es',e)[4]}
document.addEventListener('click',v=>{const q=v.target.closest('[data-pre]');if(!q)return;tock();if(q.dataset.no){toast(LX('Todavía no','Not yet'),LX('Se abre ganando trofeos.','Win trophies to unlock it.'));return}cfg[q.dataset.pre.slice(0,2)]=+q.dataset.pre.slice(2);premPon();save();q.parentNode.querySelectorAll('[data-pre]').forEach(o=>o.setAttribute('aria-pressed',o===q))});

/* ---------- mini retos del range ----------
   id, nombre, qué hay que hacer, cuántas veces, regla (1 suma, -1 vuelve a cero, 0 nada) y bolas, si van contadas */
const MRET=[
['gong',['¡Gong!','Gong!'],['Haz sonar un gong','Ring a gong'],1,q=>q.tg==='gong'],
['diana',['Diana','Target practice'],['Dale a una diana','Hit a target board'],1,q=>q.tg==='diana'],
['pin',['Dada','Gimme'],['Deja una bola a {3} de una bandera','Stop a ball within {3} of a flag'],1,q=>q.pin<=3],
['aro',['Por el aro','Through the hoop'],['Pasa la bola por un aro','Send the ball through a ring'],1,q=>q.tg==='aro'],
['puras',['Tres puras','Three pures'],['Tres golpes puros seguidos','Three pure shots in a row'],3,q=>q.pura?1:-1],
['recta',['Tiralíneas','Ruler'],['Cinco seguidas de más de {100} sin irte {8} de la línea','Five in a row past {100} and within {8} of the line'],5,q=>q.tot>100&&q.off<8?1:-1],
['largo',['Cañón','Cannon'],['Pasa de {230}','Send one past {230}'],1,q=>q.tot>=230],
['trio',['Triatlón','Triathlon'],['Un gong, una diana y un aro con seis bolas','A gong, a board and a ring with six balls'],3,(q,r)=>{if(q.tg&&!r.s.includes(q.tg)){r.s.push(q.tg);return 1}return 0},6],
['centro',['En todo el centro','Dead centre'],['Da en el centro de una diana','Hit the middle of a target board'],1,q=>q.tg==='diana'&&q.c],
['diez',['Diez bolas','Ten balls'],['Suma 12 puntos: gong 2, diana 2, aro 3, centro 5','Score 12: gong 2, board 2, ring 3, middle 5'],12,q=>q.c&&q.tg==='diana'?5:q.tg==='aro'?3:q.tg?2:0,10]];
var MRA;const mrHecho=()=>cfg.mr=cfg.mr||{},mrN=()=>MRET.filter(d=>mrHecho()[d[0]]).length;
function mrUI(pop){const e=$('mrH'),r=MRA;e.hidden=!r;body.toggle('mret',!!r);if(!r)return;e.innerHTML=`<div><b class="big">${LZ(r.d[1])}</b><span>${LZ(r.d[2])}</span></div>${r.d[3]>1||r.d[5]?`<em class="big">${r.n}/${r.d[3]}${r.d[5]?`<small>${r.d[5]-r.k} ${LX(r.d[5]-r.k===1?'bola':'bolas',r.d[5]-r.k===1?'ball':'balls')}</small>`:''}</em>`:''}<button type="button" aria-label="${LX('Dejar el reto','Quit the challenge')}">✕</button>`;e.querySelector('button').onclick=()=>{tock();MRA=null;mrUI()};if(pop){e.classList.remove('mpop');void e.offsetWidth;e.classList.add('mpop')}}
const mrPon=d=>{MRA={d,n:0,k:0,s:[]};mrUI(1)};
function mrGolpe(){if(!b||!res||res.whiff)return;const c=Math.cos(P.a),s=Math.sin(P.a),f=b.p[0],e=b.p[2],X=P.x+e*c+f*s,F=P.f+f*c-e*s,q={tg:res.tg&&res.tg.k,c:res.tg&&res.tg.c,pura:res.word==='¡Pura!',tot:Math.hypot(f,e),off:Math.abs(e),pin:b.mode==='hole'?0:Math.min(...signs.map(z=>Math.hypot(X-z.t[1],F-(cfg.unit==='m'?z.t[0]:z.t[0]*YD))))};
 if(q.tg)suma(q.tg);const r=MRA;if(!r){trMira();return}r.k++;const v=r.d[4](q,r),g=v===true?1:v===-1?-r.n:+v||0;r.n=Math.min(r.d[3],r.n+g);
 if(r.n>=r.d[3]){const nue=!mrHecho()[r.d[0]];mrHecho()[r.d[0]]=Date.now();tope('range',mrN());MRA=null;save();word(LX('¡Superado!','Done!'));[784,988,1175,1568].forEach((f,i)=>tone(f,f,.4,.06,'triangle',.08*i));trMira();mrUI();const sg=nue&&MRET.find(d=>!mrHecho()[d[0]]);if(sg)setTimeout(()=>{if(zone==='range'&&!MRA&&S.ph!=='menu')mrPon(sg)},2200);return}
 if(r.d[5]&&r.k>=r.d[5]){toast(LX('Se acabaron las bolas','Out of balls'),LX(`${r.n} de ${r.d[3]}. Otra vez.`,`${r.n} of ${r.d[3]}. Go again.`));r.n=r.k=0;r.s=[]}mrUI(g>0);trMira()}
function mrLista(){const h=mrHecho();box(`<h2 class="big">${LX('Retos del range','Range challenges')}</h2><p>${LX(`Llevas ${mrN()} de ${MRET.length}. Elige uno y a pegar bolas.`,`${mrN()} of ${MRET.length} done. Pick one and start swinging.`)}</p><div class="mrL">${MRET.map((d,i)=>`<button type="button" data-i="${i}" class="${h[d[0]]?'si':''}"><i>${h[d[0]]?'✓':i+1}</i><span><b>${LZ(d[1])}</b><small>${LZ(d[2])}</small></span></button>`).join('')}</div><div class="cta"><button class="pill x">${LX('Cerrar','Close')}</button></div>`,z=>{z.scrollTop=0;z.querySelector('.x').onclick=()=>{tock();unbox()};z.querySelectorAll('[data-i]').forEach(q=>q.onclick=()=>{tock();unbox();mrPon(MRET[+q.dataset.i])})})}
$('mrB').onclick=()=>{tock();mrLista()};
$('bMr').onclick=()=>{tock();wipe(()=>{enter('range');setTimeout(mrLista,450)})};

/* ---------- evento de la semana: tres hoyos con una norma rara, la misma semilla para todos y tantos intentos como quieras ----------
   m: lo que cambia en las físicas (Golf.mod) · k: único palo · w: viento · z: jugar con la otra mano · o: de noche */
const EVI={xxl:'<ellipse cx="24" cy="34" rx="20" ry="8" fill="#16324a"/><path d="M24 33V6l14 5-14 5" fill="#ff5a3c"/>',luna:'<circle cx="24" cy="24" r="18" fill="#fff3c4"/><circle cx="17" cy="18" r="4" fill="#e9d596"/><circle cx="31" cy="29" r="5" fill="#e9d596"/><circle cx="19" cy="33" r="2.500" fill="#e9d596"/>',wedge:'<path d="M36 4 23 32"/><path d="M23 32c-5 8-12 10-16 6 2-6 8-9 16-6z" fill="#dfe8ee"/><path d="M4 44h40"/>',viento:'<path d="M5 17h24a6 6 0 1 0-6-6M5 27h32a6 6 0 1 1-6 6M5 37h15" fill="none"/>',goma:'<path d="M4 42c4-22 10-22 14 0 3-14 7-14 10 0" fill="none" stroke-dasharray="1 7"/><circle cx="34" cy="17" r="10" fill="#ff8ac2"/><path d="M3 44h42"/>',reves:'<path d="M20 10 7 24l13 14M8 24h32M28 10l13 14-13 14" fill="none"/>',noche:'<path d="M31 6a18 18 0 1 0 11 26A15 15 0 0 1 31 6z" fill="#ffe08a"/><path d="M38 11v7M34.500 14.500h7"/>'};
const EVS=[
{id:'xxl',n:['Hoyo talla XXL','XXL hole'],d:['El hoyo mide más de un metro. No hay excusa que valga.','The hole is over a yard wide. No excuses.'],h:[3,17,9],m:{cr:8}},
{id:'luna',n:['Golf en la Luna','Golf on the Moon'],d:['La mitad de gravedad. La bola vuela lo que no está escrito y tarda en bajar.','Half the gravity. The ball flies forever and takes its time coming down.'],h:[7,15,10],m:{g:.5}},
{id:'wedge',n:['Solo el sand','Sand wedge only'],d:['Te han robado la bolsa. Te queda el sand wedge, también para los putts.','Someone nicked your bag. All you have left is the sand wedge, putts included.'],h:[3,14,9],k:8},
{id:'viento',n:['Vendaval','Gale'],d:['55 km/h de lado. Apunta a donde no quieres ir.','34 mph across you. Aim where you don\'t want to go.'],h:[17,3,2],w:{v:55,d:285}},
{id:'goma',n:['Bola de goma','Rubber ball'],d:['Bota como una pelota de playa. A ver quién la para.','It bounces like a beach ball. Good luck stopping it.'],h:[3,17,13],m:{b:.8}},
{id:'reves',n:['Con la otra mano','Wrong-handed'],d:['Hoy juegas del otro lado. El palo, el swing y tu cabeza, al revés.','Today you play from the other side. Club, swing and brain, all backwards.'],h:[2,14,17],z:1},
{id:'noche',n:['Golf a oscuras','Lights out'],d:['Tres hoyos de noche. Fíate del número y pega.','Three holes in the dark. Trust the number and swing.'],h:[9,17,18],o:1}];
const EV0=Date.parse('2026-12-21T00:00:00+01:00'),evW=()=>Math.max(0,Math.floor((Date.now()-EV0)/6048e5)),evE=()=>EVS[pruOn()&&PRU.evi>=0?PRU.evi:evW()%EVS.length],evK=()=>evW()+(pruOn()&&PRU.evi>=0?'p'+PRU.evi:''),evMejor=()=>((cfg.ev||{})[evK()]||{}).b;
function evUI(){const q=$('bEv');q.hidden=!pru('ev');$('mrT').textContent=LX('Retos del range','Range challenges');$('mrC').textContent=mrN()?LX(`${mrN()} de ${MRET.length} superados`,`${mrN()} of ${MRET.length} done`):LX('10 pruebas, de fácil a difícil','10 challenges, easy to hard');if(q.hidden)return;
 const e=evE(),d=Math.ceil((EV0+(evW()+1)*6048e5-Date.now())/864e5),m=evMejor();q.innerHTML=`<span class="evI"><svg viewBox="0 0 48 48" stroke="#16324a" stroke-width="3.600" stroke-linecap="round" stroke-linejoin="round" fill="#fffdf6">${EVI[e.id]}</svg></span><span class="ctx"><b class="big">${LZ(e.n)}</b><small>${LX('Evento de la semana','Event of the week')}, ${d<=1?LX('último día','last day'):LX(`quedan ${d} días`,`${d} days left`)}</small></span>${m?`<em class="big">${m}</em>`:''}`}
$('bEv').onclick=()=>{tock();const e=evE(),m=evMejor(),pr=e.h.reduce((a,h)=>a+HOLES[h].par,0);box(`<div class="evB"><svg viewBox="0 0 48 48" stroke="#16324a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="#fffdf6">${EVI[e.id]}</svg></div><h2 class="big">${LZ(e.n)}</h2><p>${LZ(e.d)}</p><p><b>${LX(`3 hoyos, par ${pr}. Juégalo las veces que quieras: vale la mejor.`,`3 holes, par ${pr}. Play it as often as you like: your best counts.`)}</b>${m?'<br>'+LX('Tu mejor: ','Your best: ')+m:''}</p><div class="cta"><button class="pill x">${LX('Ahora no','Not now')}</button><button class="pill big go">${LX('Jugar','Play')}</button></div>`,z=>{z.querySelector('.x').onclick=()=>{tock();unbox()};z.querySelector('.go').onclick=()=>{tock();unbox();evGo()}})};
function evGo(){if(wiping)return;const e=evE(),w=evW(),kk=evK(),run=()=>{if(MT)endMatch();if(!cfg.keep)cfg.keep={tee:cfg.tee,assist:cfg.assist,wind:cfg.wind};if(!RND.ev&&e.z){cfg.kh=cfg.hand;cfg.hand*=-1}cfg.tee='amarillas';cfg.assist='mid';cfg.wind=1;OPT.wr=0;apply();
  CO.e={hs:e.h,k:'rEV',n:LZ(e.n),l:LZ(e.n)};Object.assign(RND,{imp:0,xr:0,all:1,c:'e',sc:[],st:[],recs:{},rid:uid(),seed:20270000+w,pre:1,real:0,ev:e,evk:kk,duel:null});RND.w=e.w?{...e.w,dv:0,dd:0}:seeded(RND.seed+'w',()=>Golf.windNew());if(!e.w)RND.w.v=Math.min(16,RND.w.v);
  Golf.mod({...(e.m||{}),w:e.w?66:0});ZC.hole=e.k!=null?[e.k]:ZH;tbKey='';body.add('lockI','ev');crU.value=Golf.CRV();const k=(e.m&&e.m.cr)||1;cup.pit[0].scale.set(k,1,k);cup.pit[1].scale.set(1+(k-1)*.95,1+(k-1)*.95,1);startHole(e.h[0]);if(e.o)evNoche()};
 const F=[...new Set(e.h.map(h=>HOLES[h].tile))].filter(k=>!TL[k]);if(!F.length)wipe(run);else{busy(1);Promise.all(F.map(loadTile)).then(()=>{busy(0);wipe(run)}).catch(()=>{busy(0);note(LX('No se ha podido cargar el campo','The course could not be loaded'))})}}
const ZH=[0,1,2,3,4,5,6,7,8,9];
function evNoche(){iceSky(1);hemi.intensity=.26;sun.intensity=.16;HAZE.set('#1b2a58');scene.fog.color.copy(HAZE);cloudM.color.set('#3a4d86');cloudM.emissive.set('#1d2a55');for(const g of[hills,hills2,hills3,hills4])g.children.forEach(m=>m.material.color.set('#1d2c58'));bolaM.emissiveIntensity=1.5;NG.value=1}
/* de noche, el foco sigue a la bola */
function evTick(){if(!NG.value)return;const q=b&&b.gnd&&b.gnd.at?b.gnd.at(b.p[0],b.p[2]):[P.x,P.f];NLZ.value.set(q[0],q[1])}
function endEv(){const e=RND.ev;RND.ev=null;RND.all=0;RND.c='c';RND.sc=[];RND.st=[];Golf.mod({});ZC.hole=ZH;tbKey='';crU.value=Golf.CRV();cup.pit[0].scale.set(1,1,1);cup.pit[1].scale.set(1,1,1);if(e&&e.o){NG.value=0;bolaM.emissiveIntensity=.35;iceSky(0)}if(cfg.kh){cfg.hand=cfg.kh;cfg.kh=0}body.remove('lockI','ev');restore();save()}
function evFin(last,e){if(!last)return;const w=RND.evk,t=RND.sc.reduce((a,b)=>a+b,0);cfg.ev=cfg.ev||{};const o=cfg.ev[w],mj=!o||t<o.b;if(mj)cfg.ev[w]={b:t,id:RND.ev.id};suma('ev');tope('evd',new Set(Object.values(cfg.ev).map(q=>q.id)).size);trMira();save();e.textContent=mj?o?LX(`Tu mejor esta semana. Antes, ${o.b}.`,`Your best this week. Before, ${o.b}.`):LX('Tu primera marca de la semana. A ver si la bajas.','Your first score of the week. See if you can beat it.'):LX(`Tu mejor esta semana: ${o.b}.`,`Your best this week: ${o.b}.`);e.hidden=false}
/* en el panel de pruebas se puede elegir cualquiera de los siete */
PRUL.push(['ev','Evento de la semana','Tres hoyos con una norma rara, distinta cada semana. Sale en Jugar. Aquí eliges cuál quieres probar:',()=>`<div class="evS">${EVS.map((e,i)=>btn(`data-evi="${i}"`,evE()===e,LZ(e.n))).join('')}</div>`,(q,dr)=>q.querySelectorAll('[data-evi]').forEach(o=>o.onclick=()=>{tock();PRU.evi=+o.dataset.evi;pruPon();dr()})]);
if(cfg.kh){cfg.hand=cfg.kh;cfg.kh=0;save();apply()}
trInicio();premPon();evUI();
