/* ---------- putts de los vídeos ----------
   golfinger.vercel.app/putt abre el juego con la bola en el mismo sitio donde la dejó un jugador de verdad, para que lo acabe quien ve el vídeo.
   Tantos intentos como quiera. No cuenta para nada: va como el evento (RND.ev), que ya está fuera de tablas, hándicap y estadísticas.
   h: hoyo · b: bola · c: bandera · n: el resultado de quien lo tuvo, en metros */
const PTS={1:{h:17,b:[-28.26,129.77],c:[-27.08,132.21],n:.10}};
const ptD=d=>cfg.unit==='m'?d<1?Math.max(1,Math.round(d*100))+'\u00a0cm':num(d,1)+'\u00a0m':d<.6?Math.max(1,Math.round(d*39.37))+LX('\u00a0pulgadas','\u00a0inches'):num(d*3.2808,1)+LX('\u00a0pies','\u00a0feet');
function ptGo(id){if(wiping||GE)return;const q=PTS[id]||PTS[1],k=HOLES[q.h].tile,run=()=>{if(MT)endMatch();if(!cfg.keep)cfg.keep={tee:cfg.tee,assist:cfg.assist,wind:cfg.wind};cfg.tee='amarillas';cfg.assist='mid';cfg.wind=1;OPT.wr=0;apply();
  CO.e={hs:[q.h],k:'rPT',n:'Putt',l:'Putt'};Object.assign(RND,{imp:0,xr:0,all:1,c:'e',sc:[],st:[],recs:{},rid:uid(),seed:1,pre:1,real:0,ev:{id:'pt',pt:q,i:1,n:['Acaba tú este putt','Finish this putt'],d:['','']},evk:'pt',duel:null});RND.w={v:0,d:0,dv:0,dd:0};
  body.add('lockI','ev','pt');startHole(q.h);P.c=[...q.c];teeOff();ptBola();toast(LX('Este putt es tuyo','This putt is yours'),LX(`Quien lo tuvo se quedó a ${ptD(q.n)}.`,`Whoever had it left it ${ptD(q.n)} away.`),3600)};
 if(TL[k])wipe(run);else{busy(1);loadTile(k).then(()=>{busy(0);wipe(run)}).catch(()=>{busy(0);note(LX('No se ha podido cargar el campo','The course could not be loaded'))})}}
function ptBola(){const q=RND.ev.pt;S.ph='addr';setSpot(q.b[0],q.b[1]);toAim()}
/* no ha entrado: la bola vuelve a su sitio */
function ptOtra(){const q=RND.ev.pt,p=res.at||q.b,d=Math.hypot(p[0]-q.c[0],p[1]-q.c[1]);RND.ev.i++;RD={n:0,h:[],rec:[]};ptBola();toast(LX(`Te quedas a ${ptD(d)}`,`${ptD(d)} away`),LX('Otra vez, desde el mismo sitio.','Go again, same spot.'),2600)}
function ptFin(e){const n=RND.ev.i;$('eN').textContent=LX('¡Dentro!','It’s in!');$('eS').textContent=n===1?LX('A la primera. Eso es tener manos.','First try. That is a golden touch.'):LX(`Al intento ${n}.`,`On attempt ${n}.`);$('eA').textContent=LX('Jugar el hoyo','Play the hole');$('eRt').hidden=false;$('eRt').textContent='Retar a un amigo';e.textContent=LX(`Este putt es del hoyo ${hn(HN)}. ¿Y si pegas tú también el primer golpe?`,`This putt is on hole ${hn(HN)}. How about hitting the first shot too?`);e.hidden=false}
const ptReta=()=>shareBox(LX('Reta a un amigo','Challenge a friend'),LX('Le sale este mismo putt.','They get this exact putt.'),RND.ev.i===1?LX('Este putt lo he metido a la primera. ¿Y tú?','I holed this putt first try. Can you?'):LX(`Este putt lo he metido en ${RND.ev.i} intentos. ¿Y tú?`,`I holed this putt in ${RND.ev.i} tries. Can you?`),'https://golfinger.vercel.app/putt');
const ptHoyo=()=>{const h=HN;wipe(()=>{endEv();cfg.campo=CAMP(h);Object.assign(RND,{imp:0,xr:0,all:0,c:'x',sc:[],st:[],pre:0});startHole(h)})};
