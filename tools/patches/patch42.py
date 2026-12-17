s=open('v26.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a));s=s.replace(a,b)
# --- ayudante de Navidad: nieve en copas, luces, nevada, guirnalda del menú ---
helper=r'''/* ===== Navidad (solo con NAVIDAD): nieve en las copas, luces en los árboles, nevada y guirnalda del menú ===== */
const XM=!!window.NAVIDAD,XL=[];
const capG={},capGeo=dt=>capG[dt]??=(()=>{let g=new T.IcosahedronGeometry(1.07,dt);if(g.index)g=g.toNonIndexed();const p=g.attributes.position.array,o=[],nn=[];for(let i=0;i<p.length;i+=9){if((p[i+1]+p[i+4]+p[i+7])/3>.3)for(let j=0;j<9;j+=3){o.push(p[i+j],p[i+j+1],p[i+j+2]);const l=Math.hypot(p[i+j],p[i+j+1],p[i+j+2]);nn.push(p[i+j]/l,p[i+j+1]/l,p[i+j+2]/l)}}const q=new T.BufferGeometry();q.setAttribute('position',new T.Float32BufferAttribute(o,3));q.setAttribute('normal',new T.Float32BufferAttribute(nn,3));return q})();
const capM=XM?toon('#f3f7fb',{emissive:'#a9c0d6',emissiveIntensity:.22}):null,bulbG=new T.IcosahedronGeometry(1,1),BC=['#ff3b3b','#ffd23f','#3fd16b','#3fa8ff','#ff7ad9','#fff1b8'].map(c=>new T.Color(c));
/* Ms: matrices de las copas (en el sistema de par); nb: bombillas por copa */
function xmTrees(par,Ms,dt=1,nb=4,bs=.2){if(!XM||!Ms.length)return;const cap=new T.InstancedMesh(capGeo(dt),capM,Ms.length),Lp=[],r=rnd;
 Ms.forEach((M,i)=>{cap.setMatrixAt(i,M);for(let j=0;j<nb;j++){const a=r()*6.283,y=-.3+r()*.85,q=Math.sqrt(1-y*y);Lp.push(new T.Vector3(Math.cos(a)*q*1.04,y*1.04,Math.sin(a)*q*1.04).applyMatrix4(M))}});cap.frustumCulled=false;par.add(cap);
 for(let k=0;k<2;k++){const L=Lp.filter((_,i)=>i%2===k);if(!L.length)continue;const m=new T.InstancedMesh(bulbG,new T.MeshBasicMaterial({color:'#ffffff',fog:false}),L.length),O=new T.Object3D();
  L.forEach((p,i)=>{O.position.copy(p);O.scale.setScalar(bs);O.updateMatrix();m.setMatrixAt(i,O.matrix);m.setColorAt(i,BC[(i*5+k*3)%BC.length])});m.frustumCulled=false;par.add(m);XL.push([m.material,k*Math.PI])}}
const xmInst=(par,cr,dt,nb,bs)=>{if(!XM)return;const Ms=[];for(let i=0;i<cr.count;i++){const M=new T.Matrix4();cr.getMatrixAt(i,M);Ms.push(M)}xmTrees(par,Ms,dt,nb,bs)};
/* nevada suave alrededor de la cámara */
const snowU={time:{value:0},pr:{value:1},bx:{value:new T.Vector3(64,30,64)}};
if(XM){const N=900,p=new Float32Array(N*3),sp=new Float32Array(N);for(let i=0;i<N;i++){p[i*3]=Math.random()*64;p[i*3+1]=Math.random()*30;p[i*3+2]=Math.random()*64;sp[i]=.6+Math.random()*.9}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(p,3));g.setAttribute('sp',new T.BufferAttribute(sp,1));
 const m=new T.Points(g,new T.ShaderMaterial({uniforms:snowU,transparent:true,depthWrite:false,fog:false,
  vertexShader:'attribute float sp;uniform float time,pr;uniform vec3 bx;varying float a;void main(){vec3 o=position+vec3(sin(time*.7*sp+position.y)*1.1,-time*1.5*sp,cos(time*.5*sp+position.x)*.8);vec3 q=mod(o-cameraPosition,bx)-bx*.5+cameraPosition;vec4 m=viewMatrix*vec4(q,1.);float d=-m.z;gl_PointSize=clamp(5.*sp*28./max(d,.5),1.2,6.5)*pr;a=smoothstep(.3,2.,d)*(1.-smoothstep(20.,31.,d));gl_Position=projectionMatrix*m;}',
  fragmentShader:'varying float a;void main(){float r=length(gl_PointCoord-.5);gl_FragColor=vec4(1.,1.,1.,a*.92*(1.-smoothstep(.22,.5,r)));}'}));m.frustumCulled=false;m.renderOrder=5;scene.add(m)}
function xmTick(){snowU.time.value=clock;snowU.pr.value=ren.getPixelRatio();for(const[m,p]of XL)m.color.setScalar(.35+.65*(.5+.5*Math.sin(clock*2.4+p)))}
if(XM){const L=document.createElement('div');L.id='xmL';L.setAttribute('aria-hidden','true');$('menu').prepend(L);const C=['#ff3b3b','#ffd23f','#3fd16b','#3fa8ff','#ff7ad9'];
 const draw=()=>{const W=innerWidth,n=Math.max(2,Math.round(W/190)),sg=W/n,s=15;let w='',b='',k=0;
  for(let i=0;i<n;i++){const x0=i*sg;w+=`M${x0.toFixed(1)} 1Q${(x0+sg/2).toFixed(1)} ${1+2*s} ${(x0+sg).toFixed(1)} 1`;const m=Math.max(3,Math.round(sg/36));
   for(let j=1;j<m;j++){const t=j/m,x=x0+sg*t,y=1+4*s*t*(1-t),an=Math.atan2(4*s*(1-2*t),sg)*57.3,c=C[k++%5];
    b+=`<g class="bl" style="animation-delay:${(-(k%3)*.55).toFixed(2)}s" transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${an.toFixed(1)})"><circle cy="10" r="10" fill="${c}" opacity=".32"/><rect x="-3" y="-1" width="6" height="5" rx="1.5" fill="#16324a"/><ellipse cy="10" rx="4.6" ry="7" fill="${c}" stroke="#16324a" stroke-width="1.6"/><ellipse cx="-1.5" cy="7.5" rx="1.3" ry="2.4" fill="#fff" opacity=".7"/></g>`}}
  L.innerHTML=`<svg width="${W}" height="48"><path d="${w}" fill="none" stroke="#16324a" stroke-width="2.2"/>${b}</svg>`};draw();addEventListener('resize',draw)}
'''
rep("/* Colinas, árboles, nubes, globo */",helper+"/* Colinas, árboles, nubes, globo */")
# colinas nevadas
rep("hills.add(m)}","hills.add(m)}\nif(XM)hills.children.forEach((m,i)=>m.material.color.set(['#eaf0f6','#e1e9f2','#f2f6fa','#dbe5ef','#e6edf5'][i]));")
# árboles del campo de prácticas y arboleda
rep("trees.add(tr,a)}","trees.add(tr,a);xmInst(trees,a,2,3,.24)}")
rep("grove.add(o)}}","grove.add(o)}if(XM){grove.updateMatrixWorld(true);const iv=new T.Matrix4().copy(grove.matrixWorld).invert(),Ms=[];grove.traverse(m=>{if(m.isMesh&&m.geometry===g&&m.parent.children[0].visible)Ms.push(new T.Matrix4().multiplyMatrices(iv,m.matrixWorld))});xmTrees(grove,Ms,2,3,.16)}}")
# árboles de los campos
rep("tk.frustumCulled=cr.frustumCulled=false;root.add(tk,cr)}","tk.frustumCulled=cr.frustumCulled=false;root.add(tk,cr);xmInst(root,cr,1,2,.34)}")
rep("a.frustumCulled=b.frustumCulled=false;root.add(a,b)}","a.frustumCulled=b.frustumCulled=false;root.add(a,b);xmInst(root,b,1,3,.34)}")
# matorrales con nieve encima (sin luces)
rep("s.frustumCulled=false;root.add(s);","s.frustumCulled=false;root.add(s);xmInst(root,s,1,0);")
# luces parpadeando
rep("clock+=dt;bU.time.value=clock;","clock+=dt;bU.time.value=clock;if(XM)xmTick();")
# suelo del campo de prácticas (fondo de la home)
rep("const gU={cp:cpU,","const gU={xm:{value:window.NAVIDAD?1:0},cp:cpU,")
rep("uniform vec4 tg[5],gr,bk;uniform vec2 cp;","uniform vec4 tg[5],gr,bk;uniform vec2 cp;uniform float xm;")
rep("c=mix(c,mix(rough,rough*1.12,step(.5,n(w*.16))),rr);","vec3 SN=mix(vec3(.96,.975,1.),vec3(.84,.88,.95),smoothstep(.3,.7,n(w*.08)));c=mix(c,SN,xm*.9*smoothstep(.6,.7,n(w*.07)*.6+n(w*.3)*.4));c=mix(c,mix(mix(rough,rough*1.12,step(.5,n(w*.16))),SN,xm),rr);")
# suelo de los campos: rough de nieve, semirough con trozos de nieve
rep("const hB={time:bU.time,haze:{value:HAZE},fg:{value:1}};","const hB={time:bU.time,haze:{value:HAZE},fg:{value:1},xm:{value:window.NAVIDAD?1:0}};")
rep("uniform float fg,ih,sm,ex;","uniform float fg,ih,sm,ex,xm;")
rep("c*=1.+.16*(g3-.5)*(1.-smoothstep(60.,260.,d))+.14*(n(w*7.)-.5)*near;","c*=1.+.16*(g3-.5)*(1.-smoothstep(60.,260.,d))+.14*(n(w*7.)-.5)*near;\n  vec3 SN=mix(vec3(.96,.975,1.),vec3(.82,.87,.95),smoothstep(.3,.75,g2*.7+g1*.3))*(1.+.05*(g3-.5)*near);c=mix(c,SN,xm);")
rep("vec3 ob=mix(vec3(.70,.66,.50),vec3(.62,.62,.44),g2);","vec3 ob=mix(mix(vec3(.70,.66,.50),vec3(.62,.62,.44),g2),SN*.98,xm);")
rep("c=mix(c,mix(vec3(.80,.73,.50),vec3(.70,.68,.42),g2),sm*.55*smoothstep(.40,.66,g1));c=mix(c,vec3(.35,.64,.27)*(1.+.07*(g3-.5)),","c=mix(c,mix(vec3(.80,.73,.50),vec3(.70,.68,.42),g2),sm*.55*(1.-xm)*smoothstep(.40,.66,g1));vec3 SR=vec3(.35,.64,.27)*(1.+.07*(g3-.5));SR=mix(SR,SN,xm*smoothstep(.56,.66,n(w*.32)*.6+g2*.4));c=mix(c,SR,")
rep("${HFOG}gl_FragColor=vec4(c,1.);}`}));land.frustumCulled","c=mix(c,SN*.97,xm*smoothstep(0.,45.,length(oo)));\n  ${HFOG}gl_FragColor=vec4(c,1.);}`}));land.frustumCulled")
# hierba de alrededor de la bola: nevada en el rough
rep("const bU={head:{value:V(9,9,9)},time:{value:0},len:{value:1},dry:{value:0},","const bU={head:{value:V(9,9,9)},time:{value:0},len:{value:1},dry:{value:0},sn:{value:0},")
rep("uniform float time,len,dry;","uniform float time,len,dry,sn;")
rep("clamp(hue*.7+k*.4,0.,1.)),dry);","clamp(hue*.7+k*.4,0.,1.)),dry);c=mix(c,vec3(.93,.96,1.)*(.88+.12*hue),sn);")
rep("bU.dry.value=ho&&lie==='rough'?.6:0;","bU.dry.value=ho&&lie==='rough'&&!XM?.6:0;bU.sn.value=XM?(lie==='rough'?.85:lie==='semi'?.3:0):0;")
# CSS guirnalda
rep("#lgC{position:absolute;","#xmL{position:absolute;left:0;top:0;right:0;height:48px;pointer-events:none;z-index:0;overflow:hidden}#xmL svg{display:block}#xmL .bl{animation:xmB 1.5s ease-in-out infinite alternate}@keyframes xmB{0%{opacity:.4}100%{opacity:1}}\n#lgC{position:absolute;")
open('index.html','w',encoding='utf-8').write(s);print('ok',len(s))
