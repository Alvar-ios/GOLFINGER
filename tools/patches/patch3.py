s=open('v02.html').read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:110]);s=s.replace(a,b)
def cut(a,z,n):
    global s
    i=s.index(a);j=s.index(z,i);s=s[:i]+n+s[j:]
# ================= física =================
r("const H=(g,X,F)=>{if(!g)return 0;","""/* ---------- Hoyo real: rejilla de alturas y distancias a cada contorno, 1 dato por metro ---------- */
function course(d,raw){
 const W=d.w,N=W*d.h,nm=['fairway','green','water','bunker','path','inb','tee'],S={},x0=d.x0,f0=d.f0;let o=0;
 for(const k of nm){const a=S[k]=new Uint8Array(N);for(let i=0;i<N;i++)a[i]=(i%W?a[i-1]:0)+raw[o+i];o+=N}
 const z=new Float32Array(N),q=new Int32Array(N);for(let i=0;i<N;i++){let v=raw[o+i]<<8|raw[o+N+i];if(v>32767)v-=65536;q[i]=v}
 for(let i=W;i<N;i++)q[i]+=q[i-W];for(let i=0;i<N;i++){if(i%W)q[i]+=q[i-1];z[i]=q[i]*.002}
 const cx=c=>c<0?0:c>W-1?W-1:c,cy=c=>c<0?0:c>d.h-1?d.h-1:c;
 const sd=(k,X,F)=>{const a=S[k],u=Math.min(W-1,Math.max(0,X-x0-.5)),v=Math.min(d.h-1,Math.max(0,F-f0-.5)),i=u|0,j=v|0,s=u-i,t=v-j,i1=cx(i+1),j1=cy(j+1);return((a[j*W+i]*(1-s)+a[j*W+i1]*s)*(1-t)+(a[j1*W+i]*(1-s)+a[j1*W+i1]*s)*t-128)/10};
 /* B-spline cuadrática: superficie suave, con la pendiente exacta */
 const hg=(X,F)=>{const u=X-x0-.5,v=F-f0-.5,i=Math.round(u),j=Math.round(v),s=u-i,t=v-j,a=[.5*(.5-s)**2,.75-s*s,.5*(.5+s)**2],b=[.5*(.5-t)**2,.75-t*t,.5*(.5+t)**2],p=[s-.5,-2*s,s+.5],q=[t-.5,-2*t,t+.5];let h=0,gx=0,gf=0;
  for(let n=0;n<3;n++){const y=cy(j+n-1)*W;for(let m=0;m<3;m++){const e=z[y+cx(i+m-1)];h+=e*a[m]*b[n];gx+=e*p[m]*b[n];gf+=e*a[m]*q[n]}}return[h,gx,gf]};
 const wet=(X,F)=>sd('water',X,F)>0,lvl=X=>X<-34?d.pond:0;
 return{d,S,sd,hg,wet,lvl,H:(X,F)=>hg(X,F)[0],grad:(X,F)=>hg(X,F).slice(1),out:(X,F)=>sd('inb',X,F)<0||X<x0+1||X>x0+W-1||F<f0+1||F>f0+d.h-1,
  surf:(X,F)=>sd('green',X,F)>0?'green':sd('bunker',X,F)>0?'sand':wet(X,F)?'water':sd('path',X,F)>0?'path':sd('tee',X,F)>0?'tee':sd('fairway',X,F)>0?'fairway':sd('green',X,F)>-1.6?'fringe':sd('water',X,F)>-3.6?'stone':sd('fairway',X,F)>-3.2?'semi':'rough'}}
const H=(g,X,F)=>{if(!g)return 0;if(g.f)return g.f.H(X,F);""")
r("const grad=(g,X,F,e=.06)=>[","const grad=(g,X,F,e=.06)=>g.f?g.f.grad(X,F):[")
r("const surf=(g,X,F)=>{","const surf=(g,X,F)=>{if(g.f)return g.f.surf(X,F);")
r("const SMU={green:.066,fringe:.12,rough:.24,sand:.9},SE={green:1,fringe:.9,rough:.75,sand:.12};","""const SMU={green:.066,fringe:.12,rough:.24,sand:.9},SE={green:1,fringe:.9,rough:.75,sand:.12};
const CMU={green:.066,fringe:.12,fairway:.17,tee:.15,semi:.27,rough:.5,sand:.9,path:.1,stone:.35,water:9},CE={green:1,fringe:.9,fairway:1,tee:1,semi:.8,rough:.5,sand:.12,path:1.3,stone:1.1,water:.1};
/* cuánto deja pegar cada sitio: [velocidad, spin] */
const LIE={tee:[1,1],fairway:[1,1],green:[1,1],fringe:[1,1],semi:[.95,.85],rough:[.84,.55],sand:[.8,.8],path:[1,1],stone:[.82,.7]};""")
r("const terrain=(g,x,f,a)=>{const c=","""const terrain=(g,x,f,a)=>{if(g.f){const c=Math.cos(a),s=Math.sin(a),q=g.f,h0=q.H(x,f),at=(pf,pr)=>[x+pr*c+pf*s,f-pr*s+pf*c],t=(pf,pr)=>{const[X,F]=at(pf,pr),k=q.surf(X,F),w=k==='water',[h,gx,gf]=w?[q.lvl(X),0,0]:q.hg(X,F);return{h:h-h0,hf:gx*s+gf*c,hr:gx*c-gf*s,mu:CMU[k],e:CE[k],k}};
  t.y=(pf,pr)=>{const[X,F]=at(pf,pr);return(q.wet(X,F)?q.lvl(X):q.H(X,F))-h0};t.wet=(pf,pr)=>q.wet(...at(pf,pr));t.at=at;return t}
 const c=""")
r("  const g=b.gnd?b.gnd(b.p[0],b.p[2]):{h:0,hf:0,hr:0,e:1};\n  if(b.p[1]<=g.h){","""  if(b.gnd&&b.gnd.wet&&(b.n=(b.n|0)+1)%5===0&&!b.gnd.wet(b.p[0],b.p[2]))b.dry=[b.p[0],b.p[2]];
  const g=b.gnd?b.gnd.y&&b.p[1]>b.gnd.y(b.p[0],b.p[2])?{h:-1e9}:b.gnd(b.p[0],b.p[2]):{h:0,hf:0,hr:0,e:1};
  if(g.k==='water'&&b.p[1]<=g.h){if(!b.bounces)b.carry=Math.hypot(b.p[0],b.p[2]);b.p[1]=g.h;b.ev={type:'water',vn:-b.v[1]};b.v=[0,0,0];b.mode='water';return b}
  if(b.p[1]<=g.h){""")
r("b.ev={type:'bounce',vn,sand:g.e<.3};","b.ev={type:'bounce',vn,sand:g.e<.3,k:g.k};")
r("   if(b.gnd)b.p[1]=b.gnd(b.p[0],b.p[2]).h}","   if(b.gnd){const t=b.gnd(b.p[0],b.p[2]);b.p[1]=t.h;if(t.k==='water'){b.ev={type:'water',vn:s};b.v=[0,0,0];b.mode='water'}else if(b.gnd.wet)b.dry=[b.p[0],b.p[2]]}}")
r("const over=b=>b.mode==='stop'||b.mode==='hole';","const over=b=>b.mode==='stop'||b.mode==='hole'||b.mode==='water';")
r("b.mode==='hole'||(b.mode='stop')","over(b)||(b.mode='stop')")
r("return{CLUBS,shot,","return{course,LIE,CLUBS,shot,")
# ================= HUD =================
r('  <div id="col">','''  <div id="info" class="pill"></div>
  <div id="col">''')
r('    <button id="movB"','''    <button id="mapB" class="pill"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#16324a" stroke-width="3" stroke-linejoin="round"><path d="M2.5 6 9 3l6 3 6.5-3v15L15 21l-6-3-6.500 3zM9 3v15M15 6v15"/></svg>Mapa</button>
    <button id="movB"''')
r("body[data-z=range] #movB{display:none}","body[data-z=range] #movB,body[data-z=hole] #movB,body:not([data-z=hole]) #mapB,body:not([data-z=hole]) #info{display:none}\nbody.map #mapB{background:var(--sun)}\n#info{margin-top:10px;display:inline-block;padding:4px 12px;font-size:14px;white-space:nowrap;box-shadow:0 3px 0 var(--ink);border-radius:13px}\n.tag{position:fixed;left:0;top:0;padding:2px 9px;font-size:15px;pointer-events:none;border-width:2.5px;border-radius:11px;box-shadow:none;display:none;white-space:nowrap;will-change:transform}\n#tgP{background:var(--hot);color:#fff}")
r('<div id="word"','<div id="tgC" class="pill tag"></div><div id="tgP" class="pill tag"></div>\n<div id="word"')
r("body.menu #hud,body.menu #bot,body.menu #aimP{display:none}","body.menu #hud,body.menu #bot,body.menu #aimP,body.intro #hud,body.intro #bot,body.intro #aimP,body.end #bot,body.end #aimP{display:none}")
r('<small id="jT">Muy pronto</small>','<small id="jT">Hoyo 16 del Centro Nacional</small>')
r('<div id="wipe"></div>','''
<style>
.ov{position:fixed;inset:0;display:none;z-index:2;padding:16px;pointer-events:none}
body.intro #intro,body.end #end{display:grid}
#intro{align-content:space-between;justify-items:center}
.ov>div{pointer-events:auto;width:min(420px,100%);padding:14px 18px 16px}
#intro h2,#end h2{margin:0;font-size:38px;line-height:1}
#intro p{margin:6px 0 0;font-size:15px}
#iF{display:flex;gap:18px;align-items:center}
#iF>b{font-size:74px;line-height:.9;color:var(--hot);font-weight:400}
#iT{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:10px 0 12px}
#iT button{height:60px;padding:0;font-size:14px;line-height:1.15;border-radius:14px;box-shadow:0 3px 0 var(--ink)}
#iT button b{display:block;font-size:19px;font-weight:400}
#iT button i{display:inline-block;width:11px;height:11px;border-radius:50%;border:2px solid var(--ink);margin-right:4px}
#iT button[aria-pressed=true]{background:var(--sun)}
.cta{display:flex;gap:10px}
.cta button{height:58px;flex:1;font-size:24px;padding:0}
.cta .go{background:var(--hot);color:#fff}
.cta .sm{flex:0 0 112px;font:800 16px Nunito,sans-serif}
#end{place-content:end center;padding-bottom:22px}
#eN{color:var(--hot)}
#end ol{list-style:none;margin:12px 0;padding:0;max-height:34vh;overflow:auto;border-block:2px solid #16324a22}
#end li{display:grid;grid-template-columns:24px 92px 1fr;gap:6px;padding:5px 0;font-size:15px}
#end li+li{border-top:1px solid #16324a1c}
#end li span:last-child{text-align:right}
#eS{margin:4px 0 0;font-size:16px}
@media(max-height:460px){#intro{grid-template:1fr/1fr 1fr;align-content:end;align-items:end;gap:14px}#intro>div{padding:10px 14px}#iF>b{font-size:54px}#intro h2{font-size:28px}#iT button{height:50px}.cta button{height:48px}#end{place-content:center}#end ol{max-height:30vh}}
</style>
<div id="intro" class="ov">
  <div class="pill"><div id="iF"><b class="big">16</b><div><h2 class="big">Par 5</h2><p>Centro Nacional de Golf, hándicap 1. Lago por toda la izquierda y fuera de límites a la derecha.</p></div></div></div>
  <div class="pill"><span>¿Desde qué barras sales?</span><div id="iT"></div><div class="cta"><button id="iB" class="pill sm">Volver</button><button id="iG" class="pill big go">Al tee</button></div></div>
</div>
<div id="end" class="ov"><div class="pill"><h2 class="big"><span id="eN"></span></h2><p id="eS"></p><ol id="eL"></ol><div class="cta"><button id="eM" class="pill sm">Menú</button><button id="eA" class="pill big go">Otra vez</button></div></div></div>
<div id="wipe"></div>''')
# ================= escena =================
r("new T.PerspectiveCamera(50,1,.05,1600)","new T.PerspectiveCamera(50,1,.2,2600)")
r("world.add(new T.Mesh(new T.PlaneGeometry(1600,1600).rotateX(-Math.PI/2),gMat(0)));","const plane=new T.Mesh(new T.PlaneGeometry(1600,1600).rotateX(-Math.PI/2),gMat(0));world.add(plane);")
r("for(const [x,z,r,h,c] of [[-330","const hills=new T.Group(),trees=new T.Group();world.add(hills,trees);\nfor(const [x,z,r,h,c] of [[-330")
r("m.scale.set(r,h,r*.5);m.position.set(x,-6,z);world.add(m)}","m.scale.set(r,h,r*.5);m.position.set(x,-6,z);hills.add(m)}")
r("world.add(tr,a)}","trees.add(tr,a)}")
r("time:{value:0},len:{value:1},sl:","time:{value:0},len:{value:1},dry:{value:0},sl:")
r("uniform float time,len;uniform vec2 sl;","uniform float time,len,dry;uniform vec2 sl;")
r("clamp(hue*.6+k*.5,0.,1.));gl_Position","clamp(hue*.6+k*.5,0.,1.));c=mix(c,mix(vec3(.50,.56,.22),vec3(.93,.83,.45),clamp(hue*.7+k*.4,0.,1.)),dry);gl_Position")
open('p3.html','w').write(s);print('ok',len(s))
