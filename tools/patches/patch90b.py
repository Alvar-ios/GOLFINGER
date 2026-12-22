css=open('/home/claude/golf/ui90.css').read();js=open('/home/claude/golf/ui90.js').read();exec(open('/home/claude/golf/en90.py').read())
rep("addEventListener('beforeinstallprompt'","""
/* Reto Navideño. RETO_ACTIVO=true lo enseña a todos (con la Navidad encendida). Mientras esté en false solo se ve en el móvil donde se
   toque 3 veces seguidas el botón Manual, y las vueltas van a una tabla de pruebas. Se cierra solo el 31 de diciembre. */
const RETO_ACTIVO=false;window.RETO={act:RETO_ACTIVO,fin:Date.parse('2026-12-31T23:59:59+01:00'),test:(()=>{try{return localStorage.getItem('golfReto')==='1'}catch(e){return false}})()};
addEventListener('beforeinstallprompt'""")
# --- terreno ---
rep("return TL[k]=buildHole(d,raw)})()","const z_=Golf.FZ.on;Golf.freeze(0);try{return TL[k]=buildHole(d,raw)}finally{Golf.freeze(z_)}})()")
rep("return lerp(f.H(x,y),eB?d.hz-3:1.5,ease(k))","return lerp(f.hr(x,y)[0],eB?d.hz-3:1.5,ease(k))")
rep("const q=f.grad(clamp(X,d.x0+2,d.x0+d.w-2),clamp(F,d.f0+2,d.f0+d.h-2));","const q=f.hr(clamp(X,d.x0+2,d.x0+d.w-2),clamp(F,d.f0+2,d.f0+d.h-2)).slice(1);")
rep("xm:{value:window.NAVIDAD?1:0}};\nconst HFOG","xm:{value:window.NAVIDAD?1:0},iz:{value:0}};\nconst HFOG")
rep("uniform float fg,ih,sm,ex,xm,va;","uniform float fg,ih,sm,ex,xm,va,iz;")
rep("ln(a.z,-4.3,.06)*q)","ln(a.z,-4.3,.06)*q*(1.-iz))")
rep("*smoothstep(0.,45.,length(oo)));\n  ${HFOG}","""*smoothstep(0.,45.,length(oo)));
  /* campo congelado: todo lo que es hierba pasa a azul hielo, con escarcha que brilla de cerca */
  if(iz>.5){float gr=smoothstep(.03,.15,c.g-c.b)*(1.-in_(a.w,-.1))*(1.-in_(b.x,-.35))*(1.-rim*(1.-in_(a.y,-1.6)));float cg=clamp((c.g-.72)*1.5+.72,.50,1.);c=mix(c,vec3(.62*cg+.05,.76*cg+.14,.66*cg+.34),gr);c=mix(c,vec3(.90,.96,1.),gr*(.26*smoothstep(.50,.78,g2*.6+g3*.4)+.10*step(.86,n(w*14.))*near));c=mix(c,SN*.97,rim*(1.-in_(a.y,-1.6))*.62*smoothstep(.30,.55,n(w*.6)));}
  ${HFOG}""")
# --- agua → hielo ---
rep("uniform sampler2D tA;uniform vec4 o;uniform vec3 haze;uniform float fg,time;\n","uniform sampler2D tA;uniform vec4 o;uniform vec3 haze;uniform float fg,time,iz;\n")
rep("""   ${HFOG}gl_FragColor=vec4(c,smoothstep(-.3,-.1,s));}`}));m.position.set(x,y+.03,-F)""","""   if(iz>.5){float g1=n(w*.05),g2=n(w*.19),g3=n(w*.9);
    c=mix(vec3(.66,.88,.96),vec3(.40,.70,.88),smoothstep(0.,8.,s));c=mix(c,vec3(.30,.58,.80),.55*smoothstep(.45,.75,g1*.6+g2*.4));
    /* grietas: bordes de celdas irregulares, a dos tamaños */
    vec2 u=w*.085+vec2(n(w*.12),n(w*.12+7.))*.9;float k1=9.,k2=9.;vec2 iu=floor(u);for(int i=-1;i<2;i++)for(int j=-1;j<2;j++){vec2 z=iu+vec2(i,j);float e=distance(u,z+.5+.42*sin(6.28*vec2(h(z),h(z+3.7))));if(e<k1){k2=k1;k1=e;}else if(e<k2)k2=e;}
    float ck=1.-smoothstep(.012,.03+fwidth(u.x),k2-k1);c=mix(c,vec3(.90,.975,1.),ck*.85*k);c=mix(c,vec3(.84,.95,1.),.35*smoothstep(.16,.0,k2-k1)*k);
    /* brillos en diagonal, nieve amontonada y orilla blanca */
    c+=.10*smoothstep(.80,.97,sin(w.x*.33-w.y*.21+g2*4.))*k;float sn=smoothstep(.50,.68,g1*.50+g2*.32+g3*.18);c=mix(c,vec3(.95,.975,1.),sn*.82);
    /* de cerca: rayas de patín, burbujas y escarcha */
    float nr=1.-smoothstep(5.,26.,d),li=n(vec2(w.x*.8+w.y*2.1,w.y*.25-w.x*.1));c=mix(c,vec3(.93,.98,1.),nr*(.42*(1.-smoothstep(.008,.022,abs(li-.5)))+.30*(1.-smoothstep(.006,.020,abs(n(vec2(w.x*.3-w.y*.5,w.y*2.2+w.x*1.4)+31.)-.52)))+.16*smoothstep(.62,.85,n(w*5.))));
    c=mix(c,vec3(.96,.98,1.),1.-smoothstep(.3+g3*1.2,1.0+g3*2.6,s));}
   ${HFOG}gl_FragColor=vec4(c,smoothstep(-.3,-.1,s));}`}));m.position.set(x,y+.03,-F)""")
# --- estacas rojas y muñecos solo donde toca ---
rep("pole(red,'#ff4030');const s16","const sR=pole(red,'#ff4030');const s16")
rep("s16(n===16);s17(n!==16)};","s16(n===16);s17(n!==16&&!Golf.FZ.on);sR(!Golf.FZ.on);if(g.men)g.men.visible=!!Golf.FZ.on};")
rep(" root.visible=false;world.add(root);g.root=root;return g}"," if(XM&&!eP&&!eV)g.men=snowmen(d,f,root);\n root.visible=false;world.add(root);g.root=root;return g}")
# --- hierba junto a la bola ---
rep("sn:{value:0},hs:gU.hs,","sn:{value:0},iz:hB_iz,hs:gU.hs,")
rep("const bU={head:","const hB_iz={value:0};\nconst bU={head:")
rep("iz:{value:0}};\nconst HFOG","iz:hB_iz};\nconst HFOG")
rep("uniform float time,len,dry,sn,hs;","uniform float time,len,dry,sn,hs,iz;")
rep("*(.88+.12*hue),max(sn,hs));gl_Position","*(.88+.12*hue),max(sn,hs));c=mix(c,vec3(.62*c.g+.05,.76*c.g+.14,.66*c.g+.34),iz*step(c.b+.04,c.g));gl_Position")
rep("rough:1.5+1.6*nest,sand:0,path:0,stone:0}[lie]","rough:1.5+1.6*nest,sand:0,path:0,stone:0,ice:0}[lie]")
# --- textos, contacto y sonido ---
rep("stone:'En las piedras del lago'}","stone:'En las piedras del lago',ice:'Sobre el hielo'}")
rep("path:'Camino',stone:'Piedras'}","path:'Camino',stone:'Piedras',ice:'Hielo'}")
rep("lie==='fairway'||lie==='path'?1","lie==='fairway'||lie==='path'||lie==='ice'?1")
rep("L==='path'||L==='stone'||L==='green'||(c.tee","L==='path'||L==='stone'||L==='ice'||L==='green'||(c.tee")
rep("if(L==='stone'||L==='path'){tone(2900","if(L==='stone'||L==='path'||L==='ice'){tone(2900")
rep("else if(L==='stone'||L==='path')burst","else if(L==='stone'||L==='path'||L==='ice')burst")
rep("if(e.k==='path'||e.k==='stone')tone(1650","if(e.k==='ice'){iceHit(k);if(!b.icy){b.icy=1;word('¡Hielo!')}}else if(e.k==='path'||e.k==='stone')tone(1650")
rep(":e.k==='path'||e.k==='stone'?['#efe2c0'",":e.k==='ice'?['#ffffff','#d9f3ff','#9fd8f2']:Golf.FZ.on&&e.k!=='path'&&e.k!=='stone'?['#ffffff','#cfe9f7','#8fc4dd']:e.k==='path'||e.k==='stone'?['#efe2c0'")
rep("else if(e.type==='tree'){const Q=","else if(e.type==='tree'&&e.ice){const Q=V(b.p[2],b.p[1]+.03,-b.p[0]),k=clamp(e.vn/20);puff('lowpass',520,.16,.16+.3*k,.6);tone(150,60,.13,.10+.16*k);if(e.vn>2)word('¡Al muñeco!');if(J)burst(Q,(18+26*k)*J|0,['#ffffff','#eaf5fc','#cfe6f5'],1.8+3*k,2.8,.09,V(0,0,0))}\n else if(e.type==='tree'){const Q=")
rep("(b.treed===2?' Ha dado en un tronco.'","(b.treed===3?' Ha dado en un muñeco de nieve.':b.treed===2?' Ha dado en un tronco.'")
rep("function puff(type,","""/* bola contra el lago helado: golpe sordo por debajo, y el eco que se aleja por el hielo */
function iceHit(k){if(!on())return;const n=AC.currentTime,lp=AC.createBiquadFilter(),out=AC.createGain(),dl=AC.createDelay(1),fb=AC.createGain(),dg=AC.createGain(),wt=AC.createGain();lp.type='lowpass';lp.frequency.value=380;lp.Q.value=1.4;out.gain.value=.55+1.1*k;lp.connect(out).connect(AC.destination);
 dl.delayTime.value=.23;fb.gain.value=.46;dg.gain.value=.55;out.connect(dl);dl.connect(fb).connect(dl);dl.connect(dg).connect(AC.destination);wt.gain.value=.10+.22*k;out.connect(wt).connect(rev());
 const o=AC.createOscillator(),g=AC.createGain();o.frequency.setValueAtTime(132,n);o.frequency.exponentialRampToValueAtTime(46,n+.15);g.gain.setValueAtTime(.0001,n);g.gain.linearRampToValueAtTime(.62,n+.004);g.gain.exponentialRampToValueAtTime(.0001,n+.26);o.connect(g).connect(lp);o.start(n);o.stop(n+.3);
 const s=AC.createBufferSource(),q=AC.createGain();s.buffer=nz;q.gain.setValueAtTime(.42,n);q.gain.exponentialRampToValueAtTime(.0001,n+.07);s.connect(q).connect(lp);s.start(n,Math.random()*.5,.1);setTimeout(()=>{try{fb.disconnect();dg.disconnect();wt.disconnect()}catch(e){}},2600)}
function puff(type,""")
# muñecos de nieve
rep("function buildHole(d,raw){","""/* Muñecos de nieve del Reto Navideño: cuatro por hoyo y alguno en el lago. Son macizos, pero de nieve: se tragan el golpe */
const SMg=()=>{const L=(l)=>{const P=[],N=[],K=[],m=new T.Matrix4(),q=new T.Quaternion(),e=new T.Euler(),v=new T.Vector3(),n3=new T.Matrix3();for(const[g0,c,p,sc=[1,1,1],r=[0,0,0]]of l){const g=g0.toNonIndexed(),a=g.attributes.position,b=g.attributes.normal,k=new T.Color(c);m.compose(new T.Vector3(...p),q.setFromEuler(e.set(...r)),new T.Vector3(...sc));n3.getNormalMatrix(m);for(let i=0;i<a.count;i++){v.fromBufferAttribute(a,i).applyMatrix4(m);P.push(v.x,v.y,v.z);v.fromBufferAttribute(b,i).applyMatrix3(n3).normalize();N.push(v.x,v.y,v.z);K.push(k.r,k.g,k.b)}}
  const o=new T.BufferGeometry();o.setAttribute('position',new T.Float32BufferAttribute(P,3));o.setAttribute('normal',new T.Float32BufferAttribute(N,3));o.setAttribute('color',new T.Float32BufferAttribute(K,3));return o};
 const S=new T.SphereGeometry(1,14,10),s=new T.SphereGeometry(1,7,5),C=new T.CylinderGeometry(1,1,1,12),Co=new T.ConeGeometry(1,1,9),To=new T.TorusGeometry(1,.26,6,16),W='#ffffff',k='#22303f',br='#7a5236',HP=Math.PI/2;
 const body=(sc)=>[[S,W,[0,.52,0],[.66,.60,.66]],[S,W,[0,1.28,0],[.47,.44,.47]],[S,W,[0,1.86,0],[.33,.32,.33]],[Co,'#ff8a2b',[0,1.84,.46],[.065,.40,.065],[HP,0,0]],[s,k,[-.12,1.95,.285],[.045,.055,.04]],[s,k,[.12,1.95,.285],[.045,.055,.04]],
  ...[[-.13,1.75],[-.065,1.715],[0,1.70],[.065,1.715],[.13,1.75]].map(([x,y])=>[s,k,[x,y,.292],[.022,.022,.022]]),...[1.45,1.28,1.11].map(y=>[s,k,[0,y,.455-(Math.abs(y-1.28)*.12)],[.05,.05,.04]]),
  [To,sc,[0,1.60,0],[.31,.31,.36],[HP,0,0]],[C,sc,[.17,1.42,.40],[.085,.36,.035],[-.12,0,.12]],
  [C,br,[-.70,1.46,0],[.026,.66,.026],[0,0,1.0]],[C,br,[.70,1.46,0],[.026,.66,.026],[0,0,-1.0]],[C,br,[-.96,1.70,0],[.02,.2,.02],[0,0,.2]],[C,br,[.96,1.70,0],[.02,.2,.02],[0,0,-.2]]];
 return[L([...body('#2f9e54'),[C,'#fffdf6',[0,2.10,0],[.29,.10,.29]],[Co,'#d8343a',[.03,2.36,0],[.26,.50,.26],[0,0,-.18]],[s,'#fffdf6',[.09,2.62,0],[.08,.08,.08]]]),L([...body('#d8343a'),[C,'#26313f',[0,2.12,0],[.42,.045,.42]],[C,'#26313f',[0,2.33,0],[.26,.40,.26]],[C,'#d8343a',[0,2.19,0],[.268,.09,.268]]])]};
let SMG=null;
function snowmen(d,f,root){const G_=SMG??=SMg(),V_=[],r=rngOf('sm'+d.id),ok=(X,F,z)=>X>d.x0+4&&F>d.f0+4&&X<d.x0+d.w-4&&F<d.f0+d.h-4&&f.sd('inb',X,F)>1&&f.sd('path',X,F)<-1.2&&f.sd('bunker',X,F)<-1.6&&f.sd('tee',X,F)<-3.5&&f.sd('green',X,F)<-3.2&&(z?f.sd('water',X,F)>4:f.sd('water',X,F)<-5&&f.sd('fairway',X,F)<-1.2)&&Math.hypot(...f.hr(X,F).slice(1))<(z?9:.32)&&!V_.some(q=>Math.hypot(q[0]-X,q[1]-F)<13)&&!(f.trees&&(f.trees.near(X,F)||[]).some(t=>!t.ice&&Math.hypot(t.X-X,t.F-F)<2.2)),put=(X,F,tx,tf,z)=>{const s=.92+.3*r(),y=z?f.lvl(X,F):f.hr(X,F)[0];V_.push([X,F,y-.05,s,Math.atan2(tx-X,-(tf-F)),V_.length%2])};
 for(let n=1;n<19;n++){const h=HOLES[n];if(h.tile!==(d.id||'A'))continue;const t=h.tees[1],g=h.gc,D=Math.hypot(g[0]-t[0],g[1]-t[1]),ux=(g[0]-t[0])/D,uf=(g[1]-t[1])/D,W=(q,fn,lim=260)=>{for(let i=0;i<lim&&q>0;i++){const[X,F]=fn();if(!ok(X,F))continue;put(X,F,t[0],t[1]);q--}};
  /* junto al green, a los lados y detrás; junto a la salida, sin tapar la línea; y por el camino */
  W(2,()=>{const a=r()*6.283,q=14+r()*13;return[g[0]+Math.cos(a)*q,g[1]+Math.sin(a)*q]});W(1,()=>{const a=9+r()*22,l=(r()<.5?-1:1)*(8+r()*8);return[t[0]+ux*a+uf*l,t[1]+uf*a-ux*l]});
  const cl=h.CL&&h.CL.length>2?h.CL:null;if(h.par>3)W(2,()=>{let X,F;if(cl){[X,F]=cl[r()*cl.length|0]}else{const q=.3+r()*.5;X=lerp(t[0],g[0],q);F=lerp(t[1],g[1],q)}return[X+(r()-.5)*56,F+(r()-.5)*56]},500)}
 for(const p of[d.lake,...d.ponds]){if(!p||p.length<3)continue;const xs=p.map(q=>q[0]),fs=p.map(q=>q[1]),a=Math.min(...xs),b=Math.max(...xs),c=Math.min(...fs),e=Math.max(...fs);let q=(b-a)*(e-c)>3000?3:1;for(let i=0;i<220&&q>0;i++){const X=lerp(a,b,r()),F=lerp(c,e,r());if(!ok(X,F,1))continue;put(X,F,X+Math.cos(i),F+Math.sin(i),1);q--}}
 const o=new T.Group(),O=new T.Object3D();for(const p of[0,1]){const l=V_.filter(q=>q[5]===p);if(!l.length)continue;const m=new T.InstancedMesh(G_[p],toon('#ffffff',{vertexColors:true,emissive:'#8fb4d6',emissiveIntensity:.08}),l.length),u=new T.InstancedMesh(G_[p],hull(.022),l.length);l.forEach(([X,F,y,s,a],i)=>{O.position.set(X,y,-F);O.rotation.set(0,a,0);O.scale.setScalar(s);O.updateMatrix();m.setMatrixAt(i,O.matrix);u.setMatrixAt(i,O.matrix)});m.frustumCulled=u.frustumCulled=false;o.add(m,u)}
 for(const[X,F,y,s]of V_)f.trees.add(X,F,y,.52*s,2.1*s,[],1);o.visible=false;o.list=V_;root.add(o);return o}
function buildHole(d,raw){""")
# --- partida ---
rep("else if(!RND.all||!RND.sc.length||!RND.w){","else if(!RND.xr&&(!RND.all||!RND.sc.length||!RND.w)){")
rep("function startHole(n){HN=n||HN;","function startHole(n){Golf.freeze(RND.xr?1:0);hB_iz.value=RND.xr?1:0;HN=n||HN;")
rep("function menu(){tuEnd();endMatch();if(RND.imp)endImp();","function menu(){tuEnd();endMatch();if(RND.imp)endImp();if(RND.xr)endReto();")
s=s.replace("RND.imp=0;","RND.imp=0;RND.xr=0;")
rep("RND.seed=j.seed;RND.w=","RND.seed=j.seed;RND.xr=0;RND.w=")
rep("const again=()=>{","const again=()=>{if(RND.xr&&lastH()){retoGo();return}")
rep("if(!q||MT||RND.imp)return;tock();cfg.tee","if(!q||MT||RND.imp||RND.xr)return;tock();cfg.tee")
rep("$('eRt').hidden=RND.all&&!last||HN>200;$('tjR').hidden=HN>200;","$('eRt').hidden=RND.all&&!last||HN>200||!!RND.xr;$('tjR').hidden=HN>200||!!RND.xr;")
rep("const rk=CO[RND.c].k+cfg.tee,o=cfg[rk]","const rk=RND.xr?'rXR':CO[RND.c].k+cfg.tee,o=cfg[rk]")
rep("const hn=HN,o=await flush();","const hn=HN;if(RND.xr){retoHole(last,e,hn);return}const o=await flush();")
rep("cfg.wind<1&&!MT)RND.real=0","cfg.wind<1&&!MT||RND.xr)RND.real=0")
rep("cfg.last={c:RND.c,","cfg.last={xr:RND.xr?1:0,c:RND.c,")
rep("pillT((VAL(R.c)?","pillT(R.xr?'Reto Navideño, 18 hoyos congelados':(VAL(R.c)?")
# --- tabla y gorros ---
rep("classList.toggle('chal',c.tab==='w');","classList.toggle('chal',c.tab==='w'&&!xrT());document.getElementById('cpP').classList.toggle('xmc',c.tab==='w'&&xrT());")
rep("c.m,c.hole,c.tee,c.days].join()","c.m,c.hole,c.tee,c.days,c.xm,c.wm,c.wk].join()",2)
rep("if(c.tab==='w'){const wm=","if(c.tab==='w'&&xrT()){const bx=await api('xmas_board',{p_code:ME()||null,p_test:!RETO.act});hatsSet(bx.top);put(xrSg()+(bx.rows.length?rows(bx,null)+`<p class=\"mt\">${retoOn()?'Los 10 primeros se llevan el gorro. Se cierra el 31 de diciembre.':'El reto ha terminado. Los 10 primeros se han llevado el gorro.'}</p>`:'<p class=\"mt\">Todavía no hay nadie en el Reto Navideño. Puedes ser el primero.</p>'));return}\n  if(c.tab==='w'){const wm=")
rep("const filtW=q=>`","const filtW=q=>(xrV()?xrSg():'')+`")
rep("CP.tab==='w'?(CP.wm==='r'?'r':'c')","CP.tab==='w'?(CP.wm==='r'&&!xrT()?'r':'c')")
rep("else if(has('wk')){","else if(has('xm')){CP.xm=+d.xm;cpDraw()}else if(has('wk')){")
rep("<span class=\"n\">${hx(q.name)}${q.hi!=null","<span class=\"n\">${HATS.has(q.tag)?HATI:''}${hx(q.name)}${q.hi!=null")
rep("<div class=\"av big\">${ini}</div>","<div class=\"av big${gz(o.tag)}\">${ini}</div>")
rep("<span class=\"av big\">${hx((f.name||'?')[0])","<span class=\"av big${gz(f.tag)}\">${hx((f.name||'?')[0])",2)
rep("function meUI(o){","function meUI(o){if(o&&o.tag)myTag=o.tag;$('meI').classList.toggle('gz',!!myTag&&HATS.has(myTag));")
rep("const CP={tab:'g'","""let myTag='';const HATS=new Set(),gz=t=>t&&HATS.has(t)?' gz':'',HATI='<i class="hti" role="img" aria-label="Gorro de Navidad"></i>',retoOn=()=>XM&&(RETO.act||RETO.test)&&Date.now()<RETO.fin,xrV=()=>XM&&(RETO.act||RETO.test),xrT=()=>xrV()&&CP.xm!==0,
 hatsSet=t=>{if(!Array.isArray(t))return;HATS.clear();t.forEach(x=>HATS.add(x));$('meI').classList.toggle('gz',!!myTag&&HATS.has(myTag))},xrSg=()=>`<div class="sg">${btn('data-xm="1"',xrT(),'Reto Navideño')}${btn('data-xm="0"',!xrT(),'El reto imposible')}</div>`;
const CP={tab:'g'""")
# --- home ---
rep('<nav class="nav" id="m1">','<nav class="nav" id="m1">\n    <div id="xrc" hidden><button id="bXr" class="pill"><svg width="46" height="46" viewBox="0 0 48 48" aria-hidden="true"><g stroke="#16324a" stroke-width="2.4" stroke-linejoin="round"><path d="M9 25l7 3M39 25l-7 3" stroke-linecap="round"/><circle cx="24" cy="35" r="11" fill="#fff"/><circle cx="24" cy="19" r="8.500" fill="#fff"/><path d="M15.500 14.500C17 6 26 3 32 8l-2 1.500c2 1.500 2.500 3 2.500 5z" fill="#e23b3f"/><path d="M15 13.500h18v4H15z" fill="#fff"/></g><circle cx="33" cy="8" r="2.800" fill="#fff" stroke="#16324a" stroke-width="2"/><circle cx="21" cy="20.500" r="1.400" fill="#16324a"/><circle cx="27" cy="20.500" r="1.400" fill="#16324a"/><path d="M24 22l5 1.500-5 1z" fill="#ff8a2b"/><circle cx="24" cy="32" r="1.300" fill="#16324a"/><circle cx="24" cy="37" r="1.300" fill="#16324a"/></svg><span><b class="big">Reto Navideño</b><small>Solo hasta el 31 de diciembre</small></span></button><button id="bXrL" class="pill shb" aria-label="Clasificación del Reto Navideño"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M7 4h10v5a5 5 0 0 1-10 0z"/><path d="M7 6H4v1.500A3.500 3.500 0 0 0 7.500 11M17 6h3v1.500a3.500 3.500 0 0 1-3.500 3.500"/><path d="M12 14v4M8.500 20h7"/></svg></button></div>')
_=s.index('<div id="impB">');s=s[:_]+'<div id="xrB"><b class="big">Reto Navideño</b> · 18 hoyos congelados</div>\n'+s[_:]
rep("$('bImpL').onclick=()=>{tock();cpOpen('w')}","$('bImpL').onclick=()=>{tock();CP.xm=0;cpOpen('w')}")
_=s.index('.wkn{display:grid');_=s.index('</style>',_);s=s[:_]+css+s[_:]
rep("window.lab={tuStart","window.lab={meUI2:meUI,retoGo,endReto,iceHit,HATS,hatsSet,meUI,",1) if 0 else rep("window.lab={tuStart,","window.lab={meUI2:meUI,retoGo,retoOpen,iceHit,HATS,hatsSet,tuStart,")
_=s.index("window.lab={meUI2:meUI,retoGo,retoOpen");s=s[:_]+js+s[_:]
_a=s.index('var D={')+6;_D,_b=json.JSONDecoder().raw_decode(s,_a)
for k,v in EN90.items():_D[k]=v
s=s[:_a]+json.dumps(_D,ensure_ascii=False)+s[_b:]
