s=open('v40.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90])
    s=s.replace(a,b)

# ===== 1. fotos fijas de los campos y reto arriba en la home =====
rep('src="campos/nacional.webp" alt="" width="400" height="222"','src="campos/nacional.jpg" alt="" width="800" height="444"')
rep('src="campos/pedrena.webp" alt="" width="400" height="222"','src="campos/pedrena.jpg" alt="" width="800" height="444"')
fw0='''
    <div class="fw"><div class="fire" aria-hidden="true"></div><button id="bImp" class="pill one imp"><span><b class="big">El reto imposible</b><small>Cuenta para la clasificación mundial</small></span></button></div>'''
fw='''
    <div class="fw hs"><div class="fire" aria-hidden="true"></div><button id="bImp" class="pill one imp"><span><b class="big">El reto imposible</b><small>Cuenta para la clasificación mundial</small></span></button><button id="bImpS" class="pill shb" aria-label="Compartir el reto imposible"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 10.6l6.8-4M8.6 13.4l6.8 4"/></svg></button></div>'''
rep(fw0+'\n  </nav>\n  <nav class="nav" id="m2" hidden>','\n  </nav>\n  <nav class="nav" id="m2" hidden>')
rep('<nav class="nav" id="m1">','<nav class="nav" id="m1">'+fw)

# ===== 2. cielo y luz de atardecer =====
rep("scene.add(new T.HemisphereLight('#ffffff','#9fd39a',.72));","const SS={value:0},hemi=new T.HemisphereLight('#ffffff','#9fd39a',.72);scene.add(hemi);")
rep("const s=new T.Mesh(new T.SphereGeometry(1400,24,16),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,vertexShader:","const s=new T.Mesh(new T.SphereGeometry(1400,24,16),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:{ss:SS},vertexShader:")
rep("fragmentShader:'varying vec3 p;void main(){float h=clamp(p.y,0.,1.);vec3 c=mix(vec3(.79,.933,.98),vec3(.33,.72,.95),smoothstep(0.,.55,h));float s=distance(normalize(p),normalize(vec3(.32,.34,-.88)));c=mix(vec3(1.,.95,.72),c,smoothstep(.075,.082,s));c=mix(c,vec3(1.,.97,.85),.35*(1.-smoothstep(.08,.3,s)));gl_FragColor=vec4(c,1.);}'",
"fragmentShader:'uniform float ss;varying vec3 p;void main(){float h=clamp(p.y,0.,1.);vec3 c=mix(vec3(.79,.933,.98),vec3(.33,.72,.95),smoothstep(0.,.55,h));vec3 d=mix(mix(vec3(1.,.5,.22),vec3(.78,.3,.42),smoothstep(0.,.22,h)),vec3(.16,.12,.38),smoothstep(.18,.75,h));c=mix(c,d,ss);vec3 sd=normalize(mix(vec3(.32,.34,-.88),vec3(.3,.075,-.95),ss));float s=distance(normalize(p),sd),r=mix(.075,.1,ss);c=mix(mix(vec3(1.,.95,.72),vec3(1.,.42,.12),ss),c,smoothstep(r,r+.007,s));c=mix(c,mix(vec3(1.,.97,.85),vec3(1.,.55,.25),ss),(.35+.3*ss)*(1.-smoothstep(.08,.3+.2*ss,s)));gl_FragColor=vec4(c,1.);}'")
rep('<canvas id="gl" aria-label="Campo de prácticas"></canvas>','<canvas id="gl" aria-label="Campo de prácticas"></canvas><div id="dusk"></div>')

# ===== 3. HTML del contrato =====
hand=r'''<svg class="hb" viewBox="-20 -150 340 590" aria-hidden="true"><defs><linearGradient id="hg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ec4a44"/><stop offset=".55" stop-color="#c3141b"/><stop offset="1" stop-color="#790910"/></linearGradient></defs><g class="gp"><path d="M350,-150 L356,-66 C338,-42 300,-28 256,-20 C200,-10 150,-12 126,-32 C104,-52 114,-94 148,-106 C190,-120 244,-132 296,-150 Z" fill="url(#hg)" stroke="#3a0407" stroke-width="6" stroke-linejoin="round"/><path d="M176,-60C190,-72 206,-76 222,-72M214,-92C226,-100 240,-102 252,-98" fill="none" stroke="#7d0a10" stroke-width="4" stroke-linecap="round" opacity=".7"/></g></svg>'''
claw='M-7,-6C-10,12-5,30 7,46C9,29 10,12 7,-6Z'
fing=''.join(f'<use href="#f{i}" stroke="#3a0407" stroke-width="30"/><use href="#f{i}" stroke="url(#hg)" stroke-width="23"/><use href="#f{i}" stroke="#ff8a80" stroke-opacity=".5" stroke-width="5" transform="translate(-5,0)"/>' for i in (1,2,3,4,5))
tips=[(140,44,6),(184,62,2),(228,74,-4),(268,66,-8),(298,104,16)]
claws=''.join(f'<g transform="translate({x},{y}) rotate({r})"><path d="{claw}" fill="#17080a" stroke="#000" stroke-width="1.5" stroke-linejoin="round"/><path d="M-3,2C-4,14 0,26 4,36" fill="none" stroke="#a88" stroke-opacity=".55" stroke-width="2" stroke-linecap="round"/></g>' for x,y,r in tips)
hf=f'''<svg class="hf" viewBox="-20 -150 340 590" aria-hidden="true"><defs><path id="f1" d="M150,-34C150,0 146,26 140,44"/><path id="f2" d="M186,-38C188,0 187,36 184,62"/><path id="f3" d="M222,-38C226,0 229,42 228,74"/><path id="f4" d="M258,-32C266,4 271,38 268,66"/><path id="f5" d="M300,-30C320,0 324,62 298,104"/></defs><g class="gp"><g fill="none" stroke-linecap="round" stroke-linejoin="round"><g opacity=".3" transform="translate(7,10)" stroke="#000" stroke-width="26"><use href="#f1"/><use href="#f2"/><use href="#f3"/><use href="#f4"/><use href="#f5"/></g>{fing}</g>{claws}</g></svg>'''
pent='<svg class="pen" viewBox="-20 -20 40 40" aria-hidden="true"><circle r="17" fill="none" stroke="#7a1010" stroke-width="2.2"/><path d="M0,-16L9.4,12.9-15.2,-4.9H15.2L-9.4,12.9Z" fill="none" stroke="#7a1010" stroke-width="2.4" stroke-linejoin="round"/></svg>'
html=f'''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><filter id="paperF" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="11"/></filter><filter id="burnF" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".05 .09" numOctaves="2" seed="9"/><feDisplacementMap in="SourceGraphic" scale="7"/></filter></defs></svg>
<div id="dv" role="dialog" aria-label="Contrato del reto imposible"><canvas id="dvC" aria-hidden="true"></canvas>
 <div id="dvS"><div class="cd" id="cd">{hand}
  <div class="cw" id="cw"><div class="ct" id="ct"><div class="pp"></div><div class="tx"><h2>Contrato</h2><p class="yo">Yo, <b id="dvN">jugador</b>, acepto el reto imposible:</p><ul><li>18 hoyos seguidos</li><li>Salidas negras</li><li>Viento a tope</li><li>Swing real, sin ayudas</li></ul><p class="rk">Mi resultado cuenta para la clasificación mundial.</p><div class="cc" id="dvCh"><button type="button" data-c="c"></button><button type="button" data-c="r"></button></div><div class="fm">{pent}<div class="fb"><small>FIRMA AQUÍ</small><div class="dsg" id="dvSg"></div><i></i></div></div></div></div></div><div class="dfr" id="dvF"></div>
  {hf}</div>
  <button id="dvSh" type="button" aria-label="Compartir el reto">Compartir</button><button id="dvG" type="button">Firmar</button><button id="dvX" type="button" class="lnk">Echarme atrás</button></div></div>
<div id="blk"></div>
'''
rep('<div id="impB">',html+'<div id="impB">')

css=r'''#dusk{position:fixed;inset:0;pointer-events:none;opacity:0;transition:opacity .9s;background:radial-gradient(ellipse at 50% 42%,rgba(255,140,60,0) 38%,rgba(70,10,50,.55) 100%),linear-gradient(rgba(255,125,70,.2),rgba(255,125,70,.2))}body.dusk #dusk{opacity:1}
#blk{position:fixed;inset:0;background:#000;z-index:10;opacity:0;pointer-events:none;transition:opacity .8s}#blk.on{opacity:1;pointer-events:auto}#blk.slow{transition-duration:1.6s}
#dv{position:fixed;inset:0;z-index:7;display:none;opacity:0;transition:opacity .9s;background:radial-gradient(ellipse at 50% 36%,#3d0b0d 0,#160509 52%,#000 100%);overflow:auto;-webkit-overflow-scrolling:touch}#dv.on{display:block}#dv.shw{opacity:1}
#dvC{position:fixed;inset:0;width:100%;height:100%;pointer-events:none}
#dvS{position:relative;min-height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;padding:calc(14px + env(safe-area-inset-top)) 12px calc(16px + env(safe-area-inset-bottom));--w:min(380px,92vw,calc((100dvh - 210px)/1.47))}
.cd{position:relative;width:var(--w);aspect-ratio:300/440;margin-top:0;animation:cin 1.1s cubic-bezier(.2,.85,.25,1) backwards}
@keyframes cin{from{transform:translateY(40px) rotate(-3deg);opacity:0}}
.cw{position:absolute;inset:0;z-index:2}.cw.burn{filter:url(#burnF)}
.ct{position:absolute;inset:0;container-type:inline-size;--b:-25;-webkit-mask-image:linear-gradient(to top,transparent calc(var(--b)*1%),#000 calc(var(--b)*1% + 1.5px));mask-image:linear-gradient(to top,transparent calc(var(--b)*1%),#000 calc(var(--b)*1% + 1.5px))}
.ct::after{content:"";position:absolute;inset:0;pointer-events:none;mix-blend-mode:multiply;background:linear-gradient(to top,transparent calc(var(--b)*1%),#1c0a04 calc(var(--b)*1% + .5%),#5b2f12 calc(var(--b)*1% + 5%),transparent calc(var(--b)*1% + 15%))}
.pp{position:absolute;inset:0;background:radial-gradient(ellipse at 28% 18%,#f3e1ae,#dcc184 58%,#bf9a5d),linear-gradient(0deg,#6b3b16 0,#a56a2e 5%,transparent 17%);background-blend-mode:normal;filter:url(#paperF) drop-shadow(0 14px 26px #000c)}
.tx{position:absolute;inset:6.5% 9.5% 5%;display:flex;flex-direction:column;color:#3b1d0e;font-family:Georgia,"Times New Roman",serif}
.tx h2{margin:0 0 2cqw;font-size:11.5cqw;letter-spacing:.07em;text-transform:uppercase;color:#6a0c0f;font-weight:700;text-align:left;line-height:1}
.yo{margin:5cqw 0 2cqw;font-size:4.7cqw;font-style:italic;line-height:1.25}.yo b{font-style:normal;color:#14146a;font-family:"Brush Script MT","Segoe Script","Snell Roundhand",cursive;font-size:6cqw}
.tx ul{margin:0 0 2.5cqw;padding:0;list-style:none;display:grid;gap:1.2cqw;font-size:5.2cqw;font-weight:700}.tx li::before{content:"✦ ";color:#8a1014}
.rk{margin:0 0 3cqw;font-size:4.2cqw;font-style:italic;line-height:1.25;color:#6a0c0f}
.cc{display:grid;grid-template-columns:1fr 1fr;gap:2.5cqw}.cc button{display:flex;align-items:center;justify-content:center;gap:1.5cqw;padding:1.6cqw 1cqw;border:.7cqw solid #6a0c0f;border-radius:2cqw;background:transparent;color:#4a0a0c;font:700 3.9cqw Georgia,serif;min-height:11cqw}.cc button[aria-pressed=true]{background:#7a0e12;color:#f6e3b4}.cc .em{margin:0;vertical-align:0}.cc .em svg{width:7cqw;height:7cqw}
.fm{margin-top:auto;display:flex;align-items:flex-end;gap:4cqw}.pen{width:13cqw;height:13cqw;flex:none;opacity:.85}.fb{position:relative;flex:1;height:17cqw}.fb small{position:absolute;left:0;top:0;font-size:3.1cqw;letter-spacing:.22em;color:#6a0c0f;font-weight:700}.fb i{position:absolute;left:0;right:0;bottom:1.5cqw;border-bottom:.6cqw solid #3b1d0e}
.dsg{position:absolute;left:1cqw;bottom:2.2cqw;max-width:100%;white-space:nowrap;overflow:hidden;font:8.5cqw "Brush Script MT","Segoe Script","Snell Roundhand",cursive;color:#14146a;clip-path:inset(0 100% 0 0);transform:rotate(-4deg);transform-origin:left bottom}.dsg.on{animation:sig 1s .05s cubic-bezier(.4,0,.2,1) forwards}@keyframes sig{to{clip-path:inset(0 0 0 0)}}
.hb,.hf{display:none!important}
.dfr{position:absolute;left:-16%;right:-16%;height:15%;bottom:calc(var(--bb,-25)*1% - 3%);z-index:3;pointer-events:none;opacity:0;-webkit-mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent);mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent);animation:flk .18s steps(2) infinite;background:linear-gradient(0deg,rgba(255,50,0,0),rgba(255,74,12,.9) 32%,rgba(255,170,40,.95) 50%,rgba(255,60,0,0))}.cd.bn .dfr{opacity:1}@keyframes flk{50%{transform:translateY(-2%) scaleY(1.12)}}
.hb,.hf{position:absolute;left:-6.67%;width:113.33%;top:-34.09%;height:134.09%;pointer-events:none;overflow:visible}.hb{z-index:1}.hf{z-index:3}
.hb,.hf{animation:hin 1.2s .2s cubic-bezier(.2,.8,.2,1) backwards;transition:transform 1s cubic-bezier(.5,0,.8,.4),opacity .9s}@keyframes hin{from{transform:translateY(-90%) scale(1.15);opacity:0}}
#dv.rel .hb,#dv.rel .hf{transform:translateY(-110%);opacity:0}
.gp{animation:grip 2.6s ease-in-out infinite}@keyframes grip{50%{transform:translateY(3px)}}
#dvG{border:4px solid #000;border-radius:18px;background:linear-gradient(#b3141a,#7e0b10);color:#f6e3b4;font:400 28px "Lilita One",Signos,Nunito,sans-serif;letter-spacing:.04em;width:min(300px,80vw);min-height:60px;box-shadow:0 5px 0 #000,0 0 28px #c3141a99;animation:pulseG 1.8s ease-in-out infinite}#dvG:active{transform:translateY(4px);box-shadow:0 1px 0 #000}#dvG:disabled{animation:none;opacity:.5}@keyframes pulseG{50%{box-shadow:0 5px 0 #000,0 0 44px #ff3a1ecc}}
#bx:has(#bxI.dk){background:#000c}#bxI.dk{background:#0b0a0d;color:#f3e6dc;border-color:#a3141a;box-shadow:0 0 0 2px #3a0a0e,0 6px 0 #000,0 0 28px rgba(190,20,26,.35)}#bxI.dk h2{color:#fff}#bxI.dk .lk{background:#241014;color:#f0c9bb}#bxI.dk .pill{background:#1b1417;color:#f3e6dc;border-color:#a3141a;box-shadow:0 4px 0 #000}#bxI.dk .pill.big{background:#b3141a;color:#fff}#bxI.dk .lnk{color:#d9a}
#impB{top:calc(3px + env(safe-area-inset-top))!important;padding:2px 9px!important;font-size:9.5px!important;border-width:2px!important;border-radius:10px!important;box-shadow:none!important;opacity:.82}#impB b{font-size:10.5px!important}
.fw.hs{display:flex;gap:10px;align-items:stretch}.fw.hs .imp{flex:1;width:auto;min-width:0}.shb{position:relative;z-index:1;flex:0 0 62px;background:#0b0b10;color:#ffd9a8;border-color:#000;box-shadow:0 4px 0 #000;display:grid;place-items:center;padding:0}.shb:active{box-shadow:0 0 0 #000}
#dvSh{position:fixed;top:calc(12px + env(safe-area-inset-top));right:12px;z-index:3;font:700 14px/1 Nunito,sans-serif;color:#f3d9c9;background:rgba(120,12,18,.55);border:1.5px solid rgba(255,160,130,.45);border-radius:20px;padding:10px 15px;transition:opacity .5s}#dv.rel #dvSh,#dv.go #dvSh{opacity:0;pointer-events:none}
#dvX{color:#c99;font-size:15px;min-height:36px}#dvX[hidden]{display:none}
#dv.rel #dvG,#dv.rel #dvX{opacity:0;transition:opacity .5s}
@media(max-height:520px){#dvS{--w:300px;justify-content:flex-start}.hb,.hf{display:none}.cd{margin-top:0}}
@media(prefers-reduced-motion:reduce){.gp,#dvG{animation:none!important}}
'''
rep("#m3 #cv,#m3 #vs{display:none}",css+"#m3 #cv,#m3 #vs{display:none}")

# ===== 4. lógica =====
# musica
rep("mS_.pl<2?music(1,mS_.pl+1):nextSong()","mS_.pl<(SONGB?1:2)?music(1,mS_.pl+1):nextSong()")
rep("const SND=(f0,f1,d,g,ty='sine',at=0)=>{if(!on())return;","const LGH=()=>body.contains('menu')&&!$('m1').hidden&&!$('dv').classList.contains('on');const SND=(f0,f1,d,g,ty='sine',at=0)=>{if(!on()||!LGH())return;")
rep("const TIK=(g,f)=>{if(!on()||!nz)return;","const TIK=(g,f)=>{if(!on()||!nz||!LGH())return;")
rep("const v=S.ph==='menu'||S.ph==='intro'||S.ph==='end'?.50:.24;","const v=SONGB&&$('dv').classList.contains('on')?.95:S.ph==='menu'||S.ph==='intro'||S.ph==='end'?.50:.24;")
rep("unbox=()=>$('bx').classList.remove('on');","unbox=()=>{$('bx').classList.remove('on');$('bxI').classList.remove('dk')};")
rep("addEventListener(ev,()=>{if(!AC||AC.state!=='running')audio()}","addEventListener(ev,e=>{if(!AC&&e.target.closest&&e.target.closest('#bImp,#bImp2'))return;if(!AC||AC.state!=='running')audio()}")
rep("function music(skip,pl){","function music(skip,pl,fast){")
rep("X=o?XF:.9","X=o?(fast?.45:XF):.9")
rep("G.setValueCurveAtTime(cvF(0).map(x=>x*v0),n,XF);o.s.stop(n+XF+.1)","G.setValueCurveAtTime(cvF(0).map(x=>x*v0),n,fast?.45:XF);o.s.stop(n+(fast?.45:XF)+.1)")
rep("let mG=null,mN=0,mS_=null,","let SONGB=null,mG=null,mN=0,mS_=null,")
# endImp y startImp
a=s.index("function endImp(){")
b=s.index("function impPick(){")
c=s.index("$('bImp').onclick=impPick;")
d=s.index("\n",c)
new_logic=r'''function endImp(){RND.imp=0;body.remove('lockI');body.remove('imp');duskSet(0);impMus(0);restore()}
/* ===== el contrato del reto imposible ===== */
const IMPM=[{u:'reto/lacrimosa.m4a',t:'Lacrimosa · Mozart',s:0,e:400,L:200},{u:'reto/sun-day-red-knight.m4a',t:'Sun Day Red Knight',s:0,e:400,L:227}];
const fastM=()=>mBusy?setTimeout(fastM,100):music(1,0,1);setTimeout(()=>{try{fetch(IMPM[0].u)}catch(e){}},4000);
function impMus(on){if(on){if(SONGB)return;SONGB={a:SONG.slice(),n:mN};SONG.splice(0,SONG.length,...IMPM.map(x=>({...x,pf:fetch(x.u).then(r=>r.arrayBuffer()).catch(()=>null)})));mN=0;fastM()}else{if(!SONGB)return;SONG.splice(0,SONG.length,...SONGB.a);mN=SONGB.n;SONGB=null;fastM()}}
function duskSet(on){SS.value=on?1:0;HAZE.set(on?'#e8905f':'#c9eefa');scene.fog.color.copy(HAZE);hemi.color.set(on?'#ffb48a':'#ffffff');hemi.groundColor.set(on?'#5d4a63':'#9fd39a');hemi.intensity=on?.62:.72;sun.color.set(on?'#ff8a3c':'#fff4d6');sun.intensity=on?.95:.62;if(on)sun.position.set(-6,2.4,3);else sun.position.set(-3,8,4);body.toggle('dusk',!!on)}
const DV={c:'c',busy:0,run:0,ps:[]};
function dvName(){$('dvN').textContent=(cfg.me&&cfg.me.name)||'jugador'}
function dvSel(){$('dvCh').querySelectorAll('button').forEach(q=>q.setAttribute('aria-pressed',String(q.dataset.c===DV.c)))}
function dvLoop(){if(DV.run)return;DV.run=1;const cv=$('dvC'),x=cv.getContext('2d');let t0=performance.now();const rs=()=>{const r=Math.min(2,devicePixelRatio||1);cv.width=innerWidth*r;cv.height=innerHeight*r;x.setTransform(r,0,0,r,0,0)};rs();addEventListener('resize',rs);
 const f=t=>{if(!DV.run){removeEventListener('resize',rs);return}const dt=Math.min(.05,(t-t0)/1000);t0=t;x.clearRect(0,0,innerWidth,innerHeight);x.globalCompositeOperation='lighter';
  if(DV.ps.length<46&&Math.random()<.35)DV.ps.push({x:Math.random()*innerWidth,y:innerHeight+6,vx:(Math.random()-.5)*14,vy:-(18+Math.random()*34),l:0,m:5+Math.random()*5,r:1+Math.random()*2.2,h:8+Math.random()*30});
  if(DV.burn){const q=$('cw').getBoundingClientRect(),fy=q.bottom-q.height*DV.burn/100;for(let i=0;i<7;i++)if(DV.burn<108)DV.ps.push({x:q.left+q.width*(-.05+1.1*Math.random()),y:fy+(Math.random()-.5)*10,vx:(Math.random()-.5)*50,vy:-(50+Math.random()*130),l:0,m:.6+Math.random()*.9,r:1.5+Math.random()*3.5,h:12+Math.random()*34})}
  for(let i=DV.ps.length-1;i>=0;i--){const p=DV.ps[i];p.l+=dt;if(p.l>p.m){DV.ps.splice(i,1);continue}p.x+=p.vx*dt+Math.sin(p.l*4+i)*10*dt;p.y+=p.vy*dt;const a=Math.sin(Math.PI*p.l/p.m);x.fillStyle=`hsla(${p.h},100%,${55+a*10}%,${a*.85})`;x.beginPath();x.arc(p.x,p.y,p.r*(1.15-p.l/p.m*.6),0,6.2832);x.fill()}
  requestAnimationFrame(f)};requestAnimationFrame(f)}
function dvOpen(c){if(wiping||DV.run)return;impMus(1);audio();tock();DV.c=c||(cfg.campo==='p'?'r':'c');DV.busy=0;DV.burn=0;DV.ps=[];const v=$('dv');v.classList.remove('rel');$('cw').classList.remove('burn');$('cd').classList.remove('bn');$('ct').style.setProperty('--b',-25);$('cd').style.setProperty('--bb',-25);$('dvSg').className='dsg';$('dvSg').textContent='';$('dvG').disabled=false;$('dvX').hidden=false;$('dvCh').querySelectorAll('button').forEach(q=>q.innerHTML=emb(q.dataset.c==='r'?'p':'n')+(q.dataset.c==='r'?'Pedreña':'Centro Nacional'));dvName();dvSel();v.classList.add('on');requestAnimationFrame(()=>requestAnimationFrame(()=>v.classList.add('shw')));dvLoop()}
function dvClose(){const v=$('dv');v.classList.remove('shw');setTimeout(()=>{v.classList.remove('on');DV.run=0},900);impMus(0)}
function dvFire(){if(!on())return;const n=AC.currentTime,r=AC.createBufferSource();r.buffer=nz;r.loop=true;const f=AC.createBiquadFilter();f.type='bandpass';f.frequency.value=1700;f.Q.value=.5;const g=AC.createGain();g.gain.setValueAtTime(0,n);g.gain.linearRampToValueAtTime(.12,n+.4);for(let t=.4;t<2.5;t+=.05)g.gain.setValueAtTime(.03+Math.random()*.13,n+t);g.gain.linearRampToValueAtTime(0,n+3);r.connect(f).connect(g).connect(AC.destination);r.start(n);r.stop(n+3.1);tone(95,36,.8,.2)}
function dvSign(){if(DV.busy)return;if(!ME()){askName('Para firmar con tu nombre y que cuente en la clasificación mundial, ponte un nombre.',()=>dvName());return}
 DV.busy=1;$('dvG').disabled=true;$('dvX').hidden=true;dvName();const sg=$('dvSg');sg.textContent=(cfg.me&&cfg.me.name)||'Jugador';sg.classList.add('on');tone(260,170,.35,.07,'triangle');
 setTimeout(()=>{$('dv').classList.add('rel');$('cw').classList.add('burn');$('cd').classList.add('bn');dvFire();const T0=performance.now(),D=2500,st=t=>{const u=Math.min(1,(t-T0)/D),e=u*.55+u*u*(3-2*u)*.45,b=e*122-14;DV.burn=b;$('ct').style.setProperty('--b',b);$('cd').style.setProperty('--bb',b);if(u<1)requestAnimationFrame(st)};requestAnimationFrame(st)},1500);
 setTimeout(()=>{const k=$('blk');k.classList.remove('slow');k.classList.add('on')},4500);
 setTimeout(()=>dvGo(DV.c),5400)}
function dvGo(c){const n=impPrep(c),run=()=>{$('dv').classList.remove('on','shw','rel');DV.run=0;DV.burn=0;startHole(n);setTimeout(()=>{const k=$('blk');k.classList.add('slow');k.classList.remove('on')},700)};const k=HOLES[n].tile;if(TL[k])run();else loadTile(k).then(run).catch(()=>{$('blk').classList.remove('on');dvClose();note('No se ha podido cargar el campo')})}
function impPrep(c){if(!cfg.keep)cfg.keep={tee:cfg.tee,assist:cfg.assist,wind:cfg.wind};cfg.tee='negras';cfg.assist='real';cfg.wind=1;OPT.wr=0;cfg.campo=c==='r'?'p':'n';apply();RND.all=1;RND.c=c;RND.sc=[];RND.st=[];RND.imp=1;body.add('lockI');body.add('imp');duskSet(1);return RH()[0]}
const startImp=c=>dvOpen(c);
$('dvCh').onclick=e=>{const q=e.target.closest('button');if(!q||DV.busy)return;tock();DV.c=q.dataset.c;dvSel()};
$('dvG').onclick=dvSign;const shareReto=()=>{tock();shareBox('Reta a un amigo','Manda el reto imposible: 18 hoyos, salidas negras, viento a tope y swing real. Cuenta para la clasificación mundial.','Firma el contrato del reto imposible en Golfinger, ¿te atreves?','https://golfinger.vercel.app/reto/');$('bxI').classList.add('dk')};$('dvSh').onclick=shareReto;$('bImpS').onclick=shareReto;
if(new URLSearchParams(location.search).has('reto')){try{history.replaceState(null,'',location.pathname)}catch(e){}setTimeout(()=>dvOpen(),1500);document.addEventListener('pointerdown',()=>{audio();if(SONGB&&!mS_)fastM()},{once:true})}
$('dvX').onclick=()=>{tock();dvClose()};
$('bImp').onclick=()=>dvOpen();$('bImp2').onclick=()=>dvOpen(cfg.campo==='p'?'r':'c');'''
s=s[:a]+new_logic+s[d:]
rep("window.lab={get EX(){return EX},","window.lab={get EX(){return EX},dvOpen,dvSign,duskSet,impMus,get SONG2(){return SONG},get mN2(){return mN},")
open('index.html','w',encoding='utf-8').write(s)
print('ok',len(s))
