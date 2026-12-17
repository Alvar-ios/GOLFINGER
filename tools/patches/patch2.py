s=open('p1.html').read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:100])
    s=s.replace(a,b)
def cut(a,z,new):
    global s
    i=s.index(a);j=s.index(z,i);s=s[:i]+new+s[j:]
# ---------- cabecera ----------
r("<title>Prototipo de golpeo de golf</title>","<title>Golfinger</title>")
cut('<meta name="claude:search"','<link rel="preconnect"','<meta name="claude:search" content="Golfinger, juego de golf en 3D con estilo cartoon que se juega con el dedo o el ratón. Se lleva el palo atrás arrastrando y se barre a través de la bola. Menú con práctica en tres zonas: campo de prácticas con todos los palos, chip alrededor del green y putt en un green con caída. Cartoon golf game, driving range, chipping and putting practice.">\n')
# ---------- HUD ----------
r('''  <div id="top">
    <div id="club" class="pill">''','''  <div id="top">
    <button id="home" class="pill" aria-label="Volver al menú"><svg width="26" height="26" viewBox="0 0 26 26" fill="none" stroke="#16324a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5 7 13l8 8M8 13h13"/></svg></button>
    <div id="club" class="pill">''')
cut('    <button id="gear"','  </div>\n  <div id="card"','')
r('  <div id="card" class="pill">','''  <div id="col">
    <button id="gear" class="pill" aria-label="Ajustes"><svg width="26" height="26" viewBox="0 0 26 26" stroke="#16324a" stroke-width="4" stroke-linecap="round"><path d="M3 7h20M3 19h20"/><circle cx="17" cy="7" r="3.5" fill="#ffc93c" stroke-width="3"/><circle cx="9" cy="19" r="3.5" fill="#ff5a3c" stroke-width="3"/></svg></button>
    <button id="aimB" class="pill"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#16324a" stroke-width="3.4" stroke-linecap="round"><circle cx="12" cy="12" r="7"/><path d="M12 1.8v5M12 17.2v5M1.8 12h5M17.2 12h5"/></svg>Apuntar</button>
    <button id="movB" class="pill"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#16324a" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 0 1 14-5.3L21 9M21 3v6h-6M20 12a8 8 0 0 1-14 5.3L3 15M3 21v-6h6"/></svg>Mover</button>
  </div>
  <div id="card" class="pill">''')
r('<small>Vuelo</small>','<small id="lC">Vuelo</small>');r('<small>Total</small>','<small id="lT">Total</small>');r('<small>Desvío</small></div></div>','<small id="lO">Desvío</small></div></div>')
r("#top{display:flex;justify-content:space-between;gap:10px;align-items:flex-start}","#top{display:flex;gap:8px;align-items:flex-start}\n#home{width:50px;height:56px;display:grid;place-items:center;padding:0}\n#col{position:absolute;right:12px;top:12px;display:grid;gap:10px;justify-items:end}\n#col button+button{width:64px;height:58px;padding:0;display:grid;justify-items:center;align-content:center;gap:1px;font-size:13px;line-height:1.1}")
r("#club button:active,#gear:active{","#club button:active,#gear:active,#home:active,#col button:active{")
r("#club div{text-align:center;width:118px;line-height:1.05}","#club div{text-align:center;width:112px;line-height:1.05;white-space:nowrap}\nbody[data-z=putt] #club button,body[data-z=range] #movB{display:none}\nbody[data-z=putt] #club div{width:176px}")
r("#club button{width:46px","#club button{width:44px")
r("width:min(340px,100%);padding:8px 12px 6px;","width:min(340px,calc(100% - 74px));padding:8px 10px 6px;")
r("grid-template-columns:repeat(4,1fr);gap:6px 4px;","grid-template-columns:repeat(3,1fr);gap:6px 4px;")
r("body.fly #bot{opacity:0}","""body.fly #bot,body.aim #bot{opacity:0;visibility:hidden}
body.menu #hud,body.menu #bot,body.menu #aimP{display:none}
#aimP{position:fixed;left:0;right:0;bottom:18px;padding:0 12px;display:none;justify-items:center;gap:10px;pointer-events:none}
body.aim #aimP{display:grid}
#aimP p{margin:0;padding:8px 16px;text-align:center;font-size:15px;max-width:400px}
#aimP div{display:flex;gap:10px;align-items:stretch;width:min(400px,100%)}
#aimP button{pointer-events:auto;height:64px;width:62px;display:grid;place-items:center;padding:0}
#aimP #go{flex:1;background:var(--hot);color:#fff;font-size:27px}
#aimP button:active{transform:translateY(3px);box-shadow:0 1px 0 var(--ink)}""")
r("body.new #hint{display:block;position:fixed;right:80px;","body.new #hint{display:block;position:fixed;right:88px;")
r("#card{width:270px}","#card{width:270px}#aimP{bottom:10px;gap:6px}#aimP button{height:52px}#aimP p{font-size:14px;padding:5px 14px}#aimP div{width:min(340px,100%)}")
r("""<style>
#set{position:fixed""","""<div id="aimP"><p class="pill" id="aimT"></p><div><button id="aL" class="pill" aria-label="Apuntar más a la izquierda"><svg width="18" height="20" viewBox="0 0 18 20"><path d="M14 3 4 10l10 7z" fill="#16324a" stroke="#16324a" stroke-width="4" stroke-linejoin="round"/></svg></button><button id="go" class="pill big">¡Al golpe!</button><button id="aR" class="pill" aria-label="Apuntar más a la derecha"><svg width="18" height="20" viewBox="0 0 18 20"><path d="M4 3l10 7-10 7z" fill="#16324a" stroke="#16324a" stroke-width="4" stroke-linejoin="round"/></svg></button></div></div>

<style>
#menu{position:fixed;inset:0;display:none;grid-template-rows:auto 1fr auto;justify-items:center;padding:max(5vh,20px) 18px 22px;z-index:3}
body.menu #menu{display:grid}
#logo{display:grid;justify-items:center}
#logo h1{margin:0;font-size:clamp(58px,17.4vw,118px);line-height:1;color:var(--paper);-webkit-text-stroke:.16em var(--ink);paint-order:stroke fill;transform:rotate(-3deg);filter:drop-shadow(0 6px 0 var(--ink));white-space:nowrap}
#logo h1 svg{width:.6em;height:.6em;vertical-align:-.03em;margin:0 .015em;overflow:visible}
#logo>svg{width:clamp(190px,52vw,300px);margin-top:4px;overflow:visible}
#flick{animation:flick 3s infinite}
#fb{animation:fb 3s infinite}
@keyframes flick{0%,58%{transform:none}70%{transform:translateX(26px)}76%{transform:translateX(-20px)}92%,100%{transform:none}}
@keyframes fb{0%,74%{transform:none;opacity:1}88%{transform:translate(-330px,-120px) scale(.5);opacity:1}89%{opacity:0;transform:none}96%,100%{opacity:1;transform:none}}
.nav{width:min(400px,100%);display:grid;gap:14px;grid-row:3}
.nav[hidden]{display:none}
.nav button{min-height:70px;padding:8px 16px;text-align:left;display:flex;align-items:center;gap:14px;transition:transform .12s,box-shadow .12s}
.nav button:active{transform:translateY(4px);box-shadow:0 0 0 var(--ink)}
.nav b{display:block;font-size:26px;line-height:1.05}
.nav small{font-size:15px;line-height:1.2;display:block}
.nav svg{flex:none}
.nav .one{justify-content:center;text-align:center;min-height:76px}
.nav .one b{font-size:34px}
#bPra{background:var(--hot);color:#fff}
#bJug{background:var(--sun)}
#bJug.no{animation:no .35s}
@keyframes no{25%{transform:translateX(-7px)}50%{transform:translateX(7px)}75%{transform:translateX(-4px)}}
#bBack{min-height:48px;justify-content:center;font-size:17px}
#wipe{position:fixed;inset:-5% -30%;background:var(--ink);z-index:9;transform:translateX(-120%) skewX(-12deg);pointer-events:none;visibility:hidden}
#wipe.a{visibility:visible;animation:wa .34s cubic-bezier(.5,0,.8,.6) both}
#wipe.b{visibility:visible;animation:wb .4s cubic-bezier(.2,.5,.4,1) both}
@keyframes wa{to{transform:translateX(0) skewX(-12deg)}}
@keyframes wb{from{transform:translateX(0) skewX(-12deg)}to{transform:translateX(120%) skewX(-12deg)}}
@media(max-height:520px){#menu{grid-template:1fr/1.1fr 1fr;align-items:center;gap:20px;padding:14px 24px}#logo h1{font-size:min(11vw,92px)}#logo>svg{width:190px}.nav{grid-row:1;gap:9px}.nav button{min-height:58px;padding:4px 14px}.nav .one{min-height:64px}#bBack{min-height:42px}}
</style>
<div id="menu">
  <div id="logo">
    <h1 class="big" aria-label="Golfinger">G<svg viewBox="0 0 60 60" aria-hidden="true"><circle cx="30" cy="30" r="27" fill="#fffdf6" stroke="#16324a" stroke-width="9"/><g fill="#c9dbe5"><circle cx="20" cy="22" r="3.4"/><circle cx="31" cy="17" r="3.4"/><circle cx="41" cy="24" r="3.4"/><circle cx="17" cy="34" r="3.4"/><circle cx="29" cy="30" r="3.4"/><circle cx="39" cy="37" r="3.4"/><circle cx="27" cy="43" r="3.4"/></g></svg>lfinger</h1>
    <svg viewBox="0 0 270 112" aria-hidden="true"><g id="fb"><circle cx="34" cy="58" r="20" fill="#fffdf6" stroke="#16324a" stroke-width="6"/><g fill="#c9dbe5"><circle cx="27" cy="51" r="2.8"/><circle cx="38" cy="49" r="2.8"/><circle cx="33" cy="60" r="2.8"/><circle cx="43" cy="61" r="2.8"/><circle cx="26" cy="67" r="2.8"/></g></g>
    <g id="flick" fill="#fffdf6" stroke="#16324a" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"><rect x="214" y="34" width="50" height="64" rx="13" fill="#ff5a3c"/><rect x="146" y="26" width="82" height="80" rx="30"/><rect x="134" y="84" width="56" height="23" rx="11.5"/><rect x="126" y="64" width="66" height="25" rx="12.5"/><rect x="66" y="40" width="126" height="29" rx="14.5"/><path d="M206 44c-4-24-26-33-40-27-13 6-6 20 8 23 6 2 10 8 16 14" /><path d="M188 43v22" stroke="#fffdf6" stroke-width="9"/></g></svg>
  </div>
  <nav class="nav" id="m1">
    <button id="bPra" class="pill one"><b class="big">Práctica</b></button>
    <button id="bJug" class="pill one"><span><b class="big">Jugar</b><small id="jT">Muy pronto</small></span></button>
  </nav>
  <nav class="nav" id="m2" hidden>
    <button class="pill" data-go="range"><svg width="66" height="48" viewBox="0 0 66 48" fill="none" stroke="#16324a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 43h58"/><path d="M8 40C18 6 40 2 52 34" stroke="#ff5a3c" stroke-dasharray="1 8"/><path d="M56 43V17l-11 5 11 5" fill="#ffc93c"/><circle cx="8" cy="39" r="4" fill="#fffdf6" stroke-width="3"/></svg><span><b class="big">Campo</b><small>Del driver al sand</small></span></button>
    <button class="pill" data-go="chip"><svg width="66" height="48" viewBox="0 0 66 48" fill="none" stroke="#16324a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M22 43c2-9 38-9 41 0z" fill="#8fe06a"/><path d="M4 43h59"/><path d="M8 38c5-15 16-17 22-2" stroke="#ff5a3c" stroke-dasharray="1 8"/><path d="M48 37V9l-12 5 12 5" fill="#ffc93c"/><circle cx="8" cy="39" r="4" fill="#fffdf6" stroke-width="3"/></svg><span><b class="big">Chip</b><small>Alrededor del green, a bandera</small></span></button>
    <button class="pill" data-go="putt"><svg width="66" height="48" viewBox="0 0 66 48" fill="none" stroke="#16324a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="33" cy="26" rx="29" ry="19" fill="#8fe06a"/><path d="M14 31c8 8 24 6 31-9" stroke="#ff5a3c" stroke-dasharray="1 8"/><ellipse cx="47" cy="20" rx="6" ry="3.6" fill="#16324a"/><circle cx="14" cy="29" r="4" fill="#fffdf6" stroke-width="3"/></svg><span><b class="big">Putt</b><small>Green con caída</small></span></button>
    <button id="bBack" class="pill">Volver</button>
  </nav>
</div>
<div id="wipe"></div>

<style>
#set{position:fixed""")
r("Teclado: 1 a 0 o rueda para cambiar de palo, R bola nueva, T guía del suelo, Esc suelta el ratón.","Teclado: 1 a 9 o rueda para cambiar de palo, A apuntar, R bola nueva, M mover la bola, T guía del suelo, Esc suelta el ratón.")

# ---------- ajustes guardados ----------
r("guide:1,snd:1,club:0,shots:0}","guide:1,snd:1,club:0,shots:0,cl:{range:0,chip:8,putt:9}}")
# ---------- escena: todo el campo cuelga de world, y world se coloca según la bola y el rumbo ----------
r("scene.fog=new T.Fog(HAZE,120,620);","scene.fog=new T.Fog(HAZE,120,620);\nconst world=new T.Group(),up=new T.Vector3(0,1,0);scene.add(world);")
r("s.renderOrder=-1;scene.add(s)}","s.renderOrder=-1;world.add(s)}")
r("up=V(0,1,0);\nconst between","_=0;\nconst between")
cut("/* Suelo */","/* Colinas, árboles","""/* Suelo: plano lejano + parche con relieve para los greens. Los dos pintan con el mismo shader en coordenadas de campo */
const gU={haze:{value:HAZE},tg:{value:[]},tee:{value:1},gr:{value:new T.Vector4(0,0,1,0)},bk:{value:new T.Vector4(0,0,1,0)}};
const TG=[[50,-9,7],[100,13,9],[150,-12,11],[200,9,13],[250,-6,15]];
gU.tg.value=TG.map(()=>new T.Vector4());
const gMat=patch=>new T.ShaderMaterial({uniforms:gU,
 vertexShader:`varying vec2 w,sl;varying float d;${patch?'attribute vec2 slope;':''}void main(){w=vec2(position.x,-position.z);sl=${patch?'slope':'vec2(0.)'};vec4 m=modelViewMatrix*vec4(position,1.);d=-m.z;gl_Position=projectionMatrix*m;}`,
 fragmentShader:`precision highp float;varying vec2 w,sl;varying float d;uniform float tee;uniform vec3 haze;uniform vec4 tg[5],gr,bk;
 float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.5);}
 float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
 float st(float x,float p){float a=abs(fract(x/p)-.5)*2.,e=max(fwidth(x/p)*2.,.01);return smoothstep(.5-e,.5+e,a);}
 float bl(vec2 p,float k){float a=atan(p.y,p.x);return 1.+.1*sin(2.*a+k)+.06*sin(3.*a+2.*k);}
 void main(){
  ${patch?'':'if(gr.w>.5&&max(abs(w.x-gr.x),abs(w.y-gr.y))<24.)discard;'}
  vec3 A=vec3(.47,.80,.32),B=vec3(.40,.73,.28),rough=vec3(.27,.60,.27),G1=vec3(.60,.90,.42),G2=vec3(.53,.85,.38),dk=vec3(.36,.68,.28);
  float far=smoothstep(60.,380.,d);
  vec3 c=mix(B,A,mix(st(w.y,18.),.5,far*.6));
  float edge=36.+w.y*.05+n(w*.06)*9.;
  float rr=smoothstep(edge-.4,edge+.4,abs(w.x));
  c=mix(c,mix(rough,rough*1.12,step(.5,n(w*.16))),rr);
  for(int i=0;i<5;i++){float q=distance(w,tg[i].xy)+(n(w*.35)-.5)*1.6;float R=tg[i].z,e=max(fwidth(q),.03);
   c=mix(c,dk,1.-smoothstep(R+1.6-e,R+1.6+e,q));
   c=mix(c,mix(G1,G2,st(w.x,3.)),1.-smoothstep(R-e,R+e,q));
   float k=abs(distance(w,tg[i].xy)-R*.45);c=mix(c,vec3(1.),.75*(1.-smoothstep(.12,.12+e+.05,k)));}
  if(gr.w>.5){vec2 p=w-gr.xy;float q=length(p)/(gr.z*bl(p,.6)),e=max(fwidth(q),.002);
   c=mix(c,mix(c,dk,.55),1.-smoothstep(1.5-e,1.5+e,q+(n(w*.6)-.5)*.1));
   c=mix(c,dk,1.-smoothstep(1.12-e,1.12+e,q));
   c=mix(c,mix(G1,G2,st(w.x,1.5)),1.-smoothstep(1.-e,1.+e,q));
   if(bk.w>.5){vec2 o=w-bk.xy;float k=length(o)/(bk.z*bl(o,2.1)),u=max(fwidth(k),.003);
    c=mix(c,vec3(.30,.60,.25),1.-smoothstep(1.1-u,1.1+u,k));
    c=mix(c,mix(vec3(.98,.88,.62),vec3(.94,.82,.54),st(w.y+.25*sin(w.x*2.4),.42)),1.-smoothstep(1.-u,1.+u,k));}
   c*=1.+clamp(dot(sl,vec2(.62,-.78))*4.2,-.17,.17);}
  float t=max(abs(w.x)-1.7,abs(w.y)-2.3);
  c=mix(c,mix(vec3(.53,.85,.36),vec3(.48,.81,.33),st(w.x+w.y,.5)),(1.-smoothstep(-.02,.02,t))*tee);
  c*=1.+.05*(n(w*9.)-.5)*(1.-smoothstep(3.,30.,d));
  c=mix(c,haze,smoothstep(120.,620.,d)*.92);
  gl_FragColor=vec4(c,1.);}`});
world.add(new T.Mesh(new T.PlaneGeometry(1600,1600).rotateX(-Math.PI/2),gMat(0)));
const patches={};
for(const k of ['putt','chip']){const g=Golf.GR[k],N=120,p=[],sl=[],ix=[];for(let j=0;j<=N;j++)for(let i=0;i<=N;i++){const X=g.c[0]-24+i*.4,F=g.c[1]-24+j*.4;p.push(X,Golf.H(g,X,F),-F);sl.push(...Golf.grad(g,X,F));if(i<N&&j<N){const a=j*(N+1)+i,b=a+N+1;ix.push(a,a+1,b,a+1,b+1,b)}}
 const q=new T.BufferGeometry();q.setAttribute('position',new T.Float32BufferAttribute(p,3));q.setAttribute('slope',new T.Float32BufferAttribute(sl,2));q.setIndex(ix);const m=patches[k]=new T.Mesh(q,gMat(1));m.frustumCulled=false;m.visible=false;world.add(m)}

""")
r("m.scale.set(r,h,r*.5);m.position.set(x,-6,z);scene.add(m)}","m.scale.set(r,h,r*.5);m.position.set(x,-6,z);world.add(m)}")
r("scene.add(tr,a)}\nconst clouds=new T.Group();scene.add(clouds);","""world.add(tr,a)}
/* Arboleda alrededor de los greens de práctica */
const grove=new T.Group();world.add(grove);
{const t=new T.CylinderGeometry(.3,.45,2.6,7),g=new T.IcosahedronGeometry(1,2),cs=['#4fb052','#63bd55','#3f9f49','#7acb5c'];for(let i=0;i<34;i++){const a=-2.5+i/33*5+(rnd()-.5)*.1,q=27+rnd()*13,k=.8+rnd()*.75,o=new T.Group();part(t,'#8a5a3c',o).position.y=1.2;
 if(i%3===1){const b=part(g,cs[i%4],o);b.scale.set(2.2,1.3,1.9);b.position.y=.7;o.children[0].visible=false}else{const b=part(g,cs[i%4],o),c=part(g,cs[(i+1)%4],o);b.scale.set(2.1,2.2,2.1);b.position.y=4;c.scale.setScalar(1.4);c.position.set(.5,5.7,.3)}
 o.scale.setScalar(k);o.position.set(Math.sin(a)*q,0,-40-Math.cos(a)*q);o.rotation.y=rnd()*6;grove.add(o)}}
/* Flechas que resbalan por la caída */
const FN=460,flow=new T.InstancedMesh((()=>{const s=new T.Shape();s.moveTo(-.5,-.32);s.lineTo(0,.34);s.lineTo(.5,-.32);s.lineTo(.5,-.02);s.lineTo(0,.64);s.lineTo(-.5,-.02);return new T.ShapeGeometry(s).rotateX(-Math.PI/2)})(),new T.MeshBasicMaterial({transparent:true,opacity:.92,depthWrite:false}),FN);flow.frustumCulled=false;flow.visible=false;world.add(flow);let flowA=[];
const clouds=new T.Group();world.add(clouds);""")
r("const balloon=new T.Group();scene.add(balloon);","const balloon=new T.Group();world.add(balloon);")
r("/* Objetivos: green, bandera y cartel */\nconst signs=[];","/* Objetivos: green, bandera y cartel */\nconst signs=[],signG=new T.Group();world.add(signG);")
r("l.position.set(s.position.x,.6,-.2);scene.add(g);","l.position.set(s.position.x,.6,-.2);signG.add(g);")
r("gU.tg.value[i].set(s.t[1],f,s.t[2],0);","gU.tg.value[i].set(zone==='range'?s.t[1]:9999,f,s.t[2],0);")
# hierba y guías siguen la pendiente
r("time:{value:0},len:{value:1}};","time:{value:0},len:{value:1},sl:{value:new T.Vector2()}};")
r("uniform float time,len;varying vec3 c;","uniform float time,len;uniform vec2 sl;varying vec3 c;")

r("p.y*=1.-.6*f;\n","p.y*=1.-.6*f;p.y+=dot(off,sl);\n")
r("scene.add(old);let oldN=0;","world.add(old);let oldN=0;")
r("const bucket=scene.getObjectByName('bucket');","""const bucket=scene.getObjectByName('bucket');
/* Línea de puntería y rastro del último putt */
const aimL=new T.InstancedMesh(new T.PlaneGeometry(1,1).rotateX(-Math.PI/2),new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.95,depthWrite:false}),44);aimL.frustumCulled=false;aimL.renderOrder=2;scene.add(aimL);
const aimR=flat(new T.RingGeometry(.72,1,40),'#ffffff',.95);aimR.renderOrder=2;scene.add(aimR);
const GN=200,ghG=new T.BufferGeometry();ghG.setAttribute('position',new T.BufferAttribute(new Float32Array(GN*6),3));{const ix=[];for(let i=0;i<GN-1;i++)ix.push(i*2,i*2+1,i*2+2,i*2+1,i*2+3,i*2+2);ghG.setIndex(ix)}
const ghost=new T.Mesh(ghG,new T.MeshBasicMaterial({color:'#ff5a3c',side:T.DoubleSide,transparent:true,opacity:.6,depthWrite:false}));ghost.frustumCulled=false;ghost.visible=false;ghost.renderOrder=1;world.add(ghost);""")
r("if(q.p.y<.01)q.p.y=.01;","{const y=gy(q.p.x,q.p.z)+.01;if(q.p.y<y)q.p.y=y}")
r("const cup=new T.Group();scene.add(cup);","const cup=new T.Group();world.add(cup);")
r("f.scale.setScalar(.22);f.position.y=1.52;cup.add(a,r,f)}\nlet cupD=5;","f.scale.setScalar(.3);f.position.y=1.42;cup.add(a,r,f);cup.f=f}")
r("h.x+=lat;h.y=Math.max(.002,h.y)+","h.x+=lat;h.y=Math.max(.002,h.y)+gy(h.x*cfg.hand,h.z)+")
open('p2.html','w').write(s)
print('ok')
