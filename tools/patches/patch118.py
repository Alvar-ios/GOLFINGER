"""patch118: rendimiento en el campo. El terreno se parte en trozos y solo se dibujan los que se ven; el ruido del césped sale de una textura en vez de
calcularse en cada píxel; las matas, los árboles sueltos y las luces van por celdas; los árboles lejanos usan una copa muy simple; lo que no se
mueve no se recalcula; y la nitidez se ajusta sola, comprobando que bajarla sirve de algo.
Uso: python patch118.py  (después de patch117)"""
import re,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..');F=os.path.join(R,'index.html')
s=open(F,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:140]);s=s.replace(a,b)
# ---------- ruido en textura ----------
rep("const n2=(x,y)=>","""/* ruido del césped y del agua: una textura de 256 × 256 valores al azar que se repite. Una lectura en vez de cuatro senos por punto */
const RZ={value:(()=>{const a=new Uint8Array(65536*4);let e=7;for(let i=0;i<a.length;i++){e=Math.imul(e^e>>>15,2246822519)+0x9e3779b9|0;a[i]=(e^e>>>13)>>>9&255}const t=new T.DataTexture(a,256,256,T.RGBAFormat);t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=t.minFilter=T.LinearFilter;t.needsUpdate=true;return t})()};
const n2=(x,y)=>""")
rep("hU={cp:cpU,cr:crU,...hB,","hU={cp:cpU,cr:crU,rz:RZ,...hB,")
MIX="return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);"
for a in("fragmentShader:`precision highp float;varying vec2 w,sl;varying float d;uniform sampler2D tA,tB;","fragmentShader:`precision highp float;varying vec2 w;varying float d;uniform sampler2D tA;"):
    assert s.count(a)==1,a;i=s.index(a);j=s.index(MIX,i);assert j-i<900;s=s[:j]+"return texture2D(rz,(i+f+.5)/256.).r;"+s[j+len(MIX):]
rep("uniform sampler2D tA,tB;uniform vec4 o;uniform vec3 haze;uniform vec2 cp;","uniform sampler2D tA,tB,rz;uniform vec4 o;uniform vec3 haze;uniform vec2 cp;")
rep("varying float d;uniform sampler2D tA;uniform vec4 o;uniform vec3 haze;uniform float fg,time,iz,ng;","varying float d;uniform sampler2D tA,rz;uniform vec4 o;uniform vec3 haze;uniform float fg,time,iz,ng;")
# ---------- terreno a trozos ----------
rep("void main(){if(distance(w,cp)<cr)discard;vec2 uv=(w-o.xy)/o.zw;vec4 a=(texture2D(tA,uv)","void main(){\n#ifdef HOYO\nif(distance(w,cp)<cr)discard;\n#endif\nvec2 uv=(w-o.xy)/o.zw;vec4 a=(texture2D(tA,uv)")
rep("nx=xs.length,p=[],sl=[],ix=[];","nx=xs.length,p=[],sl=[],TZ=40,tz=new Map();")
m=re.search(r"ix\.push\(a,a\+1,b,a\+1,b\+1,b\)\}\}\)\);\s*const q=new T\.BufferGeometry\(\);q\.setAttribute\('position',new T\.Float32BufferAttribute\(p,3\)\);q\.setAttribute\('slope',new T\.Float32BufferAttribute\(sl,2\)\);q\.setIndex\(new T\.Uint32BufferAttribute\(ix,1\)\);f\.mesh=\{xs,fs,p,nx\};return q\};",s);assert m
s=s[:m.start()]+"""const k=(i/TZ|0)+','+(j/TZ|0);let ix=tz.get(k);if(!ix)tz.set(k,ix=[]);ix.push(a,a+1,b,a+1,b+1,b)}}));
  /* los trozos comparten vértices; cada uno lleva sus triángulos y la esfera que lo envuelve, para no dibujar lo que no se ve */
  const ps=new T.Float32BufferAttribute(p,3),ss=new T.Float32BufferAttribute(sl,2),bx=new T.Box3(),v=new T.Vector3();f.mesh={xs,fs,p,nx};
  return[...tz.values()].map(ix=>{const q=new T.BufferGeometry();q.setAttribute('position',ps);q.setAttribute('slope',ss);q.setIndex(new T.Uint32BufferAttribute(ix,1));bx.makeEmpty();for(const i of ix)bx.expandByPoint(v.fromArray(p,i*3));q.boundingBox=bx.clone();q.boundingSphere=bx.getBoundingSphere(new T.Sphere());return q})};"""+s[m.end():]
rep("const land=new T.Mesh(q,new T.ShaderMaterial({uniforms:hU,vertexShader:'attribute vec2 slope;","const land=new T.Group(),lM=new T.ShaderMaterial({uniforms:hU,vertexShader:'attribute vec2 slope;")
i=s.index("land.frustumCulled=false;root.add(land);");j=s.rindex("`}));",0,i);assert i-j<10
s=s[:j]+"""`});
  /* solo los trozos de alrededor del green llevan el agujero del hoyo: los demás se saltan ese descarte, que en el móvil sale caro */
  const lH=lM.clone();lH.uniforms=hU;lH.defines={HOYO:1};
  const lNew=l=>{for(const m of land.children)m.geometry.dispose();land.clear();for(const q of l){const m=new T.Mesh(q,lM);m.renderOrder=.5;m.matrixAutoUpdate=false;land.add(m)}},lCup=(X,F)=>{for(const m of land.children){const b=m.geometry.boundingBox;m.material=X>b.min.x-45&&X<b.max.x+45&&-F>b.min.z-45&&-F<b.max.z+45?lH:lM}};lNew(q);root.add(land);"""+s[i+len("land.frustumCulled=false;root.add(land);"):]
rep("woven=n;land.geometry.dispose();land.geometry=weave(...zones(n))}","woven=n;lNew(weave(...zones(n)))}lCup(...HOLES[n].gc);")
# ---------- celdas para lo que se repite ----------
rep("function buildHole(d,raw){","""/* reparte las copias de una malla en celdas de CL metros; de cada celda se dibuja solo lo que cae en pantalla y a menos de D metros */
function celdas(m,CL,D,R,L){const c=new Map(),M=new T.Matrix4(),v=new T.Vector3(),k=new T.Color(),w=[],p=m.parent;for(let i=0;i<m.count;i++){m.getMatrixAt(i,M);v.setFromMatrixPosition(M);const q=Math.floor(v.x/CL)+','+Math.floor(v.z/CL);let o=c.get(q);if(!o)c.set(q,o={i:[],b:new T.Box3()});o.i.push(i);o.b.expandByPoint(v)}
 for(const o of c.values()){const n=new T.InstancedMesh(m.geometry,m.material,o.i.length);o.i.forEach((i,j)=>{m.getMatrixAt(i,M);n.setMatrixAt(j,M);if(m.instanceColor){m.getColorAt(i,k);n.setColorAt(j,k)}w[i]=[n,j]});n.frustumCulled=false;n.renderOrder=m.renderOrder;p.add(n);const s=o.b.getBoundingSphere(new T.Sphere());s.radius+=R;L.push([n,s,D])}p.remove(m);m.dispose();return w}
const vFr=new T.Frustum(),vM=new T.Matrix4(),vE=new T.Vector3();
function buildHole(d,raw){""")
rep("a.frustumCulled=b.frustumCulled=false;root.add(a,b);xmInst(root,b,1,2,.36)}","a.frustumCulled=b.frustumCulled=false;root.add(a,b);xmInst(root,b,1,2,.36);celdas(a,110,900,7,VL);celdas(b,110,900,11,VL)}")
rep("const O=new T.Object3D(),pole=(l,c)=>","const VL=[],O=new T.Object3D(),pole=(l,c)=>")
rep("s.frustumCulled=false;root.add(s);xmInst(root,s,0,0);","s.frustumCulled=false;root.add(s);xmInst(root,s,0,0);celdas(s,110,420,4,VL);")
rep("O.updateMatrix();tm.setMatrixAt(i,O.matrix)};tuft.forEach((t,i)=>{setT(i);tm.setColorAt(i,tc[rnd()*5|0])});let hid=[];","O.updateMatrix();if(tW)tW[i][0].setMatrixAt(tW[i][1],O.matrix);else tm.setMatrixAt(i,O.matrix)};let tW=null;tuft.forEach((t,i)=>{setT(i);tm.setColorAt(i,tc[rnd()*5|0])});tW=celdas(tm,56,135,1.5,VL);let hid=[];")
rep("g.clear=(X,F)=>{hid.forEach(i=>setT(i));hid=[];tuft.forEach((t,i)=>{if(Math.hypot(t[0]-X,t[1]-F)<1.1){setT(i,1);hid.push(i)}});tm.instanceMatrix.needsUpdate=true};",
"g.clear=(X,F)=>{const c=i=>tW[i][0].instanceMatrix.needsUpdate=true;hid.forEach(i=>{setT(i);c(i)});hid=[];tuft.forEach((t,i)=>{if(Math.hypot(t[0]-X,t[1]-F)<1.1){setT(i,1);c(i);hid.push(i)}})};")
rep("root.visible=false;world.add(root);g.root=root;return g}","""for(const m of[...root.children])if(m.isInstancedMesh&&(m.geometry===bulbG||m.material===capM))celdas(m,110,m.geometry===bulbG?260:900,6,VL);
 /* lo que se ve en cada imagen */
 g.ver=c=>{vM.multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse).multiply(root.matrixWorld);vFr.setFromProjectionMatrix(vM);vE.setFromMatrixPosition(c.matrixWorld).applyMatrix4(vM.copy(root.matrixWorld).invert());const map=kMap>.35;for(const[m,s,D]of VL)m.visible=(map?D>400:s.center.distanceTo(vE)-s.radius<D)&&vFr.intersectsSphere(s);if(g.va)g.va(c)};
 /* nada de esto se mueve de sitio: no hace falta recalcular sus matrices en cada imagen */
 root.traverse(o=>{o.updateMatrix();o.matrixAutoUpdate=false});
 root.visible=false;g.root=root;return g}""")
rep("if(zone==='hole'&&C16&&C16.va)C16.va(c)};","if(zone==='hole'&&C16&&C16.ver)C16.ver(c)};")
# ---------- árboles lejanos ----------
rep("function vaDeco(d,f,root,at){","""/* de lejos, cada copa es una bola de 20 caras con el color medio de su especie: una sola llamada por celda */
const farG=(()=>{const g=new T.IcosahedronGeometry(1,0),p=g.attributes.position,k=[];for(let i=0;i<p.count;i++){const v=1+.2*p.getY(i);k.push(v,v,v)}g.setAttribute('color',new T.Float32BufferAttribute(k,3));g.fijo=1;return g})(),farK={},farC=(V_,k)=>farK[k]??=(()=>{const g=V_.T[k][1],p=g.attributes.position,c=g.attributes.color,h=TDIM[k][1],s=[0,0,0];let n=0;for(let i=0;i<p.count;i++)if(p.getY(i)>h){s[0]+=c.getX(i);s[1]+=c.getY(i);s[2]+=c.getZ(i);n++}return s.map(v=>v/(n||1))})();
function vaDeco(d,f,root,at){""")
rep("c.lo.add(inst(V_.T[k][1],k==='6'?vMatD:vMat,L,fn,tn))}","c.lo.add(inst(V_.T[k][1],k==='6'?vMatD:vMat,L,fn,tn));for(const q of L)for(const e of TDIM[k][2])fa.push([q,k,e])}\n   c.fa=new T.Group();if(fa.length)c.fa.add(inst(farG,vMat,fa,([q,k,e])=>{const s=q[2]*1.08,h=q[8];O.position.set(q[0],at(q[0],q[1])-.06*s+e[0]*s*h,-q[1]);O.rotation.set(0,q[5],0);O.scale.set(e[1]*s,e[2]*s*h,e[1]*s)},([q,k])=>{const a=farC(V_,k);tn(q);return col.setRGB(col.r*a[0],col.g*a[1],col.b*a[2])}));")
rep("for(const k in c.t){const L=c.t[k],sy=q=>","const fa=[];for(const k in c.t){const L=c.t[k],sy=q=>")
rep("c.g.add(c.hi,c.lo,c.un);","c.g.add(c.hi,c.lo,c.fa,c.un);")
rep("q.lo.visible=!q.hi.visible;q.un.visible=D<(map?0:150)}","q.fa.visible=D>165&&!map;q.lo.visible=!q.hi.visible&&!q.fa.visible;q.un.visible=D<(map?0:120)}")
# ---------- nitidez que se ajusta sola ----------
rep("let maxPR=2,slowN=0,okN=0;","let maxPR=2,slowN=0,okN=0;const NIT={t:0,n:0,skip:20,ant:0,de:0,no:0};")
rep("last=t;frame(dt);if(dt>.024&&dt<.05)slowN++;if(++okN>=90){if(slowN>45&&maxPR>1){maxPR=Math.max(1,maxPR-.35);size()}okN=slowN=0}}requestAnimationFrame(loop)}",
"last=t;frame(dt);nitidez(t);okN=slowN=0}}requestAnimationFrame(loop)}".replace('okN=slowN=0}}','{okN=slowN=0}}'))
rep("let last=0,run=true;function loop(t){","""/* cada 40 imágenes: si va lento, baja un poco la nitidez y mira si ha servido. Si no (ahorro de batería a 30, o el límite es otro), la devuelve y no insiste.
   Lo aprendido se guarda para la próxima vez */
function nitidez(t){const N=NIT,d=t-(N.l||t);N.l=t;if(d<=0||d>120||document.hidden||EX)return;if(N.skip>0){N.skip--;return}N.t+=d;if(++N.n<40)return;const m=N.t/N.n;N.t=N.n=0;
 if(N.de){if(m>N.ant*.94){maxPR=N.de;N.no++;N.skip=600;size()}else{cfg.pr=[118,maxPR];save()}N.de=0;return}
 if(m>19.5&&maxPR>1.05&&N.no<3){N.ant=m;N.de=maxPR;maxPR=Math.max(1,Math.min(maxPR,devicePixelRatio||1)-.3);N.skip=8;size()}}
if(cfg.pr&&cfg.pr[0]===118&&!window.GAPP)maxPR=clamp(cfg.pr[1]+.15,1,2);
let last=0,run=true;function loop(t){""")
rep("const dt=Math.min(.05,(t-last)/1000||.016);last=t;frame(dt);nitidez(t);{okN=slowN=0}}requestAnimationFrame(loop)}","const dt=Math.min(.05,(t-last)/1000||.016);last=t;frame(dt);nitidez(t);{okN=slowN=0}}requestAnimationFrame(loop)}")
open(F,'w',encoding='utf-8',newline='').write(s);print('118 ok',len(s))
