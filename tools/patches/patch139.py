"""139: Pebble Beach (hoyos 401-418), SIN PUBLICAR: sale en Jugar con el interruptor «pb» del modo pruebas. Valderrama entra también en el modo pruebas («va»)
como un campo más de Jugar (los 3 toques de Ajustes siguen igual). Datos y scripts en tools/pebble/; teselas y alrededores en campos/pb/.
No cambia nada de los campos publicados. Uso: python3 tools/patches/patch139.py index.html"""
import sys,os,json,re
f=sys.argv[1];s=open(f,encoding='utf-8').read();AQ=os.path.dirname(os.path.abspath(__file__));P=lambda n:open(os.path.join(AQ,'p139',n),encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
# ---------- física: capa de roca y acantilado (zona roja). La bola que se para ahí, penalidad y dropaje por donde entró
R(";for(let i=0;i<N;i++){if(i%W)q[i]+=q[i-1];z[i]=q[i]*.002}\n",";for(let i=0;i<N;i++){if(i%W)q[i]+=q[i-1];z[i]=q[i]*.002}\n if(d.pb){o+=2*N;const a=S.mar=new Uint8Array(N);for(let i=0;i<N;i++)a[i]=(i%W?a[i-1]:0)+raw[o+i]}\n")
R("const me={h16:0,d,S,sd,hg,hr,wet,lvl,","const roca=(X,F)=>!!S.mar&&sd('mar',X,F)>0&&sd('green',X,F)<0&&sd('tee',X,F)<0&&sd('path',X,F)<0&&sd('bunker',X,F)<0,playa=(X,F)=>!!S.mar&&sd('mar',X,F)>0&&sd('bunker',X,F)>0;\n const me={h16:0,d,S,sd,hg,hr,wet,lvl,roca,playa,roja:(X,F)=>wet(X,F)||roca(X,F)||playa(X,F),")
R(":sd('green',X,F)>-1.6?'fringe':sd('water'",":sd('green',X,F)>-1.6?'fringe':S.mar&&sd('mar',X,F)>0?'stone':sd('water'")
R("return{h:h-h0,hf:gx*s+gf*c,hr:gx*c-gf*s,k}};","return{h:h-h0,hf:gx*s+gf*c,hr:gx*c-gf*s,k,r:k==='stone'&&q.S.mar?1:0}};")
R("t.wet=(pf,pr)=>q.wet(...at(pf,pr))","t.wet=(pf,pr)=>q.roja(...at(pf,pr))")
R("if(s<=d&&hold&&C<=.25){b.v=[0,0,0];b.mode='stop';b.ev={type:'stop'}}","if(s<=d&&hold&&C<=.25){b.v=[0,0,0];b.mode=g.r?'water':'stop';if(g.r)b.roca=1;b.ev={type:'stop'}}")
R("const windNew=()=>{const v=Math.min(32,Math.max(3,15*Math.sqrt(-Math.log(1-Math.random()*.985)))),q=Math.random(),d=","const windNew=mar=>{const v=Math.min(32,Math.max(mar?7:3,(mar?18:15)*Math.sqrt(-Math.log(1-Math.random()*.985)))),q=Math.random(),d=mar?(q<.75?112+gauss()*20:q<.9?25+gauss()*24:Math.random()*360):")
i=s.index("function startHole(n){");j=s.index('\n',i);l=s[i:j];assert l.count("Golf.windNew()")>=1,l[:200];s=s[:i]+l.replace("Golf.windNew()","Golf.windNew(HN>400)")+s[j:]
R("if(b.mode==='water'){res.out='water';RD.n++;e.to='Agua, +1';","if(b.mode==='water'&&b.roca){res.out='water';RD.n++;e.to='Rocas, +1';res.msg=LX('A las rocas, zona roja: un golpe de penalidad. Dropas por donde entró.','In the rocks, red penalty area: one stroke. You drop where it went in.');word(LX('¡A las rocas!','On the rocks!'));return}\n if(b.mode==='water'){res.out='water';RD.n++;e.to='Agua, +1';")
R("if(G.f.out(X,F)||G.f.sd('water',X,F)>-4.4||","if(G.f.out(X,F)||G.f.sd('water',X,F)>-4.4||G.f.S.mar&&G.f.sd('mar',X,F)>-1.4||")
R("&&!(b&&b.mode==='water')&&!(EX&&EX.boom)","&&!(b&&b.mode==='water'&&!b.roca)&&!(EX&&EX.boom)")
R("const k=G.f.surf(...q);res.k=k;e.to=WHERE[k].replace(","const k=G.f.surf(...q),W_=G.f.playa(...q)?LX('En la playa','On the beach'):WHERE[k];res.k=k;e.to=W_.replace(")
R("res.msg=(res.keep?res.msg+' ':'')+WHERE[k]+', a '","res.msg=(res.keep?res.msg+' ':'')+W_+', a '")
# la playa es zona roja, pero se puede jugar: se elige
R("let t=[q[0],q[1]];if(o==='water')","let pd=null;if(!o&&was.mode==='stop'&&G.f.playa(...q)){b=was;pd=dropAt();b=null;setTimeout(()=>playaBox(pd),650)}let t=[q[0],q[1]];if(o==='water')")
R("function holeNext(){",P('playa.js')+"function holeNext(){")
# ---------- teselas
R("TDIR=k=>k[0]==='K'?'cc'","TDIR=k=>k[0]==='M'?'pb':k[0]==='K'?'cc'")
R("bajaTile=k=>TR_[k]??=(async()=>{const d=","bajaTile=k=>TR_[k]??=(async()=>{const q_=k[0]==='M'?marBaja():0,d=")
R("d.data=null;\n","d.data=null;await q_;\n")
R("let C16=null; /* bloque en el que se está jugando */","let C16=null; /* bloque en el que se está jugando */\n"+P('alrededor.js')+P('vida.js'))
# ---------- plantas: ciprés de Monterey, uña de gato y hierba dorada. Sin nieve: allí no nieva
R("if(XM&&snow&&n.y>.66)","if(XM&&!VB.n&&snow&&n.y>.66)")
a="'#c23a83','#f59ac6',.26)])]];";assert s.count(a)==1
s=s.replace(a,a[:-2]+""",
  /* ciprés de Monterey: tronco claro y torcido, copa en capas planas peinada por el viento del mar */
  [J([[cy(.085,.17,.80,6),'#85786a','#a89a88',[0,0,0],[1,1,1],[0,0,-.26]],up_(.40,.06,.70,.70,.065,'#988a79'),up_(-.16,-.10,.62,.86,.06,'#988a79'),up_(.16,.26,.66,.74,.05,'#988a79'),up_(.30,-.24,.70,.66,.05,'#988a79'),...crown([[.26,1.34,.02,.88,.19,.68],[-.36,1.50,.10,.56,.18,.50],[.46,1.66,-.12,.74,.20,.58],[.02,1.88,.10,.62,.20,.50],[.34,2.08,-.02,.46,.15,.38]],'#1f4030','#5d8a49',.24)]),
   J([[cy(.08,.16,1.0,5),'#8d8071','#a89a88',[0,0,0],[1,1,1],[0,0,-.2]],...crown([[.16,1.42,0,.94,.24,.76],[.12,1.80,.02,.76,.26,.62],[.26,2.08,0,.44,.15,.38]],'#1f4030','#5d8a49',.22)])]];""")
R("15:[.10,.7,[[1.2,.84,.52,.8]]]};","15:[.10,.7,[[1.2,.84,.52,.8]]],16:[.12,.9,[[1.72,.98,.48,1.05]]]};")
i=s.index("/* romero */ J([");j=s.index("];\n",i);s=s[:j]+""",
  /* uña de gato, en flor */ J([[I1,'#5f8238','#a3b84a',[0,.10,0],[1,.17,.92],[0,0,0],.34,1],[oc,'#8f4a35','#c98552',[.46,.09,.30],[.62,.15,.52],[0,1,0],0,1],...bloom(9,.92,.15,.13,['#ff4fa8','#ff8ccb','#ffe14a'],.15,.25,'#fff3a0')]),
  /* hierba dorada de los bordes */ J([...[...Array(8)].map((_,i)=>blade(.30+.10*(i%3),.06,.95+.22*(i%2),.42,'#a89344','#ecd98e',i*.8,0,.05,2))])"""+s[j:]
R("function vaDeco(d,f,root,at){\n const V_=VG.g??=VB(),","function vaDeco(d,f,root,at){\n VB.n=d.pb?1:0;const V_=VG[d.pb?'n':'g']??=VB(),")
R("const k=g(i*6+4);o.push([g(i*6)/10,g(i*6+2)/10,(k&255)/10,k>>8&15,k>>12&1])","const k=g(i*6+4);o.push(d.pb?[g(i*6)/10,g(i*6+2)/10,(k&255)/10,(k>>8&15)|(k>>13&1)<<4,k>>12&1,(k>>13&1)?rnd()*1.3-.95:undefined,undefined,undefined,[undefined,.76,1.3,1.62][k>>14&3]]:[g(i*6)/10,g(i*6+2)/10,(k&255)/10,k>>8&15,k>>12&1])")
R("['#ff86b8','#ffe27a'],['#ffffff','#ffc93c']];\n if(!XM)for(","['#ff86b8','#ffe27a'],['#ffffff','#ffc93c'],['#ff8f1f','#ffd23f']];\n if(!XM||d.pb)for(")
R("f.sd('tee',X,F)>-2)continue;const a=n2(X*.055+3,F*.055);if(a<.40)continue;const p=","f.sd('tee',X,F)>-2||d.pb&&(f.sd('mar',X,F)<-2.9&&f.sd('inb',X,F)>9))continue;const a=n2(X*.055+3,F*.055);if(a<.40)continue;const p=d.pb?rnd()<.8?6:rnd()<.5?3:1:")
R("cell(X,F).fl.push([X,F,1.05+rnd()*.85,Math.min(5,p|0)])","cell(X,F).fl.push([X,F,1.05+rnd()*.85,Math.min(6,p|0)])")
R("k==='7'||k==='8'?vMatD:vMat","k==='7'||k==='8'||k==='11'?vMatD:vMat")
R("},farK={},farC=(V_,k)=>farK[k]??=","},farK={},farC=(V_,k)=>farK[k+(VB.n?'n':'')]??=") if s.count("},farK={},farC=(V_,k)=>farK[k]??=") else R("farK={},farC=(V_,k)=>farK[k]??=","farK={},farC=(V_,k)=>farK[k+(VB.n?'n':'')]??=")
R(" if(XM)for(const c of cells.values()){const L=[];"," if(XM&&!d.pb)for(const c of cells.values()){const L=[];")
R(" if(d.va&&!d.cc){\n"," if(d.pb)an.push(...pbDeco(d,f,root,at,V_));\n if(d.va&&!d.cc&&!d.pb){\n")
R("  for(const a of an)a()}}","  for(const a of an)a(e)}}")
# ---------- terreno
R("KK:301,KL:303,KM:310,KN:313}[d.id]","KK:301,KL:303,KM:310,KN:313,MA:401,MB:404,MC:406,MD:414,ME:409,MF:411}[d.id]")
R("ex:{value:eD?2000:eC?-60:90}};","ex:{value:eD?2000:eC?-60:90}};if(d.pb)Object.assign(hU,{xm:{value:0},tC:{value:MR.t[0]},tD:{value:MR.t[1]},og:{value:new T.Vector2(...d.o)},hz_:{value:d.hz}});")
R("hU.o.value.set(d.x0,d.f0,d.w,d.h);","hU.o.value.set(d.x0,d.f0,d.w,d.h);root.mar=hU.tA;")
R("const ax=(a,b,fine,ext)=>{const o=[a-900,a-420,a-190,a-80,a-30];","const ax=(a,b,fine,ext)=>{const o=d.pb?[a-22,a-8]:[a-900,a-420,a-190,a-80,a-30];")
R("o.push(b,b+30,b+80,b+190,b+420,b+900);return o}","o.push(...(d.pb?[b,b+8,b+22]:[b,b+30,b+80,b+190,b+420,b+900]));return o}")
R("k=clamp(Math.hypot(X-x,F-y)/190);return lerp(","k=clamp(Math.hypot(X-x,F-y)/190);if(d.pb)return k?lerp(f.hr(x,y)[0],marZ(X+d.o[0],F+d.o[1])+d.hz,clamp(k*190/12)):f.hr(x,y)[0];return lerp(")
R("vertexShader:'attribute vec2 slope;varying vec2 w,sl;varying float d;void main(){w=vec2(position.x,-position.z);sl=slope;vec4 m=modelViewMatrix*vec4(position,1.);d=-m.z;gl_Position=projectionMatrix*m;}',\n fragmentShader:`precision highp float;varying vec2 w,sl;varying float d;uniform sampler2D tA,tB,rz;","defines:d.pb?{MAR:1}:{},vertexShader:'attribute vec2 slope;varying vec2 w,sl;varying float d,wy;void main(){w=vec2(position.x,-position.z);wy=position.y;sl=slope;vec4 m=modelViewMatrix*vec4(position,1.);d=-m.z;gl_Position=projectionMatrix*m;}',\n fragmentShader:`precision highp float;varying vec2 w,sl;varying float d,wy;\n#ifdef MAR\nuniform sampler2D tC,tD;uniform vec2 og;uniform float hz_,time;\n#endif\nuniform sampler2D tA,tB,rz;")
R("lH.defines={HOYO:1};","lH.defines={...lM.defines,HOYO:1};")
R("  float q=in_(b.y,0.);vec3 ob=mix(mix(","""#ifdef MAR
  /* Pebble: el suelo sale de la foto pasada a manchas; roca con vetas donde hay acantilado y arena mojada junto al agua */
  vec2 W=w+og;vec3 pt=texture2D(tC,(W+100.*vec2(1.,1.5))/vec2(2500.,2050.)+(vec2(n(w*.35),n(w*.35+19.))-.5)*.0013).rgb;float pl=smoothstep(.72,.82,pt.b)*step(.9,pt.r),gk=smoothstep(.04,.14,pt.g-max(pt.r,pt.b)),hs=wy-hz_,rkk=0.;vec3 rkc=c;
  {c=pt*(1.+(.15*(g3-.5)*(1.-smoothstep(70.,300.,d))+.10*(g2-.5)+.12*(n(w*7.)-.5)*near)*(1.-pl));c=mix(c,c*vec3(1.16,1.06,.80),gk*smoothstep(.52,.76,g1*.7+g2*.3)*.55);c=mix(c,vec3(.80,.76,.44),gk*step(.82,n(w*3.3))*.22*(1.-smoothstep(25.,90.,d)));
   float ti=texture2D(tD,(W+100.*vec2(1.,1.5))/vec2(2500.,2050.)).g*100.,rk=smoothstep(.50,.92,length(sl));c=mix(c,c*vec3(.86,.84,.74),rk*smoothstep(38.,85.,ti));rk*=1.-smoothstep(38.,85.,ti);float ve=n(vec2((w.x+w.y)*.20+n(w*.3)*1.4,hs*1.25)),gr_=n(vec2(w.x*.9+w.y*.4,hs*.35));vec3 ro=mix(vec3(.86,.73,.53),vec3(.63,.51,.39),smoothstep(.30,.70,ve));ro=mix(ro,ro*.80,smoothstep(.60,.72,gr_)*.7);rkc=ro;rkk=rk*(1.-smoothstep(24.,44.,hs))*(1.-smoothstep(-5.,-2.6,a.y))*(1.-smoothstep(-4.6,-2.4,b.z));c=mix(c,ro,rkk);
   float moj=(1.-smoothstep(.35,1.15,hs+.22*sin(time*.85+n(W*.07)*8.)));c=mix(c,c*mix(vec3(.66,.62,.60),vec3(.80,.74,.64),pl),moj);}
#endif
  float q=in_(b.y,0.);vec3 ob=mix(mix(""")
R("if(cc>.5)fw=mix(vec3(.42,.76,.28),vec3(.56,.86,.34),st(dot(w,sd),12.));}","if(cc>.5)fw=mix(vec3(.42,.76,.28),vec3(.56,.86,.34),st(dot(w,sd),12.));\n#ifdef MAR\nfw=mix(vec3(.37,.73,.27),vec3(.54,.86,.35),st(dot(w,sd)*.8+dot(w,vec2(-sd.y,sd.x))*.6,9.)*.5+st(dot(w,sd)*.8-dot(w,vec2(-sd.y,sd.x))*.6,9.)*.5);\n#endif\n}")
R("  /* camino y muro de piedra del lago */\n","#ifdef MAR\nc=mix(c,rkc,rkk);\n#endif\n  /* camino y muro de piedra del lago */\n")
R("c=mix(c,vec3(.93,.86,.70)*(1.+.05*(g3-.5)),in_(b.x,0.));","c=mix(c,vec3(.93,.86,.70)*(1.+.05*(g3-.5)),in_(b.x,0.));\n#ifdef MAR\nc=mix(c,vec3(.74,.73,.72)*(1.+.05*(g3-.5)),in_(b.x,-.35));vec3 pr=c;\n#endif\n")
R("st(w.y+.25*sin(w.x*2.1),.55)*near+.5*(1.-near)),in_(a.w,0.));c*=1.-.14*in_(a.w,0.)*(1.-in_(a.w,.7));","st(w.y+.25*sin(w.x*2.1),.55)*near+.5*(1.-near)),in_(a.w,0.));c*=1.-.14*in_(a.w,0.)*(1.-in_(a.w,.7));\n#ifdef MAR\nc=mix(c,pr,pl);\n#endif\n")
R("c=mix(c,vec3(.92,.25,.2),ln(a.z,-rm-.7,.06)*q*(1.-iz));","\n#ifndef MAR\nc=mix(c,vec3(.92,.25,.2),ln(a.z,-rm-.7,.06)*q*(1.-iz));\n#endif\n")
R("  vec2 oo=max(abs(uv-.5)-.49,0.)*o.zw;c=mix(c,mix(","\n#ifndef MAR\n  vec2 oo=max(abs(uv-.5)-.49,0.)*o.zw;c=mix(c,mix(")
R("smoothstep(.34,.66,sf))*smoothstep(0.,45.,length(oo)));","smoothstep(.34,.66,sf))*smoothstep(0.,45.,length(oo)));\n#endif\n")
R("const HFOG='c=mix(c,haze,smoothstep(180.,760.,d)*.9*fg);';","const HFOG='\\n#ifdef MAR\\nc=mix(c,haze,smoothstep(420.,4600.,d)*.80*fg);\\n#else\\nc=mix(c,haze,smoothstep(180.,760.,d)*.9*fg);\\n#endif\\n';")
R(" for(const[a,b_,c_,e_,y]of d.waters){"," for(const[a,b_,c_,e_,y]of d.pb?[]:d.waters){")
R(" for(const A of d.ar||[]){acc=6;"," if(d.pb){ob.push(...d.ob);red.push(...d.red)}\n for(const A of d.ar||[]){acc=6;")
R("g.set=n=>{if(d.cc){const h=HOLES[n]","g.set=n=>{if(d.cc||d.pb){const h=HOLES[n]")
R("(d.cc?['#d9c871','#b9bd5a','#e4d183','#9cb24e','#cdbd66']:","(d.pb?['#6fae45','#8cc04e','#c9c062','#5c9c40','#d9c871']:d.cc?['#d9c871','#b9bd5a','#e4d183','#9cb24e','#cdbd66']:")
R("if(XM&&!eP&&!eV)g.men=","if(XM&&!eP&&!eV&&!d.pb)g.men=")
R("q.un.visible=D<(map?0:120)","q.un.visible=D<(map?0:d.pb?92:120)")
R("  c=mix(c,vec3(.27,.53,.22),in_(a.w,-.75));","\n#ifdef MAR\nc=mix(c,vec3(.27,.53,.22),in_(a.w,-.75)*in_(b.a,-.7));\n#else\n  c=mix(c,vec3(.27,.53,.22),in_(a.w,-.75));\n#endif\n")
# ---------- cielo, distancia y cámara
R("{const s=new T.Mesh(new T.SphereGeometry(1400,24,16)","let CIELO=null;{const s=CIELO=new T.Mesh(new T.SphereGeometry(1400,24,16)")
R("scene.fog.near=ho?180:120;scene.fog.far=ho?800:620;","scene.fog.near=ho?fogN():120;scene.fog.far=ho?fogF():620;cam.far=marH()?9000:2600;if(NEV)NEV.visible=!marH();CIELO.rotation.y=marH()?2.52:0;")
R("if(zone==='hole'){scene.fog.near=180+kMap*3000;scene.fog.far=800+kMap*6000}","if(zone==='hole'){scene.fog.near=fogN()+kMap*3000;scene.fog.far=fogF()+kMap*6000}")
R("scene.fog.near=180;scene.fog.far=800;","scene.fog.near=fogN();scene.fog.far=fogF();",2)
R("const v=ho&&'VK'.includes(HO.tile[0]),hz=v?C16.f.d.hz:0;","const v=ho&&'VKM'.includes(HO.tile[0]),hz=v?C16.f.d.hz:0;")
R("balloon.visible=kMap<.05&&!POP.hid;","balloon.visible=kMap<.05&&!POP.hid&&!marH();")
R("c*=1.+clamp(dot(sl,vec2(.62,-.78))*1.55,-.30+.18*xm*smoothstep(.50,.80,min(c.r,c.b)),.24)*(1.-.62*in_(a.w,0.));","\n#ifdef MAR\nc*=1.+clamp(dot(sl,vec2(.62,-.78))*1.45,-.20,.22)*(1.-.62*in_(a.w,0.));\n#else\nc*=1.+clamp(dot(sl,vec2(.62,-.78))*1.55,-.30+.18*xm*smoothstep(.50,.80,min(c.r,c.b)),.24)*(1.-.62*in_(a.w,0.));\n#endif\n")
R("const snowU={time:{value:0}","let NEV=null;const snowU={time:{value:0}")
R("m.frustumCulled=false;m.renderOrder=5;scene.add(m)}","m.frustumCulled=false;m.renderOrder=5;scene.add(m);NEV=m}")
# ---------- hoyos y recorridos
H=json.loads(P('hoyosM.json'))
R("const HOLES={\n","const HOLES={\n"+',\n'.join(f'{k}:'+json.dumps(H[k],ensure_ascii=False,separators=(',',':')) for k in sorted(H))+',\n')
R("l:'los 18 hoyos del Club de Campo'}},CCM=","l:'los 18 hoyos del Club de Campo'},s:{hs:HL.slice(0,9).map(h=>h+400),k:'rS',n:'Pebble Beach 1 a 9',l:'los primeros nueve de Pebble Beach'},t:{hs:HL.slice(9).map(h=>h+400),k:'rT',n:'Pebble Beach 10 a 18',l:'los segundos nueve de Pebble Beach'},u:{hs:HL.map(h=>h+400),k:'rU',n:'Pebble Beach 18 hoyos',l:'los 18 hoyos de Pebble Beach'}},PBM=c=>'stu'.includes(c||'-'),CCM=")
R("VLD=h=>h>200&&h<300,CAMP=h=>h>300?'k':h>100?'p':'n',DE=h=>h>300?","VLD=h=>h>200&&h<300||h>400,CAMP=h=>h>400?'m':h>300?'k':h>200?'v':h>100?'p':'n',DE=h=>h>400?' de Pebble Beach':h>300?")
R("hn=n=>n>300?n-300:","hn=n=>n>400?n-400:n>300?n-300:")
R("donde=c=>PED(c)||VAL(c)||CCM(c)?","donde=c=>PED(c)||VAL(c)||CCM(c)||PBM(c)?")
R("pillT((CCM(R.c)?","pillT((PBM(R.c)?{s:'Pebble Beach, hoyos 1 a 9',t:'Pebble Beach, hoyos 10 a 18',u:'Pebble Beach, los 18 hoyos'}[R.c]:CCM(R.c)?")
R("(RND.ev?CO.e:HN>309?","(RND.ev?CO.e:HN>409?CO.t:HN>400?CO.s:HN>309?")
R("VAL(q.c)?'Valderrama':CCM(q.c)?'Club de Campo':","VAL(q.c)?'Valderrama':PBM(q.c)?'Pebble Beach':CCM(q.c)?'Club de Campo':")
R("camp:HN>300?'Club de Campo':","camp:HN>400?'Pebble Beach':HN>300?'Club de Campo':")
R("const s=PN_[CCM(z.q.c)?'k':","const s=PN_[PBM(z.q.c)?'m':CCM(z.q.c)?'k':")
R("RND.xr?'x':HN>300?'k':","RND.xr?'x':HN>400?'m':HN>300?'k':")
# ---------- elegir campo: los dos en pruebas
R("""<small id="s4k"></small></span></span></button>
""","""<small id="s4k"></small></span></span></button>
    <button type="button" class="pill crs" data-c="v" id="crV" hidden><img data-s="valderrama" data-v="1" alt="" width="800" height="444" decoding="async"><span class="cb"><span id="e4v"></span><span><b class="big">Valderrama</b><small id="s4v"></small></span></span></button>
    <button type="button" class="pill crs" data-c="m" id="crM" hidden><img data-s="pebble" data-v="1" alt="" width="800" height="444" decoding="async"><span class="cb"><span id="e4m"></span><span><b class="big">Pebble Beach</b><small id="s4m"></small></span></span></button>
""")
R("document.querySelectorAll('.crs img').forEach(q=>q.src=`campos/${q.dataset.s}${XM?'-nieve':''}.jpg?v=2`);","document.querySelectorAll('.crs img:not([data-v])').forEach(q=>q.src=`campos/${q.dataset.s}${XM?'-nieve':''}.jpg?v=2`);const crsPon=(id,on)=>{const e=$(id),i=e.querySelector('img');e.hidden=!on;if(on&&!i.src)i.src=`campos/${i.dataset.s}${XM&&id==='crV'?'-nieve':''}.jpg?v=1`};")
R("PN_={n:'Centro Nacional',p:'Pedreña',k:'Club de Campo'}","PN_={n:'Centro Nacional',p:'Pedreña',k:'Club de Campo',v:'Valderrama',m:'Pebble Beach'}")
R("function cpo(){return cfg.campo==='k'&&pru('cc')?'k':","function cpo(){return cfg.campo==='m'&&pru('pb')?'m':cfg.campo==='v'&&pru('va')?'v':cfg.campo==='k'&&pru('cc')?'k':")
R("const cK={n:'c',p:'r',k:'l'}","const cK={n:'c',p:'r',k:'l',v:'x',m:'u'}")
R("{n:'ab',p:'pq',k:'jk'}[q]","{n:'ab',p:'pq',k:'jk',v:'vw',m:'st'}[q]")
R("$('c3s').textContent=q==='k'?LX('Recorrido Negro','Black Course'):","$('c3s').textContent=q==='k'?LX('Recorrido Negro','Black Course'):q==='v'||q==='m'?LX('En pruebas: no guarda resultados','Test mode: results are not saved'):")
R("preHoyo({p:101,k:301}[cfg.campo]||1)}","preHoyo({p:101,k:301,v:201,m:401}[cpo()]||1)}")
R("$('crK').hidden=!pru('cc');Object.assign(","$('crK').hidden=!pru('cc');crsPon('crV',pru('va'));crsPon('crM',pru('pb'));if(cfg.campo==='v'&&!pru('va')||cfg.campo==='m'&&!pru('pb')){cfg.campo='n';save()}Object.assign(")
R("PRU_OK={ic:1,eq:window.GAPP?0:1,app:0,tg:1,ev:0,cc:1,rei:1,mull:1}","PRU_OK={ic:1,eq:window.GAPP?0:1,app:0,tg:1,ev:0,cc:1,rei:1,mull:1,pb:0,va:0}")
R("const PRUL=[['app',","const PRUL=[['pb','Pebble Beach','Campo nuevo, los 18 hoyos. Con esto encendido sale en Jugar, con los demás campos. No nieva y no guarda resultados.'],['va','Valderrama','Los 18 hoyos, también en Jugar. No guarda resultados.'],['app',")
R("app: approach de swing Real","pb: Pebble Beach · va: Valderrama · app: approach de swing Real")
i=s.index("const EMB={n:'");s=s[:i]+"const EMB={m:'<svg viewBox=\"0 0 32 32\" aria-hidden=\"true\"><circle cx=\"22.500\" cy=\"9\" r=\"4.500\" fill=\"#ffc93c\" stroke=\"#16324a\" stroke-width=\"1.600\"/><path d=\"M2.500 28.500V17c3-1.500 6-1.500 8.500 0l3 3.500 2 8z\" fill=\"#d9b27c\" stroke=\"#16324a\" stroke-width=\"1.600\" stroke-linejoin=\"round\"/><path d=\"M2.500 17c3-1.500 6-1.500 8.500 0l1.500 1.800c-3.500 1.200-7 1-10 .2z\" fill=\"#7ec850\" stroke=\"#16324a\" stroke-width=\"1.400\" stroke-linejoin=\"round\"/><path d=\"M12 28.500c0-2.500 2-4.500 4-3 .5-3 4-4.500 6-1.500 2-1.500 5-.5 5 2 1.500 0 2.500 1 2.500 2.500z\" fill=\"#3cb4e0\" stroke=\"#16324a\" stroke-width=\"1.600\" stroke-linejoin=\"round\"/><path d=\"M5 8c1.500-1.500 3-1.500 4 .3 1-1.800 2.500-1.800 4-.3\" fill=\"none\" stroke=\"#16324a\" stroke-width=\"1.600\" stroke-linecap=\"round\"/></svg>',v:'',n:'"+s[i+len("const EMB={n:'"):]
R("${EMB[c&&PED(c)?'p':","${EMB[c==='m'||c&&PBM(c)?'m':c&&VAL(c)?'v':c&&PED(c)?'p':")
R("function vaOpen(){","EMB.v=EMV;function vaOpen(){")
# ---------- inglés
T=json.loads(P('en_pb.json'));T.update({'Pebble Beach 1 a 9':'Pebble Beach 1 to 9','Pebble Beach 10 a 18':'Pebble Beach 10 to 18','Pebble Beach 18 hoyos':'Pebble Beach 18 holes','Pebble Beach, hoyos 1 a 9':'Pebble Beach, holes 1 to 9','Pebble Beach, hoyos 10 a 18':'Pebble Beach, holes 10 to 18','Pebble Beach, los 18 hoyos':'Pebble Beach, all 18 holes','Campo nuevo, los 18 hoyos. Con esto encendido sale en Jugar, con los demás campos. No nieva y no guarda resultados.':'New course, all 18 holes. With this on, it shows up in Play with the other courses. No snow, and results are not saved.','Los 18 hoyos, también en Jugar. No guarda resultados.':'All 18 holes, also in Play. Results are not saved.','los primeros nueve de Pebble Beach':'the front nine at Pebble Beach','los segundos nueve de Pebble Beach':'the back nine at Pebble Beach','los 18 hoyos de Pebble Beach':'all 18 holes at Pebble Beach'})
a="var D={";assert s.count(a)==1;s=s.replace(a,a+json.dumps(T,ensure_ascii=False)[1:-1]+', ',1)
open(f,'w',encoding='utf-8').write(s);print('ok 139',len(s))
