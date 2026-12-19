s=open('v37.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90])
    s=s.replace(a,b)
def cut(a,b,new):
    """sustituye desde a (incluido) hasta b (incluido)"""
    global s
    assert s.count(a)==1,(s.count(a),a[:90])
    i=s.index(a);j=s.index(b,i)+len(b);s=s[:i]+new+s[j:]

# ---------- menú ----------
rep('<b class="big">Campo</b><small>Del driver al sand</small>','<b class="big">Range</b><small>Greens, dianas y gongs</small>')
rep('<b class="big">Chip</b><small>Alrededor del green, a bandera</small>','<b class="big">Chip</b><small>Elige sitio: calle, rough o búnker</small>')

# ---------- CSS ----------
rep('body:not([data-z=hole]) #mapB,','body:not([data-z=hole]):not([data-z=range]) #mapB,')
rep('body.map #mapB{background:var(--sun)}','''body.map #mapB,body.pick #movB{background:var(--sun)}
#tm{position:fixed;inset:0;z-index:80;pointer-events:auto;display:none;place-items:center;background:rgba(10,22,32,.38);padding:16px}
#tm.on{display:grid;animation:tmIn .18s ease-out}
@keyframes tmIn{from{transform:scale(.9);opacity:0}}
#tm .dv{width:min(92vw,400px);background:#23282f;border:5px solid var(--ink);border-radius:30px;padding:16px 14px 12px;box-shadow:0 8px 0 var(--ink)}
#tm .gr{display:grid;grid-template-columns:repeat(3,1fr);background:#07090b;border-radius:16px;padding:6px 4px}
#tm .c{padding:10px 4px 8px;text-align:center;border-right:2px solid #2b323a;min-width:0}
#tm .c:nth-child(3n){border-right:0}
#tm .c:nth-child(n+4){border-top:2px solid #2b323a}
#tm .c small{display:block;color:#7fb6e8;font:800 15px Nunito,sans-serif}
#tm .c b{display:block;color:#fff;font:400 clamp(26px,9vw,38px)/1.05 "Lilita One",sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#tm .c i{display:block;color:#9aa4ad;font:700 13px Nunito,sans-serif;font-style:normal}
#tm .ft{display:flex;justify-content:space-between;align-items:center;margin:10px 6px 0;color:#c9d3db;font:800 14px Nunito,sans-serif}''')
rep('<canvas id="gl" aria-label="Campo de prácticas"></canvas>','<canvas id="gl" aria-label="Campo de prácticas"></canvas>\n<div id="tm" role="dialog" aria-label="Datos del último golpe"><div class="dv"><div class="gr" id="tmG"></div><div class="ft"><span>Toca para cerrar</span><span id="tmN"></span></div></div></div>')

# ---------- física: calle en la zona de chip ----------
rep("chip:{c:[0,40],R:9,z:(x,y)=>.42+.016*y-.009*x+.09*bump(x-2.5,y-3,15)-.07*bump(x+3,y+1.5,13),sand:[8.6,-8.4,3.1]}}",
    "chip:{c:[0,40],R:9,z:(x,y)=>.42+.016*y-.009*x+.09*bump(x-2.5,y-3,15)-.07*bump(x+3,y+1.5,13),sand:[8.6,-8.4,3.1],\n  /* calle que llega al green por delante: distancia con signo al borde (negativa dentro) */\n  fw:(X,F)=>{const r=6.2+1.1*Math.sin(F*.19+.6),a=Math.abs(X)-r,b=Math.max(4-F,F-33);return Math.hypot(Math.max(a,0),Math.max(b,0))+Math.min(Math.max(a,b),0)}}};")
rep("const q=rr(g,X,F);return q<1?'green':q<1.12?'fringe':'rough'};",
    "const q=rr(g,X,F);if(q<1)return'green';if(q<1.12)return'fringe';if(g.fw){const d=g.fw(X,F);if(d<0)return'fairway';if(d<1.6)return'semi'}return'rough'};")

# ---------- greens del range y sombreado del suelo ----------
rep("const TG=[[50,-9,7],[100,13,9],[150,-12,11],[200,9,13],[250,-6,15]];","const TG=[[50,-3,9],[90,4,11],[130,-5,13],[175,3,15],[225,-2,17]];")
rep("bk:{value:new T.Vector4(0,0,1,0)}};","bk:{value:new T.Vector4(0,0,1,0)},fw:{value:new T.Vector4(0,0,0,0)},fg:{value:1}};")
rep("uniform vec4 tg[5],gr,bk;uniform vec2 cp;","uniform vec4 tg[5],gr,bk,fw;uniform float fg;uniform vec2 cp;")
rep("float far=smoothstep(60.,380.,d);","float far=smoothstep(60.,380.,d)*fg;")
rep("c=mix(c,mix(mix(rough,rough*1.12,step(.5,n(w*.16))),SN,xm),rr);",r'''c=mix(c,mix(mix(rough,rough*1.12,step(.5,n(w*.16))),SN,xm),rr);
  if(fw.x>.5){float r=6.2+1.1*sin(w.y*.19+.6);vec2 q2=vec2(abs(w.x)-r,max(4.-w.y,w.y-33.));float fd=length(max(q2,0.))+min(max(q2.x,q2.y),0.),fe=max(fwidth(fd),.02),rg=1.-smoothstep(52.,70.,distance(w,vec2(0.,26.)));
   vec3 RO=mix(mix(rough,rough*1.12,step(.5,n(w*.16))),SN,xm),SE=mix(RO,B,.5),FW=mix(mix(vec3(.56,.87,.39),vec3(.48,.80,.32),st(w.y,2.8)),SN,xm*.9);
   vec3 cc=mix(RO,SE,1.-smoothstep(1.6-fe,1.6+fe,fd));cc=mix(cc,FW,1.-smoothstep(-fe,fe,fd));c=mix(c,cc,rg);}''')
rep(r'''  for(int i=0;i<5;i++){float q=distance(w,tg[i].xy)+(n(w*.35)-.5)*1.6;float R=tg[i].z,e=max(fwidth(q),.03);
   c=mix(c,dk,1.-smoothstep(R+1.6-e,R+1.6+e,q));
   c=mix(c,mix(G1,G2,st(w.x,3.)),1.-smoothstep(R-e,R+e,q));
   float k=abs(distance(w,tg[i].xy)-R*.45);c=mix(c,vec3(1.),.75*(1.-smoothstep(.12,.12+e+.05,k)));}''',
r'''  for(int i=0;i<5;i++){float q=distance(w,tg[i].xy)+(n(w*.35)-.5)*1.2;float R=tg[i].z,e=max(fwidth(q),.03),sd=mod(float(i),2.)>.5?-1.:1.;
   c=mix(c,dk,1.-smoothstep(R+1.6-e,R+1.6+e,q));
   c=mix(c,mix(G1,G2,st(w.x+w.y*.4,2.4)),1.-smoothstep(R-e,R+e,q));
   vec2 bo=(w-tg[i].xy-vec2(sd*R*1.1,-R*.62))/vec2(R*.34,R*.2);float bq=length(bo),be=max(fwidth(bq),.01);
   c=mix(c,vec3(.30,.60,.25),1.-smoothstep(1.16-be,1.16+be,bq));
   c=mix(c,mix(vec3(.98,.88,.62),vec3(.94,.82,.54),st(w.y+.25*sin(w.x*2.4),.42)),1.-smoothstep(1.-be,1.+be,bq));
   float k=distance(w,tg[i].xy),ke=max(fwidth(k),.004);c=mix(c,vec3(1.),1.-smoothstep(.075,.075+ke,k));c=mix(c,vec3(.10,.13,.12),1.-smoothstep(.058,.058+ke,k));}''')
rep("float t=max(abs(w.x)-1.7,abs(w.y)-2.3);","float t=max(abs(w.x)-3.4,abs(w.y+.9)-2.8);")
rep("c=mix(c,haze,smoothstep(120.,620.,d)*.92);","c=mix(c,haze,smoothstep(120.,620.,d)*.92*fg);")

# ---------- abetos alrededor ----------
a="{const N=190,tr=new T.InstancedMesh(new T.CylinderGeometry(.35,.5,3,6),toon('#8a5a3c'),N)"
cut(a,"trees.add(tr,a);xmInst(trees,a,2,3,.24)}",r'''/* Abetos: muchos y apretados, a los lados y al fondo. Tronco y tres pisos de copa, cada uno un cono */
{const N=440,tr=new T.InstancedMesh(new T.CylinderGeometry(.2,.32,2.2,5,1,true),toon('#6e4630'),N),cg=new T.ConeGeometry(1,1,7,1,true),cn=new T.InstancedMesh(cg,toon('#ffffff'),N*3),o=new T.Object3D(),cols=['#2f7d48','#28703f','#327f4a','#24673a','#3a8a50'].map(c=>new T.Color(c)),SNW=new T.Color('#eef3f8');let i=0;
 const put=(x,z,k)=>{if(i>=N)return;const ry=rnd()*6.28,sx=.85+rnd()*.3,c=cols[rnd()*5|0];o.rotation.set(0,ry,0);o.position.set(x,1.1*k,z);o.scale.set(k,k,k);o.updateMatrix();tr.setMatrixAt(i,o.matrix);
  [[2.3,3.6,2.7],[1.75,3.1,4.6],[1.1,2.6,6.4]].forEach(([r,h,y],j)=>{o.position.set(x,y*k,z);o.scale.set(r*k*sx,h*k,r*k*sx);o.updateMatrix();cn.setMatrixAt(i*3+j,o.matrix);cn.setColorAt(i*3+j,XM?c.clone().lerp(SNW,.55+.12*j):c.clone().multiplyScalar(.92+.08*j))});i++};
 for(let j=0;j<350;j++){const s=j%2?1:-1,z=-(6+rnd()*350),e=46-z*.05,x=s*(e+Math.pow(rnd(),2.2)*55);put(x,z,1.3+rnd()*1.3)}
 for(let j=0;j<90;j++)put((rnd()-.5)*380,-(350+Math.pow(rnd(),1.6)*60),1.5+rnd()*1.3);
 tr.count=i;cn.count=i*3;trees.add(tr,cn)}''')

# ---------- cubo con nivel de bolas ----------
rep("for(let i=0;i<13;i++){const a=i*2.4,q=.037*Math.sqrt(i);part(new T.SphereGeometry(.031,14,10),i%3?'#ffffff':'#dfeaf0',g,.005).position.set(Math.cos(a)*q,.21-.1*q,Math.sin(a)*q)}scene.add(g);g.name='bucket'}",
    "const pl=new T.Group();pl.name='pile';g.add(pl);for(let i=0;i<13;i++){const a=i*2.4,q=.037*Math.sqrt(i);part(new T.SphereGeometry(.031,14,10),i%3?'#ffffff':'#dfeaf0',pl,.005).position.set(Math.cos(a)*q,.21-.1*q,Math.sin(a)*q)}scene.add(g);g.name='bucket'}")

rep("const bucket=scene.getObjectByName('bucket');",r'''const bucket=scene.getObjectByName('bucket');
/* ---------- Range: estado de la tanda, aparato de datos, dianas, aros y gongs ---------- */
/* n: chuletas de la fila; l: filas; sx,sf: dónde empieza la fila; dv: la chuleta de este golpe; cap/balls: bolas del cubo */
const RG={n:0,l:0,sx:0,sf:0,dv:null,gap:.24,step:.3,cap:40,balls:40,fill:0,tw:null,last:null};
function rgPile(k){const p=bucket.getObjectByName('pile');p.position.y=-.15*(1-k);p.children.forEach((q,i)=>q.visible=k>0&&i<Math.ceil(13*k))}
function rgReset(){Object.assign(RG,{n:0,l:0,sx:0,sf:0,dv:null,tw:null,balls:RG.cap,fill:0});rgPile(1)}
/* la bola siguiente va justo detrás de la última chuleta; a las cinco, el jugador da un paso a un lado y empieza otra fila */
function rgNext(){if(RG.dv!==null){const a=P.a,hd=cfg.hand;let x,f;RG.n++;
  if(RG.n>=5){RG.n=0;RG.l++;if(RG.l>=9){RG.l=0;RG.sx=RG.sf=0;for(const m of marks)if(m&&m.c&&/^(divot|scuff)$/.test(m.c[5]))m.visible=false}else{RG.sx-=Math.cos(a)*RG.step*hd;RG.sf+=Math.sin(a)*RG.step*hd}x=RG.sx;f=RG.sf}
  else{const k=RG.gap+RG.dv;x=P.x-Math.sin(a)*k;f=P.f-Math.cos(a)*k}
  RG.dv=null;RG.tw={x0:P.x,f0:P.f,x1:x,f1:f,t:0,d:RG.n?.32:.75}}
 if(RG.balls<=0&&!RG.fill){RG.fill=1e-4;rattle()}}
function rgTick(dt){if(RG.tw){const w=RG.tw;w.t+=dt;const k=ease(clamp(w.t/w.d));P.x=lerp(w.x0,w.x1,k);P.f=lerp(w.f0,w.f1,k);pose();if(k>=1){RG.tw=null;grassCut()}}
 if(RG.fill){RG.fill+=dt/1.3;const k=Math.min(1,RG.fill);rgPile(k);if(k>=1){RG.fill=0;RG.balls=RG.cap;rgPile(1);tmDraw()}}}
function rgDone(){if(RG.tw){P.x=RG.tw.x1;P.f=RG.tw.f1;RG.tw=null;pose()}if(RG.fill){RG.fill=0;RG.balls=RG.cap}}
/* qué hay bajo la bola en el range: greens, sus búnkeres y calle */
function rgK(X,F){const L=gU.tg.value;for(let i=0;i<L.length;i++){const t=L[i];if(t.x>9000)break;const R=t.z,sd=i%2?-1:1,bx=(X-t.x-sd*R*1.1)/(R*.34),by=(F-t.y+R*.62)/(R*.2);if(bx*bx+by*by<1)return'sand';if(Math.hypot(X-t.x,F-t.y)<R)return'green'}return'fairway'}
/* el hoyo de referencia para la física es el del green más cercano a la bola */
function rgCup(){if(!b||b.mode==='cup'||b.mode==='hole')return;const c=Math.cos(P.a),q=Math.sin(P.a);let best=null,bd=1e9;for(const t of gU.tg.value){if(t.x>9000)continue;const dX=t.x-P.x,dF=t.y-P.f,f=dF*c+dX*q,e=dX*c-dF*q,d=Math.hypot(f-b.p[0],e-b.p[2]);if(d<bd){bd=d;best=[f,e]}}b.cup=best}

/* aparato de datos junto al cubo: total, carry, bola, curva y smash */
const tmC=document.createElement('canvas');tmC.width=512;tmC.height=320;const tmT=new T.CanvasTexture(tmC),tmD=new T.Group();tmD.rotation.order='YXZ';scene.add(tmD);
{const k=part(new T.BoxGeometry(.3,.215,.045),'#2a3038',tmD,.006);k.position.set(0,.1075,0);const s=new T.Mesh(new T.PlaneGeometry(.262,.166),new T.MeshBasicMaterial({map:tmT}));s.position.set(0,.122,.0235);tmD.add(s);
 const l=part(new T.BoxGeometry(.05,.012,.004),'#8fd0ff',tmD);l.position.set(.1,.022,.024);const st_=part(new T.BoxGeometry(.18,.13,.014),'#1b1f25',tmD);st_.position.set(0,.06,-.07);st_.rotation.x=-.55}
const SMI={DR:1.48,'3W':1.46,HY:1.43,'5I':1.38,'7I':1.33,'8I':1.31,'9I':1.28,PW:1.24,SW:1.12};
const SHN={DR:'Driver','3W':'M3',HY:'Híbrido','5I':'H5','7I':'H7','8I':'H8','9I':'H9',PW:'PW',SW:'SW'};
function tmVals(){const q=RG.last,u=U(),sn=n=>SHN[n]||n;if(!q)return[['Total','—',u],['Carry','—',u],['Bola','—','mph'],['Curva','—',''],['Smash','—',''],['Palo',sn(club().id),'']];
 const k=q.sm/q.id,col=k>=.985?'#7ee081':k>=.95?'#ffc93c':'#ff7a5c',cu=q.cu==null?null:D(q.cu),ca=cu==null?0:Math.abs(cu);
 return[['Total',num(D(q.tot)),u],['Carry',num(D(q.car)),u],['Bola',num(q.v),'mph'],['Curva',cu==null?'—':ca<.5?'0':num(ca,ca<10?1:0),cu==null||ca<.5?'recta':u+(cu>0?' a la dcha':' a la izda')],['Smash',q.sm.toFixed(2).replace('.',','),k>=.985?'pura':k>=.95?'buena':'floja',col],['Palo',sn(q.c),'']]}
function tmDraw(){const x=tmC.getContext('2d'),L=tmVals();x.fillStyle='#07090b';x.fillRect(0,0,512,320);x.strokeStyle='#323a44';x.lineWidth=3;x.beginPath();x.moveTo(171,16);x.lineTo(171,262);x.moveTo(341,16);x.lineTo(341,262);x.moveTo(16,139);x.lineTo(496,139);x.moveTo(16,268);x.lineTo(496,268);x.stroke();
 x.textAlign='center';L.forEach((q,i)=>{const cx=86+(i%3)*170,cy=i<3?0:128;x.fillStyle='#7fb6e8';x.font='800 28px Nunito,sans-serif';x.fillText(q[0],cx,cy+40);x.fillStyle=q[3]||'#ffffff';const v=q[1].replace('\u00a0',' ');x.font=(v.length>7?'34px':v.length>4?'46px':'60px')+' "Lilita One",Nunito,sans-serif';x.fillText(v,cx,cy+98);x.fillStyle='#9aa4ad';x.font='700 20px Nunito,sans-serif';x.fillText(q[2],cx,cy+124)});
 x.textAlign='left';x.fillStyle='#c9d3db';x.font='800 24px Nunito,sans-serif';x.fillText('Último golpe',22,302);x.textAlign='right';x.fillText('Bolas '+RG.balls+'/'+RG.cap,490,302);tmT.needsUpdate=true}
function tmFill(){$('tmG').innerHTML=tmVals().map(q=>`<div class="c"><small>${q[0]}</small><b style="${q[3]?'color:'+q[3]:''}">${q[1]}</b><i>${q[2]||'&nbsp;'}</i></div>`).join('');$('tmN').textContent='Bolas en el cubo: '+RG.balls+' de '+RG.cap}
const tmBx=[...Array(8)].map((_,i)=>V(i&1?.15:-.15,i&2?.22:0,i&4?.03:-.03));
/* ¿el dedo ha caído sobre el aparato? */
function tmAt(px,py){if(!tmD.visible)return 0;tmD.updateMatrixWorld();cam.updateMatrixWorld();let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(const p of tmBx){const q=p.clone().applyMatrix4(tmD.matrixWorld).project(cam);if(q.z>1)return 0;const X=(q.x+1)/2*W,Y=(1-q.y)/2*H;x0=Math.min(x0,X);x1=Math.max(x1,X);y0=Math.min(y0,Y);y1=Math.max(y1,Y)}const m=16;return px>x0-m&&px<x1+m&&py>y0-m&&py<y1+m}
let tmO=0;function tmOpen(){tmFill();$('tm').classList.add('on');tmO=performance.now();tock()}
/* lo que se lee en el aparato cuando la bola se para */
function rgStat(){if(!b||!res||res.whiff)return;const c=club(),tot=Math.hypot(b.p[0],b.p[2]),car=b.bounces?b.carry:tot,lp=b.land?b.land.p:[b.p[0],b.p[2]],cu=res.dir!=null&&!res.tg&&!res.shank?lp[1]-lp[0]*Math.tan(res.dir*Math.PI/180):null,id=SMI[c.id]||1.3,sm=clamp(id*res.v/(c.vmax*(res.power||1)),.6,id+.01);
 RG.last={tot,car,v:res.v*MPH,cu,sm,id,c:c.id};tmDraw();if($('tm').classList.contains('on'))tmFill()}

/* dianas, aros y gongs a los lados del range, a distintas alturas. X a la derecha, F hacia el fondo, y altura del centro, R radio (metros) */
const TGT=[{k:'gong',X:-21,F:72,y:3.4,R:2.1},{k:'diana',X:23,F:88,y:3,R:2.3},{k:'aro',X:-25,F:112,y:11,R:3.4},{k:'gong',X:26,F:128,y:7.5,R:2.7},{k:'diana',X:-29,F:152,y:9,R:3.2},{k:'gong',X:31,F:188,y:5,R:3.6},{k:'aro',X:-32,F:205,y:7,R:4.2}];
{const wd='#8a5a3c',tex=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');['#ff5a3c','#fffdf6','#3f8fe0','#fffdf6','#ff5a3c','#ffc93c'].forEach((k,i)=>{x.fillStyle=k;x.beginPath();x.arc(128,128,128-i*21,0,6.283);x.fill()});x.strokeStyle=INK;x.lineWidth=5;for(let i=0;i<6;i++){x.beginPath();x.arc(128,128,125-i*21,0,6.283);x.stroke()}return new T.CanvasTexture(c)})();
 TGT.forEach(t=>{const g=new T.Group(),R=t.R;g.position.set(t.X,0,-t.F);g.rotation.y=Math.atan2(-t.X,t.F);signG.add(g);t.g=g;t.cw=V(t.X,t.y,-t.F);t.nw=V(-t.X,0,t.F).normalize();t.hit=-99;
  if(t.k==='gong'){const Hh=t.y+R+1.1,L=Hh-.15-(t.y+R*.92);for(const s of[-1,1])part(new T.BoxGeometry(.34,Hh,.34),wd,g,.05).position.set(s*(R+.7),Hh/2,0);part(new T.BoxGeometry(2*R+2.2,.38,.44),wd,g,.05).position.set(0,Hh,0);
   const sw=new T.Group();sw.position.set(0,Hh-.15,0);g.add(sw);t.sw=sw;for(const s of[-1,1])part(new T.BoxGeometry(.09,L,.09),'#4a4038',sw).position.set(s*R*.42,-L/2,0);
   const d=new T.Group();d.position.y=t.y-(Hh-.15);sw.add(d);t.d=d;part(new T.CylinderGeometry(R,R,.16,44).rotateX(Math.PI/2),'#d9a441',d,.07);part(new T.TorusGeometry(R*.62,.07,6,40),'#b98327',d).position.z=.09;part(new T.TorusGeometry(R*.96,.1,6,44),'#a8741f',d).position.z=.06;part(new T.CylinderGeometry(R*.24,R*.32,.16,28).rotateX(Math.PI/2),'#f0c862',d).position.z=.14}
  else if(t.k==='diana'){const d=new T.Group();d.position.y=t.y;g.add(d);t.d=d;part(new T.CylinderGeometry(R*1.04,R*1.04,.22,40).rotateX(Math.PI/2),'#fffdf6',d,.07);const f=new T.Mesh(new T.CircleGeometry(R,48),new T.MeshBasicMaterial({map:tex}));f.position.z=.115;d.add(f);
   if(t.y>R+1.5)part(new T.CylinderGeometry(.2,.26,t.y,8),wd,g,.05).position.set(0,t.y/2,-.3);else for(const s of[-1,1]){const l=part(new T.BoxGeometry(.22,t.y+.3,.22),wd,g,.04);l.position.set(s*R*.55,(t.y+.3)/2-.15,-.25);l.rotation.z=s*.12}}
  else{const d=new T.Group();d.position.y=t.y;g.add(d);t.d=d;part(new T.TorusGeometry(R,.26,10,48),'#ff5a3c',d,.06);part(new T.TorusGeometry(R,.11,6,48),'#ffc93c',d).position.z=.22;part(new T.CylinderGeometry(.18,.24,t.y-R,8),'#fffdf6',g,.05).position.y=(t.y-R)/2}})}
const _c=V(0,0,0),_n=V(0,0,0),_d=V(0,0,0);
/* ¿ha cruzado la bola el plano de algún objetivo entre p0 y p1 (escena)? */
function tgtCheck(p0,p1){if(!b||!res||res.tg)return;for(const t of TGT){_c.copy(t.cw).applyMatrix4(world.matrix);_n.copy(t.nw).applyQuaternion(world.quaternion);const d0=_d.subVectors(p0,_c).dot(_n),d1=_d.subVectors(p1,_c).dot(_n);if(!(d0>0&&d1<=0))continue;
  const I=p0.clone().lerp(p1,d0/(d0-d1)),r=I.distanceTo(_c);if(t.k==='aro'?r<t.R-.25:r<t.R){tgtHit(t,I,r);return}}}
function tgtHit(t,I,r){t.hit=clock;res.tg={k:t.k,c:r<t.R*.2,d:Math.hypot(t.X-P.x,t.F-P.f)};
 if(t.k!=='aro'){const n=_n.clone(),vs=V(b.v[2],b.v[1],-b.v[0]),vn=vs.dot(n),vN=n.clone().multiplyScalar(vn),nv=vs.sub(vN).multiplyScalar(.4).addScaledVector(vN,-.3),q=I.clone().addScaledVector(n,.1);b.v=[-nv.z,nv.y,nv.x];b.p=[-q.z,q.y-BR,q.x];b.w*=.25}
 const Dd=I.distanceTo(cam.position);if(t.k==='gong'){gong(Dd,t.R);word('¡GONG!')}else if(t.k==='diana'){thock(Dd,res.tg.c);word(res.tg.c?'¡En el centro!':'¡Diana!')}else{chime(Dd);word('¡Por el aro!')}
 if(cfg.juice)burst(I.clone(),22,t.k==='gong'?['#ffc93c','#fff6c8','#ffffff']:['#ffffff','#ffc93c','#ff5a3c'],5,3,.14,V(0,0,0));try{navigator.vibrate&&navigator.vibrate([12,40,12])}catch(e){}}
function tgtTick(){if(zone!=='range')return;for(const t of TGT){const a=clock-t.hit;if(a>9)continue;const e=Math.exp(-a*.8);
 if(t.k==='gong'){t.sw.rotation.x=.3*e*Math.sin(a*4.2);t.d.rotation.z=.05*e*Math.sin(a*7.3);const s=1+.014*e*Math.sin(a*61);t.d.scale.set(s,s,1)}
 else if(t.k==='diana')t.d.rotation.x=-.14*Math.exp(-a*3)*Math.sin(a*14);else t.d.rotation.y=.5*Math.exp(-a*1.2)*Math.sin(a*6)}}''')

# ---------- turf: la chuleta pegada a la anterior ----------
rep(" const w=.085+.045*deep,l=.13+.23*deep+.10*f;at('divot',w,l,-.012-j+.15*f);",
    " const w=.085+.045*deep,z0=-.012-j+.15*f;let l=.13+.23*deep+.10*f;if(zone==='range'){RG.dv=z0;if(RG.n>0)l=Math.max(.1,RG.gap+z0)}at('divot',w,l,z0);")
rep("let lie='tee',kMap=0,","let lie='tee',kMap=0,kPk=0,")

# ---------- sonidos: gong con mucha reverb, diana, aro y bolas al cubo ----------
rep("function puff(type,f,d,v,q=.8){",r'''/* reverb larga: ruido que se apaga y se va oscureciendo */
let RV=null;function rev(){if(RV||!AC)return RV;const sr=AC.sampleRate,L=sr*4.6|0,B=AC.createBuffer(2,L,sr);for(let c=0;c<2;c++){const d=B.getChannelData(c);let y=0;for(let i=0;i<L;i++){const t=i/sr,a=.85*Math.exp(-t*.9)+.08;y+=(Math.random()*2-1-y)*a;d[i]=y*Math.exp(-t*1.05)*(1-i/L)}}RV=AC.createConvolver();RV.buffer=B;const g=AC.createGain();g.gain.value=1.2;RV.connect(g).connect(AC.destination);return RV}
function rvOsc(f0,f1,d,v,type,t0,wet){const o=AC.createOscillator(),g=AC.createGain(),w=AC.createGain();o.type=type;o.frequency.setValueAtTime(f0,t0);o.frequency.exponentialRampToValueAtTime(f1,t0+d);g.gain.setValueAtTime(0,t0);g.gain.linearRampToValueAtTime(v,t0+.003);g.gain.exponentialRampToValueAtTime(.0001,t0+d);w.gain.value=wet;o.connect(g);g.connect(AC.destination);g.connect(w).connect(rev());o.start(t0);o.stop(t0+d+.05)}
/* gong: parciales inarmónicos que baten, golpe sordo y un brillo que crece; llega con el retraso de la distancia */
function gong(D,R){if(!on())return;const n=AC.currentTime+Math.min(.45,D/343),f0=150/Math.sqrt(R),out=AC.createGain(),wet=AC.createGain();out.gain.value=.8;wet.gain.value=1.3;out.connect(AC.destination);out.connect(wet).connect(rev());
 [[1,1,6],[1.51,.7,4.6],[2.03,.55,3.9],[2.47,.5,3.2],[2.97,.4,2.8],[3.64,.32,2.3],[4.21,.3,2],[5.3,.22,1.6],[6.1,.16,1.3],[7.4,.12,1]].forEach(([r,a,dc],i)=>{for(const bt of [0,.5+i*.13]){const o=AC.createOscillator(),g=AC.createGain(),f=f0*r+bt;o.frequency.setValueAtTime(f*(i>4?.985:1),n);o.frequency.linearRampToValueAtTime(f,n+.3);g.gain.setValueAtTime(0,n);g.gain.linearRampToValueAtTime(a*.1*(bt?.6:1),n+.004+i*.002);g.gain.exponentialRampToValueAtTime(.0001,n+dc);o.connect(g).connect(out);o.start(n);o.stop(n+dc+.05)}});
 const s=AC.createBufferSource(),b2=AC.createBiquadFilter(),g=AC.createGain();s.buffer=nz;b2.type='lowpass';b2.frequency.value=1300;g.gain.setValueAtTime(.4,n);g.gain.exponentialRampToValueAtTime(.0001,n+.14);s.connect(b2).connect(g).connect(out);s.start(n,Math.random()*.4,.16);
 const o=AC.createOscillator(),q=AC.createGain();o.frequency.value=f0*9.3;q.gain.setValueAtTime(0,n);q.gain.linearRampToValueAtTime(.014,n+.6);q.gain.exponentialRampToValueAtTime(.0001,n+3.4);o.connect(q).connect(out);o.start(n);o.stop(n+3.5)}
function thock(D,c){if(!on())return;const n=AC.currentTime+Math.min(.45,D/343);rvOsc(260,150,.16,.32,'triangle',n,.7);rvOsc(900,500,.05,.12,'square',n,.4);if(c)[1047,1319,1568].forEach((f,i)=>rvOsc(f,f,.9,.07,'sine',n+.1+i*.09,.9))}
function chime(D){if(!on())return;const n=AC.currentTime+Math.min(.45,D/343);[[1568,1.8,.1],[2349,1.4,.07],[3136,1.1,.05],[1175,2,.06]].forEach(([f,d,v],i)=>rvOsc(f,f*1.002,d,v,'sine',n+i*.04,1.1))}
/* bolas nuevas cayendo en el cubo */
function rattle(){if(!on())return;const n=AC.currentTime;for(let i=0;i<36;i++){const t=n+Math.pow(i/36,1.25)*1.25+Math.random()*.03,s=AC.createBufferSource(),b2=AC.createBiquadFilter(),g=AC.createGain();s.buffer=nz;b2.type='bandpass';b2.frequency.value=1800+Math.random()*2800;b2.Q.value=5;const v=(.06+Math.random()*.1)*(1-.45*i/36);g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0001,t+.035+Math.random()*.03);s.connect(b2).connect(g).connect(AC.destination);s.start(t,Math.random()*.5,.08);
  if(i%5===0){const o=AC.createOscillator(),q=AC.createGain();o.frequency.setValueAtTime(240+Math.random()*80,t);o.frequency.exponentialRampToValueAtTime(130,t+.07);q.gain.setValueAtTime(.07,t);q.gain.exponentialRampToValueAtTime(.0001,t+.09);o.connect(q).connect(AC.destination);o.start(t);o.stop(t+.1)}}}
function puff(type,f,d,v,q=.8){''')

# ---------- golpe: cuenta bolas y termina el paso ----------
rep(" const c=club(),sc=sh();res=sc?Golf.short(c,bs,lr,path,strike,cfg.hand,cfg.assist)"," if(zone==='range')rgDone();$('tm').classList.remove('on');\n const c=club(),sc=sh();res=sc?Golf.short(c,bs,lr,path,strike,cfg.hand,cfg.assist)")
rep(" drawLast(path,strike);cfg.shots++;"," drawLast(path,strike);cfg.shots++;if(zone==='range'&&!res.whiff){RG.balls=Math.max(0,RG.balls-1);rgPile(RG.balls/RG.cap)}")
rep("if(!G){const c=Math.cos(P.a),q=Math.sin(P.a);b.gnd=(f,e)=>{const X=e*c+f*q,F=f*c-e*q;return{h:0,hf:0,hr:0,k:gU.tg.value.some(t=>Math.hypot(X-t.x,F-t.y)<t.z)?'green':'fairway'}}}",
    "if(!G){const c=Math.cos(P.a),q=Math.sin(P.a),px=P.x,pf=P.f;b.gnd=(f,e)=>({h:0,hf:0,hr:0,k:rgK(px+e*c+f*q,pf+f*c-e*q)});rgCup()}")

# ---------- veredicto del range ----------
rep("if(res.told)return;if(zone==='range'){res.told=1;if(!res.keep)res.msg+=spinSays();return}",
    "if(res.told)return;if(zone==='range'){res.told=1;if(!res.keep)res.msg+=spinSays();rgStat();if(b.mode==='hole'){word('¡Dentro!');toast('¡Embocada!','En el green de '+num(D(Math.hypot(b.p[0],b.p[2])))+' '+U())}return}")
rep(" if(zone==='range'){const o=D(b.p[2]),t=why||bk||",
    " if(zone==='range'&&res.tg){toast(res.tg.k==='gong'?'¡Gong!':res.tg.k==='aro'?'¡Por el aro!':res.tg.c?'¡Diana en el centro!':'¡Diana!','A '+far(res.tg.d));return}\n if(zone==='range'){const o=D(b.p[2]),t=why||bk||")
rep(" if(won){b=null;moveBall();toAim()}else{b=null;S.ph='addr';kAim=0;tick()}}",
    " if(won&&G){b=null;moveBall();toAim()}else{b=null;S.ph='addr';kAim=0;if(zone==='range')rgNext();tick()}}")

# ---------- chip: elegir sitio tocando ----------
rep("lie=zone==='putt'?'green':bk?'sand':q()<.5?'semi':'rough';",
    "lie=zone==='putt'?'green':bk?'sand':zone==='chip'?LIEOF(Golf.surf(G,k.x,k.f)):q()<.5?'semi':'rough';")
rep("function moveBall(){",r'''const LIEOF=s=>/^(fringe|fairway|semi|sand)$/.test(s)?s:'rough';
/* chip: toca en la vista desde arriba dónde quieres jugar */
function pickOn(){if(!idle())finish();$('card').classList.remove('on');S.map=0;body.remove('map');S.pick=1;body.add('pick');kCam=kCam0=0;toAim()}
function pickOff(){S.pick=0;body.remove('pick')}
function pickAt(e){ray.setFromCamera(new T.Vector2(e.clientX/W*2-1,1-e.clientY/H*2),cam);const o=ray.ray;if(o.direction.y>-.01)return;
 const q=o.at(-o.origin.y/o.direction.y,V(0,0,0)).applyMatrix4(world.matrix.clone().invert()),X=q.x,F=-q.z,k=Golf.surf(G,X,F),dc=Math.hypot(X-G.c[0],F-G.c[1]);
 if(k==='green'){toast('En el green no','Elige un sitio fuera para hacer approach');return}
 if(F<1||dc>46||!(dc<25||Math.abs(X)<13)){toast('Ahí no','Elige un sitio más cerca del green');return}
 const c=P.c;lie=LIEOF(k);nest=sit(lie,X*7.3,F*5.1,0);P={x:X,f:F,a:Math.atan2(c[0]-X,c[1]-F),c};pickOff();ghost.visible=false;lastM.visible=false;tbKey='';tock();setClub(cfg.club);toAim()}
function moveBall(){''')
rep("bU.len.value=ho?{green:.28,fringe:.7,tee:.6,fairway:.75,semi:1.35,rough:1.5+1.6*nest,sand:0,path:0,stone:0}[lie]:putt()?.28:zone==='chip'?{semi:1.25,rough:1.5+1.6*nest,sand:0}[lie]:1;",
    "bU.len.value=ho?{green:.28,fringe:.7,tee:.6,fairway:.75,semi:1.35,rough:1.5+1.6*nest,sand:0,path:0,stone:0}[lie]:putt()?.28:zone==='chip'?{fringe:.7,fairway:.75,semi:1.25,rough:1.5+1.6*nest,sand:0}[lie]:1;")
rep("$('aimT').textContent=S.map?","$('aimT').textContent=S.pick?'Toca dónde quieres jugar: calle, rough o búnker. Otra vez el botón: sitio al azar':S.map?")
rep("function toAddr(){S.map=0;body.remove('map');","function toAddr(){S.map=0;body.remove('map');pickOff();")
rep("$('movB').onclick=()=>{audio();mover()};","$('movB').onclick=()=>{audio();if(zone==='chip'&&!S.pick)pickOn();else{pickOff();mover()}};$('tm').onpointerdown=$('tm').onclick=e=>{e.stopPropagation();e.preventDefault();if(performance.now()-tmO>450)$('tm').classList.remove('on')};")
rep(" if(S.ph==='aim'){if(S.drag===null){"," if(zone==='range'&&!S.map&&(S.ph==='addr'||S.ph==='aim')&&tmAt(e.clientX,e.clientY)){tmOpen();return}\n if(S.ph==='aim'){if(S.pick){pickAt(e);return}if(S.drag===null){")

# ---------- zonas ----------
rep("signG.visible=bucket.visible=z==='range';","signG.visible=bucket.visible=tmD.visible=z==='range';if(z==='range'){rgReset();tmDraw()}gU.fw.value.x=z==='chip'?1:0;pickOff();$('tm').classList.remove('on');")
rep("function apply(){rig.scale.x=cfg.hand;bucket.position.set(.62*cfg.hand,0,.42);","function apply(){rig.scale.x=cfg.hand;bucket.position.set(.62*cfg.hand,0,.42);tmD.position.set(.68*cfg.hand,0,.03);tmD.rotation.set(-.95,-cfg.hand*Math.PI/2,0);")

# ---------- vista cenital en el range y vista de elegir sitio en chip ----------
rep("mp=S.map&&zone==='hole',","mp=S.map&&(zone==='hole'||zone==='range'),")
rep("i<n?pO.scale.set(mp?pinD()*.004+.5:","i<n?pO.scale.set(mp?(zone==='range'?D:pinD())*.004+.5:")
rep("aimR.scale.setScalar(sty!=='range'?.1+D*.006:mp?3+pinD()*.02:4.5)","aimR.scale.setScalar(sty!=='range'?.1+D*.006:mp?3+(zone==='range'?D:pinD())*.02:4.5)")
rep("const e=ease(kMap),c=V(cupL.x/2,0,cupL.z/2),dr=V(cupL.x,0,cupL.z).normalize(),pt=W<H,D=pinD()+26,",
    "const rg=zone==='range',e=ease(kMap),c=rg?V(0,0,-118):V(cupL.x/2,0,cupL.z/2),dr=rg?V(0,0,-1):V(cupL.x,0,cupL.z).normalize(),pt=W<H,D=rg?262:pinD()+26,")
rep("if(S.map&&kMap>.5){ball.scale.setScalar(pinD()*.011+1.2);ball.position.y+=2}",
    "if(S.map&&kMap>.5){ball.scale.setScalar((zone==='range'?150:pinD())*.011+1.2);ball.position.y+=2}if(kPk>.5){ball.scale.setScalar(.75);ball.position.y+=.5}")
rep("hB.fg.value=1-kMap;","hB.fg.value=gU.fg.value=1-kMap;")
rep("if(zone==='hole'){scene.fog.near=180+kMap*3000;scene.fog.far=800+kMap*6000}","if(zone==='hole'){scene.fog.near=180+kMap*3000;scene.fog.far=800+kMap*6000}else if(zone==='range'){scene.fog.near=120+kMap*3000;scene.fog.far=620+kMap*6000}")
rep("const m=S.map&&S.ph==='aim'?1:0;kMap+=clamp(m-kMap,-dt/.55,dt/.55)}","const m=S.map&&S.ph==='aim'?1:0;kMap+=clamp(m-kMap,-dt/.55,dt/.55);kPk+=clamp((S.pick&&S.ph==='aim'?1:0)-kPk,-dt/.5,dt/.5)}")
rep("else if(S.ph==='fly')kMap=0,","else if(S.ph==='fly')kMap=kPk=0,")
rep(" $('tgS').style.display='none';",r''' if(kPk>0&&I){ /* chip: desde arriba, para tocar dónde jugar */
  const e=ease(kPk),c=V(0,0,-24).applyMatrix4(world.matrix),dr=V(0,0,-1).applyQuaternion(world.quaternion),pt=W<H,D=58,h=D/(2*Math.tan(cam.fov/114.59)*(pt?.58:cam.aspect*.74)),u=pt?dr:V(dr.z,0,-dr.x);
  M4.lookAt(V(c.x,h,c.z),c,u);fQ.setFromRotationMatrix(M4);cam.position.lerp(V(c.x,h,c.z),e);cam.quaternion.slerp(fQ,e)}
 $('tgS').style.display='none';''')
rep("aimL.visible=aimR.visible=S.ph==='aim';","aimL.visible=aimR.visible=S.ph==='aim'&&!S.pick;")
rep("flow.visible=!!G&&S.ph==='aim'","flow.visible=!!G&&S.ph==='aim'&&!S.pick")
rep("if(S.ph==='aim'&&P.c&&zone!=='putt'&&sty!=='putt')","if(S.ph==='aim'&&!S.pick&&P.c&&zone!=='putt'&&sty!=='putt')")

# ---------- bucle ----------
rep("clock+=dt;bU.time.value=clock;","clock+=dt;bU.time.value=clock;if(zone==='range'){rgTick(dt);tgtTick()}")
rep("if(b&&!I&&!Golf.over(b)){acc+=Math.min(.1,gt);while(acc>=1/240&&!Golf.over(b)){acc-=1/240;Golf.step(b,1/240);recStep();events()}",
    "if(b&&!I&&!Golf.over(b)){const p0=zone==='range'&&b.mode==='air'?V(b.p[2],b.p[1]+BR,-b.p[0]):null;if(zone==='range')rgCup();acc+=Math.min(.1,gt);while(acc>=1/240&&!Golf.over(b)){acc-=1/240;Golf.step(b,1/240);recStep();events()}if(p0)tgtCheck(p0,V(b.p[2],b.p[1]+BR,-b.p[0]));")

rep("function setClub(i){const l=ZC[zone];if(!l.includes(i))return;","function setClub(i){const l=ZC[zone];if(!l.includes(i))return;if(zone==='range'&&!RG.last)setTimeout(tmDraw);")
# ---------- huecos de hierba: más marcas para las filas de chuletas ----------
rep("const MKN=44,","const MKN=64,")
rep("window.lab={api,","window.lab={get RG(){return RG},TGT,tgtHit,tmVals,tmOpen,tmAt,pickOn,pickAt,get tmD(){return tmD},api,")
open('index.html','w',encoding='utf-8').write(s)
print('ok')
