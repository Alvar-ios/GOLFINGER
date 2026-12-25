"""patch117: la Navidad se apaga sola el 7 de enero; los campos, la música, los golpes grabados y la imagen de arranque salen del HTML
a archivos sueltos (campos/, musica/, sonidos/); los terrenos se bajan y se construyen cuando hacen falta y se tiran los que ya no; y vuelven
la flecha del viento, la línea de puntería y el cono de antes, con el arco de altura como una cinta de color.
Uso: python patch117.py  (cambia index.html del repo)"""
import re,os,base64
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..');F=os.path.join(R,'index.html')
s=open(F,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:140]);s=s.replace(a,b)
def cut(a,z,b):
    """cambia desde a hasta z (z se queda)"""
    global s
    assert s.count(a)==1,(s.count(a),a[:120]);i=s.index(a);j=s.index(z,i);s=s[:i]+b+s[j:]
def out(p,d):
    p=os.path.join(R,p);os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'wb').write(d)

# ---------- Navidad ----------
rep("""const NAVIDAD_ACTIVA=true&&(!window.GAPP||(d=>d.getMonth()===11||d.getMonth()===0&&d.getDate()<8)(new Date())); /* en la app va por fechas: del 1 de diciembre al 7 de enero */""",
"""const NAVIDAD_ACTIVA=true&&(window.GAPP?(d=>d.getMonth()===11||d.getMonth()===0&&d.getDate()<7)(new Date()):Date.now()<Date.parse('2027-01-07T00:00:00+01:00')); /* se apaga sola el 7 de enero. En la app, además, vuelve cada 1 de diciembre */""")
rep("en false, solo se ve con ?navidad. Con ella encendida","en false, solo se ve con ?navidad. Se apaga sola el 7 de enero de 2027. Con ella encendida")

# ---------- fuera del HTML ----------
DIR=lambda k:'va' if k[0]=='V' else 'pe' if k in'PQR' else 'cn'
ks=re.findall(r'<script type="application/json" id="campo(\w+)">',s);assert sorted(ks)==sorted('D E P Q VV VW VX VY VZ R A C B'.split()),ks
for k in ks:
    m=re.search(r'<script type="application/json" id="campo'+k+r'">([\s\S]*?)</script>\n?',s);out(f'campos/{DIR(k)}/{k}.json',m[1].strip().encode());s=s[:m.start()]+s[m.end():]
for i,n in enumerate(('into-the-woods.m4a','golf-waltz.m4a','sunday-swing.mp3','roque-rage.m4a')):
    m=re.search(r'<script type="text/plain" id="mS'+str(i)+r'">([\s\S]*?)</script>\n?',s);out('musica/'+n,base64.b64decode(m[1]));s=s[:m.start()]+s[m.end():]
    rep(f"{{id:'mS{i}',t:",f"{{u:'musica/{n}',t:")
for k,n in(('golpesD','golpes.pcm'),('golpesV','golpes-ref.pcm')):
    m=re.search(r'<script type="text/plain" id="'+k+r'">([\s\S]*?)</script>\n?',s);out('sonidos/'+n,base64.b64decode(m[1].strip()));s=s[:m.start()]+s[m.end():]
m=re.search(r'(<div id="boot" aria-hidden="true"><img alt="" width="300" height="300" draggable="false") src="data:image/webp;base64,([^"]+)">',s);out('brand/boot.webp',base64.b64decode(m[2]));s=s[:m.start()]+m[1]+'>'+s[m.end():]
m=re.search(r"if\(NAVIDAD\)\{const i=document\.querySelector\('#boot img'\);i\.height=338;i\.src='data:image/webp;base64,([^']+)';",s);out('navidad/boot.webp',base64.b64decode(m[1]))
s=s[:m.start()]+"{const i=document.querySelector('#boot img');if(NAVIDAD)i.height=338;i.src=NAVIDAD?'navidad/boot.webp':'brand/boot.webp'}\nif(NAVIDAD){"+s[m.end():]

# golpes grabados: se bajan al rato de abrir; hasta entonces suena el golpe sintetizado
rep("let GOLPES=null,gLast=-1;","""let GOLPES=null,gLast=-1;const PCM={},pcm=n=>PCM[n]??=fetch('sonidos/'+n+'.pcm?v=1').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(b=>PCM[n].d=new Int16Array(b)).catch(()=>{setTimeout(()=>delete PCM[n],8e3)});setTimeout(()=>{pcm('golpes');pcm('golpes-ref')},1500);""")
cut("function golpes(){if(GOLPES||!AC)return GOLPES;","/* Swoosh: el palo","""function golpes(){if(GOLPES||!AC)return GOLPES;const q=(pcm('golpes'),PCM.golpes.d),N=16000;if(!q)return null;GOLPES=[];
 for(let k=0;k<(q.length/N|0);k++){const B=AC.createBuffer(1,N,32000),d=B.getChannelData(0);for(let i=0;i<N;i++)d[i]=q[k*N+i]/32768;GOLPES.push(B)}return GOLPES}
""")
cut("function golpesV(){if(GV||!AC)return GV;","const vR=(a,b)=>","""function golpesV(){if(GV||!AC)return GV;const q=(pcm('golpes-ref'),PCM['golpes-ref'].d);if(!q)return null;GV=[];let o=0;for(const N of [28000, 20000, 20000, 20000, 24800, 24800, 15200]){const B=AC.createBuffer(1,N,32000),d=B.getChannelData(0);for(let i=0;i<N;i++)d[i]=q[o+i]/32768;o+=N;GV.push(B)}return GV}
""")
# música: todas son archivos; si una falla se pasa a la siguiente, sin borrarla de la lista
rep("if(q.u){ab=(await q.pf)||await fetch(q.u).then(r=>r.arrayBuffer());q.pf=null}else{const t=atob($(q.id).textContent),u=new Uint8Array(t.length);for(let i=0;i<t.length;i++)u[i]=t.charCodeAt(i);ab=u.buffer}",
"ab=(await q.pf)||await fetch(q.u).then(r=>{if(!r.ok)throw Error('canción '+r.status);return r.arrayBuffer()});q.pf=null;")
rep("mS_={s:c,g,end:n+q.L,pl:pl||1}}catch(e){if(SONG[mN]&&SONG[mN].u){console.warn('cancion',e);const bad=SONG[mN];for(const A of[SONG,SONG0]){const k=A.indexOf(bad);if(k>=0)A.splice(k,1)}if(!SONG.length)SONG.push(...SONG0.filter(x=>!x.u));mN=0;setTimeout(()=>music(1),50)}}finally{mBusy=0}}",
"mS_={s:c,g,end:n+q.L,pl:pl||1};mBad=0}catch(e){console.warn('cancion',e);mBad++;mN=(mN+1)%SONG.length;setTimeout(()=>music(1),mBad<SONG.length?50:15e3)}finally{mBusy=0}}")
rep("let SONGB=null,mG=null,mN=0,","let SONGB=null,mBad=0,mG=null,mN=0,")

# ---------- terrenos: se bajan por adelantado, se construyen con el juego quieto y se tiran los que sobran ----------
cut("const TL={},TB_={},loadTile=k=>","let C16=null;","""const TL={},TB_={},TR_={},TDIR=k=>k[0]==='K'?'cc':k[0]==='V'?'va':'PQR'.includes(k)?'pe':'cn',
 /* solo bajar y descomprimir: no para el juego */
 bajaTile=k=>TR_[k]??=(async()=>{const d=await fetch('campos/'+TDIR(k)+'/'+k+'.json?v=1').then(r=>{if(!r.ok)throw Error('tesela');return r.json()}),t=atob(d.data),u=new Uint8Array(t.length);for(let i=0;i<t.length;i++)u[i]=t.charCodeAt(i);d.data=null;
  return[d,new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer())]})().catch(e=>{delete TR_[k];throw e}),
 loadTile=k=>TB_[k]??=(async()=>{const[d,raw]=await bajaTile(k),z_=Golf.FZ.on;Golf.freeze(0);try{TL[k]=buildHole(d,raw)}finally{Golf.freeze(z_)}delete TR_[k];return TL[k]})().catch(e=>{delete TB_[k];throw e}),
 /* tira un terreno: geometrías, texturas y copias. Los materiales se quedan para no tener que volver a compilar */
 tiraTile=k=>{const g=TL[k];if(!g||g===C16)return;delete TL[k];delete TB_[k];world.remove(g.root);g.root.traverse(o=>{if(o.geometry&&!o.geometry.fijo)o.geometry.dispose();if(o.isInstancedMesh)o.dispose()});if(g.fin)g.fin()};
/* los dos siguientes terrenos de la vuelta: se bajan ya y se construyen al acabar el hoyo, con la tarjeta en pantalla */
let preT=0;const sigTiles=()=>{const o=[],l=RND.all?RH().slice(RH().indexOf(HN)+1):[];for(const h of l){const k=HOLES[h].tile;if(k!==HO.tile&&!o.includes(k))o.push(k)}return o.slice(0,2)},
 prepara=()=>{const l=sigTiles();clearTimeout(preT);for(const k in TL)if(k!==HO.tile&&!l.includes(k))tiraTile(k);preT=setTimeout(()=>{for(const k of l)if(!TL[k])bajaTile(k).catch(()=>{})},2500)},
 construye=()=>{const k=sigTiles()[0];if(k&&!TL[k]&&RND.all&&!lastH()&&HOLES[RH()[RH().indexOf(HN)+1]].tile===k)setTimeout(()=>{if(S.ph==='end')loadTile(k).catch(()=>{})},900)};
""")
rep("setTimeout(async()=>{for(const k of ['D','E','C','B','A','P','Q','R']){await loadTile(k).catch(()=>{});await new Promise(q=>setTimeout(q,250))}},350);",
"""/* al abrir solo se baja lo que hace falta para el primer hoyo del campo elegido, o para la vuelta a medias */
const preHoyo=h=>{const k=HOLES[h]&&HOLES[h].tile;if(k&&!TL[k])bajaTile(k).catch(()=>{})},preCampo=()=>{const q=cfg.cur;if(curOk(q))preHoyo(CO[q.c].hs[q.sc.length]);preHoyo({p:101,k:301}[cfg.campo]||1)};setTimeout(preCampo,1800);""")
rep("const ccPre=async()=>{for(const k of['KK','KL','KM','KN']){await loadTile(k).catch(()=>{});await new Promise(q=>setTimeout(q,200))}};\n","")
rep("save();if(cfg.campo==='k')ccPre();page(3)","save();preCampo();page(3)")
s=re.sub(r"\n \(async\(\)=>\{for\(const k of\['VW','VV','VX','VY','VZ'\]\)\{await loadTile\(k\)\.catch\(\(\)=>\{\}\);await new Promise\(q=>setTimeout\(q,200\)\)\}\}\)\(\);","\n preHoyo(201);",s,1);assert 'preHoyo(201)' in s
print(s.count('ccPre'))
# los carteles de carga, con el muñeco de espera si tarda
rep("if(TL[k]){f();return}if(el)el.textContent='Cargando el campo';loadTile(k).then(()=>{if(el)bests();f()}).catch(()=>{if(el)el.textContent='No se ha podido cargar el campo'})};",
"if(TL[k]){f();return}if(el)el.textContent='Cargando el campo';if(goB)return;goB=1;const bt=setTimeout(()=>busy(1),250),z=()=>{goB=0;clearTimeout(bt);busy(0)};loadTile(k).then(()=>{z();if(el)bests();f()}).catch(()=>{z();if(el)el.textContent='No se ha podido cargar el campo';else note('No se ha podido cargar el campo')})};")
rep("const go=(n,el)=>{","let goB=0;const go=(n,el)=>{")
# al empezar hoyo se preparan los siguientes; al acabarlo, se construye el que viene
rep("P={x:0,f:0,a:0,c};atTee();S.ph='intro';","P={x:0,f:0,a:0,c};atTee();prepara();S.ph='intro';")
rep("function endHole(){S.ph='end';","function endHole(){S.ph='end';construye();")
rep("for(const k in TL)TL[k].root.visible=ho&&TL[k]===C16;","for(const k in TL){const r=TL[k].root,v=ho&&TL[k]===C16;r.visible=v;if(v){if(r.parent!==world)world.add(r)}else if(r.parent)world.remove(r)}")

# ---------- flechas y líneas de antes ----------
rep("""<svg width="32" height="32" viewBox="0 0 32 32" fill="none" stroke="#16324a" stroke-width="5.600" stroke-linecap="round" stroke-linejoin="round"><path d="M16 26.500V6M7.500 14 16 5.500 24.500 14"/></svg>""",
"""<svg width="30" height="30" viewBox="0 0 30 30"><path d="M15 2.500 25 14h-6v13h-8V14H5z" fill="#16324a" stroke="#16324a" stroke-width="2" stroke-linejoin="round"/></svg>""")
rep("const aimL=copias(new T.SphereGeometry(1,14,10),new T.SphereGeometry(1.5,14,10),44,2);scene.add(aimL);",
"const aimL=new T.InstancedMesh(new T.PlaneGeometry(1,1).rotateX(-Math.PI/2),new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.95,depthWrite:false,fog:false}),44);aimL.frustumCulled=false;aimL.renderOrder=2;scene.add(aimL);")
rep("const aro=(a,b,c,o)=>{const m=flat(new T.RingGeometry(a,b,44),c),k=new T.Mesh(new T.RingGeometry(a-.13,b+.13,44),mBas(INK));m.material.fog=false;m.renderOrder=o+.5;k.renderOrder=o;m.add(k);scene.add(m);return m};\n","")
rep("const aimR=aro(.70,1,'#fffdf6',2),aimC=aro(.5,.95,'#ffc93c',3);aimR.gg=[[aimR.geometry,aimR.children[0].geometry],[new T.RingGeometry(.91,1,64),new T.RingGeometry(.86,1.05,64)]];",
"const aimR=flat(new T.RingGeometry(.72,1,40),'#ffffff',.95),aimC=flat(new T.RingGeometry(.55,1,32),'#ffc93c',1);aimR.renderOrder=2;aimC.renderOrder=3;aimR.material.fog=aimC.material.fog=false;scene.add(aimR,aimC);aimR.gg=[aimR.geometry,new T.RingGeometry(.88,1,64)];")
rep("const aimA=new T.Group();{const o=new T.Mesh(capsG(FLE,.31),mBas(INK,{depthTest:false})),m=new T.Mesh(capsG(FLE,.185),mBas('#ff5a3c',{depthTest:false}));o.renderOrder=6;m.renderOrder=6.5;aimA.add(o,m);scene.add(aimA)}",
"/* la flecha roja que bota donde cae la bola: un cono con la punta en el suelo */\nconst aimA=part(new T.ConeGeometry(1,2.2,14).rotateX(Math.PI),toon('#ff5a3c',{fog:false}),scene,.12);")
rep("{const q=aimR.gg[sty==='range'&&!mp?1:0];aimR.geometry=q[0];aimR.children[0].geometry=q[1];tumba(","{aimR.geometry=aimR.gg[sty==='range'&&!mp?1:0];tumba(")
cut("/* puntos hacia el objetivo: del mismo tamaño","const reachOf=c=>","""/* línea discontinua hacia el objetivo, acostada en el suelo. El cono marca dónde bota */
function aimDots(){const D=aimL.D,mp=aimL.mp,sty=ST();if(!D)return;aimA.s=aimA.D*(S.cd?.011:.0125)+(S.cd?.05:0);if(kGv>.5){gvDots();return}const n=mp?22:Math.min(44,Math.max(8,Math.round(D/(sty==='putt'?.24:.6))));
 for(let i=0;i<44;i++){if(i<n){const f=.3+(i+.5)/n*(D-.3),l=(D-.3)/n*.5,y=gs(0,-f),t=mp?0:Math.atan2(gs(0,-f-l*.5)-gs(0,-f+l*.5),l);pO.rotation.set(t,0,0);pO.position.set(0,y+(mp?1.2:.03+f*.0006),-f);pO.scale.set(mp?(zone==='range'?D:pinD())*.004+.5:.018+f*.0032,1,l)}else pO.scale.setScalar(0);pO.updateMatrix();aimL.setMatrixAt(i,pO.matrix)}
 aimL.instanceMatrix.needsUpdate=true}
""")
# lupa: la misma línea, vista desde arriba
cut("function gvDots(){const L=S.gl>.5?S.gl:pinD()","/* línea discontinua hacia","""function gvDots(){const L=S.gl>.5?S.gl:pinD(),n=12,W=2*LUP.l+10,l=W/n*.52,w=LUP.mpp*5;for(let i=0;i<44;i++){const f=L-1.4-(i+.5)/n*W;if(i<n&&f>.4){pO.rotation.set(Math.atan2(gs(0,-f-l*.5)-gs(0,-f+l*.5),l),0,0);pO.position.set(0,gs(0,-f)+.06,-f);pO.scale.set(w,1,l)}else pO.scale.setScalar(0);pO.updateMatrix();aimL.setMatrixAt(i,pO.matrix)}aimL.instanceMatrix.needsUpdate=true;aimA.s=LUP.mpp*9}
""")
rep("aimA.scale.set(aimA.s*(1.06-.08*q),aimA.s*(.92+.1*q),aimA.s);aimA.position.set(0,aimA.g+aimA.s*(.34+.36*q),-aimA.D)}","aimA.scale.setScalar(aimA.s);aimA.position.set(0,aimA.g+aimA.s*(1.25+.55*q),-aimA.D)}")
rep("aimA.quaternion.copy(cam.quaternion);","S.gv&&kGv>.4?aimA.quaternion.copy(cam.quaternion):aimA.quaternion.identity();")
# arco de altura: una cinta translúcida de color que se dibuja sola
cut("const ARN=46,arM=","/* aviso corto al parar la bola","""const ARN=46,arA=new Float32Array(ARN*2),arG=new T.BufferGeometry();arG.setAttribute('position',new T.BufferAttribute(new Float32Array(ARN*6),3));arG.setAttribute('t',new T.BufferAttribute(Float32Array.from({length:ARN*2},(_,i)=>(i>>1)/(ARN-1)),1));arG.setAttribute('e',new T.BufferAttribute(Float32Array.from({length:ARN*2},(_,i)=>i%2*2-1),1));{const ix=[];for(let i=0;i<ARN-1;i++)ix.push(i*2,i*2+1,i*2+2,i*2+1,i*2+3,i*2+2);arG.setIndex(ix)}
const arM=new T.Mesh(arG,new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,uniforms:{o:{value:0},k:{value:0},a:{value:new T.Color('#ffc93c')},b:{value:new T.Color('#ff5a3c')}},vertexShader:'attribute float t,e;varying float u,v;void main(){u=t;v=e;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:'uniform float o,k;uniform vec3 a,b;varying float u,v;void main(){float w=abs(v),e=fwidth(v)*1.2,c=1.-smoothstep(.34-e,.34+e,w),f=(1.-smoothstep(.34,1.,w))*.34;float al=max(c*.80,f)*o*smoothstep(0.,.05,u)*(1.-smoothstep(k-.02,k,u));gl_FragColor=vec4(mix(mix(a,b,u),vec3(1.),c*.18),al);}'}));arM.frustumCulled=false;arM.visible=false;arM.renderOrder=4;scene.add(arM);let arP=[],arT=0;
const ARC=[['#6fd3ff','#2f7fe6'],['#ffd75a','#ff9a3c'],['#ff9a5c','#f0386b']]; /* baja, centrada, alta */
function arc(){const c=club(),o=Golf.place(sh()?Golf.short(c,P.c&&TB?clamp(bsAt(pinD()),.05,1):1,0,0,0,cfg.hand,'mid'):Golf.shot(c,1,1,0,0,cfg.hand),c,bpos_);if(lieOn())lieFx(o,c);const q=Golf.launch(o,0),l=[];if(G)q.gnd=Golf.terrain(G,P.x,P.f,P.a);let n=0;while(!q.bounces&&!Golf.over(q)&&n++<4000){Golf.step(q,1/240);l.push([q.p[2],q.p[1],-q.p[0]])}
 arP=Array.from({length:ARN},(_,i)=>V(...l[Math.min(l.length-1,Math.round((i+1)/ARN*(l.length-1)))]));const K=ARC[bpos_>.2?2:bpos_<-.2?0:1];arM.material.uniforms.a.value.set(K[0]);arM.material.uniforms.b.value.set(K[1]);if(clock>arcT-1.65)arT=clock}
function arDib(){const u=arM.material.uniforms,p=arG.attributes.position.array,s=V(0,0,0),d=V(0,0,0);u.o.value=clamp((arcT-clock)/.35);u.k.value=1.02*ease(clamp((clock-arT)/.45))+.001;for(let i=0;i<ARN;i++){const q=arP[i];d.copy(arP[Math.min(ARN-1,i+1)]).sub(arP[Math.max(0,i-1)]);s.copy(cam.position).sub(q);const l=s.length();s.cross(d).normalize().multiplyScalar(Math.max(.012,l*.0085));p.set([q.x-s.x,q.y-s.y,q.z-s.z,q.x+s.x,q.y+s.y,q.z+s.z],i*6)}arG.attributes.position.needsUpdate=true}
""")
rep("if(arM.visible){arM.material.opacity=clamp((arcT-clock)/.350);arP.forEach((p,i)=>{pO.position.copy(p);pO.rotation.set(0,0,0);pO.scale.setScalar(cam.position.distanceTo(p)*.0042);pO.updateMatrix();arM.setMatrixAt(i,pO.matrix)});arM.instanceMatrix.needsUpdate=true}","if(arM.visible)arDib();")
open(F,'w',encoding='utf-8',newline='').write(s);print('117 ok',len(s))
