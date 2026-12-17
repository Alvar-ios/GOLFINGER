import json,re
s=open('p8.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# ---- datos: dos bloques de terreno dentro del mismo archivo
i=s.index('<script type="application/json" id="campo">');j=s.index('</script>',i)+9
s=s[:i]+s[i:j].replace('id="campo"','id="campoA"')+'\n<script type="application/json" id="campoB">'+open('campoB.json').read()+'</script>'+s[j:]
# ---- física: semirough segado de cada bloque
r("me.h16&&sd('in16',X,F)<0","me.h16&&!d.semi&&sd('in16',X,F)<0")
r("sd('fairway',X,F)>-3.2?'semi':'rough'}","sd('fairway',X,F)>-3.2||(d.semi&&sd('in16',X,F)>0)?'semi':'rough'}")
# ---- carga por bloques
a=s.index("let C16=null;const loadHole=");b=s.index("const hU={tA:")
s=s[:a]+"""const TL={},TB_={},loadTile=k=>TB_[k]??=(async()=>{const d=JSON.parse($('campo'+k).textContent),t=atob(d.data),u=new Uint8Array(t.length);for(let i=0;i<t.length;i++)u[i]=t.charCodeAt(i);
 const raw=new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer());return TL[k]=buildHole(d,raw)})().catch(e=>{delete TB_[k];throw e});
let C16=null; /* bloque en el que se está jugando */
"""+s[b:]
r("const hU={tA:{value:null},tB:{value:null},o:{value:new T.Vector4()},time:bU.time,haze:{value:HAZE},fg:{value:1},ih:{value:1}};","const hB={time:bU.time,haze:{value:HAZE},fg:{value:1}};")
r("hU.fg.value=1-kMap","hB.fg.value=1-kMap")
a=s.index("function buildHole(d,raw){");b=s.index("/* ---------- Estado ---------- */");f=s[a:b]
def q(x,y,n=1):
    global f
    assert f.count(x)==n,(f.count(x),x[:110]);f=f.replace(x,y)
q("function buildHole(d,raw){\n","function buildHole(d,raw){\n const eB=!!d.semi,hU={...hB,tA:{value:null},tB:{value:null},o:{value:new T.Vector4()},ih:{value:1},sm:{value:eB?1:0}};\n")
q("g={f,c:[0,385],R:17}","g={f,c:eB?[8,240]:[0,385],R:17}")
q("const xs=ax(d.x0,d.x0+d.w,[[-78,55],[79,97]]),fs=ax(d.f0,d.f0+d.h,[[105,142],[203,228],[350,424]])","const xs=ax(d.x0,d.x0+d.w,eB?[[-131,-74],[-14,45],[62,94],[128,207]]:[[-78,55],[79,97]]),fs=ax(d.f0,d.f0+d.h,eB?[[-194,-138],[0,54],[196,262]]:[[105,142],[203,228],[350,424]])")
q("return lerp(f.H(x,y),1.5,ease(k))","return lerp(f.H(x,y),eB?d.hz-3:1.5,ease(k))")
q("uniform float fg,ih;\n","uniform float fg,ih,sm;\n")
q("b.y=min(b.y,mix(99.,b.a,ih));","b.y=min(b.y,mix(99.,b.a,ih));")
q("c=mix(c,vec3(.35,.64,.27)*(1.+.07*(g3-.5)),in_(a.x,-3.2)*q);","c=mix(c,mix(vec3(.80,.73,.50),vec3(.70,.68,.42),g2),sm*.55*smoothstep(.40,.66,g1));c=mix(c,vec3(.35,.64,.27)*(1.+.07*(g3-.5)),max(in_(a.x,-3.2),sm*in_(b.a,(g3-.5)*.8))*q);")
q("*step(o.y+3.,w.y);","*step(o.y+3.,w.y)*step(w.y,o.y+o.w-3.);")
q("c=mix(c,mix(vec3(.50,.70,.40),vec3(.56,.75,.43),smoothstep(.4,.6,n(w*.02))),","c=mix(c,mix(mix(vec3(.50,.70,.40),vec3(.56,.75,.43),smoothstep(.4,.6,n(w*.02))),mix(vec3(.66,.66,.46),vec3(.57,.64,.40),smoothstep(.35,.65,n(w*.02))),sm*(1.-smoothstep(90.,240.,w.x))),")
q("if(X>-206&&F>-88)ob.push([X,F])","if(X>d.x0+4&&F>d.f0+7&&(!eB||X<d.x0+d.w-5&&F<d.f0+d.h-5))ob.push([X,F])")
q("if(X<-206||F<-90||f.sd('green',X,F)>-3)continue;if(f.sd('in16'","if(X<d.x0+4||F<d.f0+5||f.sd('green',X,F)>-3)continue;if(!eB&&f.sd('in16'")
q("pole=(l,c)=>{","pole=(l,c)=>{if(!l.length)return()=>{};")
q("g.set=n=>{f.h16=n===16?1:0;hU.ih.value=f.h16;","g.set=n=>{f.h16=n===16?1:0;hU.ih.value=f.h16;")
q(" /* muro de contención delante del green */\n {const a="," /* muro de contención delante del green */\n if(!eB){const a=")
x=f.index(" const tr=[[3,66,.8]");y=f.index(" {const n=tr.length,a=new T.InstancedMesh(");tree=f[x:y]
t2=tree.replace(" const tr=[["," const tr=[];if(!eB){tr.push([",1)
m=t2.index("]];\n");t2=t2[:m]+"]);"+t2[m+3:]
t2=t2.rstrip('\n')+"}else for(const[X,F,q]of d.tr)tr.push([X,F,clamp(q/2.3,.5,1.7)]);\n if(eB)for(let i=0;i<110;i++){const e=i%3,X=e?256+rnd()*170:110+rnd()*200,F=e?-290+rnd()*600:-272-rnd()*110;tr.push([X,F,.7+rnd()*.7])}\n"
f=f.replace(tree,t2)
q("const eB=!!d.semi","const eB=!!d.semi")
q("cs=['#3f9f49','#4fb052','#5c9a45','#2f8f4a','#7aa84c'].map(c=>new T.Color(c));\n tr.forEach(([X,F,k],i)=>{const y=at(X,F),","cs=(eB?['#4f8a45','#5d9a4c','#477f48','#6ba056','#3f7a44']:['#3f9f49','#4fb052','#5c9a45','#2f8f4a','#7aa84c']).map(c=>new T.Color(c)),low=eB?.72:1;\n tr.forEach(([X,F,k],i)=>{const y=at(X,F),")
q("O.position.y=y+3.9*k;O.scale.set(2.1*k,2.2*k,2.1*k);","O.position.y=y+3.9*k*low;O.scale.set((eB?2.5:2.1)*k,(eB?1.75:2.2)*k,(eB?2.5:2.1)*k);")
q("O.position.set(X+k*.5,y+5.6*k,-F+k*.3);O.scale.setScalar(1.4*k);","O.position.set(X+k*(eB?1.1:.5),y+5.6*k*low,-F+k*.3);O.scale.setScalar((eB?1.5:1.4)*k);")
q(" /* matas altas en el rough */\n",""" /* bloque B: la tapia del Monte de El Pardo, el matorral de la foto, el refugio y la caseta */
 if(eB){const w=[[-22,296],[-40,268],[-53,252],[-84,223],[-109,168],[-132,121],[-150,79],[-173,29],[-183,0],[-169,-32],[-153.5,-67],[-136,-98],[-100,-126],[-61,-153],[-23,-180],[16,-205],[54,-230],[89,-250]],L=[];
  for(let i=0;i<w.length-1;i++){const a=w[i],b=w[i+1],l=Math.hypot(b[0]-a[0],b[1]-a[1]),n=Math.max(1,Math.round(l/4)),ux=(b[0]-a[0])/l,uf=(b[1]-a[1])/l;for(let j=0;j<n;j++){const k=(j+.5)/n,X=lerp(a[0],b[0],k)+uf*1.8,F=lerp(a[1],b[1],k)-ux*1.8;L.push([X,F,Math.atan2(uf,ux),l/n])}}
  const m=new T.InstancedMesh(new T.BoxGeometry(1,2.5,.55),toon('#c9a880'),L.length),c=new T.InstancedMesh(new T.BoxGeometry(1,.22,.8),toon('#a8875f'),L.length);L.forEach(([X,F,a,l],i)=>{const y=f.H(X,F);O.rotation.set(0,a,0);O.scale.set(l+.15,1,1);O.position.set(X,y+.85,-F);O.updateMatrix();m.setMatrixAt(i,O.matrix);O.position.y=y+2.15;O.updateMatrix();c.setMatrixAt(i,O.matrix)});m.frustumCulled=c.frustumCulled=false;root.add(m,c);
  const bu=d.bu.map(b=>[b[0],b[1],b[2]]);for(let i=0;bu.length<d.bu.length+150&&i<3000;i++){const F=58+rnd()*146,X=-63+rnd()*26;if(f.surf(X,F)==='rough'&&f.sd('path',X,F)<-1.5&&f.sd('fairway',X,F)<-4)bu.push([X,F,.4+rnd()*.5])}
  const s=new T.InstancedMesh(new T.IcosahedronGeometry(1,1),toon('#ffffff'),bu.length),bc=['#6f9a4d','#7da653','#5f8d4a','#94ac58'].map(c=>new T.Color(c));bu.forEach(([X,F,q],i)=>{O.rotation.set(0,rnd()*6,0);O.scale.set(q,q*.8,q*.92);O.position.set(X,f.H(X,F)+q*.42,-F);O.updateMatrix();s.setMatrixAt(i,O.matrix);s.setColorAt(i,bc[rnd()*4|0])});s.frustumCulled=false;root.add(s);
  const hut=(X,F,w,l,h,rot,roof,wall)=>{const o=new T.Group();for(const i of [-1,1])for(const j of [-1,1])part(new T.CylinderGeometry(.11,.11,h,6),'#8a5a3c',o).position.set(i*w*.42,h/2,j*l*.42);if(wall)part(new T.BoxGeometry(w*.8,h,l*.8),wall,o).position.y=h/2;const r=part(new T.ConeGeometry(.72,1,4),roof,o);r.rotation.y=Math.PI/4;r.scale.set(w*1.1,h*.62,l*1.1);r.position.y=h*1.3;o.position.set(X,f.H(X,F),-F);o.rotation.y=rot;root.add(o)};
  hut(-47,-60,5,5,2.5,.5,'#8aa3b5');hut(75,-128,8,7,3,-.6,'#c96f4a','#f4efe2')}
 /* matas altas en el rough */
""")
q("const X=-130+rnd()*265,F=-80+rnd()*520;","const X=eB?-178+rnd()*400:-130+rnd()*265,F=eB?-225+rnd()*520:-80+rnd()*520;")
q(" house(-48,469,"," if(eB){house(206,-224,26,16,7,.5,'#f4efe2','#8aa3b5');house(182,-236,16,14,6,.5,'#f3e3c3','#c96f4a')}else{house(-48,469,")
q("house(124,70,46,26,7,-.62,'#f4efe2','#3fa79a');","house(124,70,46,26,7,-.62,'#f4efe2','#3fa79a')}")
q("wi=new T.InstancedMesh(new T.BoxGeometry(2.6,2.2,l+.3),toon('#5aa9c9'),n*Math.floor(hh/4.5))","wi=new T.InstancedMesh(new T.BoxGeometry(2.6,2.2,l+.3),toon('#5aa9c9'),Math.max(1,n*Math.floor(hh/4.5)))")
s=s[:a]+f+s[b:]
# ---- horizonte por bloque
r("hills2.visible=clouds2.visible=false;world.add(hills2,clouds2);","hills2.visible=clouds2.visible=false;const hills3=hills.clone(),hills4=hills.clone();hills3.rotation.y=Math.PI/2;hills4.rotation.y=-Math.PI/2;hills3.position.set(-20,4,0);hills4.position.set(90,4,0);hills3.visible=hills4.visible=false;world.add(hills2,clouds2,hills3,hills4);")
r("if(C16)C16.root.visible=ho;hills.position.z=ho?-560:0;hills.position.x=ho?-40:0;hills.position.y=ho?4:0;","const tB=ho&&HO.tile==='B';for(const k in TL)TL[k].root.visible=ho&&TL[k]===C16;hills.position.set(ho?tB?0:-40:0,ho?tB?16:4:0,ho?tB?-390:-560:0);hills2.position.set(tB?0:-60,tB?16:4,tB?190:40);hills3.visible=hills4.visible=tB;hills3.position.y=hills4.position.y=14;balloon.position.x=tB?-190:-62;balloon.position.z=tB?-470:-250;balloon.h=tB?120:58;")
r('balloon.position.y=58+Math.sin(clock*.5)*2.5','balloon.position.y=(balloon.h||58)+Math.sin(clock*.5)*2.5')
# ---- hoyos
r("const HOLES={\n 16:{par:5,","""const HOLES={
 13:{tile:'B',par:4,hcp:13,txt:'Hándicap 13. Corto y cuesta arriba, con el green detrás de cuatro búnkeres.',card:[256,296,302,320],tees:[[-27,32],[-46.5,-4],[-48.6,-10],[-64,-34]],gc:[9,241],T:10.5,
  CL:[[-2,102],[4,112],[12,126],[20,140],[28,155],[36,170],[46,184],[56,197],[60,208]],
  fly:[[-84,-74,9],[-60,-14,8],[-22,50,11],[18,118,13],[44,168,12],[52,204,10],[38,232,8],[16,268,6.5]]},
 14:{tile:'B',par:3,hcp:17,txt:'Hándicap 17. El par 3 más largo, cuesta abajo y pegado a la tapia de El Pardo.',card:[127,166,185,221],tees:[[-65.2,145],[-53,187],[-41.5,205],[-31.5,231]],gc:[-104,25],T:8.5,
  CL:[[-95,46],[-104,25]],
  fly:[[-18,268,11],[-38,216,9],[-56,166,11],[-74,118,12],[-88,78,10],[-92,46,8],[-118,6,6.5]]},
 15:{tile:'B',par:4,hcp:11,txt:'Hándicap 11. Salida en alto, cuesta abajo. A la derecha y detrás del green, fuera de límites.',card:[305,348,362,378],tees:[[-94.5,-70],[-121,-33],[-131.5,-17],[-143,-8.5]],gc:[183,-174],T:12,
  CL:[[-30,-110],[-12,-114],[5,-124],[22,-136],[40,-150],[58,-164],[74,-174],[92,-178],[110,-178],[128,-184],[142,-191]],
  fly:[[-166,14,10],[-132,-22,9],[-84,-74,13],[-22,-110,14],[36,-142,14],[84,-172,12],[132,-192,10],[168,-196,8],[206,-184,6.5]]},
 16:{par:5,""")
for n in (17,18):r(f"\n {n}:{{par:",f"\n {n}:{{tile:'A',par:")
r("\n 16:{par:5,","\n 16:{tile:'A',par:5,")
r("let HO=HOLES[16],HN=16,FLY=null;const RND={all:0,sc:[]};","const HL=[13,14,15,16,17,18],PAR=HL.reduce((a,h)=>a+HOLES[h].par,0);let HO=HOLES[16],HN=16,FLY=null;const RND={all:0,sc:[]};")
r("HO=HOLES[HN];C16.c=HO.gc;","HO=HOLES[HN];C16=TL[HO.tile];C16.c=HO.gc;")
r("const last=RND.all&&HN===18;if(RND.all){RND.sc[HN-16]=n;const p=[5,3,4],g=RND.sc.reduce((a,b)=>a+b,0),q=RND.sc.reduce((a,b,i)=>a+b-p[i],0);","const last=RND.all&&HN===18;if(RND.all){RND.sc[HL.indexOf(HN)]=n;const g=RND.sc.reduce((a,b)=>a+b,0),q=RND.sc.reduce((a,b,i)=>a+b-HOLES[HL[i]].par,0);")
r("[16,17,18].map((h,i)=>`<div>","HL.map((h,i)=>`<div${h===HN?' class=\"now\"':''}>")
r("<small>Total</small><b class=\"big\">${g}</b></div>`;","<small>Total</small><b class=\"big\">${g}</b></div>`;if(!last)t=`Hoyo ${HN} en ${n}. Vas ${q?toPar(q):'al par'} tras ${RND.sc.length} ${RND.sc.length===1?'hoyo':'hoyos'}.`;")
r("const rk='r3'+cfg.tee","const rk='r6'+cfg.tee")
r("const again=()=>{if(RND.all){if(HN<18)startHole(HN+1);else{RND.sc=[];startHole(16)}}else startHole(HN)};","""/* abre un hoyo cuando su terreno está listo; en la vuelta completa, el siguiente bloque se prepara por adelantado */
const go=(n,el)=>{const k=HOLES[n].tile,f=()=>wipe(()=>{startHole(n)});if(TL[k]){f();return}if(el)el.textContent='Cargando el campo';loadTile(k).then(()=>{if(el)bests();f()}).catch(()=>{if(el)el.textContent='No se ha podido cargar el campo'})};
const again=()=>{if(!RND.all){go(HN);return}if(HN<18)go(HN+1);else{RND.sc=[];go(HL[0])}};""")
r("for(const h of [16,17,18]){","for(const h of HL){")
r("const b=cfg['r3'+(cfg.tee||'amarillas')];$('h3').textContent=b?'Par 12. Tu mejor vuelta: '+b:'Par 12, con tarjeta'}","const b=cfg['r6'+(cfg.tee||'amarillas')];$('h3').textContent=`Par ${PAR}`+(b?'. Tu mejor vuelta: '+b:', con tarjeta')}")
r("$('eA').onclick=()=>{tock();wipe(again)};","$('eA').onclick=()=>{tock();again()};")
a=s.index("document.querySelectorAll('[data-h]')");b=s.index("\n",a)
s=s[:a]+"document.querySelectorAll('[data-h]').forEach(q=>q.onclick=()=>{if(wiping)return;tock();const h=q.dataset.h;RND.all=h==='all'?1:0;RND.sc=[];go(RND.all?HL[0]:+h,$('h3'))});"+s[b:]
# ---- menú
r('<b class="big">Los tres seguidos</b><small id="h3">Par 12, con tarjeta</small>','<b class="big">Los seis seguidos</b><small id="h3">Par 23, con tarjeta</small>')
r('<div id="hs"><button','<div id="hs">'+''.join(f'<button class="pill" data-h="{h}"><b class="big">{h}</b><small id="h{h}">Par {p}</small></button>' for h,p in ((13,4),(14,3),(15,4)))+'<button')
r("#eR{display:grid;grid-template-columns:repeat(4,1fr)","#eR .now{background:#dff3ff}#eR{display:grid;grid-template-columns:repeat(6,1fr) 1.35fr")
r("gap:6px;margin-top:10px;text-align:center}#eR[hidden]","gap:5px;margin-top:10px;text-align:center}#eR[hidden]")
s=s.replace("Hoyos 16, 17 y 18","Hoyos 13 a 18").replace("los hoyos 16, 17 y 18","los hoyos 13 a 18")
# ---- carga tras pintar el menú
r("requestAnimationFrame(loop);\nwindow.lab=","requestAnimationFrame(loop);\nsetTimeout(()=>loadTile('B').catch(()=>{}).then(()=>setTimeout(()=>loadTile('A').catch(()=>{}),250)),350);\nwindow.lab=")
r("loadHole,get lie()","loadTile,TL,HL,get lie()")
open('p9.html','w').write(s);print(len(s))
print([m for m in re.findall(r'.{40}16, 17.{40}',s)][:6])
