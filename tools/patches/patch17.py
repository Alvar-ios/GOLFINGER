s=open('p16.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
r("tee:'amarillas',cl:{","tee:'amarillas',set:0,wind:1,cl:{")
# ---------- Ajustes
r("""  <div><span>Impacto</span><div class="seg" data-k="juice">""","""  <div><span>Palos</span><div class="seg" data-k="set"><button type="button" value="0">Coral</button><button type="button" value="1">Negro y oro</button><button type="button" value="2">Cobre</button></div></div>
  <div><span>Viento en el campo</span><div class="seg" data-k="wind"><button type="button" value="0">Sin viento</button><button type="button" value="0.5">Flojo</button><button type="button" value="1">Real</button></div></div>
  <div><span>Sensación al golpear</span><div class="seg" data-k="juice">""")
# ---------- HUD: rosa del viento bajo los botones y huella en la cara durante el vuelo
r("""3 21v-6h6"/></svg></button>
  </div>""","""3 21v-6h6"/></svg></button>
    <div id="wnd" role="img"><div class="pill"><svg width="30" height="30" viewBox="0 0 30 30"><path d="M15 2.500 25 14h-6v13h-8V14H5z" fill="#16324a" stroke="#16324a" stroke-width="2" stroke-linejoin="round"/></svg></div><b class="out" id="wV"></b><small class="out" id="wU">km/h</small></div>
  </div>""")
r("""<div id="tgS" class="pill tag"></div>""","""<div id="imp" class="pill" aria-hidden="true"><svg viewBox="0 0 104 68" width="84" height="55"><g id="imF"></g></svg><small id="imT"></small></div>
<div id="tgS" class="pill tag"></div>""")
r("""#word{position:fixed;left:0;right:0;""","""#wnd{display:none;justify-items:center;width:46px;line-height:1;pointer-events:none}body.wi #wnd{display:grid}
#wnd .pill{width:46px;height:46px;border-radius:50%;display:grid;place-items:center;box-shadow:0 3px 0 var(--ink)}#wnd svg{transition:transform .38s}
#wnd.w2 .pill{background:var(--sun)}#wnd.w3 .pill{background:var(--hot)}
#wnd b{font-size:23px;margin-top:5px;-webkit-text-stroke-width:5px}#wnd small{font-size:13px;margin-top:1px;-webkit-text-stroke-width:4px}
body.wi #toast{max-width:min(360px,calc(100% - 138px))}
#imp{position:fixed;left:calc(12px + env(safe-area-inset-left));bottom:calc(16px + env(safe-area-inset-bottom));padding:5px 7px 4px;display:grid;justify-items:center;border-radius:15px;box-shadow:0 3px 0 var(--ink);pointer-events:none;opacity:0;transform:translateY(8px)}
body.fly #imp.on{opacity:1;transform:none;transition:opacity .18s .12s,transform .18s .12s}
#imp svg{display:block;overflow:visible}#imp small{font-size:13px;line-height:1.1;margin-top:2px;white-space:nowrap}
#iW{display:flex;align-items:center;justify-content:center;gap:7px}#iW[hidden]{display:none}#iW svg{flex:none}
#word{position:fixed;left:0;right:0;""")
r("""<p id="iX"></p>""","""<p id="iX"></p><p id="iW"></p>""")
# ---------- estado del viento
r("function setSpot(x,f,plug){bpos_=0;","""/* ---------- Viento ---------- */
/* RND.w es el dominante de la vuelta; WN, el de este golpe. Los hoyos 16 a 18 tienen su mapa girado 53 grados respecto al norte. Solo sopla en el campo */
let WN=null,wKey='',wP=0;
const north=()=>HO.tile==='A'?53.2:0;
function blow(){const k=HN+'.'+RD.n;if(k===wKey||!RND.w)return;wKey=k;WN=Golf.windShot(RND.w)}
const windy=()=>zone==='hole'&&cfg.wind>0&&WN?WN.v*cfg.wind:0;
const windTo=()=>(WN.d-north())/57.2958-P.a; /* hacia dónde va, visto desde el golpe: 0 a favor, 90° a la derecha */
const windV=()=>{const v=windy()/3.6;return v?[v*Math.cos(windTo()),v*Math.sin(windTo())]:null};
const kmh=v=>Math.round(cfg.unit==='m'?v:v*.6214),kmU=()=>cfg.unit==='m'?'km/h':'mph';
const FROM=['norte','nordeste','este','sureste','sur','suroeste','oeste','noroeste'],GO=a=>{a=Math.abs(((a*57.2958+540)%360+360)%360-180);return a<35?'a favor':a>145?'en contra':a<70?'cruzado, a favor':a>110?'cruzado, en contra':'cruzado'};
function windUI(){const v=windy(),w=$('wnd');body.toggle('wi',v>0);if(!v)return;w.className=v<10?'':v<20?'w2':'w3';$('wV').textContent=kmh(v);$('wU').textContent=kmU();
 /* la flecha apunta adonde apunta en la pantalla: de pie sobre la bola, el objetivo queda a un lado */
 let a=windTo()*57.2958;if(S.map&&S.ph==='aim'){a-=Math.atan2(cupL.x,-cupL.z)*57.2958;if(W>=H)a+=90}else if(S.ph!=='aim')a-=90*cfg.hand;a=wP+((a-wP)%360+540)%360-180;wP=a;w.querySelector('svg').style.transform=`rotate(${a}deg)`;w.setAttribute('aria-label','Viento '+GO(windTo())+', '+kmh(v)+' '+kmU())}
/* lo que ha hecho el viento con la bola, comparado con el mismo golpe en calma */
const wm=m=>num(D(Math.abs(m)))+' '+U(),windTxt=()=>{const c=res.calm;if(!c||!b.land||b.poled)return'';const f=b.land.p[0]-c[0],r_=b.land.p[1]-c[1],m=Math.max(Math.abs(f),Math.abs(r_));return m<5?'':m===Math.abs(f)?f<0?'El viento la frena '+wm(-f):'El viento le da '+wm(f)+' más':'El viento la lleva '+wm(r_)+' a la '+(r_>0?'derecha':'izquierda')};
/* ---------- Huella en la cara ---------- */
/* Dónde pega la bola en vertical: más arriba con la bola adelantada o alta en la hierba; más abajo con la bola atrás, si aceleras de más o si la coges de filo */
function faceHigh(c,bs,sp,lr){if(res.whiff)return 0;const g=()=>(Math.random()+Math.random()+Math.random()-1.5)/1.5,k={easy:.6,mid:1,real:1.4}[cfg.assist]||1;if(c.kind==='putt')return clamp(g()*.3*k,-1,1);
 let h=g()*.42*k+bpos_*.30;if(res.thin)h-=.55+.45*res.thin;else if(res.fat)h+=.35+.45*res.fat;else if(res.sc)h-=clamp(lr,-.6,.6)*.7;else h-=clamp(sp-1,-.35,.5)*1.1;
 if(lieOn()){if(lie==='rough')h+=.55*(.45-nest);else if(lie==='stone'||lie==='path')h-=.25}return clamp(h,-1,1)}
const FACE={wood:['M8 38C8 16 34 7 58 7 82 7 96 20 96 35 96 52 80 60 52 60 22 60 8 54 8 38z',52,34,32,17],iron:['M97 6 88 38C70 30 40 14 20 9 10 7 6 12 6 20L6 50C6 57 10 60 17 60L86 60C93 60 96 57 97 51L104 8z',47,42,29,12],wedge:['M97 4 88 36C72 30 44 8 24 5 10 4 5 12 5 22L5 48C5 57 10 61 18 61L86 61C93 61 96 57 97 50L104 6z',45,40,28,15],putt:['M11 16H93Q97 16 97 20V50Q97 54 93 54H11Q7 54 7 50V20Q7 16 11 16z',52,35,36,11]};
function faceUI(c){const[d,X,Y,A_,B_]=FACE[c.kind],M=K||{},dark=c.kind==='wood',bg=c.kind==='putt'?'#dde6ec':dark?M.ca[1]:c.kind==='wedge'?FCOL[c.id==='SW'?M.sw:M.pw]:FCOL[M.ir],ln=dark?M.a:'#16324a66',s=res.shank?1.35*Math.sign(res.strike||-1):clamp(res.strike,-1.12,1.12),h=res.high||0,x=X-s*A_*cfg.hand,q=Math.hypot(s,h*.8),y=clamp(Y-h*B_,9,57);let g='';
 if(c.kind!=='putt')for(let i=0;i<5;i++)g+=`M${X-A_} ${Y-B_+i*B_*.5}H${X+A_}`;else g=`M${X-18} 24V46M${X+18} 24V46`;
 const f=cfg.hand>0?'':'transform="translate(104 0) scale(-1 1)"';
 $('imF').innerHTML=`<g ${f}><path d="${d}" fill="${bg}" stroke="#16324a" stroke-width="3.500" stroke-linejoin="round"/><path d="${g}" stroke="${ln}" stroke-width="1.800" fill="none"/><circle cx="${X}" cy="${Y}" r="9" fill="none" stroke="${dark?'#fffdf6':'#16324a'}" stroke-width="1.800" stroke-dasharray="3 3"/></g><circle cx="${cfg.hand>0?x:104-(X-s*A_)}" cy="${y}" r="7.500" fill="${q<.36?'#8fe06a':q<.72?'#ffc93c':'#ff5a3c'}" stroke="#16324a" stroke-width="3"/>`;
 const a=s>.28?'Punta':s<-.28?'Talón':'',v=h>.3?'arriba':h<-.3?'abajo':'';$('imT').textContent=res.shank?'Cuello':a&&v?a+', '+v:a||v.replace(/^./,q=>q.toUpperCase())||'Centro';$('imp').classList.add('on')}
const FCOL={steel:'#cfdae1',dark:'#8494a1',bronze:'#cf9f74'};
function setSpot(x,f,plug){bpos_=0;blow();""")
r("RD={n:0,h:[]};","RD={n:0,h:[]};if(!RND.all||!RND.sc.length||!RND.w)RND.w=Golf.windNew();wKey='';")
r("$('iX').textContent=HO.txt;","$('iX').textContent=HO.txt;{const v=windy(),e=$('iW');e.hidden=!v;if(v){const a=windTo()*57.2958;e.innerHTML=`<svg width=\"20\" height=\"20\" viewBox=\"0 0 30 30\" style=\"transform:rotate(${a}deg)\"><path d=\"M15 2.500 25 14h-6v13h-8V14H5z\" fill=\"#ff5a3c\" stroke=\"#16324a\" stroke-width=\"3\" stroke-linejoin=\"round\"/></svg><span>Viento del ${FROM[Math.round(((WN.d+180)%360)/45)%8]} a ${kmh(v)} ${kmU()}, ${GO(windTo())}</span>`}}")
r("function label(){posUI();","function label(){posUI();windUI();")
# ---------- golpe
r("res.club=cfg.club;res.sc=sc;","res.club=cfg.club;res.sc=sc;Golf.high(res,c,faceHigh(c,bs,sp,lr));")
r("&&q<.28&&Math.abs(path)<2.2","&&q<.28&&Math.abs(res.high||0)<.45&&Math.abs(path)<2.2")
r("b=Golf.launch(res,putt());if(!G)","faceUI(c);b=Golf.launch(res,putt());if(!G)")
r("b.pole=!putt();b.D=Math.hypot(cupL.x,cupL.z)}","b.pole=!putt();b.D=Math.hypot(cupL.x,cupL.z)}\n const wv=putt()?null:windV();if(wv){const q=Golf.launch(res,0);q.gnd=b.gnd;for(let i=0;i<4000&&!q.bounces&&!Golf.over(q);i++)Golf.step(q,1/240);res.calm=q.land?[...q.land.p]:[q.p[0],q.p[2]];b.wind=wv}")
r("$('big').style.visibility=res.whiff?'hidden':'';","")
r(" hs=0;puff('bandpass',900,.16,.22);","$('imp').classList.remove('on');hs=0;puff('bandpass',900,.16,.22);") if s.count(" hs=0;puff('bandpass',900,.16,.22);")==1 else r("{hs=0;puff('bandpass',900,.16,.22);","{$('imp').classList.remove('on');hs=0;puff('bandpass',900,.16,.22);")
r("if(zone==='hole')toast(putt()?'A '+far(L):SITE[res.k]+', a '+far(L),putt()?'':why||bk);","if(zone==='hole')toast(putt()?'A '+far(L):SITE[res.k]+', a '+far(L),putt()?'':why||bk||windTxt());")
# ficha completa
r("['Velocidad',num(Math.min(1.5,res.sp)*100)+' %'],bo=","['Velocidad',num(Math.min(1.5,res.sp)*100)+' %'],hg=res.high||0,cu=res.curve||0,bo=")
r("['Subida',num(res.bs*100)+' %'],vel];","['Subida',num(res.bs*100)+' %'],vel,['Alto o bajo',Math.abs(hg)<.15?'Centro':(hg>0?'Arriba ':'Abajo ')+num(Math.abs(hg)*100)+'%'],['Efecto',Math.abs(cu)<1?'Recto':(cu>0?'Fade ':'Draw ')+num(Math.abs(cu))+'°'],['Viento',windy()?kmh(windy())+' '+kmU():'No hay']];")
# ---------- el viento se ve: bandera, nubes, hierba y rachas
r("uniforms:bU,vertexShader:`attribute vec2 off;","uniforms:bU,vertexShader:`uniform vec2 wd;attribute vec2 off;")
r("sl:{value:new T.Vector2()}};\n","sl:{value:new T.Vector2()},wd:{value:new T.Vector2()}};\n")
r("p.x+=k*.006*sin(time*1.7+off.x*5.+off.y*3.);","p.x+=k*.006*sin(time*1.7+off.x*5.+off.y*3.);p.xz+=k*wd*(.75+.45*sin(time*(2.2+60.*length(wd))+off.x*2.6+off.y*3.4));")
r("cup.add(a,r,f);cup.f=f;","f.geometry=new T.PlaneGeometry(1,1,10,1);cup.add(a,r,f);cup.f=f;")
r("const signs=[],signG","""/* bandera de tela: con viento se tiende y ondea, en calma cuelga del palo */
function flagWave(f,k,t){const p=f.geometry.attributes.position,dr=(1-k)*1.28+.04,c=Math.cos(dr),s=Math.sin(dr);for(let i=0;i<p.count;i++){const u=(i%11)/10,top=i<11?1:0,w=.75*(1-u),l=u*2.4,wv=Math.sin(u*(5+2*k)-t*(3.5+9*k))*(.10+.15*k)*u;p.setXYZ(i,l*c+(1-k)*.12*u,(top?1:-1)*w*(1-.25*(1-k)*u)+.75-l*s*.85+wv*.4,wv)}p.needsUpdate=true}
const signs=[],signG""")
r("cup.f.rotation.y=Math.sin(clock*1.7)*.45-.15;","{const v=windy()||9,k=clamp(Math.sqrt(v/26),.18,1),q=windy()?windTo():1.6;cup.f.rotation.y=Math.PI/2-q+Math.sin(clock*(1.1+k))*.13;flagWave(cup.f,k,clock)}")
r("clouds.position.x=Math.sin(clock*.01)*40;","{const v=windy(),d=v?Math.sin((WN.d-north())/57.2958)*v*.22:1;cloD+=d*dt;[clouds,clouds2].forEach((g,j)=>g.children.forEach(c=>{const x=c.x0??=c.position.x;c.position.x=((x+(j?-cloD:cloD)+472)%945+945)%945-472}))}")
r("/* partículas */","""/* rachas: cintas blancas que cruzan el aire en la dirección del viento, más y más rápidas cuanto más sopla */
 {const wv=(S.ph==='aim'||!I&&S.ph==='fly')&&!putt()&&kMap<.05&&(I?kAim>.6:kCam>.35)?windV():null,n=wv?Math.round(3+windy()*.36):0;stK=lerp(stK,n?1:0,damp(6,dt));stM.visible=stK>.02&&n>0;bU.wd.value.set(0,0);{const g=windV();if(g)bU.wd.value.set(g[1],-g[0]).multiplyScalar(.0021)}
  if(stM.visible){const L=Math.hypot(...wv),dx=wv[1]/L,dz=-wv[0]/L,c=V(0,0,0);cam.getWorldDirection(c);c.y=0;c.normalize().multiplyScalar(17).add(cam.position);stD+=(L*1.5+2.5)*dt*(I?1:ts);
   for(let i=0;i<STN;i++){const q=stS[i],B=44,w=(v,c)=>((v-c)%B+B*1.5)%B-B/2+c,px=w(q[0]*B+dx*stD*q[3],c.x),pz=w(q[2]*B+dz*stD*q[3],c.z),ed=Math.max(Math.abs(px-c.x),Math.abs(pz-c.z))/(B/2),y=Math.max(gy(px,pz)+1.2,c.y-2.2+q[1]*7.5),o=V(px,y,pz),dd=cam.position.distanceTo(o),a=i<n?stK*clamp((1-ed)*3)*clamp((dd-5)/5):0;
    const e=V(dx,0,dz),u=o.clone().sub(cam.position).cross(e).normalize(),z=e.clone().cross(u);M4.makeBasis(e.multiplyScalar(2.2+L*.42),u.multiplyScalar(Math.max(.001,a*.0045*dd)),z);M4.setPosition(o);stM.setMatrixAt(i,M4)}stM.instanceMatrix.needsUpdate=true}}
 /* partículas */""")
r("let toT=0;const toast=","""/* cinta de viento: fina en las puntas y con una onda suave */
const STN=18,stG=new T.BufferGeometry();{const p=[],ix=[],n=20;for(let i=0;i<=n;i++){const t=i/n,w=Math.pow(Math.sin(t*Math.PI),.8)*(.45+.55*t),y=Math.sin(t*5.4)*1.5;p.push(t-.5,y+w,0,t-.5,y-w,0);if(i<n)ix.push(i*2,i*2+1,i*2+2,i*2+1,i*2+3,i*2+2)}stG.setAttribute('position',new T.Float32BufferAttribute(p,3));stG.setIndex(ix)}
const stM=new T.InstancedMesh(stG,new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.62,side:T.DoubleSide,depthWrite:false,fog:false}),STN);stM.frustumCulled=false;stM.visible=false;stM.renderOrder=3;scene.add(stM);
const stS=Array.from({length:STN},(_,i)=>[(i*.618+.13)%1,(i*.387+.2)%1,(i*.271+.4)%1,.8+.45*((i*.53)%1)]);let stD=0,stK=0,cloD=0;
let toT=0;const toast=""")
r("window.lab={","window.lab={get WN(){return WN},set WN(v){WN=v;label()},windy,windTo,windV,windTxt,faceUI,blow,label,")
open('index.html','w').write(s)
