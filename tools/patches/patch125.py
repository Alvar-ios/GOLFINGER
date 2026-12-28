"""125 · Tipos de golpe, en el modo pruebas (interruptor «tg», pedido por Álvaro, 28 dic).
Cada palo menos el driver tiene golpe completo y chip: la barra entera del chip son unos 30 m, así que se mide mucho mejor.
El putter tiene barras de 5, 10 y 25 m (y 40 si hace falta). El juego elige la que toca y se puede cambiar al apuntar.
Con el interruptor apagado, tgK() es siempre 1 y todo queda como estaba."""
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("const PRU_OK={eq:0,app:0,","const PRU_OK={eq:0,app:0,tg:0,")
r("isFull=()=>club().kind==='wood'||club().kind==='iron',","isFull=()=>!tgC()&&(club().kind==='wood'||club().kind==='iron'),")
r("putt()?'putt':club().kind==='wedge'&&pinD()<46?'chip':'range';","putt()?'putt':(club().kind==='wedge'||tgC())&&pinD()<46?'chip':'range';")
r("const sh=()=>putt()||club().kind==='wedge'||ST()==='chip',","const sh=()=>putt()||club().kind==='wedge'||tgC()||ST()==='chip',")
r("reach=()=>reachOf(club());","reach=()=>tgC()?TB?TB[TB.length-1][2]:tgT(club()).m*.8:reachOf(club());")
# la tabla de la barra
r("lie,nest,cfg.hand,zone,bpos_].join();if(key===tbKey)return;","lie,nest,cfg.hand,zone,bpos_,tgK().toFixed(4)].join();if(key===tbKey)return;const KG=tgK();")
r("const v=Math.sqrt(Math.max(0,hi))/c.vmax/fv;t.push(","const v=Math.sqrt(Math.max(0,hi))/c.vmax/fv/KG;t.push(")
r("const o=Golf.place(Golf.short(c,k,0,0,0,cfg.hand,'mid'),c,bpos_);if(lieOn())lieFx(o,c);const q=Golf.launch(o,0);if(g)q.gnd=g;Golf.run(q);t.push([k,Math.max(t[t.length-1][1]+.01,q.p[0]),q.carry])}","const o=Golf.place(Golf.short(c,k*KG,0,0,0,cfg.hand,'mid'),c,bpos_);if(lieOn())lieFx(o,c);const q=Golf.launch(o,0);if(g)q.gnd=g;Golf.run(q);t.push([k,Math.max(t[t.length-1][1]+.01,q.p[0]),q.carry])}")
r("function pose(){\n","function pose(){tgAuto();\n")
r("cfg.cl[zone]=i;const c=club();\n refit();","cfg.cl[zone]=i;const c=club();\n refit();tgAuto();")
r("function label(){posUI();","function label(){posUI();tgUI();")
r("$('cDist').textContent=p?hd+","$('cDist').textContent=tgC()?LX('chip, hasta ','chip, up to ')+num(D(tgT(club()).m))+' '+U():p?hd+")
# el golpe
r("function hit(bs,sp,path,strike,lr=0){\n $('mulB').hidden=true;","function hit(bs,sp,path,strike,lr=0){\n $('mulB').hidden=true;const KG=tgK();if(tgC()){path*=.6;strike*=.7;lr*=.6} /* el chip es más corto y más preciso: se nota menos el fallo */")
r("res=sc?Golf.short(c,bs,lr,path,strike,cfg.hand,cfg.assist):","res=sc?Golf.short(c,bs*KG,lr,path,strike,cfg.hand,cfg.assist):")
r("res.club=cfg.club;res.sc=sc;","res.club=cfg.club;res.sc=sc;if(sc&&!res.whiff)res.bs=bs;")
r("const p=poseClub(S.dx,S.dy*.05/ASSIST[cfg.assist].tol,S.lag);","const p=poseClub(S.dx*tgV(),S.dy*.05/ASSIST[cfg.assist].tol,S.lag);")
r("o=Golf.place(sh()?Golf.short(c,P.c&&TB?clamp(bsAt(pinD()),.05,1):1,0,0,0,cfg.hand,'mid')","o=Golf.place(sh()?Golf.short(c,(P.c&&TB?clamp(bsAt(pinD()),.05,1):1)*tgK(),0,0,0,cfg.hand,'mid')")
# la chuleta de Real
i=s.index("const NOTA={},nota=c=>{");j=s.index("\nfunction meterDots()",i)
s=s[:i]+"""const NOTA={},nota=c=>{const q=c.kind==='putt',K=tgK(),tg=tgOn(),id=[c.id,c.g.id,cfg.unit,K.toFixed(3),tg&&q?tgP_:''].join();if(NOTA[id])return NOTA[id];
 if(tg&&q)return NOTA[id]=TGN[tgP_].map(d=>{const k=Math.sqrt(2*9.81*Golf.MD.g*Golf.SURF.green.roll*d)/c.vmax/K;return[k>=.96?.955:k,cfg.unit==='m'?num(d):num(D(d),D(d)<10?1:0)]});
 return NOTA[id]=(q?[.25,.5,.75]:[.5,.75,1]).map(k=>{if(tgC()){const d=D(tgVol(c,k*K));return[k>=1?.955:k,num(d)]}const o=Golf.launch(Golf.short(c,k,0,0,0,1,'real'),q);Golf.run(o);const d=D(q?o.p[0]:o.carry);return[k>=1?.955:k,q&&d<10?num(d,1):num(d)]})};
/* ---------- Tipos de golpe (modo pruebas, «tg») ----------
   Chip: la barra entera es un golpe de unos 30 m (menos con los wedges más abiertos), contando lo que rueda en un green llano.
   Putter: la barra entera son 5, 10 o 25 m en llano; la de 40, la de siempre, solo sale si hace falta.
   tgK(): lo que multiplica a la subida. Con el interruptor apagado o en el fitting, 1. */
let tgC_=0,tgP_=2,tgX_=0,tgM_='',tgS_='',tgQ_='';
const TGP=[5,10,25,40],TGN=[[1,3,5],[2,5,10],[5,15,25],[10,25,40]],TGZ={},tgOn=()=>pru('tg')&&!(eqOn()&&EQN.fit()),tgC=()=>!!tgC_&&tgOn()&&!putt()&&!club().tee,
 tgVol=(c,k)=>{const q=Golf.launch(Golf.short(c,k,0,0,0,1,'mid'),0);q.gnd=()=>({h:0,hf:0,hr:0,k:'green'});Golf.run(q);return q.p[0]},
 tgT=c=>{const id=[c.id,c.g.id,Golf.MD.g,Golf.SURF.green.roll].join();if(TGZ[id])return TGZ[id];const m=clamp(.45*tgVol(c,1),18,30);let lo=.08,hi=1;for(let i=0;i<14;i++){const k=(lo+hi)/2;tgVol(c,k)<m?lo=k:hi=k}return TGZ[id]={m,k:hi}},
 tgPv=i=>i>2?club().vmax:Math.min(club().vmax,Math.sqrt(2*9.81*Golf.MD.g*Golf.SURF.green.roll*TGP[i])),
 tgK=()=>!tgOn()?1:putt()?tgPv(tgP_)/club().vmax:tgC()?tgT(club()).k:1,tgV=()=>!tgOn()?1:putt()?[.62,.76,.92,1][tgP_]:tgC()?.6:1;
/* elige el golpe al llegar a la bola o al cambiar de palo; lo que se toca a mano se queda hasta el golpe siguiente */
function tgAuto(){if(!tgOn())return;const s=[zone,P.x.toFixed(2),P.f.toFixed(2),lie,nest].join(),k=s+'|'+cfg.club+club().g.id;if(k===tgS_)return;if(!tgS_.startsWith(s+'|')){tgM_='';tgX_=0;if(!P.c)tgC_=0}tgS_=k;if(!P.c||!G)return;
 const dx=P.c[0]-P.x,df=P.c[1]-P.f,L=Math.hypot(dx,df),g=Golf.terrain(G,P.x,P.f,Math.atan2(dx,df)),c=club();
 if(putt()){let E=0,hi=0;for(let d=.25;d<=L+.3;d+=.25){const q=g(d,0);E+=2*9.81*Golf.MD.g*Golf.SURF[q.k].roll*.25;hi=Math.max(hi,E+2*9.81*Golf.MD.g*q.h)}const v=Math.sqrt(hi)/Golf.face(c,lie,nest).v,i=[0,1,2].find(i=>v<=tgPv(i)*.94)??3;tgX_=i>2?1:0;if(!tgM_.includes('p'))tgP_=i;else if(tgP_>2&&!tgX_)tgP_=2}
 else if(!tgM_.includes('c')){tgC_=0;if(!c.tee&&L<34&&lie!=='sand'&&lie!=='tee'){const o=Golf.short(c,tgT(c).k,0,0,0,cfg.hand,'mid');lieFx(o,c);const q=Golf.launch(o,0);q.gnd=g;Golf.run(q);tgC_=q.p[0]*.96>=L?1:0}}}
function tgUI(){const on=tgOn()&&!still();body.toggle('tg',on);if(!on)return;const e=$('tpS'),p=putt(),no=!p&&!!club().tee,q=[p,p?tgP_:tgC_,tgX_,no,cfg.unit,cfg.lang].join();if(q===tgQ_)return;tgQ_=q;e.hidden=no;e.classList.toggle('dos',!p);e.parentElement.classList.toggle('solo',no);e.setAttribute('aria-label',p?LX('Largo de la barra','Bar length'):LX('Tipo de golpe','Shot type'));
 e.innerHTML=(p?TGP.slice(0,3+tgX_).map(d=>num(D(d))+' '+U()):[LX('Completo','Full'),'Chip']).map((t,i)=>`<button type="button" data-tg="${i}" aria-pressed="${i===(p?tgP_:tgC_?1:0)}">${t}</button>`).join('')}
function tgPon(i){if(!tgOn()||!(S.ph==='aim'||S.ph==='addr')||!putt()&&club().tee)return;if(putt()){tgP_=clamp(i,0,2+tgX_);tgM_+='p'}else{tgC_=i?1:0;tgM_+='c'}tone(i?700:560,i?820:640,.05,.10,'triangle');calmClub();const c=sh();mS.classList.toggle('rit',c);mS.children[0].textContent=c?'Ritmo':'Velocidad';pose();tick();if(S.ph==='aim')toAim()}
const tgZona=()=>{if(eqOn())EQN.zonas();else ZC.chip=pru('tg')?[1,2,3,4,5,6,7,8]:[6,7,8];if(!ZC.chip.includes(cfg.cl.chip))cfg.cl.chip=enB(8,ZC.chip)};"""+s[j:]
# palo recomendado cerca del green: con chip, el más parecido a un sand que llegue
r("if(rc(i)*1.03>=E){c=i;break}}}\n if(RND.ev&&","if(rc(i)*1.03>=E){c=i;break}}\n  if(tgOn()&&E<29&&!/^(sand|tee)$/.test(lie)){const z=BL.filter(i=>CLUBS[i].kind==='wedge').sort((a,b)=>Math.abs(CLUBS[a].b.la-CLUBS[8].b.la)-Math.abs(CLUBS[b].b.la-CLUBS[8].b.la)).find(i=>tgT(CLUBS[i]).m*Math.pow(Golf.face(CLUBS[i],lie,nest).v,1.6)*.94>=E);if(z!=null)c=z}}\n if(RND.ev&&")
# controles: en la misma fila que la posición de la bola
r('<div id="pos" class="pill" role="slider"','<div id="fG"><div id="pos" class="pill" role="slider"')
r('\n<div id="dock"><div id="club" class="pill">','<div id="tpS" class="pill" role="group" hidden></div></div>\n<div id="dock"><div id="club" class="pill">')
r("#pos.off{display:none}\n","""#pos.off{display:none}
#fG{display:contents}#tpS{display:none}body.tg #fG{display:flex;gap:8px;width:min(400px,100%)}body.tg #fG #pos{flex:1 1 0;min-width:0;width:auto;padding:0 8px;gap:5px}body.tg #fG:not(.solo) #pos span{display:none}body.tg #fG #pos.off{display:none}
body.tg #tpS:not([hidden]){display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);flex:1 1 0;height:46px;padding:0;overflow:hidden;pointer-events:auto}#tpS button{border:0;border-radius:0;background:none;padding:0 4px;font:400 17px/1 "Lilita One",sans-serif;color:var(--ink);cursor:pointer;min-height:0;white-space:nowrap}#tpS.dos{grid-template-columns:1.45fr 1fr!important}#tpS button+button{border-left:3px solid var(--ink)}#tpS [aria-pressed=true]{background:var(--sun)}
body.tg[data-z=range]:not(.aim) #fG{order:2;width:270px;gap:6px}body.tg[data-z=range]:not(.aim) #tpS{height:40px}body.tg[data-z=range]:not(.aim) #tpS{flex:0 0 142px;box-shadow:0 3px 0 var(--ink)}body.tg[data-z=range]:not(.aim) #tpS button{font-size:15px}@media(max-width:380px){body.tg[data-z=range]:not(.aim) #fG{width:246px}body.tg[data-z=range]:not(.aim) #fG:not(.solo) .sh{display:none}}
@media(max-height:460px){body.tg #fG{width:100%}body.tg #tpS:not([hidden]){height:52px}}
""")
r("else if(k==='t'){cfg.guide=cfg.guide?0:1;apply()}});","else if(k==='c'&&tgOn())tgPon(putt()?(tgP_+1)%(3+tgX_):tgC_?0:1);else if(k==='t'){cfg.guide=cfg.guide?0:1;apply()}});\n$('tpS').onclick=e=>{const q=e.target.closest('[data-tg]');if(q){audio();tgPon(+q.dataset.tg)}};")
# manual y panel de pruebas
r("dónde bota; con el putter, dónde para.']]:[])])","dónde bota; con el putter, dónde para.']]:[]),...(pru('tg')?[[LX('Completo o chip','Full or chip'),LX('Todos los palos menos el driver pueden dar un chip: con la barra entera la bola se va a unos 30 metros, así que se mide mejor.','Every club except the driver can chip: a full bar sends the ball about 30 metres, so it is easier to judge.')],[LX('Barras del putter','Putter bars'),LX('5, 10 o 25 metros con la barra entera, en llano. El juego elige la que toca y tú puedes cambiarla.','5, 10 or 25 metres with a full bar on the flat. The game picks one and you can change it.')]]:[])])")
r("Apagado, como está en la web.']]","Apagado, como está en la web.'],['tg','Chip y barras de putt','Todos los palos menos el driver tienen golpe completo y chip (unos 30 m con la barra entera), y el putter, barras de 5, 10 y 25 m. El juego elige la que toca y tú la cambias al apuntar.']]")
r("function pruPon(){eqPon();","function pruPon(){eqPon();tgS_=tgQ_='';tbKey='';tgZona();")
r("pruOpen,pruPon","pruOpen,pruPon,tgPon,tgT,tgK,tgE:()=>({c:tgC_,p:tgP_,x:tgX_,m:tgM_})")
r("equipo/'+f+'.js?v=3'","equipo/'+f+'.js?v=4'")
# con la fila de las barras debajo, la cámara del putt sube la bola
r("(body.contains('new')?190:132)+(putt()?0:54))","(body.contains('new')?190:132)+(putt()&&!tgOn()?0:54))")
open(p,'w',encoding='utf-8').write(s);print('ok')
