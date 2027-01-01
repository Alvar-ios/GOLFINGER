"""152: Banff Springs nevado (hoyos 601-618), el campo del reto de Reyes. De momento en el modo pruebas («bf»); no sale en Jugar para nadie más.
Datos y scripts en tools/banff/; teselas y alrededores en campos/bf/. Uso: python3 tools/patches/patch152.py index.html"""
import sys,os,json
f=sys.argv[1];s=open(f,encoding='utf-8').read();AQ=os.path.dirname(os.path.abspath(__file__));P=lambda n:open(os.path.join(AQ,'p152',n),encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
# ---------- teselas
R("TDIR=k=>k[0]==='W'?'mu'","TDIR=k=>k[0]==='N'?'bf':k[0]==='W'?'mu'")
R("const q_=k[0]==='M'?marBaja():0","const q_=k[0]==='M'?marBaja():k[0]==='N'?nvBaja():0")
R("if(d.mu)await muBaja(d);","if(d.mu)await muBaja(d);if(d.nv){d.mr=NV;d.ar_=[-500,-300,3600,2900]}")
R("marH=()=>zone==='hole'&&'MW'.includes(HO.tile[0]),","marH=()=>zone==='hole'&&'MWN'.includes(HO.tile[0]),")
R("const muBaja=async d=>",P('nieve.js')+"const muBaja=async d=>")
R("(d.mu?muDeco:pbDeco)(d,f,root,at,V_)","(d.nv?nvDeco:d.mu?muDeco:pbDeco)(d,f,root,at,V_)")
R("ME:409,MF:411}[d.id]","ME:409,MF:411,NA:613,NB:612,NC:611,ND:601,NE:608,NF:607,NG:603,NH:606}[d.id]")
R("const v=ho&&'VKMW'.includes(HO.tile[0])","const v=ho&&'VKMWN'.includes(HO.tile[0])")
R("fogN=()=>marH()?420:180,fogF=()=>marH()?3800:800","fogN=()=>nvH()?500:marH()?420:180,fogF=()=>nvH()?5200:marH()?3800:800")
# ---------- cielo, nevada y luz
R("cam.far=marH()?9000:2600;if(NEV)NEV.visible=!marH();","cam.far=nvH()?24000:marH()?9000:2600;if(nvH())nvLuz(HN);else nvFuera();if(NEV)NEV.visible=(XM&&!marH())||nvH();")
R("if(XM){const N=900,p=new Float32Array(N*3)","{const N=900,p=new Float32Array(N*3)")
R("m.frustumCulled=false;m.renderOrder=5;scene.add(m);NEV=m}","m.frustumCulled=false;m.renderOrder=5;scene.add(m);NEV=m;m.visible=XM}")
# ---------- árboles: abeto nevado y pino alto. Matas: abeto pequeño y piedra con nieve
a="[cy(.09,.10,.8,5),'#5f9a54','#7ab563',[-.42,1.2,0]]])]];";assert s.count(a)==1
s=s.replace(a,a[:-2]+""",
  /* abeto nevado: alto y estrecho, con la nieve posada en cada piso */
  [J([[cy(.07,.13,1.0,6),'#4a3426','#6b4c38'],...[[.45,1.0,1.55],[1.45,.86,1.45],[2.45,.70,1.4],[3.4,.54,1.3],[4.3,.38,1.25],[5.1,.22,1.3]].flatMap(([y,r,h],i)=>{const rx=[0,i*.9,(i%2?.03:-.03)];return[[new T.ConeGeometry(r,h,9,1,true),'#16322f',i%2?'#3a6a58':'#315e50',[0,y+h*.5,0],[1,1,1],rx],[new T.ConeGeometry(r*.63,h*.56,9,1,true),'#dbe8f6','#ffffff',[0,y+h*.735,0],[1,1,1],[0,i*.9+.35,rx[2]],.10]]})]),
   J([[cy(.07,.13,.9,5),'#54402f'],...[[.45,1.0,2.3],[1.9,.74,2.2],[3.4,.50,2.0],[4.8,.26,1.7]].flatMap(([y,r,h],i)=>[[new T.ConeGeometry(r,h,6,1,true),'#16322f','#3a6a58',[0,y+h*.5,0],[1,1,1],[0,i*.8,0]],[new T.ConeGeometry(r*.60,h*.52,6,1,true),'#d3e2f2','#ffffff',[0,y+h*.755,0],[1,1,1],[0,i*.8,0]]])])],
  /* pino alto: tronco desnudo y copa arriba */
  [J([[cy(.05,.10,3.6,6),'#6b4630','#9a6a48'],...[[.3,2.0,.5],[-1.6,2.5,.45],[2.1,2.9,.4]].map(([a,y,l])=>[cy(.012,.03,l,4),'#6b4c38','#8a644a',[Math.cos(a)*.05,y,Math.sin(a)*.05],[1,1,1],[Math.sin(a)*1.2,0,-Math.cos(a)*1.2]]),...[[2.7,.66,1.2],[3.5,.56,1.15],[4.3,.40,1.1],[5.0,.24,1.15]].flatMap(([y,r,h],i)=>[[new T.ConeGeometry(r,h,8,1,true),'#1c3a33','#47785f',[0,y+h*.5,0],[1,1,1],[0,i*.9,0]],[new T.ConeGeometry(r*.60,h*.52,8,1,true),'#dbe8f6','#ffffff',[0,y+h*.755,0],[1,1,1],[0,i*.9+.4,0],.10]])]),
   J([[cy(.05,.10,3.4,5),'#85593c'],...[[2.7,.64,1.9],[4.1,.42,2.0]].flatMap(([y,r,h],i)=>[[new T.ConeGeometry(r,h,6,1,true),'#1c3a33','#47785f',[0,y+h*.5,0]],[new T.ConeGeometry(r*.60,h*.52,6,1,true),'#d3e2f2','#ffffff',[0,y+h*.755,0]]])])]];""")
R("18:[.17,2.6,[]]};","18:[.17,2.6,[]],19:[.09,.6,[[1.7,.80,1.25,.9],[3.6,.58,1.2,.9],[5.4,.32,1.0,.9]]],20:[.08,2.6,[[3.6,.62,1.1,.85],[5.2,.42,1.0,.85]]]};")
a="blade(.30+.10*(i%3),.06,.95+.22*(i%2),.42,'#a89344','#ecd98e',i*.8,0,.05,2))])];";assert s.count(a)==1
s=s.replace(a,a[:-2]+""",
  /* abeto pequeño con nieve */ J([[cy(.05,.08,.3,5),'#54402f'],...[[.15,.62,.8],[.62,.46,.75],[1.08,.28,.75]].flatMap(([y,r,h],i)=>[[new T.ConeGeometry(r,h,7,1,true),'#16322f','#3a6a58',[0,y+h*.5,0],[1,1,1],[0,i,0]],[new T.ConeGeometry(r*.78,h*.7,7,1,true),'#dbe8f6','#ffffff',[0,y+h*.66,0],[1,1,1],[0,i+.4,0],.1]])]),
  /* piedra con su gorro de nieve */ J([[I1,'#4c5262','#8b8f9c',[0,.16,0],[.85,.42,.70],[0,.4,0],.42],[I1,'#dbe6f3','#ffffff',[.02,.40,0],[.74,.24,.60],[0,.4,0],.30],[I1,'#555b6b','#8b8f9c',[.72,.08,.34],[.34,.22,.30],[0,1,0],.4],[I1,'#e4edf7','#ffffff',[.72,.20,.34],[.29,.13,.25],[0,1,0],.3]])];""")
R("const FC=[['#e8392b'","const FC=[['#e8392b'");R("if(!XM||d.pb)for(let i=0,n=0;","if((!XM||d.pb)&&!d.nv)for(let i=0,n=0;")
R("c.fa=new T.Group();if(fa.length)","c.fa=new T.Group();if(d.nv){const L=Object.values(c.t).flat();if(L.length)c.fa.add(inst(V_.nv??=nvAbeto(V_.J),vMat,L,q=>{const s=q[2]*1.08;lie_(q,s);O.scale.set(s*.95,(q[3]===19?6.5:6.2)*s*q[8],s*.95)},tn))}else if(fa.length)")
R("tm.frustumCulled=false;root.add(tm);","tm.frustumCulled=false;root.add(tm);if(d.nv){tc.splice(0,5,...['#a8956f','#c4b48f','#8f8468','#b7a680','#d6c9a8'].map(c=>new T.Color(c)))}")
R("clouds.visible=kMap<.05;clouds2.visible=zone==='hole'&&kMap<.05;","clouds.visible=kMap<.05&&!nvH();clouds2.visible=zone==='hole'&&kMap<.05&&!nvH();")
R("sitio=h=>SIT[h]||(","sitio=h=>SIT[h]||(h>600?['ca','Banff',h-600,'Alberta, Canadá',['','']]:")
R("c=mix(c,vec3(.30,.50,.48),in_(a.z,-.15));","c=mix(c,vec3(.30,.50,.48),in_(a.z,-.15));\n#ifdef NIEVE\nc=mix(c,vec3(.66,.84,.92),in_(a.z,-.45));\n#endif\n")
R(" const tm=new T.InstancedMesh(tg,"," if(d.nv)tuft.splice(0,tuft.length,...tuft.filter((_,i)=>i%5===0));\n const tm=new T.InstancedMesh(tg,")
# ---------- suelo nevado
R("defines:d.pb?{MAR:1}:{}","defines:d.nv?{MAR:1,NIEVE:1}:d.pb?{MAR:1}:{}")
R("r1_:{value:d.mu?","...(d.nv?nvU:{}),r1_:{value:d.mu?")
R("uniform float hz_,time,mo_,rl_;\n#endif\n","uniform float hz_,time,mo_,rl_;\n#endif\n#ifdef NIEVE\nuniform vec3 sV,som,gl,hz2,sol;uniform float no;\n#endif\n")
R("c=mix(c,ro,rkk);\n   float moj=","\n#ifdef NIEVE\n{float rm=texture2D(tD,(W-ar_.xy)/ar_.zw).b;rkk=max(smoothstep(.25,.6,rm)*step(-.5,rm),smoothstep(.95,1.25,length(sl)))*(1.-smoothstep(-5.,-2.,a.x))*(1.-smoothstep(-6.,-3.,a.y))*(1.-smoothstep(-4.,-2.,b.z))*(1.-smoothstep(-3.,-1.,a.w));float es=hs+dot(W,vec2(.30,.20));rkc=mix(vec3(.36,.39,.48),vec3(.66,.63,.64),n(vec2(es*.11,7.)))*(.82+.36*n(vec2(es*.5,W.x*.05)));rkk*=1.-.85*smoothstep(.56,.66,n(vec2(es*.38,2.+W.y*.01)));c=pt*(1.+.05*(g3-.5)*(1.-smoothstep(70.,300.,d)));\n   /* nieve virgen con ondas de viento */float on=n(vec2(dot(w,vec2(.8,.6))*.9,dot(w,vec2(-.6,.8))*.13)+g2*2.);c*=1.+.07*(on-.5)*(1.-smoothstep(25.,140.,d));ro=rkc;}\n#endif\nc=mix(c,ro,rkk);\n   float moj=")
R("c=mix(c,c*mix(vec3(.66,.62,.60),vec3(.80,.74,.64),pl),moj);}","\n#ifdef NIEVE\nc=mix(c,vec3(.72,.86,.94),moj*.7);\n#else\nc=mix(c,c*mix(vec3(.66,.62,.60),vec3(.80,.74,.64),pl),moj);\n#endif\n}")
R("SR=mix(SR,SN,sl_);","SR=mix(SR,SN,sl_);\n#ifdef NIEVE\nSR=mix(vec3(.90,.945,.965),vec3(.80,.90,.86),.30+.35*smoothstep(.45,.7,g2))*(1.+.05*(g3-.5));\n#endif\n")
R("*.5+st(dot(w,sd)*.8-dot(w,vec2(-sd.y,sd.x))*.6,9.)*.5);\n#endif\n","*.5+st(dot(w,sd)*.8-dot(w,vec2(-sd.y,sd.x))*.6,9.)*.5);\n#endif\n#ifdef NIEVE\n/* calle pisada: escarcha sobre la hierba, a rayas, y ventisca que la cruza */{float k1=st(dot(w,sd)*.8+dot(w,vec2(-sd.y,sd.x))*.6,9.)*.5+st(dot(w,sd)*.8-dot(w,vec2(-sd.y,sd.x))*.6,9.)*.5;fw=mix(vec3(.56,.80,.60),vec3(.68,.88,.70),k1);fw=mix(fw,vec3(.93,.97,.99),smoothstep(.50,.72,n(w*vec2(.05,.11)+3.)*.6+g2*.4)*.55+.10*step(.80,n(w*5.))*near);}\n#endif\n")
R("  c=mix(c,vec3(.37,.69,.29),in_(a.y,-1.6));","  c=mix(c,vec3(.37,.69,.29),in_(a.y,-1.6));\n#ifdef NIEVE\nc=mix(c,vec3(.48,.76,.46),in_(a.y,-1.6));\n#endif\n")
R("c=mix(c,vec3(.74,.73,.72)*(1.+.05*(g3-.5)),in_(b.x,-.35));vec3 pr=c;","\n#ifdef NIEVE\nc=mix(c,mix(vec3(.80,.84,.90),vec3(.70,.72,.77),smoothstep(.45,.7,n(w*.7)*.5+g3*.5))*(1.+.05*(g3-.5)),in_(b.x,-.35));\n#else\nc=mix(c,vec3(.74,.73,.72)*(1.+.05*(g3-.5)),in_(b.x,-.35));\n#endif\nvec3 pr=c;")
R("c=mix(c,vec3(.27,.53,.22),in_(a.w,-.75)*in_(b.a,-.7));","\n#ifdef NIEVE\nc=mix(c,vec3(.76,.84,.94),in_(a.w,-.75));\n#else\nc=mix(c,vec3(.27,.53,.22),in_(a.w,-.75)*in_(b.a,-.7));\n#endif\n")
R("c*=mix(vec3(1.),sc_,in_(a.w,0.));c=mix(c,pr,pl);","\n#ifdef NIEVE\nc=mix(c,mix(vec3(.93,.80,.58),vec3(.86,.72,.50),st(w.y+.25*sin(w.x*2.1),.55)*near+.5*(1.-near)),in_(a.w,.25));c=mix(c,vec3(.95,.97,1.),in_(a.w,.1)*smoothstep(.58,.70,n(w*.35+9.)*.6+n(w*1.1)*.4)*.9);\n#else\nc*=mix(vec3(1.),sc_,in_(a.w,0.));c=mix(c,pr,pl);\n#endif\n")
R("c=mix(c,vec3(1.),ln(b.y,0.,.14)*ed);","\n#ifdef NIEVE\nc=mix(c,vec3(.25,.45,.80),ln(b.y,0.,.10)*ed);\n#else\nc=mix(c,vec3(1.),ln(b.y,0.,.14)*ed);\n#endif\n")
R("\n#ifdef MAR\nc*=1.+clamp(dot(sl,vec2(.62,-.78))*1.45,-.20,.22)*(1.-.62*in_(a.w,0.));","\n#ifdef NIEVE\n{vec3 N=normalize(vec3(-sl.x,1.,-sl.y));float li=.74+1.25*(dot(N,sV)-sV.y);c*=mix(som*1.12,gl,clamp(mix(li,.9,.5*in_(a.w,0.)),.30,1.08));\n /* chispas de la nieve */float ch=h(floor(w*11.));c+=sol*step(.9965,ch)*(.5+.5*sin(time*3.+ch*9000.))*near*.7*step(a.x,-.2)*step(a.y,-2.);}\n#elif defined(MAR)\nc*=1.+clamp(dot(sl,vec2(.62,-.78))*1.45,-.20,.22)*(1.-.62*in_(a.w,0.));")
# ---------- hoyos y recorrido
H=json.loads(P('hoyosN.json'));N_={1:'Peechee',2:'Rundle',3:'Gibraltar',4:"Devil's Cauldron",5:'Trough',6:'Fairholm',7:'Hoodoo',8:'Papoose',9:'Jinx',10:'Little Bow',11:'Magpie',12:'Big Bow',13:'Sulphur',14:'Wampum',15:'Spray',16:'Goat',17:'Sarcee',18:'Windy'}
T=json.loads(P('en_bf.json'))
for k,h in H.items():h['nom']=h['nen']='';h['name']=N_[int(k)-600];h['en']='';del h['nom'],h['nen'],h['en']
R("const HOLES={\n","const HOLES={\n"+',\n'.join(f'{k}:'+json.dumps(H[k],ensure_ascii=False,separators=(',',':')) for k in sorted(H))+',\n')
R("l:'los 18 pares 3 más famosos'}},MUN=c=>","l:'los 18 pares 3 más famosos'},o:{hs:HL.map(h=>h+600),k:'rO',n:'Banff nevado',l:'los 18 hoyos de Banff'}},BFN=c=>c==='o',MUN=c=>")
R("CAMP=h=>h>500?'y'","CAMP=h=>h>600?'z':h>500?'y'");R("DE=h=>h>500?' de los 18 pares 3'","DE=h=>h>600?' de Banff':h>500?' de los 18 pares 3'");R("hn=n=>n>500?n-500:","hn=n=>n>600?n-600:n>500?n-500:")
R("PBM(c)||MUN(c)?","PBM(c)||MUN(c)||BFN(c)?")
R("pillT((MUN(R.c)?{","pillT((BFN(R.c)?{o:'Reto de Reyes'}[R.c]:MUN(R.c)?{")
R("(RND.ev?CO.e:HN>509?","(RND.ev?CO.e:HN>600?CO.o:HN>509?")
R("MUN(q.c)?L('Los 18 pares 3','The 18 par 3s'):","BFN(q.c)?L('Reto de Reyes','Three Kings Challenge'):MUN(q.c)?L('Los 18 pares 3','The 18 par 3s'):")
R("camp:HN>500?LX(","camp:HN>600?'Banff':HN>500?LX(")
R("const s=PN_[MUN(z.q.c)?'y':","const s=PN_[BFN(z.q.c)?'z':MUN(z.q.c)?'y':")
R("RND.xr?'x':HN>500?'y':","RND.xr?'x':HN>600?'z':HN>500?'y':")
R("y:'Los 18 pares 3'},OPT","y:'Los 18 pares 3',z:'Banff nevado'},OPT")
R('<small id="s4y"></small></span></span></button>\n','<small id="s4y"></small></span></span></button>\n    <button type="button" class="pill crs" data-c="z" id="crZ" hidden><img data-s="banff" data-v="1" alt="" width="800" height="444" decoding="async"><span class="cb"><span id="e4z"></span><span><b class="big">Banff nevado</b><small id="s4z"></small></span></span></button>\n')
R("function cpo(){return cfg.campo==='y'","function cpo(){return cfg.campo==='z'&&pru('bf')?'z':cfg.campo==='y'")
R("m:'u',y:'h'}","m:'u',y:'h',z:'o'}");s=s.replace("y:'fg'}","y:'fg',z:'oo'}")
R("q==='m'||q==='y'?LX('En pruebas","q==='m'||q==='y'||q==='z'?LX('En pruebas")
R("m:401,y:501}[cpo()]","m:401,y:501,z:601}[cpo()]")
R("crsPon('crY',pru('p3'));if(","crsPon('crY',pru('p3'));crsPon('crZ',pru('bf'));if(cfg.campo==='z'&&!pru('bf')||")
R("pb:0,va:0,p3:0","pb:0,va:0,p3:0,bf:0")
R("const PRUL=[","const PRUL=[['bf','Banff nevado','El campo del reto de Reyes: los 18 hoyos de Banff con nieve, del amanecer a la aurora. Con esto encendido sale en Jugar. No guarda resultados.'],")
R("p3: los 18 pares 3 ·","bf: Banff nevado · p3: los 18 pares 3 ·")
R("${EMB[c==='y'||c&&MUN(c)?'y':","${EMB[c==='z'||c&&BFN(c)?'z':c==='y'||c&&MUN(c)?'y':")
i=s.index("const EMB={y:'");s=s[:i]+"const EMB={z:'<svg viewBox=\"0 0 32 32\" aria-hidden=\"true\"><circle cx=\"16\" cy=\"16\" r=\"13\" fill=\"#2f6fb5\" stroke=\"#16324a\" stroke-width=\"1.800\"/><path d=\"M4 22 12 8.500l4.500 7 3-4.500L28 22.500A13 13 0 0 1 16 29 13 13 0 0 1 4 22z\" fill=\"#8b93a8\" stroke=\"#16324a\" stroke-width=\"1.500\" stroke-linejoin=\"round\"/><path d=\"M12 8.500l3 4.700-2 1.300-1.500-1.200-1.800 1.600-1.200-.9zM19.500 11l3.200 4.300-1.700.4-1.400-1.200-1.500 1.300-.8-1.100z\" fill=\"#fffdf6\"/><path d=\"M8.500 27v-3h-2l2.500-3.500H7.500L10.500 16l3 4.500H12l2.500 3.500h-2v4.500z\" fill=\"#1f5a46\" stroke=\"#16324a\" stroke-width=\"1.200\" stroke-linejoin=\"round\"/></svg>',y:'"+s[i+len("const EMB={y:'"):]
# ---------- el reto: portada, reglas, vuelta, envío y clasificación
R("const curK=q=>",P("reto-hora.js")+"const curK=q=>")
R('    <div id="xrc" class="hc_" hidden>','    <div id="bfc" class="hc_" hidden><button type="button" id="bBf" class="pill"><span class="im"></span><span class="tx"><b class="big" id="bfT">Reto de Reyes</b><span class="ps"><em id="bfD"></em><i id="bfK"></i></span></span></button><button type="button" id="bBfL" class="rnd" aria-label="Clasificación del Reto de Reyes"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M7 4h10v5a5 5 0 0 1-10 0z"/><path d="M7 6H4v1.500A3.500 3.500 0 0 0 7.500 11M17 6h3v1.500a3.500 3.500 0 0 1-3.500 3.500"/><path d="M12 14v4M8.500 20h7"/></svg></button></div>\n    <div id="xrc" class="hc_" hidden>')
R("/* ---------- Trofeos, mini retos del range y evento de la semana ----------",P('reto.js')+"/* ---------- Trofeos, mini retos del range y evento de la semana ----------")
R("if(!RND.imp&&!RND.xr&&!RND.ev)body.remove('lockI','imp','xr','ev');","if(!RND.imp&&!RND.xr&&!RND.ev)body.remove('lockI','imp','xr','ev');if(RND.bf)body.add('lockI');")
R("if(RND.xr)endReto();if(RND.ev)endEv();MRA=null;","if(RND.xr)endReto();if(RND.bf)endBanff();if(RND.ev)endEv();MRA=null;")
R("if(RND.xr&&lastH()){retoGo();return}","if(RND.xr&&lastH()){retoGo();return}if(RND.bf&&lastH()){if(bfOn())bfElige();else menu();return}")
R("if(!q||MT||RND.imp||RND.xr||","if(!q||MT||RND.imp||RND.xr||RND.bf||")
R("RND.pre=0;if(RND.xr){RND.rid=uid();RND.pre=1}","RND.pre=0;if(RND.xr||RND.bf){RND.rid=uid();RND.pre=1}")
R("&&!(q.xr&&!retoOn())}","&&!(q.xr&&!retoOn())&&!(q.c==='o'&&!bfOn())}")
R("ponCur(q){cfg.cur=q;if(q.imp||q.xr){","ponCur(q){cfg.cur=q;if(q.imp||q.xr||q.c==='o'){")
R("else if(q.xr){cfg.assist='mid';cfg.wind=1}OPT.wr=0;","else if(q.xr||q.c==='o'){cfg.assist='mid';cfg.wind=1}if(q.c==='o'){if(q.pal)cfg.bfp=q.pal;bfBolsa(bfPal())}OPT.wr=0;")
R("xr:q.xr,imp:q.imp,recs:{},pre:1","xr:q.xr,bf:q.c==='o'?1:0,imp:q.imp,recs:{},pre:1")
R("if(RND.xr){retoHole(last,e,hn);return}","if(RND.xr){retoHole(last,e,hn);return}if(RND.bf){bfHole(last,e,hn);return}")
# ---------- del 1 al 6 de enero, la Navidad es de los Reyes: corona en lugar del gorro y la estrella en lugar del trineo
R("{const i=document.querySelector('#boot img');if(NAVIDAD)i.height=338;i.src=NAVIDAD?'navidad/boot.webp':'brand/boot.webp'}","window.REYES=NAVIDAD&&new Date().getMonth()===0;\n{const i=document.querySelector('#boot img');if(NAVIDAD)i.height=338;i.src=REYES?'navidad/reyes-boot.webp':NAVIDAD?'navidad/boot.webp':'brand/boot.webp'}")
R("l.href=l.rel==='icon'?'navidad/icon.svg':'navidad/apple-touch-icon.png'}","l.href=(REYES?'navidad/reyes-':'navidad/')+(l.rel==='icon'?'icon.svg':'apple-touch-icon.png')}")
R("${XM?'navidad/':''}icon-192.png","${REYES?'navidad/reyes-':XM?'navidad/':''}icon-192.png")
R("/* trineo de Papá Noel con renos,",P('estrella.js')+P('corona.js')+P('logo3.js')+"/* trineo de Papá Noel con renos,")
R("function xmSleigh(){for(const c of balloon.children)c.visible=false;","function xmSleigh(){for(const c of balloon.children)c.visible=false;if(REYES){const u={at:{value:V(0,0,0)},s:{value:34},time:snowU.time,fg:{value:1}},m=new T.Mesh(new T.PlaneGeometry(2,2),estM(u));m.frustumCulled=false;m.renderOrder=3;balloon.add(m);SLG=m;return}")
R("x.lineJoin='round';x.lineCap='round';x.strokeStyle=INK;x.lineWidth=.1;\n let g=x.createRadialGradient(-.29","if(REYES){corP(x,INK,.1);x.restore();return}x.lineJoin='round';x.lineCap='round';x.strokeStyle=INK;x.lineWidth=.1;\n let g=x.createRadialGradient(-.29")
R("const kHat=(x,X,Y,k,r)=>{x.save();x.translate(X,Y);x.rotate(r);x.scale(k,k);","const kHat=(x,X,Y,k,r)=>{x.save();x.translate(X,Y);x.rotate(r);x.scale(k,k);if(REYES){x.translate(0,42);x.scale(54,54);corP(x,'#16324a',.125);x.restore();return}")
R("else if(XM){/* gorro de Papá Noel, con la punta caída hacia atrás */","else if(REYES){/* corona */const pn=new T.Group();tvZ.add(pn);if(X&&h===2)pn.scale.setScalar(1.17);const au=toon('#ffc62e');au.side=T.DoubleSide;const q=el(.119,'#c9302f',-.003,.045,0,1,.72,1,0,pn),z=part(new T.CylinderGeometry(.139,.124,.062,24,1,true),au,pn,.0045);z.position.set(-.003,.066,0);for(let i=0;i<8;i++){const a=i*Math.PI/4,c=part(new T.ConeGeometry(.036,.085,4),'#ffc62e',pn,.0045);c.position.set(Math.cos(a)*.138-.003,.128,Math.sin(a)*.138);el(.013,'#fffdf6',Math.cos(a)*.141-.003,.178,Math.sin(a)*.141,1,1,1,.003,pn);el(.013,i%2?'#6cc4ff':'#e0392f',Math.cos(a+.39)*.137-.003,.064,Math.sin(a+.39)*.137,1,1,1,.003,pn)}}\n else if(XM){/* gorro de Papá Noel, con la punta caída hacia atrás */")
# el logo de tres dedos
R("const sv=$('lg'),F=$('lgF')","if(window.REYES)lg3();const sv=$('lg'),F=$('lgF')")
R("score=(v,h)=>`<b class=\"big\">${v}</b><small>${toPar(v-parOf(h,CP.tab","score=(v,h)=>`<b class=\"big\">${v}</b><small>${toPar(v-parOf(h,BFQ?'o':CP.tab")
# bola con el emblema de Traced y patrocinio en Estela (equipo/avatar*.js, nivel.js)
R("q.src='equipo/'+f+'.js?v=5'","q.src='equipo/'+f+'.js?v=6'");R("equipo/nivel.js?v=4'","equipo/nivel.js?v=5'")
# teselas nuevas: el hoyo 3, con menos peralte (1 ene)
R("'/'+k+'.json?v=1'","'/'+k+'.json?v='+(k==='NG'?2:1)")
# flechas del green: se quedaban sin sitio (300) y sin llegar al fondo en los greens grandes
R("const FN=300,","const FN=640,")
R("for(let j=-14;j<=14;j++)for(let i=-14;i<=14;i++){const X=G.c[0]","const jm=ho?28:14;for(let j=-jm;j<=jm;j++)for(let i=-jm;i<=jm;i++){const X=G.c[0]")
# al acabar sale la tabla del reto en vez de la tarjeta, y al cerrar la tarjeta se vuelve a ella
R("RND.sc.length===RH().length)openCard(0)}","RND.sc.length===RH().length)RND.bf&&!pruOn()?bfRes(1):openCard(0)}")
R("if(kView){closeCard();return}","if(kView){closeCard();if(RND.bf&&S.ph==='end'&&lastH())bfRes();return}")
# crédito de la canción: la licencia (CC BY 4.0) obliga a nombrar al autor
for a,l in (('y Nokie Golf Song.',0),('and Nokie Golf Song.',1),('Música propia de Golfinger.',0),('Original Golfinger music.',1)):
    assert a in s,a;s=s.replace(a,a+(' “Los 3 Reyes Golfos” is “Carol of the Bells” by Jason Shaw (audionautix.com), trimmed, CC BY 4.0: creativecommons.org/licenses/by/4.0' if l else ' «Los 3 Reyes Golfos» es «Carol of the Bells», de Jason Shaw (audionautix.com), recortada, CC BY 4.0: creativecommons.org/licenses/by/4.0'))
# marcador al acabar cada hoyo: la misma tarjeta que al final (círculo bajo par, cuadrado sobre par), a nueve por fila
i=s.index("  $('eR').innerHTML=(RND.ev?CO.e");j=s.index("if(!last)t=",i);assert j-i<1400
s=s[:i]+"  $('eR').innerHTML=tarjR(rh,ix);"+s[j:]
R("/* resumen del hoyo para la tarjeta:","""/* tarjeta compacta de la vuelta: la ida y, desde el 10, también la vuelta */
const tarjR=(rh,ix)=>{const d18=rh.length>9,su=(a,b)=>RND.sc.slice(a,b).reduce((x,y)=>x+(y||0),0),pa=(a,b)=>RND.sc.slice(a,b).reduce((x,y,i)=>x+(y?HOLES[rh[a+i]].par:0),0),df=(a,b)=>{const d=su(a,b)-pa(a,b);return d?toPar(d):'par'},
 fila=(a,b,t)=>`<section style="--n:${b-a}">${rh.slice(a,b).map((h,i)=>`<em${a+i===ix?' class="now"':''}>${hn(h)}</em>`).join('')}<em>${t}</em>${rh.slice(a,b).map((h,i)=>{const v=RND.sc[a+i],k=v?v-HOLES[h].par:0;return`<span${a+i===ix?' class="now"':''}>${v?`<i class="${k<-1?'k2':k<0?'k1':k>1?'k4':k>0?'k3':''}">${v}</i>`:'<i class="no">·</i>'}</span>`}).join('')}<span class="tt"><b>${su(a,b)}</b><small>${df(a,b)}</small></span></section>`;
 return fila(0,Math.min(9,rh.length),d18?LX('Ida','Out'):'Total')+(d18&&ix>8?fila(9,rh.length,LX('Vuelta','In'))+`<p><span>Total</span><b class="big">${su(0,18)}</b><small>${df(0,18)}</small></p>`:'')};
/* resumen del hoyo para la tarjeta:""")
R("/* parciales de cada nueve */","/* tarjeta al acabar cada hoyo (tarjR) */")
i=s.index("#eR p{grid-column:1/-1");j=s.index("/* ropa en el panel de la app",i);assert j-i<700
s=s[:i]+"""#eR:not([hidden]){display:block;margin-top:12px;border:3px solid var(--ink);border-radius:16px;overflow:hidden;background:#fffdf6;text-align:center}#eR section{display:grid;grid-template-columns:repeat(var(--n),1fr) minmax(50px,1.7fr)}#eR em{font:400 13.5px/24px "Lilita One",Nunito,sans-serif;background:var(--ink);color:#fffdf6}body.xm #eR em{background:#c62f38}#eR em.now,body.xm #eR em.now{background:#ffc93c;color:var(--ink)}#eR section>span{display:grid;place-items:center;height:42px}#eR section>.now{background:#dff3ff}
#eR i{position:relative;display:grid;place-items:center;width:min(29px,94%);aspect-ratio:1;border:2.5px solid #0000;font:400 19px/1 "Lilita One",Nunito,sans-serif;font-style:normal}#eR .no{opacity:.4}#eR .k1,#eR .k2{border-color:var(--hot);border-radius:50%;background:#ffd9cf}#eR .k2{background:#ffc93c;box-shadow:inset 0 0 0 2px #ffc93c,inset 0 0 0 3.5px var(--hot)}#eR .k3,#eR .k4{border-color:#7a94a8;border-radius:6px;background:#e6edf1}#eR .k4{background:#c9d6df;box-shadow:inset 0 0 0 2px #c9d6df,inset 0 0 0 3.5px #7a94a8}
#eR section>.tt{display:flex;align-items:baseline;justify-content:center;gap:2px;line-height:42px;background:var(--sun)}#eR .tt b{display:inline;font:400 20px/42px "Lilita One",Nunito,sans-serif}#eR .tt small{font:400 12px/1 "Lilita One",Nunito,sans-serif}#eR p{display:flex;align-items:baseline;justify-content:center;gap:7px;margin:0;padding:6px;border-top:3px solid var(--ink);font:800 14px/1 Nunito,sans-serif}#eR p b{display:inline;font-size:21px;line-height:1}#eR p small{font:400 15px/1 "Lilita One",Nunito,sans-serif}
"""+s[j:]
# los tres palos de los Reyes
R("window.lab={","window.lab={CARA,bfElige,bfOpen,")
R("tee:cfg.tee,d:Date.now()}}","tee:cfg.tee,...(RND.bf?{pal:[...bfPal()]}:{}),d:Date.now()}}")
R("enB=(i,l)=>eqOn()&&!l.includes(i)?EQN.cerca(i,l):i;","enB=(i,l)=>l.includes(i)?i:eqOn()?EQN.cerca(i,l):window.GFP?l.reduce((a,j)=>Math.abs(j-i)<Math.abs(a-i)?j:a,l[0]):i;")
R("BL=eqOn()?EQN.cortos():[8,7,6,5,4,3,2,1,0];","BL=eqOn()?EQN.cortos():[8,7,6,5,4,3,2,1,0].filter(i=>!window.GFP||GFP.includes(CLUBS[i].id));")
R("'.js?v=12'","'.js?v=13'")
# clasificación
R("xrSg=()=>`<div class=\"sg\">${btn('data-xm=\"1\"',xrT(),'Reto Navideño')}${btn('data-xm=\"0\"',!xrT(),'The Challenge')}</div>`","xrSg=()=>`<div class=\"sg\">${btn('data-xm=\"0\"',!rtA(),'The Challenge')}${btn('data-xm=\"3\"',rtA(),LX('Retos','Events'))}</div>`+(xrT()||bfT()?rtCab():''),rtA=()=>xrT()||bfT()||rtT()")
R("const filtW=q=>(xrV()?xrSg():'')","const filtW=q=>xrSg()")
R("classList.toggle('chal',c.tab==='w'&&!xrT());document.getElementById('cpP').classList.toggle('xmc',c.tab==='w'&&xrT());","classList.toggle('chal',c.tab==='w'&&!rtA());document.getElementById('cpP').classList.toggle('xmc',c.tab==='w'&&rtA());")
R("  if(c.tab==='w'&&xrT()){","  if(c.tab==='w'&&rtT()){const vt=await rtVit();put(xrSg()+vt);return}\n  if(c.tab==='w'&&bfT()){const bx=await bfBd();put(xrSg()+bfBoard(bx));return}\n  if(c.tab==='w'&&xrT()){")
R("xrV=()=>XM&&(RETO.act||RETO.test)||!!CP.xf,xrT=()=>xrV()&&(xrFin()?CP.xm===1:CP.xm!==0)","xrT=()=>CP.xm===1")
R("if(xrV()||RETO.act)","if(RETO.act)")
R("$('xrc').hidden=!(retoOn()||XM&&RETO.act&&xrFin());","$('xrc').hidden=!retoOn();")
R("/* insignias del perfil */","""#bfc>#bBf{position:relative;height:var(--h1);padding:0;overflow:hidden;background:#3a5f9e}#bfc .im{position:absolute;inset:0;background:linear-gradient(90deg,#122a52cc,#122a5266 55%,#122a5200),url(campos/banff-reto.jpg) 50% 42%/cover}#bfc .tx{z-index:1;position:absolute;inset:0;right:auto;display:flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:6px;padding-left:14px;text-align:left}#bfc .tx b{font-size:clamp(24px,4.2vh,30px);line-height:1;color:#fff;-webkit-text-stroke:6px var(--ink);paint-order:stroke fill}#bfc em{font:800 13px/1 Nunito,sans-serif;font-style:normal;background:var(--sun);color:var(--ink);border:2.5px solid var(--ink);border-radius:99px;padding:4px 10px}#bfc.fin>#bBf{height:var(--h2)}
#xrX.bf .hd{height:172px;background:linear-gradient(180deg,#0d1c4aee,#1c3a86aa 55%,#1c3a8633),url(campos/banff-reto.jpg) 50% 45%/cover;overflow:hidden}#xrX.bf .hd::after{background:linear-gradient(180deg,#0000 72%,#16286b)}#xrX.bf .hd .cv3{position:absolute;left:50%;bottom:12px;width:min(292px,84%);transform:translateX(-50%);z-index:1}#xrX.bf .es{position:absolute;right:58px;top:-4px;width:92px;animation:avB 3s ease-in-out infinite}
#xrX.bf h2{text-align:center;font-size:36px;line-height:1}#xrX.bf .hi1{margin:0;text-align:center;font:700 15.500px/1.4 Nunito,sans-serif;color:#fff;text-wrap:balance}#xrX .bu{display:block;width:58px;height:58px}#xrX.bf .bu3{display:flex;gap:10px}#xrX.bf .pz p{margin:0;text-align:center;font:800 15px/1.35 Nunito,sans-serif;color:#fff;text-wrap:balance}#xrX.bf .pr1{display:grid;grid-template-columns:auto 1fr;gap:12px;align-items:center;font:700 14.500px/1.35 Nunito,sans-serif;color:#fff}#xrX.bf .pr1 p{margin:0}
#xrX.el{position:relative}#xrX.el .bd1{padding-top:18px}#xrX.el h2{font-size:28px;padding:0 40px}#xrX .rk{display:grid;grid-template-columns:64px 1fr;gap:10px;align-items:center}#xrX .rk .bu{width:64px;height:64px}#xrX .rk>div>b{display:block;text-align:left;font-style:normal;transform:none;margin-bottom:6px;font-size:19px;line-height:1;color:#fff;font-weight:400}#xrX .ro{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}#xrX .ro button{min-width:0;min-height:52px;padding:4px 2px;border:2.500px solid #0f1c4d;border-radius:13px;background:#fffdf6;color:#16324a;font:800 13.500px/1.2 Nunito,sans-serif;cursor:pointer}#xrX .ro small{display:block;font:700 12px/1.3 Nunito,sans-serif;opacity:.75}#xrX .ro [aria-checked=true]{background:#ffc93c;box-shadow:0 0 0 2.500px #fffdf6}#xrX .ro [aria-checked=true] small{opacity:1}
@media(max-height:700px){#xrX.bf .hd{height:128px}#xrX.bf .hd .cv3{width:220px}#xrX.bf .es{width:72px}#xrX.bf .bd1{gap:10px;padding-bottom:12px}#xrX.bf h2{font-size:30px}#xrX.bf .hi1{font-size:14px}#xrX.bf .bu3 .bu{width:46px;height:46px}#xrX.el .bd1{gap:12px}}
#bfc .ps{display:flex;align-items:center;gap:6px}#bfc #bfK{display:block;height:28px;margin:-4px 0}#bfc #bfK:empty{display:none}#bfc #bfK svg{display:block}
#xrX.rs .rs1{display:grid;grid-template-columns:auto 1fr;gap:14px;align-items:center;text-align:left;color:#fff}#xrX.rs .rs1>b{display:grid;justify-items:center;font-size:50px;line-height:.95;color:#ffc93c;font-weight:400}#xrX.rs .rs1 small{font-size:20px;color:#fff}#xrX.rs .rs1 p{margin:0;font:700 14.500px/1.35 Nunito,sans-serif;color:#fff}#xrX.rs .ps{display:flex;align-items:center;gap:8px}#xrX.rs .ps b{font-size:23px;line-height:1.1;font-weight:400}#xrX.rs #rsN{min-height:42px;margin-top:8px;padding:0 16px;font-size:16px}
#xrX.rs #rsT{position:relative;max-height:min(300px,36vh);overflow:auto;-webkit-overflow-scrolling:touch;border-radius:16px;background:#fffdf6;color:var(--ink)}#xrX.rs #rsT:not(:empty){border:3px solid #0f1c4d}#xrX.rs .bd{list-style:none;margin:0;padding:4px;text-align:left}#xrX.rs .bd li{font:inherit;display:grid;grid-template-columns:34px 1fr auto;gap:8px}#xrX.rs .bd .gap{display:block;text-align:center;min-height:0}#xrX.rs .bd li .hi{display:inline;width:auto;height:auto;padding:0 5px;border-width:2px;border-radius:7px;background:var(--sun)}#xrX.rs .bd .n{line-height:1.3}#xrX.rs .rs2 .pill,#xrX.rs #rsN{background:#fffdf6;color:#16324a}#bfc.fin .cv3{display:none}#bfc.fin .tx{gap:4px}#bfc.fin #bfK{height:24px;margin:0}#bfc.fin #bfK svg{width:30px;height:24px}#xrX.rs .bd .me{background:#ffe28a}#xrX.rs .rs2{display:grid;grid-template-columns:1fr 1fr;gap:10px}#xrX.rs .rs2 .pill{min-height:48px;font-size:17px}
@media(max-height:520px){#xrX.rs #rsT{max-height:120px}}
#bfc .cv3{position:absolute;right:62px;bottom:5px;width:116px}#xrX.bf .pz{padding-top:16px}#xrX.bf .cs{display:flex;align-items:flex-end;gap:16px}#xrX.bf .cs span{display:grid;justify-items:center;gap:5px}#xrX.bf .cs b{width:26px;height:26px;border-radius:50%;display:grid;place-items:center;background:#fffdf6;color:#16324a;border:2.5px solid #0f1c4d;font:400 16px/1 "Lilita One",Nunito,sans-serif}#xrX.bf .pz h3{text-align:center}#xrX.bf .go[disabled]{font-size:22px;opacity:.85}
.lg3{animation:lg3 2.600s ease-in-out infinite}@keyframes lg3{50%{transform:translateY(7px)}}.vit{display:grid;gap:16px}.vt{display:block;width:100%;padding:0;text-align:center;color:var(--ink);background:#fffdf6;border:3px solid var(--ink);border-radius:20px;overflow:hidden;box-shadow:0 4px 0 var(--ink)}.vt:active{transform:translateY(3px);box-shadow:0 1px 0 var(--ink)}.vi{display:flex;flex-direction:column;align-items:flex-start;justify-content:flex-end;gap:6px;height:104px;padding:10px 12px;background-size:cover;border-bottom:3px solid var(--ink)}.vi b{font-size:25px;line-height:1;color:#fff;-webkit-text-stroke:6px var(--ink);paint-order:stroke fill}.vi em{font:800 13px/1 Nunito,sans-serif;background:#fffdf6;border:2.5px solid var(--ink);border-radius:99px;padding:4px 10px}.vt .vi em.va{background:#ffc93c!important}.vt .vi em{color:var(--ink)!important}
.vp{display:grid;grid-template-columns:1fr 1.15fr 1fr;gap:8px;align-items:end;margin:12px 12px 0;padding-bottom:8px;border-bottom:7px solid #b9814f;border-radius:0 0 4px 4px}.vp>span{display:grid;justify-items:center;gap:3px;min-width:0}.vp b{max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font:800 14px/1.2 Nunito,sans-serif}.vp .big{font-size:21px;line-height:1}.vp .cr0 .big{font-size:28px}.vp .hti{margin:0;width:38px;height:31px}.vp .cr0 .hti{width:50px;height:40px}.vb{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:10px 14px 12px;font:800 14px/1.2 Nunito,sans-serif}.vb i{font-style:normal;color:#1f6fb8;white-space:nowrap}
.vta{display:block;min-height:40px;padding:0 4px;background:none;border:0;font:800 15px/1 Nunito,sans-serif;color:#1f6fb8}.vth{margin:0 0 10px;text-align:center;font-size:24px;line-height:1.1}
.bfp{display:grid;grid-template-columns:1fr 1.15fr 1fr;gap:8px;align-items:end;margin:4px 0 10px}.bfp>div{display:grid;justify-items:center;gap:4px;min-width:0}.bfp b{max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font:800 14px/1.2 Nunito,sans-serif}.bfp .big{font-size:22px}.bfp .cr0 .big{font-size:30px}
/* insignias del perfil */""")
T.update({'Reto de Reyes':'Three Kings Challenge','Clasificación del Reto de Reyes':'Three Kings Challenge leaderboard','En la nieve':'In the snow','En la nieve pisada':'In packed snow','Nieve':'Snow','Nieve pisada':'Packed snow','Banff nevado':'Snowy Banff','Banff nevado, los 18 hoyos':'Snowy Banff, all 18 holes','los 18 hoyos de Banff':'all 18 holes at Banff','El campo del reto de Reyes: los 18 hoyos de Banff con nieve, del amanecer a la aurora. Con esto encendido sale en Jugar. No guarda resultados.':'The course for the Three Kings challenge: the 18 holes at Banff in the snow, from sunrise to the northern lights. With this on, it shows up in Play. Results are not saved.'})
a="var D={";assert s.count(a)==1;s=s.replace(a,a+json.dumps(T,ensure_ascii=False)[1:-1]+', ',1)
open(f,'w',encoding='utf-8').write(s);print('ok 152',len(s))
