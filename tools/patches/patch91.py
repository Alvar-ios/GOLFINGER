# Reto Navideño de noche, búnkeres de nieve, greens rápidos, luces en la bandera, y home despejada. Lee v91.html y escribe index.html
import re,json
s=open('/home/claude/golf/v91.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:100],s.count(a));s=s.replace(a,b)
# greens helados: menos agarre, más bote y un 30 % más de rodada
rep("green:{bst:1.18,c0:.7,c1:.55}","green:{bst:1.4,c0:.75,c1:.6,soft:.62,mu:.40,roll:.050,slide:.25}")
rep("fringe:{bst:1.2,c0:.7,c1:.55}","fringe:{bst:1.5,c0:.8,c1:.6,soft:.50,mu:.35,roll:.09}")
# cielo de noche con luna, estrellas y aurora suave
rep("uniforms:{ss:SS},vertexShader:'varying vec3 p;","uniforms:{ss:SS,nz:NZ,time:NT},vertexShader:'varying vec3 p;")
rep("const SS={value:0},","const SS={value:0},NZ={value:0},NT={value:0},")
rep("fragmentShader:'uniform float ss;varying vec3 p;void main(){","fragmentShader:'uniform float ss,nz,time;varying vec3 p;float h2(vec2 q){return fract(sin(dot(q,vec2(12.98,78.23)))*43758.5);}void main(){")
rep("(1.-smoothstep(.08,.3+.2*ss,s)));gl_FragColor=vec4(c,1.);}'}));s.renderOrder=-1","""(1.-smoothstep(.08,.3+.2*ss,s)));if(nz>.5){vec3 q=normalize(p);float y=max(q.y,0.);c=mix(vec3(.66,.80,.95),vec3(.33,.50,.82),smoothstep(0.,.20,y));c=mix(c,vec3(.12,.21,.50),smoothstep(.12,.55,y));c=mix(c,vec3(.07,.12,.34),smoothstep(.5,.95,y));c=mix(c,vec3(.98,.78,.80),.38*(1.-smoothstep(0.,.13,y)));\
float a=atan(q.x,-q.z),w1=sin(a*3.+time*.05)*.05+sin(a*7.-time*.08)*.025,b1=exp(-pow((y-.34-w1)/.055,2.))*(.82+.18*sin(a*17.+sin(a*5.)*3.+time*.25));c+=vec3(.10,.42,.34)*b1*.36*smoothstep(-.6,.5,sin(a+1.));\
float la=asin(y);vec2 u=vec2(a*21.,la*21.),i=floor(u),f=fract(u)-.5;float r=h2(i);vec2 o=vec2(h2(i+3.1),h2(i+7.7))*.6-.3;float t=length((f-o)*vec2(cos(la),1.)),z=.045+.07*h2(i+1.7)*h2(i+5.5);c+=step(.74,r)*(1.-smoothstep(z*.4,z,t))*smoothstep(.10,.32,y)*(.62+.38*sin(time*(1.2+2.*r)+r*40.));\
vec3 md=normalize(vec3(.30,.37,-.88));float m=distance(q,md);c+=vec3(.55,.68,.85)*.34*(1.-smoothstep(.05,.34,m));float k=distance(q,md+vec3(.030,.018,0.));c=mix(c,vec3(1.,.98,.90),(1.-smoothstep(.062,.067,m))*smoothstep(.052,.060,k));}gl_FragColor=vec4(c,1.);}'}));s.renderOrder=-1""".replace("\\\n",""))
rep("hB_iz.value=RND.xr?1:0;","hB_iz.value=RND.xr?1:0;if(cup.lt)cup.lt.visible=!!RND.xr;")
rep("clock+=dt;bU.time.value=clock;","clock+=dt;bU.time.value=clock;NT.value=clock;")
i=s.index("function iceSky(v){");j=s.index("\n",i)
s=s[:i]+"""function iceSky(v){NZ.value=v?1:0;HAZE.set(v?'#a9c6ea':'#c9eefa');scene.fog.color.copy(HAZE);hemi.color.set(v?'#dbe6ff':'#ffffff');hemi.groundColor.set(v?'#8fa8d8':'#9fd39a');hemi.intensity=v?.70:.72;sun.color.set(v?'#e6edff':'#fff4d6');sun.intensity=v?.46:.62;sun.position.set(...(v?[3,6,-5]:[-3,8,4]));cloudM.color.set(v?'#8fa9da':'#ffffff');cloudM.emissive.set(v?'#5b78b8':'#8fb9cc');winM.color.set(v?'#ffd98a':'#5aa9c9');winM.emissiveIntensity=v?.75:0;
 for(const g of[hills,hills2,hills3,hills4])g.children.forEach((m,i)=>m.material.color.set((v?['#a9bfe6','#9db5e0','#b6caec','#93abd8','#a3b9e2']:XM?['#eaf0f6','#e1e9f2','#f2f6fa','#dbe5ef','#e6edf5']:['#8ccf9c','#9bd6b4','#86cb97','#74c26f','#78c576'])[i%5]))}"""+s[j:]
rep("{const g=new T.SphereGeometry(1,14,10),m=new T.MeshToonMaterial({color:'#ffffff',gradientMap:grad,fog:false,emissive:'#8fb9cc',emissiveIntensity:.35});","const cloudM=new T.MeshToonMaterial({color:'#ffffff',gradientMap:grad,fog:false,emissive:'#8fb9cc',emissiveIntensity:.35}),winM=toon('#5aa9c9',{emissive:'#ffb84d',emissiveIntensity:0});\n{const g=new T.SphereGeometry(1,14,10),m=cloudM;")
s=s.replace("toon('#5aa9c9'),","winM,")
# suelo: búnker de nieve, y un punto más de noche
rep("rim*(1.-in_(a.y,-1.6))*.62*smoothstep(.30,.55,n(w*.6)));}","""rim*(1.-in_(a.y,-1.6))*.62*smoothstep(.30,.55,n(w*.6)));
   vec3 bk=mix(vec3(.985,.99,1.),vec3(.90,.945,1.),st(w.y+.25*sin(w.x*2.1),.55)*near*.8+.3*n(w*.7));bk=mix(vec3(.60,.76,.95),bk,smoothstep(.0,1.5+.8*g3,a.w));bk+=.10*step(.93,n(w*16.))*near;c=mix(c,bk*1.12*(1.+clamp(dot(sl,vec2(.62,-.78))*.8,-.09,.08)),in_(a.w,-.05));c=mix(c,vec3(.95,.975,1.),in_(a.w,-1.1)*(1.-in_(a.w,-.05))*.72);c*=vec3(.86,.91,1.);}""")
rep("   ${HFOG}gl_FragColor=vec4(c,smoothstep(-.3,-.1,s));}`}));m.position.set(x,y+.03,-F)","   if(iz>.5)c*=vec3(.86,.92,1.);\n   ${HFOG}gl_FragColor=vec4(c,smoothstep(-.3,-.1,s));}`}));m.position.set(x,y+.03,-F)")
rep(",iz*step(c.b+.04,c.g));gl_Position",",iz*step(c.b+.04,c.g));c*=mix(vec3(1.),vec3(.86,.91,1.),iz);gl_Position")
# chuletas, piques y nieve que salta
rep("const MKN=64,","""/* en el campo congelado las mismas marcas, sin verdes ni marrones: hielo azul por dentro y escarcha blanca en los bordes */
const MKZ={},mkZ=k=>MKZ[k]??=(()=>{const c0=MKM[k].map.image,c=document.createElement('canvas');c.width=c0.width;c.height=c0.height;const x=c.getContext('2d');x.drawImage(c0,0,0);const d=x.getImageData(0,0,c.width,c.height),p=d.data;for(let i=0;i<p.length;i+=4){const l=(p[i]*.3+p[i+1]*.59+p[i+2]*.11)/255,u=Math.min(1,Math.max(0,(l-.12)/.72)),v=u*u*(3-2*u);p[i]=84+v*158;p[i+1]=122+v*126;p[i+2]=168+v*87}x.putImageData(d,0,0);const t=new T.CanvasTexture(c);t.anisotropy=4;const m=MKM[k].clone();m.map=t;return m})();
const MKN=64,""")
rep("m=marks[mkI]=new T.Mesh(g,MKM[k])","m=marks[mkI]=new T.Mesh(g,Golf.FZ.on?mkZ(k):MKM[k])");rep(" m.material=MKM[k];"," m.material=Golf.FZ.on?mkZ(k):MKM[k];")
rep("function burst(p,n,cols,sp,up,size,dir){","const ICEC=['#ffffff','#e3f2fd','#b9dcf4','#8fbfe6'],ESM=new Set(['#4ea23c','#d9c871','#f5dd9b','#7fce55']);\nfunction burst(p,n,cols,sp,up,size,dir){if(Golf.FZ.on&&ESM.has(cols[0]))cols=ICEC;")
# muñecos: uno por hoyo como mucho, y uno en los lagos grandes. Al darles, gritan
i=s.index("  W(2,()=>{const a=r()*6.283,q=14+r()*13;");j=s.index("  const cl=h.CL&&h.CL.length>2?h.CL:null;",i)
s=s[:i]+"  if(n%3===1||h.par===3&&n%2)W(1,()=>{const a=r()*6.283,q=15+r()*13;return[g[0]+Math.cos(a)*q,g[1]+Math.sin(a)*q]});\n"+s[j:]
rep("if(h.par>3)W(2,()=>{let X,F;","if(h.par>3&&n%3===2)W(1,()=>{let X,F;")
rep("/* junto al green, a los lados y detrás; junto a la salida, sin tapar la línea; y por el camino */","/* pocos: unas veces junto al green y otras por el camino */")
rep("let q=(b-a)*(e-c)>3000?3:1;","let q=(b-a)*(e-c)>9000?1:0;")
rep("if(e.vn>2)word('¡Al muñeco!');","if(e.vn>1.2){word('¡Al muñeco!');grito()}")
rep("/* bola contra el lago helado:","""/* el grito del muñeco, bajito */
let GRB=null,GRP=0;function gritoLoad(){if(GRB||GRP||!AC)return;GRP=1;fetch('navidad/grito.mp3').then(r=>r.arrayBuffer()).then(b=>AC.decodeAudioData(b)).then(b=>GRB=b).catch(()=>{GRP=0})}
function grito(){if(!on()||!GRB)return;const s=AC.createBufferSource(),g=AC.createGain();s.buffer=GRB;g.gain.value=.30;s.connect(g).connect(AC.destination);s.start(AC.currentTime+.05)}
/* bola contra el lago helado:""")
rep(" rev();const k=HOLES[1].tile;"," rev();gritoLoad();const k=HOLES[1].tile;")
# lucecitas en la bandera
rep("signs.forEach(sg=>{for(const o of cup.pit)","""if(XM){const g=new T.Group(),c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),q=x.createRadialGradient(32,32,2,32,32,32);q.addColorStop(0,'#ffffffff');q.addColorStop(.25,'#ffffff90');q.addColorStop(1,'#ffffff00');x.fillStyle=q;x.fillRect(0,0,64,64);const t=new T.CanvasTexture(c),C=['#ffd23f','#ff5a5a','#5fe08a','#6cc4ff'],M=C.map((k,i)=>{const m=new T.SpriteMaterial({map:t,color:k,transparent:true,depthWrite:false,fog:false});m.k=new T.Color(k);return m}),B=C.map(k=>new T.MeshBasicMaterial({color:k,fog:false})),bg=new T.SphereGeometry(.017,8,6),P=[],wm=new T.LineBasicMaterial({color:'#24513a'});
 for(let i=0;i<=60;i++){const u=i/60,a=u*18;P.push(new T.Vector3(Math.cos(a)*.026,-.62+u*1.52,Math.sin(a)*.026))}g.add(new T.Line(new T.BufferGeometry().setFromPoints(P),wm));
 for(let i=0;i<10;i++){const p=P[3+i*6],b=new T.Mesh(bg,B[i%4]);b.position.set(p.x*1.5,p.y,p.z*1.5);g.add(b);const s=new T.Sprite(M[i%4]);s.position.copy(b.position);s.scale.setScalar(.19);g.add(s)}
 cup.lt=g;cup.lt.m=M;g.visible=false;cup.p.add(g)}
signs.forEach(sg=>{for(const o of cup.pit)""")
rep("function xmTick(){","function xmTick(){if(cup.lt&&cup.lt.visible)cup.lt.m.forEach((m,i)=>m.opacity=.38+.42*(.5+.5*Math.sin(clock*2.1+i*1.57)));")
exec(open('/home/claude/golf/patch91b.py').read()) if __import__('os').path.exists('/home/claude/golf/patch91b.py') else None
open('/home/claude/golf/index.html','w').write(s);print('ok',len(s))
