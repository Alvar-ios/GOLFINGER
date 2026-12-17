s=open('v07.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ---------- física
r("/* terreno visto desde la bola:","""/* Bola entre los pies. p: -1 en el pie de atrás (el derecho de un diestro) … 0 en su sitio … +1 en el de delante.
   Atrás el palo llega más cerrado: sale baja, algo más rápida y con menos spin, y corre. Delante llega más abierto: alta, más lenta y con más spin, y para. */
const place=(o,c,p)=>{if(!p||c.kind==='putt'||o.whiff||o.shank)return o;const a=Math.abs(p);o.la*=p>0?1+.32*a:1-.34*a;o.v*=p>0?1-.045*a:1+.015*a;o.rpm*=p>0?1+.10*a:1-.22*a;o.pos=p;return o};
/* cuánto cambia el vuelo del golpe completo con esa posición */
const PC={},posCarry=(c,p)=>{if(!p||c.kind==='putt')return 1;const k=c.id+p;if(PC[k])return PC[k];const q=p=>run(launch(place(shot(c,1,1,0,0),c,p))).carry;return PC[k]=q(p)/q(0)};
/* terreno visto desde la bola:""")
r("return{course,SURF,","return{place,posCarry,course,SURF,")
r("const launch=(o,green)=>newBall(o.v,o.la,o.dir,o.rpm,o.tilt,green);\n","")
r("/* Bola entre los pies.","const launch=(o,green)=>newBall(o.v,o.la,o.dir,o.rpm,o.tilt,green);\n/* Bola entre los pies.")
# ---------- el cuerpo se mueve respecto a la bola
r("for(const s of [-1,1]){const g=new T.Group();const a=part(new T.SphereGeometry(1,18,12),'#fffdf6',g,.06);","const shoes=[];for(const s of [-1,1]){const g=new T.Group();shoes.push(g);const a=part(new T.SphereGeometry(1,18,12),'#fffdf6',g,.06);")
r("const ha=at(.62,t*.62-lag);","const ha=at(.62,t*.62-lag),zo=c.kind==='putt'?0:bpV*.135;ha.z+=zo*.75;shoes.forEach((g,i)=>g.position.z=(i?.19:-.19)+zo);")
r("between(m,V(-.62,1.3,i?.2:-.2),","between(m,V(-.62,1.3,(i?.2:-.2)+zo),")
r("let thMax=.5;","let thMax=.5,bpos_=0,bpV=0,arcT=-9; /* posición de la bola elegida y la que se ve, que llega con suavidad */")
r("clock+=dt;bU.time.value=clock;","clock+=dt;bU.time.value=clock;bpV=lerp(bpV,bpos_,damp(14,dt));")
# ---------- golpe, tabla de distancias y alcance
r("const reachOf=c=>c.carry*YD*","const reachOf=c=>c.carry*YD*Golf.posCarry(c,bpos_)*")
r("cfg.hand,zone].join()","cfg.hand,zone,bpos_].join()")
r("const o=Golf.short(c,k,0,0,0,cfg.hand,'mid');if(lieOn())lieFx(o,c);","const o=Golf.place(Golf.short(c,k,0,0,0,cfg.hand,'mid'),c,bpos_);if(lieOn())lieFx(o,c);")
r(" if(!res.whiff){if(lieOn())lieFx(res,c);"," if(!res.whiff){Golf.place(res,c,bpos_);if(lieOn())lieFx(res,c);")
r("Golf.contact(o,c,lie,nest,cfg.hand);","Golf.contact(o,c,lie,c.kind==='putt'?nest:clamp(nest*(1+.4*bpos_)),cfg.hand); /* atrás se coge antes la bola y entra menos hierba o arena */")
r("num(D(zone==='hole'?reach():club().carry*YD))","num(D(reach()))")
r("function setSpot(x,f,plug){","function setSpot(x,f,plug){bpos_=0;")
r("function setZone(z){zone=z;","function setZone(z){zone=z;bpos_=0;")
# ---------- control: dos zapatos y la bola
r('<div id="aimP"><p class="pill" id="aimT"></p><div><div id="club"','''<div id="aimP"><p class="pill" id="aimT"></p>
<div id="pos" class="pill" role="slider" tabindex="0" aria-label="Posición de la bola entre los pies" aria-valuemin="-2" aria-valuemax="2" aria-valuenow="0"><span id="poL">Alta</span><svg class="sh" width="17" height="30" viewBox="0 0 17 30"><path d="M8.500 2C13 2 15 6 14.500 11c-.3 3-1.300 4-1.200 7C13.500 24 12 28 8.500 28S3.500 24 3.700 18c.1-3-.9-4-1.200-7C2 6 4 2 8.500 2z" fill="#fffdf6" stroke="#16324a" stroke-width="3"/><path d="M3.800 19h9.400" stroke="#ff5a3c" stroke-width="3"/></svg><div id="poT"><i></i><i></i><i></i><i></i><i></i><b></b></div><svg class="sh" width="17" height="30" viewBox="0 0 17 30"><path d="M8.500 2C13 2 15 6 14.500 11c-.3 3-1.300 4-1.200 7C13.500 24 12 28 8.500 28S3.500 24 3.700 18c.1-3-.9-4-1.200-7C2 6 4 2 8.500 2z" fill="#fffdf6" stroke="#16324a" stroke-width="3"/><path d="M3.800 19h9.400" stroke="#ff5a3c" stroke-width="3"/></svg><span id="poR">Baja</span></div>
<div id="dock"><div id="club"''')
s=s.replace("#aimP>div{","#dock{").replace("#aimP>div{","#dock{")
r("body[data-z=range]:not(.aim) #dock{width:210px}" if "body[data-z=range]:not(.aim) #dock{width:210px}" in s else "body[data-z=range]:not(.aim) #aimP>div{width:210px}","body[data-z=range]:not(.aim) #dock{width:210px}body[data-z=range]:not(.aim) #aimP{gap:9px}body[data-z=range]:not(.aim) #pos{order:2;width:270px;height:40px}")
r("body.fly #aimP{display:none}","""body.fly #aimP{display:none}
#pos{display:flex;align-items:center;justify-content:center;gap:9px;width:min(400px,100%);height:46px;padding:0 14px;font-size:15px;pointer-events:auto;touch-action:none;cursor:pointer}
#pos span{width:40px;text-align:center;opacity:.45;transition:opacity .15s}#pos span.on{opacity:1}
#pos .sh{flex:none}
#poT{flex:1;max-width:190px;height:100%;position:relative}
#poT i{position:absolute;top:50%;width:7px;height:7px;margin:-3.500px;border-radius:50%;background:#16324a55}
#poT b{position:absolute;top:50%;left:50%;width:24px;height:24px;margin:-12px;border-radius:50%;background:#fff;border:3px solid var(--ink);transition:left .12s}
#pos.off{display:none}""")
r("#dock{width:min(360px,100%)}","#aimP{grid-template-columns:min(300px,42%) min(360px,50%);justify-content:center}#aimT{grid-column:1/-1}#pos{width:100%;height:52px}#dock{width:100%}body[data-z=range]:not(.aim) #aimP{grid-template-columns:none}")
r("/* aviso corto al parar la bola;","""/* Control de la posición: cinco sitios. El pie de delante queda a la izquierda para un diestro y a la derecha para un zurdo, como se ve al mirar la bola */
const posEl=$('pos');document.querySelectorAll('#poT i').forEach((q,i)=>q.style.left=i*25+'%');
function posUI(){const p=bpos_*cfg.hand;posEl.classList.toggle('off',putt());$('poT').lastChild.style.left=50-p*50+'%';const l=$('poL'),o=$('poR'),h=cfg.hand>0;l.textContent=h?'Alta':'Baja';o.textContent=h?'Baja':'Alta';l.classList.toggle('on',p>0);o.classList.toggle('on',p<0);posEl.setAttribute('aria-valuenow',bpos_*2);posEl.setAttribute('aria-valuetext',bpos_?(bpos_>0?'Adelantada, sale alta':'Retrasada, sale baja'):'Centrada')}
function setPos(p){p=clamp(Math.round(p*2)/2,-1,1);if(p===bpos_||putt())return;bpos_=p;tone(p>0?760:p<0?520:640,p>0?860:p<0?440:640,.05,.10,'triangle');try{navigator.vibrate&&navigator.vibrate(5)}catch(e){}pose();tick();arcT=clock+1.700;arc()}
{const at=e=>{const q=$('poT').getBoundingClientRect();setPos((.5-(e.clientX-q.left)/q.width)*2*cfg.hand)};let on=null;
 posEl.addEventListener('pointerdown',e=>{audio();e.preventDefault();on=e.pointerId;try{posEl.setPointerCapture(on)}catch(x){}at(e)});posEl.addEventListener('pointermove',e=>{if(e.pointerId===on)at(e)});for(const n of ['pointerup','pointercancel'])posEl.addEventListener(n,()=>on=null);
 posEl.addEventListener('keydown',e=>{const d=e.key==='ArrowLeft'?1:e.key==='ArrowRight'?-1:0;if(d){e.preventDefault();e.stopPropagation();setPos(bpos_+d*.5*cfg.hand)}})}
/* arco del golpe perfecto: se dibuja un momento al mover la bola, para ver cuánto sube o baja */
const ARN=46,arM=new T.InstancedMesh(new T.SphereGeometry(1,8,6),new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.95,fog:false}),ARN);arM.frustumCulled=false;arM.visible=false;arM.renderOrder=4;scene.add(arM);let arP=[];
function arc(){const c=club(),o=Golf.place(sh()?Golf.short(c,P.c&&TB?clamp(bsAt(pinD()),.05,1):1,0,0,0,cfg.hand,'mid'):Golf.shot(c,1,1,0,0,cfg.hand),c,bpos_);if(lieOn())lieFx(o,c);const q=Golf.launch(o,0),l=[];if(G)q.gnd=Golf.terrain(G,P.x,P.f,P.a);let n=0;while(!q.bounces&&!Golf.over(q)&&n++<4000){Golf.step(q,1/240);l.push([q.p[2],q.p[1],-q.p[0]])}
 arP=Array.from({length:ARN},(_,i)=>V(...l[Math.min(l.length-1,Math.round((i+1)/ARN*(l.length-1)))]))}
/* aviso corto al parar la bola;""")
r(" /* estela */\n"," arM.visible=S.ph==='aim'&&clock<arcT&&!S.map&&arP.length>0;if(arM.visible){arM.material.opacity=clamp((arcT-clock)/.350);arP.forEach((p,i)=>{pO.position.copy(p);pO.rotation.set(0,0,0);pO.scale.setScalar(cam.position.distanceTo(p)*.0042);pO.updateMatrix();arM.setMatrixAt(i,pO.matrix)});arM.instanceMatrix.needsUpdate=true}\n /* estela */\n")
r("function label(){const d=","function label(){posUI();const d=")
r("body.contains('new')?190:132)","(body.contains('new')?190:132)+(putt()?0:54))")
r("H-(H<520?100:140))","H-(H<520?100:196))")
r("else if(k==='a')a?toAddr():toAim();","else if(k==='arrowup'||k==='arrowdown'){e.preventDefault();setPos(bpos_+(k==='arrowup'?.5:-.5))}else if(k==='a')a?toAddr():toAim();")
r("A apuntar, R bola nueva,","A apuntar, flechas arriba y abajo para la posición de la bola, R bola nueva,")
# ---------- tira de vuelo: velocidad, metros y spin
a=s.index("#big{position:fixed;");b=s.index("#toast{position:fixed;",a)
s=s[:a]+"""#big{position:fixed;left:50%;top:calc(12px + env(safe-area-inset-top));transform:translateX(-50%);width:min(350px,calc(100% - 28px));display:grid;grid-template-columns:1fr auto 1fr;align-items:baseline;gap:12px;text-align:center;line-height:1;white-space:nowrap;pointer-events:none;opacity:0;transition:opacity .16s}
#big b{font-weight:400;font-size:25px;-webkit-text-stroke-width:5.500px}
#big small{font-size:16px;margin-left:3px;-webkit-text-stroke-width:4.500px}
#big div:nth-child(2) b{font-size:44px;-webkit-text-stroke-width:7.500px}#big div:nth-child(2) small{font-size:24px;-webkit-text-stroke-width:6px}
#big div:first-child{text-align:right}#big div:last-child{text-align:left}
body.fly:not(.all) #big{opacity:1}
"""+s[b:]
r("top:calc(70px + env(safe-area-inset-top))","top:calc(76px + env(safe-area-inset-top))")
r("body.fly:not(.all) #toast.on~#big,body.all #toast{opacity:0}","body.all #toast{opacity:0}\nbody[data-z=range] #toast{top:calc(126px + env(safe-area-inset-top))}body.fly[data-z=range] #toast{top:calc(76px + env(safe-area-inset-top))}")
r('<div id="big" class="out" aria-hidden="true"></div>','<div id="big" aria-hidden="true"><div><b class="out" id="fV"></b><small class="out">mph</small></div><div><b class="out" id="fD"></b><small class="out" id="fU">m</small></div><div id="fR"><b class="out" id="fS"></b><small class="out">rpm</small></div></div>')
r("#big{font-size:38px}#toast{top:12px;max-width:300px}body[data-z=range] #toast{top:72px}","#toast{top:66px;max-width:300px}body[data-z=range]:not(.fly) #toast{top:120px}")
r("else{const t=putt()||res.whiff?'':num(D(Math.hypot(b.p[0],b.p[2])))+' '+U();if(t!==bigT)$('big').textContent=bigT=t}}","else{const t=num(D(Math.hypot(b.p[0],b.p[2])),putt()?1:0);if(t!==bigT)$('fD').textContent=bigT=t}}")
r(" b=Golf.launch(res,putt());"," $('big').style.visibility=res.whiff?'hidden':'';$('fV').textContent=num(res.v*MPH,putt()?1:0);$('fU').textContent=U();$('fD').textContent=bigT='0';$('fR').style.visibility=putt()?'hidden':'';$('fS').textContent=String(Math.round(res.rpm/50)*50).replace(/\\B(?=(\\d{3})$)/,'.');\n b=Golf.launch(res,putt());")
r("window.lab={","window.lab={get pos(){return bpos_},setPos,")
r("const o=D(b.p[2]);toast(num(D(Math.hypot(b.p[0],b.p[2])))+' '+U(),why||bk||(Math.abs(o)>4?num(Math.abs(o))+' '+U()+(o>0?' a la derecha':' a la izquierda'):''));return}","const o=D(b.p[2]),t=why||bk||(Math.abs(o)>4?num(Math.abs(o))+' '+U()+(o>0?' a la derecha':' a la izquierda'):'');if(t)toast('',t);return}")
r("#toast small:empty{display:none}","#toast b:empty,#toast small:empty{display:none}#toast b:empty+small{font-size:17px;margin:0}")
r('-webkit-text-stroke-width:4.5px}\n#club{','-webkit-text-stroke-width:4.5px}\nbody.all #info{font-size:16px;letter-spacing:0;-webkit-text-stroke-width:4px}\n#club{')
open('index.html','w').write(s);print(len(s))
