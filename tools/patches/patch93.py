# Navidad y Reto Navideño para todos, home de noche, aviso de nieve en Jugar y fotos nevadas de los campos
s=open('v93.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
rep("const NAVIDAD_ACTIVA=false;","const NAVIDAD_ACTIVA=true;")
rep("const RETO_ACTIVO=false;","const RETO_ACTIVO=true;")
rep("   Para activarla para todos: NAVIDAD_ACTIVA=true. Para verla antes sin activarla: añade ?navidad a la dirección (?navidad=0 la quita). */","   NAVIDAD_ACTIVA=true la enseña a todos; en false, solo se ve con ?navidad. Con ella encendida, 3 toques seguidos arriba a la izquierda del\n   menú dejan ese móvil en la versión normal, y otros 3 la devuelven (?navidad=0 también la quita). */")
# con el reto publicado no hay móviles de prueba: todas las vueltas van a la tabla de verdad
rep("test:(()=>{try{return localStorage.getItem('golfReto')==='1'}","test:(()=>{try{return !RETO_ACTIVO&&localStorage.getItem('golfReto')==='1'}")
rep("const l=localStorage.getItem('golfXmas');if(l!==null)return l==='1'}catch(e){}return NAVIDAD_ACTIVA})();","if(NAVIDAD_ACTIVA)return localStorage.getItem('golfNormal')!=='1';const l=localStorage.getItem('golfXmas');if(l!==null)return l==='1'}catch(e){}return NAVIDAD_ACTIVA})();")
rep("/* botón invisible para los desarrolladores: 3 toques seguidos en la esquina superior izquierda del menú encienden o apagan la Navidad en este móvil */","/* botón invisible: 3 toques seguidos en la esquina superior izquierda del menú pasan este móvil a la versión normal, y otros 3 vuelven a la Navidad */")
rep("try{localStorage.setItem('golfXmas',window.NAVIDAD?'0':'1')}","try{if(NAVIDAD_ACTIVA){if(window.NAVIDAD)localStorage.setItem('golfNormal','1');else localStorage.removeItem('golfNormal')}else localStorage.setItem('golfXmas',window.NAVIDAD?'0':'1')}")
rep("/* 3 toques seguidos en Manual: enciende o apaga la prueba del reto en este móvil */\n{let n=0,t=0;","/* 3 toques seguidos en Manual: enciende o apaga la prueba del reto en este móvil (solo mientras no está publicado) */\nif(!RETO.act){let n=0,t=0;")
# home de noche; al salir a jugar vuelve el día, salvo en el reto
rep("body.add('menu');$('toast').classList.remove('on');$('word').classList.remove('go')}","body.add('menu');$('toast').classList.remove('on');$('word').classList.remove('go');if(XM){iceSky(1);if(cup.lt)cup.lt.visible=true}}")
rep("function setZone(z){bkStop();","function setZone(z){if(XM&&!RND.xr){if(NZ.value)iceSky(0);if(cup.lt)cup.lt.visible=false}bkStop();")
rep("function duskSet(on){SS.value=on?1:0;","function duskSet(on){if(on&&NZ.value)iceSky(0);SS.value=on?1:0;")
rep("body.toggle('dusk',!!on)}","body.toggle('dusk',!!on);if(!on&&XM&&S.ph==='menu')iceSky(1)}")
# suelo de la home a la luz de la luna
rep("const gU={xm:{value:window.NAVIDAD?1:0},","const gU={nz:NZ,xm:{value:window.NAVIDAD?1:0},")
rep("uniform vec2 cp;uniform float xm,hs;\n float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.5);}\n float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}\n float st(","uniform vec2 cp;uniform float xm,hs,nz;\n float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.5);}\n float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}\n float st(")
rep("hs*(1.-.55*smoothstep(.70,.80,n(w*.33)*.7+n(w*1.6)*.3)));}\n","hs*(1.-.55*smoothstep(.70,.80,n(w*.33)*.7+n(w*1.6)*.3)));}\n  c=mix(c,vec3(dot(c,vec3(.3,.5,.2)))*vec3(.60,.76,1.08),nz*.72);\n")
rep("iz:hB_iz,hs:gU.hs,","nz:NZ,iz:hB_iz,hs:gU.hs,")
rep("uniform float time,len,dry,sn,hs,iz;","uniform float time,len,dry,sn,hs,iz,nz;")
rep("c*=mix(vec3(1.),vec3(.86,.91,1.),iz);gl_Position","c*=mix(vec3(1.),vec3(.86,.91,1.),iz);c*=mix(vec3(1.),vec3(.68,.80,1.03),nz*hs);gl_Position")
# fotos de los campos
for k in('nacional','pedrena'):rep(f'<img src="campos/{k}.jpg?v=2"',f'<img data-s="{k}"')
rep("document.querySelectorAll('.crs').forEach(q=>q.onclick=","document.querySelectorAll('.crs img').forEach(q=>q.src=`campos/${q.dataset.s}${XM?'-nieve':''}.jpg?v=2`);\ndocument.querySelectorAll('.crs').forEach(q=>q.onclick=")
# Jugar, nevado
FL='<svg viewBox="-13 -13 26 26" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><g stroke="#16324a" stroke-width="6.2">@</g><g stroke="#fff" stroke-width="2.7">@</g></svg>'.replace('@',''.join(f'<path d="M0 0V-10M-3.2 -8.6L0 -5.6L3.2 -8.6" transform="rotate({a})"/>' for a in range(0,360,60)))
rep('<button id="bJug" class="pill one"><span><b class="big">Jugar</b>','<button id="bJug" class="pill one"><i class="jn" aria-hidden="true"></i><i class="jf">'+FL+'</i><span><b class="big">Jugar</b>')
rep("/* cuadro del reto */","""/* Jugar con nieve encima y un copo: los campos normales también están nevados */
#bJug .jn,#bJug .jf{display:none}body.xm .nav #bJug{overflow:visible}body.xm #bJug .jf{display:block;position:absolute;right:15px;top:50%;width:52px;height:52px;margin-top:-26px;animation:jf 9s linear infinite}#bJug .jf svg{width:100%;height:100%;display:block}@keyframes jf{to{transform:rotate(1turn)}}
body.xm #bJug .jn{display:block;position:absolute;left:-5px;right:-5px;top:-9px;height:30px;pointer-events:none;background:var(--jn) left top/100% 100% no-repeat}
@media(max-width:380px){body.xm #bJug .jf{width:42px;height:42px;right:9px;top:36%;margin-top:-21px}}@media(max-height:520px){body.xm #bJug .jf{width:34px;height:34px;margin-top:-17px}body.xm #bJug .jn{height:20px;top:-6px}}@media(prefers-reduced-motion:reduce){#bJug .jf{animation:none!important}}
/* cuadro del reto */""")
JN="%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 340 30' preserveAspectRatio='none'%3E%3Cpath d='M14 5C60 0 120 3 170 2S290 1 326 5C339 7 340 19 331 21C324 23 322 14 314 14C303 14 304 27 293 27S284 15 272 14C256 13 252 19 240 18S226 12 210 13C196 14 197 23 185 23S174 13 158 13C140 13 138 18 124 17S108 12 96 13C82 14 84 26 72 26S62 14 48 14C36 14 34 21 24 21C8 22 1 9 14 5Z' fill='%23fff' stroke='%2316324a' stroke-width='2.6' vector-effect='non-scaling-stroke' stroke-linejoin='round'/%3E%3C/svg%3E"
rep("body.xm #bJug .jn{display:block;","body.xm #bJug .jn{--jn:url(\"data:image/svg+xml,"+JN+"\");display:block;")
if "body.add('xm')" not in s and "classList.add('xm')" not in s:rep("if(XM){const L=document.createElement('div');L.id='xmL';","if(XM){document.body.classList.add('xm');const L=document.createElement('div');L.id='xmL';")
open('index.html','w',encoding='utf-8').write(s);print('ok',len(s))
