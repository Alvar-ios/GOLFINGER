s=open('p5.html').read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:120]);s=s.replace(a,b)
def cut(a,z,n):
    global s
    i=s.index(a);j=s.index(z,i);s=s[:i]+n+s[j:]
r("b.land={k:g.k,vn:land,spin:b.w*60/6.2832}","b.land={k:g.k,vn:land,spin:b.w*60/6.2832,p:[b.p[0],b.p[2]]}")
# ---------- HUD
r("body:not([data-z=hole]) #mapB,body:not([data-z=hole]) #info{display:none}","body:not([data-z=hole]) #mapB,body[data-z=range] #info,body[data-z=putt] #info{display:none}")
r("#tgP{background:var(--hot);color:#fff}","#tgP{background:var(--hot);color:#fff}\n#tgS{font-size:25px;font-family:'Lilita One',Nunito,sans-serif;font-weight:400;padding:3px 13px;border-width:3px;border-radius:14px}\n#tgS.ok{background:#8fe06a}")
r('<div id="tgC" class="pill tag"></div>','<div id="tgS" class="pill tag"></div><div id="tgC" class="pill tag"></div>')
r("#mS .bar u{background:var(--hot)}","#mS .bar u{background:var(--hot)}\n#mS.rit u{display:none}#mS.rit .bar{background:linear-gradient(90deg,#ffb9a6 0 24%,#ffe08a 24% 38%,#8fe06a 38% 62%,#ffe08a 62% 76%,#ffb9a6 76%)}\n#ndl{position:absolute;top:-1px;bottom:-1px;width:8px;margin-left:-4px;border-radius:4px;background:var(--ink);display:none}#mS.rit.on #ndl{display:block}")
r('<s id="tick"></s>','<s id="tick"></s><s id="ndl"></s>')
r(".m{white-space:nowrap;display:grid;grid-template-columns:78px 1fr 46px;",".m{white-space:nowrap;display:grid;grid-template-columns:72px 1fr 58px;")
r(".m{grid-template-columns:70px 1fr 48px}",".m{grid-template-columns:66px 1fr 56px}")
r("<small>Más alto pide un barrido más rápido.</small>","<small>Más alto pide un barrido más rápido. En el juego corto se adapta solo a tu ritmo.</small>")
r("cl:{range:0,chip:8,putt:9}}","cl:{range:0,chip:8,putt:9},tempo:{t:0,m:0,nt:0,nm:0}}")
# ---------- modo de golpe corto
r("const onTee=()=>","/* golpe corto: putt, wedges y chips. La distancia la da la subida; el ritmo solo corrige */\nconst sh=()=>putt()||club().kind==='wedge'||ST()==='chip',lieOn=()=>zone==='hole'||zone==='chip';let nest=.3,TB=null,tbKey='';\nconst onTee=()=>")
r("ballY=()=>BR+(club().tee","ballY=()=>BR-(lieOn()&&(!b||b.p[0]<.05&&b.t<.1)?lie==='rough'?nest*.026:lie==='sand'?.006+nest*.03:0:0)+(club().tee")
r("const reach=()=>club().carry*YD*Math.pow(zone==='hole'?Golf.LIE[lie][0]:1,1.6);","""const reachOf=c=>c.carry*YD*Math.pow(lieOn()?Golf.face(c,lie,nest).v*(c.tee&&lie!=='tee'?.9:1):1,1.6),reach=()=>reachOf(club());
/* Tabla subida → dónde bota y dónde para, con este palo, este sitio y esta cuesta. La usan la marca, la cifra en vivo y el aro */
function plan(){const key=[cfg.club,P.x,P.f,P.a.toFixed(3),lie,nest,cfg.hand,zone].join();if(key===tbKey)return;tbKey=key;TB=null;if(!sh()||S.ph==='menu')return;const c=club(),t=[[0,0,0]],g=G?Golf.terrain(G,P.x,P.f,P.a):null;
 if(putt()){const fv=Golf.face(c,lie,nest).v;let E=0,hi=0;for(let d=.25;d<=30;d+=.25){const q=g?g(d,0):{h:0,k:'green'};E+=2*9.81*Golf.SURF[q.k].roll*.25;hi=Math.max(hi,E+2*9.81*q.h);const v=Math.sqrt(Math.max(0,hi))/c.vmax/fv;t.push([Math.max(v,t[t.length-1][0]+1e-5),d,0]);if(v>1.05)break}}
 else for(const k of [.08,.14,.2,.27,.35,.44,.54,.65,.77,.89,1]){const o=Golf.short(c,k,0,0,0,cfg.hand,'mid');if(lieOn())lieFx(o,c);const q=Golf.launch(o,0);if(g)q.gnd=g;Golf.run(q);t.push([k,Math.max(t[t.length-1][1]+.01,q.p[0]),q.carry])}
 TB=t}
const look=(x,i,o)=>{if(!TB)return 0;for(let j=1;j<TB.length;j++)if(TB[j][i]>=x){const a=TB[j-1],b=TB[j];return lerp(a[o],b[o],(x-a[i])/(b[i]-a[i]||1))}return TB[TB.length-1][o]+(i===1?.04:0)};
const distAt=k=>look(k,0,1),bsAt=d=>look(d,1,0),carAt=k=>look(k,0,2);""")
r("D=P.c&&sty!=='range'?pinD():reach(),n=mp","_p=S.drag===null&&plan(),D=P.c&&sty!=='range'?pinD():sh()&&P.c&&TB?carAt(Math.min(1,bsAt(pinD()))):reach(),n=mp")
r("aimA.D=D;aimA.g=gs(0,-D);","{const c=sh()&&!putt()&&P.c&&sty==='chip'&&TB?carAt(Math.min(1,bsAt(pinD()))):0;aimC.on=c>.5;aimC.position.set(0,gs(0,-c)+.05,-c);aimC.scale.setScalar(.16+c*.012)}\n aimA.D=D;aimA.g=gs(0,-D);")
r("const aimA=part(","const aimC=flat(new T.RingGeometry(.55,1,32),'#ffc93c',1);aimC.renderOrder=3;scene.add(aimC);\nconst aimA=part(")
r("aimL.visible=aimR.visible=S.ph==='aim';","aimL.visible=aimR.visible=S.ph==='aim';aimC.visible=S.ph==='aim'&&aimC.on&&!S.map;")
# ---------- gesto
r("if(S.x>S.max){S.max=S.x;S.turn=0}else if(","const m0=S.max;if(S.x>S.max){S.max=S.x;S.turn=0;if(sh()&&S.tk&&m0<S.tk&&S.max>=S.tk){tone(1320,1180,.035,.05);try{navigator.vibrate&&navigator.vibrate(6)}catch(e){}}}\n else if(sh()&&!S.turn&&speedAt(t,60)<.3+.6*S.max)S.max=Math.max(S.x,.001); /* si vuelves despacio, estás ajustando la subida, no pegando */\n else if(")
r("S.h.push({t,x:S.x,y:S.y});while(S.h.length>60)S.h.shift();\n if(S.x<=0)","S.h.push({t,x:S.x,y:S.y});while(S.h.length>60)S.h.shift();if(sh()&&!S.turn&&S.max<=.02&&S.x<=.005){calmClub();return}\n if(S.x<=0)")
r("function cross(t,y){\n const h=S.h,v=","/* tu velocidad natural para esa subida; el juego aprende la tuya y la toma como ritmo bueno */\nconst vExp=k=>(S.touch?1.2+7*k:1+6*k)*cfg.full;\nfunction rhythm(v){const i=S.touch?'t':'m',T=cfg.tempo,lr=Math.log(v/vExp(S.max))-T[i],n='n'+i;if(Math.abs(lr)<1.5){T[i]=clamp(T[i]+lr*Math.max(.10,.5/(1+T[n])),-1,1.1);T[n]++}return lr}\nfunction cross(t,y){\n const h=S.h,rw=Math.max(speedAt(t,42),.88*speedAt(t,85)),s_=sh(),v=s_?rw>.28?1:0:")
r("v=s_?rw>.28?1:0:Math.max(speedAt(t,42),.88*speedAt(t,85))/vFull()","v=s_?rw>.28?1:0:rw/vFull()")
r("hit(clamp(S.max/.97),v,path,-y/A.tol)}","s_?hit(clamp(S.max),1,path,-y/A.tol,T0(rw)):hit(clamp(S.max/.97),v,path,-y/A.tol)}\nconst T0=rw=>rhythm(rw);")
r("const v=speedAt(t,60);if(S.turn&&S.x<.38&&v/vFull()>(putt()?.12:.22))","const v=speedAt(t,60);if(S.turn&&(sh()?S.x<S.max*.7&&v>.5*vExp(S.max)*Math.exp(cfg.tempo[S.touch?'t':'m']):S.x<.38&&v/vFull()>.22))")
# ---------- golpe
r("function hit(bs,sp,path,strike){\n const c=club();res=Golf.shot(c,bs,sp,path,strike,cfg.hand);res.club=cfg.club;","function hit(bs,sp,path,strike,lr=0){\n const c=club(),sc=sh();res=sc?Golf.short(c,bs,lr,path,strike,cfg.hand,cfg.assist):Golf.shot(c,bs,sp,path,strike,cfg.hand);res.club=cfg.club;res.sc=sc;")
r("if(zone==='hole'&&!res.whiff)lieFx(res,c);","if(lieOn()&&!res.whiff)lieFx(res,c);")
r("S.lag=0;meters(bs,sp);","S.lag=0;meters(bs,sp,sc?lr:null);")
r("const pure=res.pure=!res.shank&&q<.28&&Math.abs(path)<2.2&&(","const pure=res.pure=!res.shank&&q<.28&&Math.abs(path)<2.2&&(!sc||Math.abs(lr)<=Golf.TEMPO[cfg.assist].dead)&&(sc||")
r("sHit(c.kind,p,q);","sHit(c.kind,p,q,lieOn()?lie:'');")
i=s.index("if(J&&!putt()){const o=V(0,.04,0)");j=s.index("\n if(zone==='hole'){RD.n++",i)
s=s[:i]+"""if(J&&!putt()){const o=V(0,.04,0),d=V(0,0,-1),L=lieOn()?lie:'';star.t=0;star.s=(.07+.16*p)*Math.sqrt(J)*(pure?1.3:1)*(L==='sand'?.5:1);
   if(L==='sand')burst(o,(26+34*p)*J|0,['#f5dd9b','#fdebb8','#e9cf8a','#fff6d8'],1.3+2.6*p,1.9+1.9*p,.019,d);
   else if(L==='stone'||L==='path')burst(o,(12+10*p)*J|0,['#ffc93c','#ffffff','#ff9a3c'],2.4+2*p,1.4,.008,d);
   else if(L==='rough')burst(o,(16+22*p)*J|0,['#d9c871','#8fac4c','#a9b653','#6f8f3a'],1.2+2.6*p,1.5+p,.017,d);
   else if(c.kind==='wood')burst(o,10*J|0,['#ffffff','#ffc93c'],1.6+2*p,1.2,.011,d);
   else burst(o,(6+20*p)*J|0,['#4ea23c','#7fce55','#7a5233'],.8+3*p,1+p,.015,d)}"""+s[j:]
r("res.word=res.shank?'¡Socket!':","res.word=res.shank?'¡Socket!':res.thin>.3?'¡Filazo!':res.fat>.3?'Pesada':")
r("res.msg=res.shank?'Te la has comido con el cuello del palo.':","res.msg=res.shank?'Te la has comido con el cuello del palo.':res.thin>.3?'Has dado un tirón: de filo, baja y sin spin.':res.fat>.3?'Te has frenado antes de la bola: pesada y corta.':")
r("res.keep=res.shank||q>.62;","res.keep=res.shank||q>.62||res.thin>.3||res.fat>.3;")
cut("function lieFx(o,c){","/* Qué ha pasado con el hoyo, contado","""function lieFx(o,c){Golf.contact(o,c,lie,nest,cfg.hand);if(c.kind==='putt')return;const g=Golf.terrain(G,P.x,P.f,P.a)(0,0);
 if(c.tee&&lie!=='tee'){o.v*=.9;o.la-=3.5}o.la=clamp(o.la+Math.atan(g.hf)*57.3*.7,3,66);o.tilt=clamp(o.tilt-Math.atan(g.hr)*57.3*.9,-45,45);o.dir-=g.hr*6}
/* cómo ha quedado la bola: en rough, de alta a hundida; en arena, limpia o enterrada si cayó a plomo */
const sit=(k,x,f,plug)=>{const h=Golf.hash(x,f);return k==='rough'?.04+.9*h:k==='sand'?plug>12.5?.62+.34*h:.04+.3*h:k==='stone'?h:.3};
/* metros que rueda tras el primer bote; negativos si el spin la trae de vuelta */
const runOut=()=>{if(!b||!b.land)return 0;const[x,y]=b.land.p,l=Math.hypot(x,y)||1;return((b.p[0]-x)*x+(b.p[2]-y)*y)/l};
const spinSays=()=>{if(putt()||!b.land||res.thin>.3)return'';const q=runOut(),n=b.land.spin,k=b.land.k;return k==='sand'||k==='water'?'':q<-.5?` El backspin la trae ${far(-q)} atrás.`:n<3400&&q>6?` Sin apenas spin, ha corrido ${far(q)}.`:q<2&&b.carry>25&&(k==='green'||k==='fringe')?' Bota y muerde.':''};
""")
# ---------- veredictos
r("+(res.keep||putt()?'':res.word==='¡Pura!'?' Golpe perfecto.':'');","+(spinSays()||(res.keep||putt()?'':res.word==='¡Pura!'?' Golpe perfecto.':''));res.plug=b.plug;")
r("al>1.2?'Larga: un poco más suave.':'Buena distancia, desviada de línea.';return}","al>1.2?'Larga: un poco más suave.':'Buena distancia, desviada de línea.';res.msg+=spinSays();return}")
r("f.mu>.5?'Al búnker.'","f.k==='sand'?'Al búnker.'");r("f.mu>.1?(al<0","f.k!=='green'?(al<0")
r("al<-1.2?'Corta: un poco más de velocidad.'","al<-1.2?'Corta: sube un poco más el palo.'");r("'Larga: un poco más suave.'","'Larga: sube menos el palo.'")
r("`Corto por ${far(-al)}.`","`Corto por ${far(-al)}: sube más el palo.`");r("al>1.2?'Larga: más suave.'","al>1.2?'Larga: sube menos el palo.'")
r("'No ha llegado a green: dale más.':'Se ha pasado el green: más suave.'","'No ha llegado a green: sube más el palo.':'Se ha pasado el green: sube menos.'")
# ---------- colocar
r("function setSpot(x,f){","function setSpot(x,f,plug){")
r("if(lie==='water')lie='stone';G.clear(x,f);","if(lie==='water')lie='stone';nest=sit(lie,x,f,plug||0);G.clear(x,f);")
r("c=max;for(let i=8;i>=max;i--)if(CLUBS[i].carry*YD*Math.pow(Golf.LIE[lie][0],1.6)*1.03>=E){c=i;break}if(lie==='sand'&&E<52)c=8}","const rc=i=>reachOf(CLUBS[i]);c=8;for(let i=8;i>=max;i--){if(rc(i)>rc(c))c=i;if(rc(i)*1.03>=E){c=i;break}}}")
r("S.ph='addr';setSpot(t[0],t[1]);toAim();","S.ph='addr';setSpot(t[0],t[1],o?0:res.plug);toAim();")
r("if(zone==='putt'){const a2=q()*6.283,r2=Math.sqrt(q())*R*.8;","if(bk){x=cx+G.sand[0]+(q()-.5)*2.6;f=cf+G.sand[1]+(q()-.5)*2.6}else if(zone==='putt'){const a2=q()*6.283,r2=Math.sqrt(q())*R*.8;")
r("q=Math.random;let k;\n","q=Math.random,bk=zone==='chip'&&lie!=='sand'&&q()<.24;let k;\n")
r(":Golf.surf(G,x,f)==='sand')continue;",":(Golf.surf(G,x,f)==='sand')!==bk)continue;")
r(" P=k;ghost.visible=false;"," lie=zone==='putt'?'green':bk?'sand':q()<.5?'semi':'rough';nest=sit(lie,q()*99,q()*99,bk&&q()<.25?20:0);\n P=k;ghost.visible=false;")
r("if(G)moveBall();else{P.x=P.f=0}pose();","lie='fairway';nest=.3;if(G)moveBall();else{P.x=P.f=0}pose();")
# ---------- marca
cut("/* marca en la barra","function toAddr(){","""/* marca en la barra: la subida que llega al hoyo con tu ritmo normal (sin ayuda en modo Real) */
function tick(){const t=$('tick');S.tk=0;if(!P.c||!sh()||cfg.assist==='real'||still()||!TB){t.style.display='none';return}
 const k=bsAt(pinD()+(putt()?.25:0));S.tk=k<=1?k:0;t.style.display=k<=1.02?'block':'none';t.style.left=clamp(k)*100+'%'}
""")
r('<div class="m" id="mB"><span>Subida</span><div class="bar"><u></u></div>','<div class="m" id="mB"><span>Subida</span><div class="bar"><u></u><s id="tick"></s></div>')
r('<s id="tick"></s><s id="ndl"></s>','<s id="ndl"></s>')
# ---------- barras
cut("function meters(x,s){","function word(t){","""function meters(x,s,lr=null){const c=sh();for(const[m,v]of[[mB,x],[mS,s]]){const k=clamp(v);m.children[1].firstChild.style.transform=`scaleX(${k})`;m.children[2].textContent=Math.round(k*100)+' %'}
 if(c){if(TB&&cfg.assist!=='real')mB.children[2].textContent=x>.02?far(distAt(clamp(x))):'';mS.classList.toggle('on',lr!==null);if(lr!==null){const d=Golf.TEMPO[cfg.assist].dead;$('ndl').style.left=clamp(.5+lr*.5,.03,.97)*100+'%'}mS.children[2].textContent=lr===null?'':Math.abs(lr)<=Golf.TEMPO[cfg.assist].dead?'Bueno':lr>0?'Rápido':'Lento'}}
""")
r("mB.classList.toggle('dim',!isFull());mB.children[0].textContent=isFull()?'Subida':'Impulso';","{const c=sh();mS.classList.toggle('rit',c);mS.classList.remove('on');mS.children[0].textContent=c?'Ritmo':'Velocidad'}")
r("semi:1.35,rough:2.3,","semi:1.35,rough:1.5+1.6*nest,")
r("putt()?.28:zone==='chip'?1.25:1;bU.dry.value=ho&&lie==='rough'?.6:0;","putt()?.28:zone==='chip'?{semi:1.25,rough:1.5+1.6*nest,sand:0}[lie]:1;bU.dry.value=ho&&lie==='rough'?.6:0;")
r("const s=Math.abs(res.strike),con=","const dv=Math.round((Math.exp(res.lr||0)-1)*100),s=Math.abs(res.strike),con=")
r("vel=['Velocidad',num(Math.min(1.5,res.sp)*100)+' %']","vel=res.sc?['Ritmo',(dv>0?'+':'')+num(dv)+' %']:['Velocidad',num(Math.min(1.5,res.sp)*100)+' %']")
r("['Rodada',num(D(Math.max(0,Math.hypot(b.p[0],b.p[2])-b.carry)),zone==='chip'?1:0)+' '+U()]","['Rodada',num(D(runOut()),Math.abs(runOut())<10?1:0)+' '+U()]")
r("num(D(Math.max(0,tot-car)),1)","num(D(runOut()),1)")
# ---------- rótulos
r("function label(){const d=","const siteTxt=()=>SITE[lie]+(lie==='rough'?nest>.6?', hundida':nest<.28?', bola alta':'':lie==='sand'&&nest>.55?', enterrada':'');\nfunction label(){const d=")
r("l=Golf.LIE[lie][0];","l=0;");r("+' · '+SITE[lie]+(p?","+' · '+siteTxt()+(p?")
r(" $('cDist').textContent=zone==='putt'?"," if(zone==='chip')$('info').textContent=siteTxt();\n $('cDist').textContent=zone==='putt'?")
r("'Arrastra para apuntar a donde quieras botarla'","'Arrastra para apuntar. El aro amarillo es donde bota; luego rueda'")
r(":'Arrastra para apuntar. La flecha marca hasta dónde vuela un golpe perfecto'",":sh()&&P.c?'Arrastra para apuntar. La flecha marca dónde tiene que botar':'Arrastra para apuntar. La flecha marca hasta dónde vuela un golpe perfecto'")
# ---------- sonido
r("function sHit(k,p,q){const v=.12+.38*p,d=1-.3*q;","function sHit(k,p,q,L){const v=.12+.38*p,d=1-.3*q;\n if(L==='sand'){puff('bandpass',1500,.20,v*1.1,.5);puff('lowpass',520,.16,v*.9);tone(150,70,.08,v*.6);return}\n if(L==='stone'||L==='path'){tone(2900,2300,.07,v*.35);puff('highpass',3600,.05,v*.7)}\n if(L==='rough')puff('bandpass',950,.15,v*.8,.5);\n ")
r("tone(130,55,.1,.05+.22*k);","if(e.k==='path'||e.k==='stone')tone(1650,1100,.05,.05+.16*k,'triangle');else tone(130,55,.1,.05+.22*k);if(e.bite>3.2&&e.k==='green'&&J)puff('bandpass',2600,.07,.07,1.2);")
# ---------- bucle
r("spinN.rotation.x+=Math.min(38,air?b.w*.12:sp/.05)*gt*(air?-1:1)","spinN.rotation.x+=Math.min(38,air?b.w*.12:sp/.05)*gt*(air||b.slip>.5?-1:1)")
r(" if(S.ph==='aim'&&zone==='hole'&&sty!=='putt'){"," $('tgS').style.display='none';if(S.ph==='addr'&&sh()&&TB&&cfg.assist!=='real'&&S.max>.04&&kAim<.05){cam.updateMatrixWorld();const q=V(head.position.x*cfg.hand,head.position.y+.12,head.position.z).project(cam),el=$('tgS'),m=distAt(clamp(S.max)),p=P.c?pinD():0;el.style.display='block';el.textContent=far(m);el.classList.toggle('ok',p>0&&Math.abs(m-p-(putt()?.25:0))<Math.max(putt()?.3:.7,p*.05));el.style.transform=`translate(${clamp((q.x+1)/2*W,52,W-52)}px,${(1-q.y)/2*H}px) translate(-50%,-190%)`}\n if(S.ph==='aim'&&zone==='hole'&&sty!=='putt'){")
r("const end=e=>{if(S.drag===e.pointerId){S.drag=null;return}","const end=e=>{if(S.drag===e.pointerId){S.drag=null;pose();return}")
r("window.lab={","window.lab={plan,distAt,bsAt,carAt,sh,get TB(){return TB},get nest(){return nest},set nest(v){nest=v;tbKey='';pose();tick()},set lie(v){lie=v;tbKey='';pose();tick()},runOut,")
r("hit:(a,c,p,s)=>{if(S.ph==='addr')hit(a,c,p,s)}","hit:(a,c,p,s,l)=>{if(S.ph==='addr')hit(a,c,p,s,l)}")
open('index.html','w').write(s);print(len(s))
