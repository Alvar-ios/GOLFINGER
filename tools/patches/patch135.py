"""135: partidas entre colegas. Clasificación en vivo en todos los formatos, hoja «Cómo va», resultado al acabar, seguir una partida desde la portada
y arreglos (hándicap a medias, resultados sin mandar al retomar, textos).
Uso: python3 tools/patches/patch135.py index.html"""
import sys,os
f=sys.argv[1];s=open(f,encoding='utf-8').read();AQ=os.path.dirname(os.path.abspath(__file__));P=lambda n:open(os.path.join(AQ,'p135',n),encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
def corta(a,b,x,desde=0):
    """cambia desde a (incluida) hasta b (sin incluir)"""
    global s
    assert s.count(a)==1,(s.count(a),a[:120]);i=s.index(a);j=s.index(b,i);s=s[:i]+x+s[j:]
# ---------- estilos ----------
R('</style><!-- valderrama-2 -->',P('partida.css')+'</style><!-- valderrama-2 -->')
# ---------- datos ----------
# con hándicap, el servidor daba un total desde el primer hoyo y la partida parecía acabada
R("throw x}return j};","throw x}return mOk(j)};")
R("const api=async(f,b={})=>","""/* lo que llega de una partida: acabado es haber jugado todos los hoyos */
const mOk=j=>{if(!j||typeof j!=='object')return j;const L=j.entries?[j]:j.matches||j.duels||[];for(const m of L)for(const e of m.entries||[])if(e.total!=null&&e.sc&&e.sc.length<mLen(m))e.total=null;return j};
const api=async(f,b={})=>""")
R("const mInfo=m=>",P('partida.js')+"const mInfo=m=>")
corta("const standing=m=>","\n","")
# ---------- marcador de arriba ----------
corta("function mbUI(pop){","\n const t=sbSt(MT,...x),sd=","""function mbUI(pop){const e=$('mb');if(!e)return;const gp=MT&&aG(MT),x=MT&&!gp&&myX(MT),no=()=>{e.dataset.h='';e.innerHTML='';body.remove('mbx')},nw=mtN?`<small class="nw">${hx(mtN)}</small>`:'',pon=h=>{if(e.dataset.h!==h){e.innerHTML=h;e.dataset.h=h;if(pop){e.classList.remove('pop');void e.offsetWidth;e.classList.add('pop')}}body.add('mbx')};
 if(gp){const R=lbR(MT),y=R.find(p=>p.me),o=R.find(p=>!p.me&&p.n);if(!y||!o){no();return}const c=(k,p,n)=>`<span class="${k}"><u>${hx(n)}</u><em class="${tpc(p.d)}">${p.n?tp(p.d):'–'}</em></span>`;
  pon(`<div class="mbr mbs" role="button" aria-label="${LX('Cómo va la partida','Match standings')}">${c('y',y,paN(y.E.filter(q=>q.me)))}<b class="big">${y.n?ordN(y.pos):'–'}</b>${c('o',o,paN(o.E))}</div>`+(nw||(o.n!==y.n?`<small>${hx(paN(o.E))}, ${thru(o,MT)}</small>`:'')));return}
 if(!x){no();return}""")
R("half(b)}<i class=\"c2\"></i></small>`:'');\n if(e.dataset.h!==h){e.innerHTML=h;e.dataset.h=h;if(pop){e.classList.remove('pop');void e.offsetWidth;e.classList.add('pop')}}body.add('mbx')}","half(b)}<i class=\"c2\"></i></small>`:'')+nw;pon(h)}\n$('mb').onclick=()=>{if(MT&&(S.ph==='aim'||S.ph==='addr'))mBox(MT,1)};")
# ---------- ficha del hoyo ----------
R("api('match',{p_match:MT.code,p_code:ME()}).then(m=>{if(MT&&m.code===MT.code){MT.entries=m.entries;mbUI()}}).catch(()=>{})}else if(MT&&teamed(MT)){","}else if(MT){const t=mPos(MT);$('iX').innerHTML=`<span class=\"ixh\">${teamed(MT)?LX('Parejas a golpes','Pairs stroke play'):MT.group?hx(MT.group.name):LX('Duelo','Duel')}</span>${t?`<span class=\"mps\">${hx(t)}</span>`:`<span class=\"ixt\">${HO.txt}</span>`}`}else if(0){")
corta("else if(0){","else if(RND.ev)$('iX')","")
R("mbUI();{const m=midGet(),sinT=","mbUI();if(MT&&Date.now()-mtT>4e3)mtVe(1).then(()=>{if(S.ph==='intro'&&MT)teeUI()});{const m=midGet(),sinT=")
R("$('iB').onclick=()=>{tock();wipe(()=>{menu();page(3)})}","$('iB').onclick=()=>{tock();const g=MT&&MT.group,d=!!MT;wipe(()=>{if(d)cpOpen(g?'g':'d',g&&g.code);else{menu();page(3)}})}")
# ---------- fin de hoyo ----------
R('<p id="eC" hidden></p>','<div id="eC" hidden></div>')
for a in ['#end ol{list-style','body:not(.all) #end ol{','#end li{display:grid','#end li+li{border-top:1px','#end li span:last-child{','#end ol{max-height:30vh}']:R(a,a.replace('#end ol','#end #eL').replace('#end li','#eL li'),1)
R('<button id="eRt" type="button" class="pill">Retar a un amigo</button>','<div class="eR2"><button id="eTj" type="button" class="pill" hidden>Tu tarjeta</button><button id="eRt" type="button" class="pill">Retar a un amigo</button></div>')
R("$('eA').textContent=fin?'Ver partida'","$('eTj').hidden=!(MT&&RND.all&&last);$('eA').textContent=fin?'Ver partida'")
R("setTimeout(()=>{if(S.ph==='end'&&RND.all&&RND.sc.length===RH().length)openCard(0)},calm?300:1300);body.add('rd');","if(!MT){setTimeout(()=>{if(S.ph==='end'&&RND.all&&RND.sc.length===RH().length)openCard(0)},calm?300:1300);body.add('rd')}")
R("if(RND.ev){evFin(last,e);return}const o=await flush();","if(RND.ev){evFin(last,e);return}if(MT&&ME()){mtYo();mcSave(last);mtFin();mbUI()}const o=await flush();")
corta(" if(MT){try{const m=await api('match',{p_match:MT.code,p_code:ME()});if(S.ph!=='end'||HN!==hn||!MT)return;","\n if(!RND.real){e.textContent="," if(MT){mtVe(1);return}")
R("$('eM').onclick=()=>{tock();wipe(()=>{menu();page(1)})}","$('eTj').onclick=()=>{tock();openCard(1)};$('eM').onclick=()=>{tock();wipe(()=>{menu();page(1)})}")
# ---------- jugar y retomar ----------
R("const j=await api('match_join',{p_code:ME(),p_match:code,p_rid:uid(),p_assist:cfg.assist});if(j.total!=null){","await flush();const j=await api('match_join',{p_code:ME(),p_match:code,p_rid:uid(),p_assist:cfg.assist});if(j.total!=null){if(cfg.mcur&&cfg.mcur.c===code){cfg.mcur=null;save()}")
R("curUI(){const w=$('curW');if(!w)return;","curUI(){const w=$('curW');if(!w)return;if(mcOk()&&!(curOk(cfg.cur)&&cfg.cur.d>cfg.mcur.d)){const m=cfg.mcur;w.dataset.m=1;w.hidden=false;$('curT').textContent=LX('Sigue la partida','Resume your match');$('curS').textContent=(m.g||m.o.join(', ')||LX('Duelo','Duel'))+' · '+LX('hoyo ','hole ')+hn(m.h)+(m.n?' · '+(m.p?tp(m.p):LX('al par','level')):'');return}delete w.dataset.m;")
R("$('bCur').onclick=curGo;$('bCurX').onclick=()=>{tock();if(!curOk(cfg.cur))return;","$('bCur').onclick=async()=>{if(!$('curW').dataset.m){curGo();return}if(wiping)return;tock();busy(1);try{await playMatch(cfg.mcur.c)}catch(e){note(e.message);if(/ya no existe/.test(e.message)){cfg.mcur=null;save();curUI()}}busy(0)};$('bCurX').onclick=()=>{tock();if($('curW').dataset.m){cfg.mcur=null;save();curUI();note(LX('La partida no se borra: la tienes en Colegas y puedes seguirla cuando quieras.','The match is not deleted: you will find it in Friends and can carry on any time.'));return}if(!curOk(cfg.cur))return;")
R('RND.pre=1;cpClose();go(j.hole||RH()[sc.length])}','RND.pre=1;cpClose();mcSave(0);save();go(j.hole||RH()[sc.length])}')
# ---------- en el grupo ----------
corta("const matchCard=m=>{","\nfunction cpOpen(","""const mCa={},matchCard=m=>{mCa[m.code]=m;const me=m.entries.find(e=>e.me),fin=me&&me.total!=null,tm=teamed(m),gp=aG(m),E_=m.entries,w=mFin(m),r=mRes(m),algo=E_.some(started),go_=tm&&!me?'':!me?'Jugar':fin?'':started(me)?'Seguir':'Jugar',
 tt=w?['Terminada','fn']:me&&!fin&&E_.length?['Te toca','me']:fin?[LX('Esperando','Waiting'),'on']:algo?['En juego','on']:['Sin empezar','no'],eq=tm&&(!gp||!w&&(!me||!started(me)));
 const dt_=[`${dot(m.tee)} <span>Barras ${m.tee}</span>`,m.group&&(tm||m.wind||m.swing)?`<span class="w">${mInfo(m)}</span>`:'',m.hcp?`<span>${LX('con hándicap','net scores')}</span>`:'',m.group||m.by&&cfg.me&&m.by===cfg.me.name?'':`<span>Reto de ${hx(m.by||'alguien')}</span>`,`<span>${ago(m.at)}</span>`].filter(Boolean).join(' · ');
 return`<div class="mc"><div class="mh"><b>${emb(m.hole?CAMP(m.hole):m.course)}${mName(m)}</b><span class="stc ${tt[1]}">${tt[0]}</span></div><p class="mt2">${dt_}</p>${r?`<p class="res">${r.g>0?icoS('copa',26):''}<span>${hx(r.t)}</span></p>`:''}${eq?teamCard(m):E_.length?lbHtml(m,8):'<p class="mt">Nadie la ha jugado aún.</p>'}<div class="ma"><span class="mal">${algo&&!m.hole?btn(`data-mv="${m.code}"`,0,LX('Hoyo a hoyo','Hole by hole'),'lnk'):''}${w?'':btn(`data-inv="${m.code}" data-t="${hx(mName(m)+', '+mInfo(m))}"`,0,'Enviar enlace','lnk')}${tm&&me&&!started(me)?btn(`data-out="${m.code}"`,0,LX('Borrarme','Leave'),'lnk'):''}</span>${go_?btn(`data-play="${m.code}"`,0,go_,'pill pl'):''}</div></div>`};""")
R(" else if(has('play')){"," else if(has('mv')){if(mCa[d.mv])mBox(mCa[d.mv])}\n else if(has('play')){")
# ---------- tarjetas: parcial de cada nueve ----------
R('''+`<div class="t"><small>Total</small><b class="big">${g}</b></div>`;if(!last)t=''','''+(()=>{const d18=rh.length>9,v2=ix>8,a=RND.sc.slice(0,9).reduce((x,y)=>x+y,0),b=RND.sc.slice(9).reduce((x,y)=>x+y,0),I_=LX('Ida','Out'),V_=LX('Vuelta','In');return`<div class="t"><small>${d18?v2?V_:I_:'Total'}</small><b class="big">${d18?v2?b:a:g}</b></div>`+(d18&&v2?`<p><span>${I_} <b class="big">${a}</b></span><span>Total <b class="big">${g}</b></span></p>`:'')})();if(!last)t=''')
R("cw=W0/9;box(X0,Y0+8,W0,262,34,ink,8)","cw=two?W0/10.45:W0/9;box(X0,Y0+8,W0,262,34,ink,8)")
R("else x.fillRect(X0,Y0,W0,68);x.restore();","else x.fillRect(X0,Y0,W0,68);if(two){x.fillStyle=sunc;x.fillRect(X0+cw*9,Y0+44,W0,87);x.fillRect(X0+cw*9,Y0+173,W0,90)}x.restore();if(two)[0,1].forEach(k=>{const v=R.sc.slice(k*9,k*9+9).reduce((a,b)=>a+b,0),d=v-par.slice(k*9,k*9+9).reduce((a,b)=>a+b,0),X=X0+cw*9+(W0-cw*9)/2,ro=k*131;F(32);txt(k?LT('Vuelta','In'):LT('Ida','Out'),X,Y0+34+ro,pap,0);const D_=d?(d>0?'+':'−')+Math.abs(d):'';F(52);const w1=x.measureText(String(v)).width;F(31);const w2=D_?x.measureText(D_).width+8:0;F(52);txt(String(v),X-(w1+w2)/2,Y0+106+ro,ink,0,'left');if(D_){F(31);txt(D_,X-(w1+w2)/2+w1+8,Y0+105+ro,ink,0,'left')}});")
# ---------- textos ----------
R('Para retar hace falta jugar con el viento en Real. Lo cambias en Ajustes.": "To challenge you need to play with the wind on Real. You can change it in Settings.','Para retar hace falta jugar con viento Real. Lo eliges al preparar la salida.": "To challenge someone you need Real wind. You choose it when setting up your round.')
R("note('Para retar hace falta jugar con el viento en Real. Lo cambias en Ajustes.')","note('Para retar hace falta jugar con viento Real. Lo eliges al preparar la salida.')")
R('var D={','var D={"Tu tarjeta": "Your scorecard", ')
open(f,'w',encoding='utf-8').write(s);print('ok',len(s))
