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
R("sitio=h=>SIT[h]||(","sitio=h=>SIT[h]||(h>600?['ca','Banff Springs',h-600,'Alberta, Canadá',['','']]:")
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
R("pillT((MUN(R.c)?{","pillT((BFN(R.c)?{o:'Banff nevado, los 18 hoyos'}[R.c]:MUN(R.c)?{")
R("(RND.ev?CO.e:HN>509?","(RND.ev?CO.e:HN>600?CO.o:HN>509?")
R("MUN(q.c)?L('Los 18 pares 3','The 18 par 3s'):","BFN(q.c)?L('Banff nevado','Snowy Banff'):MUN(q.c)?L('Los 18 pares 3','The 18 par 3s'):")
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
T.update({'En la nieve':'In the snow','En la nieve pisada':'In packed snow','Nieve':'Snow','Nieve pisada':'Packed snow','Banff nevado':'Snowy Banff','Banff nevado, los 18 hoyos':'Snowy Banff, all 18 holes','los 18 hoyos de Banff':'all 18 holes at Banff','El campo del reto de Reyes: los 18 hoyos de Banff con nieve, del amanecer a la aurora. Con esto encendido sale en Jugar. No guarda resultados.':'The course for the Three Kings challenge: the 18 holes at Banff in the snow, from sunrise to the northern lights. With this on, it shows up in Play. Results are not saved.'})
a="var D={";assert s.count(a)==1;s=s.replace(a,a+json.dumps(T,ensure_ascii=False)[1:-1]+', ',1)
open(f,'w',encoding='utf-8').write(s);print('ok 152',len(s))
