s=open('p18.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
# ---------- hoyo de verdad: agujero en el suelo y vaso por dentro
r("const gU={haze:{value:HAZE},","const cpU={value:new T.Vector2(1e5,1e5)}; /* sitio del hoyo: ahí el suelo se recorta */\nconst gU={cp:cpU,haze:{value:HAZE},")
r("uniform vec4 tg[5],gr,bk;\n","uniform vec4 tg[5],gr,bk;uniform vec2 cp;\n")
r("""discard;'}
  vec3 A=""","""discard;'}
  if(distance(w,cp)<.075)discard;
  vec3 A=""")
r("uniform sampler2D tA,tB;uniform vec4 o;uniform vec3 haze;uniform float fg,ih,sm,ex;","uniform sampler2D tA,tB;uniform vec4 o;uniform vec3 haze;uniform vec2 cp;uniform float fg,ih,sm,ex;")
r(" void main(){vec2 uv=(w-o.xy)/o.zw;vec4 a="," void main(){if(distance(w,cp)<.075)discard;vec2 uv=(w-o.xy)/o.zw;vec4 a=")
import re
m=re.findall(r"const hU=\{|hU=\{",s);assert len(m)==1,m;s=s.replace("hU={","hU={cp:cpU,",1)
r("{const a=flat(new T.CircleGeometry(.075,24),INK,1);a.position.y=.012;","""{const a=new T.Group();{const c=document.createElement('canvas');c.width=256;c.height=64;const x=c.getContext('2d');
 /* vaso: labio de tierra arriba y forro blanco que se oscurece hacia el fondo, con un lado a la sombra */
 for(let i=0;i<256;i++){const q=.5+.5*Math.sin(i/256*6.283+.6),g=x.createLinearGradient(0,0,0,64),m=(a,b,k)=>a.map((v,j)=>Math.round(v+(b[j]-v)*k)),R=v=>'rgb('+v+')',l=.62+.38*q;g.addColorStop(0,R(m([40,70,34],[74,112,48],q)));g.addColorStop(.13,R(m([64,44,28],[112,78,48],q)));g.addColorStop(.20,R(m([64,44,28],[112,78,48],q)));g.addColorStop(.21,R([238*l,244*l,246*l].map(Math.round)));g.addColorStop(.55,R([176*l,194*l,206*l].map(Math.round)));g.addColorStop(1,R([84*l,106*l,126*l].map(Math.round)));x.fillStyle=g;x.fillRect(i,0,1.5,64)}
 const w=new T.Mesh(new T.CylinderGeometry(.0755,.0755,Golf.CD+.012,36,1,true),new T.MeshBasicMaterial({map:new T.CanvasTexture(c),side:T.BackSide,fog:false}));w.position.y=.012-(Golf.CD+.012)/2;const f=flat(new T.CircleGeometry(.0755,30),'#4b6277',1);f.material.transparent=false;f.material.depthWrite=true;f.position.y=-Golf.CD;a.add(w,f)}""")
r("cup.rotation.y=-P.a}","cup.rotation.y=-P.a;cpU.value.set(P.c[0],P.c[1])}else cpU.value.set(1e5,1e5);grassCut();")
# ---------- hierba arrancada: las briznas faltan donde hay chuleta, huella u hoyo
r("wd:{value:new T.Vector2()}};\n","wd:{value:new T.Vector2()},dv:{value:Array.from({length:6},()=>new T.Vector4(0,0,0,0))}};\n")
r("vertexShader:`uniform vec2 wd;attribute vec2 off;","vertexShader:`uniform vec2 wd;uniform vec4 dv[6];attribute vec2 off;")
r("float k=p.y*18.;p.xz+=off;","for(int i=0;i<6;i++){vec2 e=(off-dv[i].xy)/max(dv[i].zw,1e-4);p.y*=smoothstep(.82,1.15,length(e)+step(dv[i].z,0.)*9.);}float k=p.y*18.;p.xz+=off;")
# ---------- marcas en el suelo y terrones
r("/* Estrella del impacto y onda de aterrizaje */","""/* ---------- Marcas en el suelo ----------
   Cada marca es un parche que se adapta al relieve y se queda en el campo hasta que cambias de hoyo */
const mkT=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.anisotropy=4;return new T.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-6})};
const mr=(()=>{let q=7;return()=>(q=(q*16807)%2147483647)/2147483647})();
const rag=(x,cx,cy,a,b,n,j,c)=>{x.fillStyle=c;x.beginPath();for(let i=0;i<n;i++){const t=i/n*6.283,k=1+(i%2?j:-j)*(.5+mr()*.7);x.lineTo(cx+Math.cos(t)*a*k,cy+Math.sin(t)*b*k)}x.closePath();x.fill()};
const MKM={
 /* chuleta: entra limpia abajo y sale rasgada arriba (arriba = hacia el objetivo) */
 divot:mkT(128,256,(x,w,h)=>{const N=44,J=Array.from({length:N},()=>mr()),P=(k,c,tear)=>{x.fillStyle=c;x.beginPath();for(let i=0;i<=N;i++){const t=i/N*6.283,f=-Math.cos(t),sd=Math.sin(t),j=J[i%N],e=Math.pow(Math.abs(sd),.62)*Math.sign(sd),top=f<-.55?(i%2?tear:-tear*.4)*j:0;const X=w/2+e*w*.36*k*(1-.16*Math.max(0,f))*(1+.07*(j-.5)),Y=h*.51+Math.sign(f)*Math.pow(Math.abs(f),.75)*h*.42*k-top;i?x.lineTo(X,Y):x.moveTo(X,Y)}x.closePath();x.fill()};
  P(1.10,'#347a2d',22);P(1.0,'#3d2616',16);P(.87,'#70492d',13);x.globalCompositeOperation='source-atop';const g=x.createLinearGradient(0,h*.93,0,h*.45);g.addColorStop(0,'#2e1b0fcc');g.addColorStop(1,'#2e1b0f00');x.fillStyle=g;x.fillRect(w*.2,0,w*.6,h);
  for(let i=0;i<15;i++){x.strokeStyle=i%3?'#8e6241':'#54351f';x.lineWidth=3+mr()*3;x.lineCap='round';const X=w*(.27+mr()*.46),y=h*(.14+mr()*.46);x.beginPath();x.moveTo(X,y);x.lineTo(X+(mr()-.5)*6,y+18+mr()*40);x.stroke()}for(let i=0;i<9;i++){x.fillStyle='#b5875c';x.beginPath();x.arc(w*(.28+mr()*.44),h*(.16+mr()*.6),2+mr()*3.5,0,7);x.fill()}x.globalCompositeOperation='source-over';
  for(let i=0;i<9;i++){const l=i%2?1:-1,y=h*(.12+mr()*.72),X=w/2+l*w*.37;x.fillStyle=i%3?'#8ddb5e':'#4b9a3a';x.beginPath();x.moveTo(X+l*5,y-7);x.lineTo(X+l*5,y+9);x.lineTo(X-l*(9+mr()*9),y-6-mr()*8);x.fill()}}),
 scuff:mkT(128,256,(x,w,h)=>{for(let i=0;i<54;i++){const X=w*(.16+mr()*.68),y=h*(.08+mr()*.66),l=24+mr()*54;x.strokeStyle=['#2f6d2acc','#c5ea86cc','#7a5a36bb','#3f8a35cc'][i%4];x.lineWidth=3+mr()*4;x.lineCap='round';x.beginPath();x.moveTo(X,y+l);x.lineTo(X+(mr()-.5)*10,y);x.stroke()}}),
 blast:mkT(128,256,(x,w,h)=>{rag(x,w/2,h/2,w*.44,h*.47,26,.05,'#fff6d8');rag(x,w/2,h*.53,w*.36,h*.40,24,.05,'#c9a864');rag(x,w/2,h*.56,w*.27,h*.31,20,.05,'#dcc083');for(let i=0;i<22;i++){x.fillStyle=i%2?'#fff6d8':'#c9a864';x.beginPath();x.arc(w*(.1+mr()*.8),h*(.03+mr()*.3),2+mr()*4,0,7);x.fill()}}),
 /* pique: la bola entra inclinada, hunde por detrás y levanta un labio por delante */
 pitch:mkT(128,128,(x,w,h)=>{rag(x,w/2,h/2,w*.45,h*.45,30,.07,'#3f8f3566');rag(x,w/2,h*.40,w*.36,h*.33,22,.08,'#d3f7a4');rag(x,w/2,h*.52,w*.31,h*.31,20,.06,'#2f6d2a');rag(x,w/2,h*.56,w*.235,h*.23,18,.06,'#5d4126');rag(x,w/2,h*.60,w*.15,h*.14,14,.06,'#7d5836')}),
 dent:mkT(128,128,(x,w,h)=>{rag(x,w/2,h/2,w*.40,h*.40,26,.12,'#2f6d2a70');rag(x,w/2,h*.53,w*.25,h*.25,18,.1,'#2a5f2699');for(let i=0;i<22;i++){const a=i/22*6.283+mr()*.2,q=w*(.24+mr()*.06),z=w*(.36+mr()*.10);x.strokeStyle=i%3?'#bfe98699':'#2f6d2a99';x.lineWidth=4;x.beginPath();x.moveTo(w/2+Math.cos(a)*q,h/2+Math.sin(a)*q);x.lineTo(w/2+Math.cos(a)*z,h/2+Math.sin(a)*z);x.stroke()}}),
 crater:mkT(128,128,(x,w,h)=>{rag(x,w/2,h/2,w*.46,h*.46,30,.05,'#fff6d8');rag(x,w/2,h*.52,w*.35,h*.35,24,.04,'#cdab66');rag(x,w/2,h*.55,w*.24,h*.24,20,.04,'#b8924f')}),
 furrow:mkT(64,64,(x,w,h)=>{x.fillStyle='#fff6d8';x.fillRect(w*.10,0,w*.8,h);x.fillStyle='#cdab66';x.fillRect(w*.26,0,w*.48,h)})};
const MKN=44,mkG=new T.Group();world.add(mkG);const marks=[];let mkI=0;
/* x, z: sitio visto desde la bola; a: rumbo, 0 hacia el objetivo y + a la derecha; w, l: ancho y largo en metros */
function mark(k,x,z,a,w,l){let m=marks[mkI];const nx=4,nz=6;if(!m){const g=new T.PlaneGeometry(1,1,nx,nz);m=marks[mkI]=new T.Mesh(g,MKM[k]);m.renderOrder=1;mkG.add(m)}mkI=(mkI+1)%MKN;
 m.material=MKM[k];m.visible=true;const p=m.geometry.attributes.position,c=Math.cos(a),s=Math.sin(a),i=world.matrix.clone().invert(),o=V(0,0,0);let n=0;for(let j=0;j<=nz;j++)for(let q=0;q<=nx;q++){const u=(q/nx-.5)*w,v=(.5-j/nz)*l,X=x+u*c+v*s,Z=z+u*s-v*c;o.set(X,gm(X,Z)+.012,Z).applyMatrix4(i);p.setXYZ(n++,o.x,o.y,o.z)}p.needsUpdate=true;m.geometry.computeBoundingSphere();
 o.set(x,0,z).applyMatrix4(i);m.c=[o.x,o.z,w*.5,l*.5,a-P.a,k];grassCut()}
/* huecos en la hierba de alrededor de la bola: el hoyo y las últimas marcas */
function grassCut(){const D=bU.dv.value;let n=0;for(const v of D)v.set(0,0,0,0);const o=V(0,0,0);if(P.c&&Math.hypot(cupL.x,cupL.z)<3)D[n++].set(cupL.x,cupL.z,.13,.13);
 for(let i=1;i<=MKN&&n<6;i++){const m=marks[(mkI-i+MKN)%MKN];if(!m||!m.visible||m.c[5]==='furrow'||m.c[5]==='dent')continue;o.set(m.c[0],0,m.c[1]).applyMatrix4(world.matrix);if(Math.hypot(o.x,o.z)>3)continue;const k=m.c[5]==='scuff'?.5:.82;D[n++].set(o.x,o.z,m.c[2]*k,m.c[3]*k)}}
/* Terrones: un pedazo de césped con su tierra, que vuela, bota una vez y se queda donde cae */
const CLN=12,clG=(()=>{const p=[],c=[],n=9,t=[],gr=new T.Color('#62b843'),gd=new T.Color('#3f8a35'),b1=new T.Color('#6b452a'),b2=new T.Color('#4a2e1b'),f=(a,b,d,k)=>{p.push(...a,...b,...d);for(let i=0;i<3;i++)c.push(k.r,k.g,k.b)};for(let i=0;i<n;i++){const a=i/n*6.283,q=.8+.35*mr();t.push([Math.cos(a)*q*.62,Math.sin(a)*q])}
 for(let i=0;i<n;i++){const a=t[i],b=t[(i+1)%n],A=[a[0],.16,a[1]],B=[b[0],.16,b[1]],C=[a[0]*.72,-.24,a[1]*.72],D=[b[0]*.72,-.24,b[1]*.72];f([0,.24,0],B,A,i%2?gr:gd);f(A,B,C,i%2?b1:b2);f(B,D,C,i%2?b1:b2);f(C,D,[0,-.30,0],b2);const m=[(a[0]+b[0])*.56,.46,(a[1]+b[1])*.56];f(A,m,B,gr)}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('color',new T.Float32BufferAttribute(c,3));g.computeVertexNormals();return g})(),clM=new T.InstancedMesh(clG,new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide}),CLN),cl=Array.from({length:CLN},()=>({on:0,s:0,p:new T.Vector3(),v:new T.Vector3(),q:new T.Quaternion(),a:new T.Vector3(1,0,0),w:0}));clM.frustumCulled=false;world.add(clM);let clI=0;const clQ=new T.Quaternion(),clY=new T.Vector3(0,1,0);
const clPut=(i)=>{const q=cl[i];M4.compose(q.p,q.q,V(q.s,q.s,q.s));clM.setMatrixAt(i,M4);clM.instanceMatrix.needsUpdate=true};
function clod(x,z,a,sp,upv,s){const i=clI,q=cl[i];clI=(clI+1)%CLN;q.on=1;q.s=s;q.n=0;q.p.set(x,gy(x,z)+.03,z).applyMatrix4(world.matrix.clone().invert());q.v.set(Math.sin(a)*sp,upv,-Math.cos(a)*sp).applyAxisAngle(clY,-P.a);q.a.set(Math.random()-.5,Math.random()*.5,Math.random()-.5).normalize();q.w=7+Math.random()*9;q.q.setFromAxisAngle(clY,Math.random()*6);clPut(i)}
function clods(dt){for(let i=0;i<CLN;i++){const q=cl[i];if(!q.on)continue;q.v.y-=9*dt;q.p.addScaledVector(q.v,dt);clQ.setFromAxisAngle(q.a,q.w*dt);q.q.premultiply(clQ);const y=(G?Golf.H(G,q.p.x,-q.p.z):0)+q.s*.22;if(q.p.y<=y&&q.v.y<0){q.p.y=y;if(q.n++<1&&q.v.y<-.8){q.v.y*=-.22;q.v.x*=.35;q.v.z*=.35;q.w*=.4}else{q.on=0;q.q.setFromAxisAngle(clY,Math.random()*6.28);if(Math.random()<.3)q.q.multiply(clQ.setFromAxisAngle(V(1,0,0),2.7))}}clPut(i)}}
function clearMarks(){for(const m of marks)m.visible=false;cl.forEach((q,i)=>{q.on=0;q.s=0;clPut(i)})}
/* lo que arranca el palo. Los hierros pegan primero a la bola y sacan la chuleta por delante, en la dirección del barrido; si llega pesada, empieza detrás */
function turf(c,p,path,L){if(c.kind==='putt'||res.thin>.3||L==='path'||L==='stone'||L==='green'||(c.tee&&onTee())||p<.1)return;const a=(path*1.6/57.3)*cfg.hand,f=res.fat||0,J=cfg.juice?1:0,at=(k,w,l,z0)=>mark(k,Math.sin(a)*(l/2-z0),-Math.cos(a)*(l/2-z0),a,w,l),j=zone==='range'?(Math.random()-.5)*.05:0;
 if(L==='sand'){at('blast',.17+.05*p,.34+.32*p,.12+.1*f);return}
 const grass=L!=='rough',deep=c.kind==='wood'?0:clamp((p-.22)*1.25+.45*f-(res.high||0)*.12);
 if(c.kind==='wood'||deep<.12||!grass){at('scuff',c.kind==='wood'?.15:.12,.20+.22*p,.02+.12*f);if(!grass&&c.kind!=='wood'&&p>.4&&J)for(let i=0;i<2;i++)clod(0,-.05,a+(Math.random()-.5)*.7,1.4+2*p*Math.random(),1.5+p,.018+.014*Math.random());return}
 const w=.085+.045*deep,l=.13+.23*deep+.10*f;at('divot',w,l,-.012-j+.15*f);puff('lowpass',380,.13,.10+.16*deep);tone(95,48,.09,.10+.10*deep);
 if(!J)return;clod(0,-.07,a+(Math.random()-.5)*.16,1.9+2.7*p+Math.random()*.5,1.7+1.2*p,.036+.034*deep);for(let i=0;i<1+2*deep;i++)clod((Math.random()-.5)*.05,-.07,a+(Math.random()-.5)*.8,1.2+2.6*p*Math.random(),1.2+1.6*Math.random(),.014+.016*Math.random())}
/* lo que hace la bola al caer */
function dentAt(e){const a=b.v[0]>.4?Math.atan2(b.v[2],b.v[0]):0,x=b.p[2],z=-b.p[0],v=e.vn,k=e.k;if(k==='sand'){if(v>1.2){const w=.17+.011*v;mark('crater',x,z,a,w,w*1.15)}}
 else if(k==='green'||k==='fringe'){if(v>3){const w=.085+.0062*v;mark('pitch',x,z,a,w,w*1.25)}}
 else if(k==='rough'||k==='semi'||k==='fairway'||k==='tee'){if(v>(k==='rough'?3:5)){const w=(k==='rough'?.20:.13)+.005*v;mark('dent',x,z,a,w,w*1.2)}}}
/* Estrella del impacto y onda de aterrizaje */""")
r("function setZone(z){zone=z;","function setZone(z){clearMarks();zone=z;")
r(" if(J&&!putt()){const o=V(0,.04,0)"," turf(c,p,path,lieOn()?lie:'fairway');\n if(J&&!putt()){const o=V(0,.04,0)")
r(" if(e.type==='bounce'){"," if(e.type==='bounce'){dentAt(e);")
# altura de la malla que se ve: en búnkeres y lomas se separa unos centímetros del relieve exacto
r("const land=new T.Mesh(q,","f.mesh={xs,fs,p,nx};const land=new T.Mesh(q,")
r("const gs=(x,z)=>{","""const meshH=(X,F)=>{const m=G&&G.f&&G.f.mesh;if(!m)return-1e9;const{xs,fs,p,nx}=m,fi=(a,v)=>{let l=0,h=a.length-1;while(h-l>1){const c=(l+h)>>1;a[c]<=v?l=c:h=c}return l},i=fi(xs,X),j=fi(fs,F),u=(X-xs[i])/(xs[i+1]-xs[i]),v=(F-fs[j])/(fs[j+1]-fs[j]),y=k=>p[k*3+1],a=j*nx+i,b=a+nx;return u+v<1?y(a)+(y(a+1)-y(a))*u+(y(b)-y(a))*v:y(b+1)+(y(b)-y(b+1))*(1-u)+(y(a+1)-y(b+1))*(1-v)};
const gm=(x,z)=>{const h=gy(x,z);if(!G||!G.f)return h;const c=Math.cos(P.a),s=Math.sin(P.a),m=meshH(P.x+x*c-z*s,P.f-x*s-z*c)-H0;return Math.abs(m-h)<.6?m:h};
const gs=(x,z)=>{""")
r("guide.children.forEach(m=>m.position.y=gy(m.position.x,m.position.z)+.03);","guide.children.forEach(m=>m.position.y=Math.max(gy(m.position.x,m.position.z),gm(m.position.x,m.position.z))+.03);")
r("w=.009+(z<0?.004:0),y=gy(x,z)+.034","w=.009+(z<0?.004:0),y=Math.max(gy(x,z),gm(x,z))+.034")
# ---------- sonido y secuencia del hoyo
r("else if(e.type==='hole'){sunk=.001;tone(420,300,.06,.2);tone(300,230,.07,.14,'sine',.07);[784,988,1318].forEach((f,i)=>tone(f,f,.3,.07,'sine',.12+i*.08));","else if(e.type==='cup'){const k=clamp(e.vn/2.2);if(e.part==='floor'){tone(330,215,.07,.07+.17*k,'triangle');tone(165,120,.06,.05+.10*k)}else if(e.part==='wall'){tone(620,470,.045,.05+.15*k,'triangle')}else if(e.part==='rim')tone(980,700,.03,.03+.10*k,'triangle');else if(e.part==='pole'){tone(1900,1500,.10,.04+.10*k);}}\n else if(e.type==='hop')tone(760,560,.04,.07,'triangle');\n else if(e.type==='hole'){sunk=.001;[784,988,1318].forEach((f,i)=>tone(f,f,.3,.07,'sine',.30+i*.08));try{navigator.vibrate&&navigator.vibrate([0,60,12])}catch(x){}")
# ---------- la bola dentro
r("if(sunk)bp.y-=Math.min(.12,sunk*.5);","const inC=!!b&&(b.mode==='cup'||b.mode==='hole')&&b.cy!==undefined,dp=inC?clamp((Golf.RC-b.cy)/.022):0;cupK=inC&&dp>0?Math.min(1,cupK+dt*9):inC?cupK:0;if(inC)bp.y-=(BR-Golf.RC)*dp;")
r("const vs=BR*Math.max(1,I?1:bp.distanceTo(cam.position)*(sty==='range'?.0072:.0058)/BR);","const vs=lerp(BR*Math.max(1,I?1:bp.distanceTo(cam.position)*(sty==='range'?.0072:.0058)/BR),lerp(BR,Golf.RC,dp),cupK);")
r(" if(b&&sp>.05){lookV.set("," if(inC&&b.mode==='cup'){cuQ.setFromAxisAngle(lookV.set(b.W[2],b.W[1],-b.W[0]).normalize(),b.w*gt);spinN.quaternion.premultiply(ball.quaternion).premultiply(cuQ).premultiply(cuR.copy(ball.quaternion).invert())}\n else if(b&&sp>.05&&b.mode!=='hole'){lookV.set(")
r("const lookV=V(0,0,0),fT=V(0,0,0);","const lookV=V(0,0,0),fT=V(0,0,0),cuQ=new T.Quaternion(),cuR=new T.Quaternion();let cupK=0;")
r("ball.visible=!(sunk>.3)&&!(b&&b.mode==='water')","ball.visible=!(b&&b.mode==='water')")
r("blob.material.opacity=sunk||","blob.material.opacity=sunk||dp>.3||")
r("if(b&&!I&&!Golf.over(b)&&!b.bk){if(!pts.length","if(b&&!I&&!Golf.over(b)&&!b.bk&&b.mode!=='cup'){if(!pts.length")
# cámara: al caer, se asoma al hoyo
r("  if(tHit<hs+.02||!fP.ok)","  if((b.in||b.mode==='cup'&&b.crossed)&&b.cup){const q=V(fP.x-cupL.x,0,fP.z-cupL.z);if(q.lengthSq()<.01)q.set(0,0,1);q.normalize();inK=Math.min(1,inK+dt*2.6);fT.copy(cupL);fT.y-=.04;const k=damp(5.6*inK,dt);fP.lerp(lookV.set(cupL.x+q.x*.30,cupL.y+1.08,cupL.z+q.z*.30),k)}else inK=.25;\n  if(tHit<hs+.02||!fP.ok)")
r("  const k=damp(putt()?5:4.2,dt);fP.x=lerp(fP.x,tx,k);fP.y=lerp(fP.y,ty,k);fP.z=lerp(fP.z,tz,damp(5.5,dt));","  const kI=b.in||b.mode==='cup'&&b.crossed,k=kI?0:damp(putt()?5:4.2,dt);fP.x=lerp(fP.x,tx,k);fP.y=lerp(fP.y,ty,k);fP.z=lerp(fP.z,tz,kI?0:damp(5.5,dt));")
r("let cupK=0;","let cupK=0,inK=0;")
r(" /* partículas */\n"," clods(I?dt:gt);\n /* partículas */\n")
r("if(J)burst(V(cupL.x,cupL.y+.1,cupL.z),22*J|0,['#ffc93c','#ff5a3c','#fffdf6','#3f8fe0'],1.1,2.6,.028,V(0,0,0))","if(J)burst(V(cupL.x,cupL.y+.1,cupL.z),14*J|0,['#ffc93c','#ff5a3c','#fffdf6','#3f8fe0'],2.2,2.3,.02,V(0,0,0))")
r(" const gt=dt*ts;"," if(b&&b.mode==='cup'&&b.crossed)ts*=.62;\n const gt=dt*ts;")
# arena: surco al rodar
r("bkM.visible=!!(b&&b.bk&&!I);","if(b&&!I&&b.mode==='roll'&&zone!=='range'&&(b.fu===undefined||Math.hypot(b.p[0]-b.fu[0],b.p[2]-b.fu[1])>.09)){const o=b.fu;b.fu=[b.p[0],b.p[2]];if(o&&b.gnd(...b.fu).k==='sand')mark('furrow',(o[1]+b.fu[1])/2,-(o[0]+b.fu[0])/2,Math.atan2(b.fu[1]-o[1],b.fu[0]-o[0]),.075,.11)}\n bkM.visible=!!(b&&b.bk&&!I);")
r("window.lab={","window.lab={mark,marks,cl,turf,bU,cup,get cam(){return cam},")
open('index.html','w').write(s)
