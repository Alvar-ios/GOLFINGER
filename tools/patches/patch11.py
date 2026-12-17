import json,re
s=open('v06.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
def cut(a,z,new,inc=False):
    global s
    i=s.index(a);j=s.index(z,i)+(len(z) if inc else 0);s=s[:i]+new+s[j:]
# ================= datos: tercer bloque
i=s.index('<script type="application/json" id="campoB">');s=s[:i]+'<script type="application/json" id="campoC">'+open('campoC.json').read()+'</script>\n'+s[i:]
# ================= terreno: lo que cambia entre B (13-15) y C (10-12)
r("const eB=!!d.semi,hU=","const eB=!!d.semi,eC=d.id==='C',hU=")
r("eB?[[-131,-74],[-14,45],[62,94],[128,207]]:","eC?[[-36,6],[62,110],[184,258]]:eB?[[-131,-74],[-14,45],[62,94],[128,207]]:")
r("eB?[[-194,-138],[0,54],[196,262]]:","eC?[[-100,6],[74,158],[243,289]]:eB?[[-194,-138],[0,54],[196,262]]:")
r("c:eB?[8,240]:[0,385]","c:eC?[78,-84]:eB?[8,240]:[0,385]")
r("sm:{value:eB?1:0}}","sm:{value:eB?1:0},ex:{value:eC?-60:90}}")
r("uniform float fg,ih,sm;","uniform float fg,ih,sm,ex;")
r("sm*(1.-smoothstep(90.,240.,w.x))","sm*(1.-smoothstep(ex,ex+150.,w.x))")
r("if(eB)for(let i=0;i<110;i++){","if(eC)for(let i=0;i<120;i++){const e=i%3,X=e===1?486+rnd()*150:e?rnd()*470:-70+rnd()*560,F=e===1?-150+rnd()*500:e?-142-rnd()*120:356+rnd()*130;if(e===1&&Math.hypot(X-526,F-191)<66)continue;tr.push([X,F,.7+rnd()*.7])}\n if(eB&&!eC)for(let i=0;i<110;i++){")
r("[54,-230],[89,-250]],L=[];","[54,-230],[89,-250]].filter(a=>a[0]>d.x0&&a[1]>d.f0),L=[];")
r("for(let i=0;bu.length<d.bu.length+150&&i<3000;i++)","for(let i=0;bu.length<d.bu.length+(eC?60:150)&&i<3000;i++)")
r("hut(75,-128,8,7,3,-.6,'#c96f4a','#f4efe2')}","hut(75,eC?-125:-128,8,7,3,-.6,'#c96f4a','#f4efe2');\n  if(eC){ /* marquesina curva del campo de prácticas y edificio de la escuela */\n   const arc=(p,w,h,c,t)=>{for(let i=0;i<p.length-1;i++){const a=p[i],b=p[i+1],l=Math.hypot(b[0]-a[0],b[1]-a[1]),X=(a[0]+b[0])/2,F=(a[1]+b[1])/2,o=new T.Group(),y=Math.max(f.H(...a),f.H(...b));part(new T.BoxGeometry(l+.6,h,w*.55),'#f4efe2',o).position.set(0,h/2-1,w*.18);part(new T.BoxGeometry(l+1.2,.6,w),c,o).position.y=h-.7;if(t)part(new T.BoxGeometry(l+1.3,.35,w*.3),t,o).position.set(0,h-.35,-w*.2);o.position.set(X,y,-F);o.rotation.y=Math.atan2(b[1]-a[1],b[0]-a[0]);root.add(o)}};\n   arc([[245,199],[264,190],[285,184],[307,181],[329,182],[351,187],[371,194],[386,202]],11,5.2,'#3fa79a','#e9f4f2');arc([[238,190],[230,178],[227,164],[230,150],[238,143]],9,4.6,'#6d8ea3')}}")
r("const X=eB?-178+rnd()*400:","const X=eC?-64+rnd()*400:eB?-178+rnd()*400:")
r("F=eB?-225+rnd()*520:","F=eC?-122+rnd()*450:eB?-225+rnd()*520:")
r(" if(eB){house(206,"," if(eC)house(526,191,100,38,10,-.77,'#f3e3c3','#c96f4a');else if(eB){house(206,")
r("const tB=ho&&HO.tile==='B';","const tB=ho&&HO.tile!=='A',tC=ho&&HO.tile==='C';")
r("hills3.position.y=hills4.position.y=14;","hills3.position.y=hills4.position.y=14;hills3.position.x=tC?60:-20;hills4.position.x=tC?330:90;")
# ================= hoyos
r("const HOLES={\n","""const HOLES={
 10:{tile:'C',par:5,hcp:3,txt:'Sube hasta la caída del drive y gira a la izquierda. Tres búnkeres guardan el green.',card:[380,405,451,477],tees:[[355.5,156.7],[379,168],[421,192.8],[439,201.2]],gc:[78,-84],T:13,
  CL:[[282,126],[262,115],[243,104],[224,95],[208,85],[192,66],[178,46],[167,28],[157,10],[146,-9],[134,-27],[120,-43],[107,-56]],
  fly:[[466,216,9],[432,197,8],[385,168,12],[330,138,14],[270,112,14],[212,80,13],[165,14,12],[128,-38,10],[102,-62,8],[60,-100,6.5]]},
 11:{tile:'C',par:4,hcp:9,txt:'Un búnker guarda la entrada al green y detrás es fuera de límites.',card:[314,352,376,394],tees:[[95.4,-.4],[71.5,-31],[60.8,-54.1],[53.2,-65.9]],gc:[230,268],T:11.5,
  CL:[[124,60],[138,75],[150,94],[163,117],[173,136],[184,156],[195,176],[204,196],[211,214],[219,232]],
  fly:[[42,-88,9],[62,-52,8],[95,10,12],[140,78,13],[180,148,13],[212,212,11],[226,244,8],[236,292,6.5]]},
 12:{tile:'C',par:4,hcp:5,txt:'La calle se estrecha entre dos búnkeres y el lago espera a la izquierda del green.',card:[294,328,356,400],tees:[[158.5,214],[173.5,249],[188,275],[206.4,306.1]],gc:[-9,-28],T:12,
  CL:[[130,164],[122,146],[110,128],[92,112],[82,100],[72,88],[60,76],[47,61],[32,47],[18,34],[8,18],[1,3]],
  fly:[[224,330,10],[204,298,8.5],[168,232,12],[128,164,13],[86,102,13],[45,56,12],[12,10,10],[-6,-14,7.5],[-22,-54,6.5]]},
""")
for a,b in [("Hándicap 13. Corto","Corto"),("Hándicap 17. El","El"),("Hándicap 11. Salida","Salida"),("Hándicap 1. Lago","Lago"),("Hándicap 15. Lago","Lago"),("Hándicap 7. Salida","Salida")]:r(a,b)
r("const HL=[13,14,15,16,17,18]","const HL=[10,11,12,13,14,15,16,17,18]")
s=s.replace("'r6'+","'r9'+")
r("setTimeout(()=>loadTile('B').catch(()=>{}).then(()=>setTimeout(()=>loadTile('A').catch(()=>{}),250)),350);","setTimeout(async()=>{for(const k of ['C','B','A']){await loadTile(k).catch(()=>{});await new Promise(q=>setTimeout(q,250))}},350);")
r('<b class="big">Los seis seguidos</b><small id="h3">Par 23, con tarjeta</small>','<b class="big">Los nueve seguidos</b><small id="h3">Par 36, con tarjeta</small>')
r('<div id="hs"><button','<div id="hs">'+''.join(f'<button class="pill" data-h="{h}"><b class="big">{h}</b><small id="h{h}">Par {p}</small></button>' for h,p in ((10,5),(11,4),(12,4)))+'<button')
s=s.replace("Hoyos 13 a 18","Hoyos 10 a 18").replace("los hoyos 13 a 18","los hoyos 10 a 18")
r("min-height:96px;padding:6px}.nav #hs b{font-size:42px;line-height:1}","min-height:clamp(64px,11.5vh,92px);padding:4px}.nav #hs b{font-size:38px;line-height:1}#m3{gap:11px}#hs{gap:10px}")
r(".nav #hs button{min-height:78px}}",".nav #hs button{min-height:56px}.nav #hs b{font-size:27px}.nav #hs small{font-size:13px}#m3{gap:8px}#hs{gap:7px}#m3 .one{min-height:56px}#m3 #bAll b{font-size:24px}}")
# ================= pantalla de juego
cut("#top{display:flex;gap:8px;align-items:flex-start}",".tag{position:fixed;","""/* Por defecto se ve lo justo: al apuntar, palo y bandera; al pegar, una barra; en vuelo, los metros; al parar, dónde ha quedado.
   body.all (Ajustes, Datos en pantalla: Todos) recupera la ficha completa */
.ic{width:46px;height:46px;padding:0;display:grid;place-items:center;border-radius:15px;box-shadow:0 3px 0 var(--ink)}
.ic:active{background:var(--sun)}
.out{color:var(--paper);-webkit-text-stroke:5px var(--ink);paint-order:stroke fill;font-family:"Lilita One",Nunito,sans-serif;font-weight:400}
#top{display:flex;gap:12px;align-items:center;min-height:46px}
#col{position:absolute;right:12px;top:12px;display:grid;gap:10px}
#hud{transition:opacity .16s}
body.sw #hud,body:not(.all).fly #hud{opacity:0;visibility:hidden}
body.aim #aimB,body:not([data-z=hole]) #mapB,body:not(.aim) #mapB,body[data-z=range] #movB,body[data-z=hole] #movB{display:none}
body.map #mapB{background:var(--sun)}
#info{font-size:20px;line-height:1.15;white-space:nowrap;letter-spacing:.4px;-webkit-text-stroke-width:4.5px}
#club{display:flex;align-items:center;height:62px;overflow:hidden;flex:1}
#club button{width:40px;flex:none;height:100%;border:0;background:none;display:grid;place-items:center}
#club button:active{background:var(--sun)}
#club div{text-align:center;flex:1;line-height:1.05;white-space:nowrap}
#club b{display:block;font-size:20px}
#club small{font-size:15px}
body[data-z=putt] #club button{display:none}
#big{position:fixed;left:0;right:0;top:calc(14px + env(safe-area-inset-top));text-align:center;font-size:50px;line-height:1;pointer-events:none;opacity:0;-webkit-text-stroke-width:8px}
body.fly:not(.all) #big{opacity:1}
#toast{position:fixed;left:50%;top:calc(70px + env(safe-area-inset-top));max-width:min(360px,calc(100% - 24px));width:max-content;padding:7px 18px 8px;text-align:center;pointer-events:none;opacity:0;transform:translate(-50%,-14px);transition:opacity .18s,transform .18s;z-index:1}
#toast.on{opacity:1;transform:translate(-50%,0)}
#toast b{display:block;font-size:22px;line-height:1.1}
#toast small{display:block;font-size:14px;line-height:1.25;margin-top:2px}
#toast small:empty{display:none}
body.fly:not(.all) #toast.on~#big,body.all #toast{opacity:0}
body:not(.all) #card,body:not(.all) #mS,body:not(.all) .m span{display:none}
""")
cut("body[data-z=putt] #club div{width:176px}","#card{margin-top:12px;","")
r("@media(min-height:521px){body[data-z=hole] #word{top:min(39%,330px)}}","@media(min-height:521px){body.all[data-z=hole] #word{top:min(39%,330px)}}")
cut('<div id="hud">','<div id="card" class="pill">','''<div id="hud">
  <div id="top"><button id="gear" class="pill ic" aria-label="Pausa y ajustes"><svg width="20" height="22" viewBox="0 0 20 22" stroke="#16324a" stroke-width="5.5" stroke-linecap="round"><path d="M4.5 4v14M15.5 4v14"/></svg></button><div id="info" class="out"></div></div>
  <div id="col">
    <button id="aimB" class="pill ic" aria-label="Apuntar"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#16324a" stroke-width="3.2" stroke-linecap="round"><circle cx="12" cy="12" r="7"/><path d="M12 1.8v5M12 17.2v5M1.8 12h5M17.2 12h5"/></svg></button>
    <button id="mapB" class="pill ic" aria-label="Mapa"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#16324a" stroke-width="2.8" stroke-linejoin="round"><path d="M2.5 6 9 3l6 3 6.5-3v15L15 21l-6-3-6.5 3zM9 3v15M15 6v15"/></svg></button>
    <button id="movB" class="pill ic" aria-label="Mover la bola"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#16324a" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 0 1 14-5.3L21 9M21 3v6h-6M20 12a8 8 0 0 1-14 5.3L3 15M3 21v-6h6"/></svg></button>
  </div>
  ''')
r('<div id="tgS" class="pill tag">','<div id="toast" class="pill" role="status"><b class="big" id="toM"></b><small id="toS"></small></div>\n<div id="big" class="out" aria-hidden="true"></div>\n<div id="tgS" class="pill tag">')
# barra única al pegar
r("#met{width:min(430px,100%);padding:8px 12px 10px;display:grid;gap:6px}","#met{width:min(430px,100%);padding:8px 12px 10px;display:grid;gap:6px}\nbody:not(.all) #met{grid-template-columns:1fr;width:min(300px,74%);padding:0;border:0;background:none;box-shadow:none}body:not(.all) .m{display:block}body:not(.all) .bar{height:22px;border-radius:12px;box-shadow:0 3px 0 var(--ink)}")
# pie al apuntar: palo y botón
cut("#aimP div{display:flex;","#aimP button:active","""#aimP>div{display:flex;gap:10px;align-items:stretch;width:min(400px,100%)}
#aimP button{pointer-events:auto}
#aimP #club{pointer-events:auto}
#aimP #go{flex:0 0 42%;height:62px;background:var(--hot);color:#fff;font-size:27px;padding:0}
body:not(.new) #aimT{display:none}
body[data-z=range]:not(.aim):not(.sw):not(.fly):not(.menu) #aimP{display:grid;bottom:auto;top:12px}
body[data-z=range]:not(.aim) #aimP>div{width:210px}body[data-z=range]:not(.aim) #aimP #go,body[data-z=range]:not(.aim) #aimT{display:none}body[data-z=range]:not(.aim) #club{height:50px;border-radius:16px;box-shadow:0 3px 0 var(--ink)}
body.fly #aimP{display:none}
""")
r("#aimP button:active{transform:translateY(3px);box-shadow:0 1px 0 var(--ink)}","#aimP #go:active{transform:translateY(3px);box-shadow:0 1px 0 var(--ink)}")
r("#aimP button{height:52px}#aimP p{font-size:14px;padding:5px 14px}#aimP div{width:min(340px,100%)}","#aimP #club,#aimP #go{height:52px}#aimP p{font-size:14px;padding:5px 14px}#aimP>div{width:min(360px,100%)}#big{font-size:38px}#toast{top:12px;max-width:300px}body[data-z=range] #toast{top:72px}")
cut('<div id="aimP">','</div></div>','<div id="aimP"><p class="pill" id="aimT"></p><div><div id="club" class="pill"><button id="prev" aria-label="Palo anterior"><svg width="16" height="18" viewBox="0 0 18 20"><path d="M14 3 4 10l10 7z" fill="#16324a" stroke="#16324a" stroke-width="4" stroke-linejoin="round"/></svg></button><div><b id="cName" class="big">Driver</b><small id="cDist">208 m</small></div><button id="next" aria-label="Palo siguiente"><svg width="16" height="18" viewBox="0 0 18 20"><path d="M4 3l10 7-10 7z" fill="#16324a" stroke="#16324a" stroke-width="4" stroke-linejoin="round"/></svg></button></div><button id="go" class="pill big">¡Pega!</button></div></div>',True)
cut("for(const[id,d]of[['aL',-1]","addEventListener('keydown'","")
# presentación y final de hoyo
cut("#iF{display:flex;","#iT{display:grid;","""#intro .hd{text-align:center;padding-top:6px;pointer-events:none}
#intro .hd h2{font-size:clamp(50px,14vw,78px);-webkit-text-stroke-width:11px}
#intro .hd b{display:block;font-size:30px;line-height:1.1;-webkit-text-stroke-width:7px;margin-top:4px}
#intro p{margin:0;text-align:center;line-height:1.3}
""")
r("#iT button{height:60px;padding:0;font-size:14px;line-height:1.15;border-radius:14px;box-shadow:0 3px 0 var(--ink)}","#iT button{height:54px;padding:0;display:grid;justify-items:center;align-content:center;gap:3px;border-radius:14px;box-shadow:0 3px 0 var(--ink)}")
r("#iT button b{display:block;font-size:19px;font-weight:400}","#iT button b{font-size:20px;line-height:1;font-weight:400}")
r("border:2.5px solid var(--ink);margin-left:5px;vertical-align:1px}","border:2.5px solid var(--ink)}")
r("#iF>b{font-size:54px}#intro h2{font-size:28px}#iT button{height:50px}","#intro .hd h2{font-size:54px}#intro .hd b{font-size:24px}#iT button{height:46px}")
r('<div class="pill"><div id="iF"><b class="big" id="iN">16</b><div><h2 class="big" id="iP">Par 5</h2><p id="iX"></p></div></div></div>','<div class="hd"><h2 class="out">Hoyo <span id="iN">16</span></h2><b class="out" id="iP">Par 5</b></div>')
r('<div class="pill"><span>¿Desde qué barras sales?</span><div id="iT"></div>','<div class="pill"><p id="iX"></p><div id="iT" role="group" aria-label="Barras de salida"></div>')
r("""aria-pressed="${cfg.tee===k}"><b class="big">${Math.round(D(HO.card[i]))}<i style="background:${CARD[k]}"></i></b>${k[0].toUpperCase()+k.slice(1)}</button>`""","""aria-pressed="${cfg.tee===k}" aria-label="${k[0].toUpperCase()+k.slice(1)}, ${Math.round(D(HO.card[i]))} ${U()}"><b class="big">${Math.round(D(HO.card[i]))}</b><i style="background:${CARD[k]}"></i></button>`""")
r("#end li{display:grid;","body:not(.all) #end ol{display:none}body:not(.all) #end .cta{margin-top:14px}#end li{display:grid;")
r("grid-template-columns:repeat(6,1fr) 1.35fr;","grid-template-columns:repeat(5,1fr);")
# ajustes: salir va dentro de la pausa
r("<h2 class=\"big\">Ajustes del golpeo</h2>","<h2 class=\"big\">Pausa</h2>")
r('<div><span>Efectos del impacto</span>','<div><span>Datos en pantalla</span><div class="seg" data-k="hud"><button type="button" value="0">Pocos</button><button type="button" value="1">Todos</button></div></div>\n  <div><span>Efectos del impacto</span>')
r('<button type="button" id="ok" class="pill big">Jugar</button>','<div id="pz"><button type="button" id="home" class="pill">Salir al menú</button><button type="button" id="ok" class="pill big">Seguir</button></div>')
r("#ok{height:50px;font-size:21px;background:var(--hot);color:#fff}","#pz{display:grid;grid-template-columns:1fr 1.3fr;gap:10px;position:sticky;bottom:-16px;background:var(--paper);padding:8px 0 16px;margin-bottom:-16px}#pz button{height:50px}#ok{font-size:23px;background:var(--hot);color:#fff}")
r("$('home').onclick=()=>{tock();","$('home').onclick=()=>{$('set').classList.remove('on');tock();")
r("const cfg={gain:1,","const cfg={hud:0,gain:1,")
r("$('sGain').value=cfg.gain;","document.body.classList.toggle('all',!!+cfg.hud);$('sGain').value=cfg.gain;")
# cámara: hay más sitio libre abajo
r("const q=(H-(H<520?138:200))/H","const q=(H-(H<520?100:body.contains('new')?190:132))/H")
# textos cortos
cut("function label(){","function setClub(i){","""function label(){const d=Math.hypot(cupL.x,cupL.z),u=Math.round(cupL.y*100),p=putt(),am=S.ph==='aim',sl=Math.abs(u)<3?'':u>0?' ↗':' ↘',all=cfg.hud;$('cName').textContent=club().name;
 const site=/^(tee|fairway|green|fringe)$/.test(lie)&&!all?'':siteTxt(),hd=num(D(d),p?1:0)+' '+U();
 $('cDist').textContent=p?hd+(all?Math.abs(u)<2?', llano':` ${u>0?'↗':'↘'} ${Math.abs(u)} cm`:sl):(isFull()?'':'hasta ')+num(D(zone==='hole'?reach():club().carry*YD))+' '+U();
 $('info').textContent=zone==='range'?'':zone==='hole'?am||all?'Golpe '+(RD.n+(S.ph==='fly'||S.ph==='hit'?0:1))+(site?' · '+site:'')+(all&&!p?' · '+hd+(Math.abs(cupL.y)>1.4?` (${cupL.y>0?'+':'−'}${num(Math.abs(cupL.y))} m)`:''):''):club().name+' · '+hd+(p?sl:''):am?site:hd+(p?sl:'')}
/* aviso corto al parar la bola; con «Todos» sale la ficha de siempre */
let toT=0;const toast=(m,t='',ms=2300)=>{$('toM').textContent=m;$('toS').textContent=t;const c=$('toast').classList;c.add('on');clearTimeout(toT);toT=setTimeout(()=>c.remove('on'),ms)};
function say(){if(!res||res.whiff||!b||b.mode==='hole')return;const L=res.left,h=drawn(),why=res.keep?res.msg.split('. ')[0].replace(/\\.$/,''):'',bk=h>1?'El backspin la trae '+far(h)+' atrás':'';
 if(zone==='range'){const o=D(b.p[2]);toast(num(D(Math.hypot(b.p[0],b.p[2])))+' '+U(),why||bk||(Math.abs(o)>4?num(Math.abs(o))+' '+U()+(o>0?' a la derecha':' a la izquierda'):''));return}
 if(res.out){toast('Un golpe más',res.out==='ob'?'Repites desde el mismo sitio':'Juegas desde donde entró');return}
 if(zone==='hole')toast(putt()?'A '+far(L):SITE[res.k]+', a '+far(L),putt()?'':why||bk);
 else toast('A '+far(L),zone==='putt'?res.msg.replace(/^Corto por [^:]+:/,'Corto:'):why||bk)}
""")
r("function show(){if(!res||res.whiff||!b){","function show(){if(!cfg.hud){$('card').classList.remove('on');say();return}if(!res||res.whiff||!b){")
r("const show2=()=>{$('card').classList.add('on');","const show2=()=>{if(!cfg.hud)return;$('card').classList.add('on');")
r("if(b&&S.ph==='fly'&&!res.shown){$('card').classList.add('on');nums();$('tip').textContent=res.msg}","if(b&&S.ph==='fly'&&!res.shown){if(cfg.hud){$('card').classList.add('on');nums();$('tip').textContent=res.msg}else{const t=putt()||res.whiff?'':num(D(Math.hypot(b.p[0],b.p[2])))+' '+U();if(t!==bigT)$('big').textContent=bigT=t}}")
r("const num=(v,d=0)=>","let bigT='';const num=(v,d=0)=>")
r("function startSwing(){body.add('sw');","function startSwing(){body.add('sw');$('toast').classList.remove('on');")
r("res.keep=res.shank||q>.62||res.thin>.3||res.fat>.3;if(res.word)word(res.word)}","res.keep=res.shank||q>.62||res.thin>.3||res.fat>.3;if(res.word&&(cfg.hud||!/^(Recta|Draw|Fade|¡Buena!)$/.test(res.word)))word(res.word)}")
r("if(k==='green'&&!putt()&&!res.keep)word('¡A green!')","if(cfg.hud&&k==='green'&&!putt()&&!res.keep)word('¡A green!')")
# etiquetas: solo la distancia a la bandera
r("if(S.ph==='aim'&&zone==='hole'&&sty!=='putt'){","if(S.ph==='aim'&&P.c&&zone!=='putt'&&sty!=='putt'){")
r("clamp((1-q.y)/2*H,H<520?100:212,H-(H<520?120:190))","clamp((1-q.y)/2*H,H<520?92:104,H-(H<520?100:140))")
r("if(sty==='range'&&(kMap>.9||kMap===0))tg('tgC',","if(cfg.hud&&sty==='range'&&(kMap>.9||kMap===0))tg('tgC',")
r("if(kMap>.9)tg('tgP',V(cupL.x,cupL.y+6,cupL.z),num(D(pinD()))+' '+U())","if(kMap>.9||(kMap===0&&!cfg.hud))tg('tgP',V(cupL.x,cupL.y+(kMap>.5?6:cup.p.scale.y*1.95),cupL.z),num(D(pinD()))+' '+U()+(Math.abs(cupL.y)>3.5?cupL.y>0?' ↗':' ↘':''))")
r("S.ph='menu';S.armed=false;body.add('menu');","S.ph='menu';S.armed=false;body.add('menu');$('toast').classList.remove('on');")
r("function endHole(){S.ph='end';","function endHole(){S.ph='end';$('toast').classList.remove('on');")
open('index.html','w').write(s);print(len(s))
