"""patch119: un hoyo empezado no se puede reiniciar. Vale también para hoyos sueltos y para el primer hoyo de una vuelta: al volver a entrar, la bola
está donde cayó. Cada tipo de vuelta (campo, The Challenge, Reto Navideño) guarda la suya; empezarla otra vez la retoma.
Uso: python patch119.py"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cab import P;p=P();rep=p.rep
# hoyos sueltos: se guarda también la semilla, el viento y las barras
rep("function midSave(){if(!(RND.all||MT)||RND.duel||RND.ev||pruOn()||!G)return;","function midSave(){if(RND.ev||pruOn()||!G||zone!=='hole')return;")
rep("m].slice(-12);\n","m].slice(-24);if(!RND.all&&!MT){const o=cfg.solo=cfg.solo||{};o[HN]={rid:RND.rid,seed:RND.seed,w:RND.w,real:RND.real?1:0,tee:cfg.tee,d:Date.now()};for(const h in o)if(!cfg.mids.some(q=>q.k===o[h].rid+':'+h))delete o[h]}\n")
rep("const midGet=()=>(RND.all||MT)&&!RND.duel&&!RND.ev?(cfg.mids||[]).find(q=>q.k===RND.rid+':'+HN):null;",
"const midDe=(rid,h)=>(cfg.mids||[]).find(q=>q.k===rid+':'+h),midGet=()=>RND.ev||pruOn()?null:midDe(RND.rid,HN),soloDe=h=>{const q=(cfg.solo||{})[h];return q&&Date.now()-q.d<7*864e5&&CARD[q.tee]&&midDe(q.rid,h)?q:null};")
rep("if(!CARD[cfg.tee])cfg.tee='amarillas';if(RND.all&&!RND.sc.length&&!RND.ev&&!RND.pre)cfg.cur=null;RD={n:0,h:[],rec:[]};if(RND.pre)RND.pre=0;else if(",
"if(!CARD[cfg.tee])cfg.tee='amarillas';RND.duel=null;RD={n:0,h:[],rec:[]};const so=!RND.all&&!MT&&!RND.ev&&!RND.xr&&!RND.imp&&!pruOn()&&soloDe(HN);if(so){RND.pre=0;Object.assign(RND,{rid:so.rid,seed:so.seed,w:so.w,real:so.real,recs:{}});cfg.tee=so.tee}else if(RND.pre)RND.pre=0;else if(")
# al acabar un hoyo suelto ya se puede repetir
rep("const last=lastH(),fin=MT&&(last||!RND.all);sendHole(n);","const last=lastH(),fin=MT&&(last||!RND.all);if(!RND.all&&!MT&&cfg.solo)delete cfg.solo[HN];sendHole(n);")
# en la presentación del hoyo: sin cambio de barras y con el botón que toca
rep("$('iT').style.display=MT?'none':'';","{const m=midGet();$('iT').style.display=MT||m?'none':'';$('iG').textContent=m?LX('A tu bola','To your ball'):'Al tee';if(m)$('iX').textContent=m.fin?LX('Este hoyo ya lo has acabado.','You already finished this hole.'):LX(`Hoyo empezado: sigues donde cayó la bola, golpe ${m.n+1}.`,`Hole in progress: you carry on where the ball ended, stroke ${m.n+1}.`)}")
rep("$('iW').style.marginBottom=MT?'12px':'';","$('iW').style.marginBottom=MT||midGet()?'12px':'';")
rep("if(!q||MT||RND.imp||RND.xr||RND.ev)return;tock();cfg.tee=q.dataset.t;","if(!q||MT||RND.imp||RND.xr||RND.ev||midGet())return;tock();cfg.tee=q.dataset.t;")
# una vuelta a medias por cada tipo
p.cut("function curSave(last){","function curOk(q){","""const curK=q=>q.c+(q.imp?'!':'')+(q.xr?'*':''),pendDe=(c,imp,xr)=>{const q=(cfg.pend||{})[curK({c,imp,xr})];return curOk(q)?q:null};
function curSave(last){if(RND.ev||!RND.all||MT||pruOn())return;const P_=cfg.pend=cfg.pend||{},k=curK(RND);if(last){delete P_[k];if(cfg.cur&&cfg.cur.rid===RND.rid)cfg.cur=null;return}P_[k]=cfg.cur={c:RND.c,sc:[...RND.sc],st:[...RND.st],rid:RND.rid,seed:RND.seed,w:RND.w,real:RND.real?1:0,xr:RND.xr?1:0,imp:RND.imp?1:0,tee:cfg.tee,d:Date.now()}}
""")
rep("function curUI(){const q=cfg.cur,w=$('curW');if(!w)return;const ok=curOk(q);if(q&&!ok){cfg.cur=null;save()}",
"function curUI(){const w=$('curW');if(!w)return;const P_=cfg.pend=cfg.pend||{};if(curOk(cfg.cur)&&!P_[curK(cfg.cur)])P_[curK(cfg.cur)]=cfg.cur;for(const k in P_)if(!curOk(P_[k]))delete P_[k];if(!curOk(cfg.cur))cfg.cur=Object.values(P_).sort((a,b)=>b.d-a.d)[0]||null;const q=cfg.cur,ok=!!q;")
rep("function curGo(){const q=cfg.cur;if(!curOk(q)||wiping)return;tock();if(q.imp||q.xr)","function curGo(){const q=cfg.cur;if(!curOk(q)||wiping)return;tock();go(ponCur(q),$('curS'))}\n/* pone la partida como estaba y dice qué hoyo toca */\nfunction ponCur(q){cfg.cur=q;if(q.imp||q.xr)")
rep("try{gritoLoad()}catch(e){}}\n  go(RH()[RND.sc.length],$('curS'))}","try{gritoLoad()}catch(e){}}\n  return RH()[RND.sc.length]}\n/* empezar una vuelta que ya está a medias es seguirla */\nconst sigue=(c,imp,xr)=>{if(pruOn())return 0;const q=pendDe(c,imp,xr);if(!q)return 0;const h=ponCur(q);setTimeout(()=>toast(LX('Sigues tu vuelta','Back to your round'),LX('Donde la dejaste','Right where you left it'),2600),900);return h};")if p.t.count("try{gritoLoad()}catch(e){}}\n  go(RH()[RND.sc.length],$('curS'))}") else rep("try{gritoLoad()}catch(e){}}\n go(RH()[RND.sc.length],$('curS'))}","try{gritoLoad()}catch(e){}}\n return RH()[RND.sc.length]}\n/* empezar una vuelta que ya está a medias es seguirla */\nconst sigue=(c,imp,xr)=>{if(pruOn())return 0;const q=pendDe(c,imp,xr);if(!q)return 0;const h=ponCur(q);setTimeout(()=>toast(LX('Sigues tu vuelta','Back to your round'),LX('Donde la dejaste','Right where you left it'),2600),900);return h};")
rep("b?'b':'a';RND.sc=[];RND.st=[];go(RH()[0],$('l6'))};","b?'b':'a';RND.sc=[];RND.st=[];go(sigue(RND.c)||RH()[0],$('l6'))};")
rep("if(RND.all)RND.c=h;RND.sc=[];RND.st=[];go(RND.all?RH()[0]:+h,","if(RND.all)RND.c=h;RND.sc=[];RND.st=[];go(RND.all?sigue(h)||RH()[0]:+h,")
rep("function dvGo(c){const n=impPrep(c),","function dvGo(c){const n=sigue(c,1)||impPrep(c),")
rep("RND.pre=0;go(o.c==='h'?o.h:RH()[0])","RND.pre=0;go(o.c==='h'?o.h:sigue(o.c)||RH()[0])")
rep("RND.xr=1;RND.real=0;body.add('lockI','xr');iceSky(1);startHole(1)};","RND.xr=1;RND.real=0;body.add('lockI','xr');iceSky(1);startHole(1)},pq=!pruOn()&&pendDe('c',0,1);if(pq){cfg.cur=pq;curGo();return}")
# dejar la vuelta: solo entre hoyo y hoyo
rep("$('bCurX').onclick=()=>{tock();const L=(a,b)=>cfg.lang==='es'?a:b;","$('bCurX').onclick=()=>{tock();const L=(a,b)=>cfg.lang==='es'?a:b,q=cfg.cur;if(q&&midDe(q.rid,CO[q.c].hs[q.sc.length])){note(L('Tienes un hoyo empezado. Acábalo y después podrás dejar la vuelta.','You have a hole in progress. Finish it first, then you can drop the round.'));return}")
rep("q.querySelector('.go').onclick=()=>{tock();cfg.cur=null;save();curUI();unbox()}})};","q.querySelector('.go').onclick=()=>{tock();if(cfg.cur)delete (cfg.pend||{})[curK(cfg.cur)];cfg.cur=null;curUI();save();unbox()}})};")
p.fin(119)
