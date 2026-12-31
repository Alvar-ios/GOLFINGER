"""140: «Los 18 pares 3», un recorrido con los 18 pares 3 más famosos del mundo (hoyos 501-518), SIN PUBLICAR: sale en Jugar con el interruptor «p3» del modo pruebas.
Una tesela por hoyo en campos/mu/ (el 7 es el 407, de Pebble Beach). Datos y scripts en tools/pares3/. No cambia nada de los demás campos.
Arregla de paso el botón de empezar 9 hoyos en Pebble Beach y Valderrama (modo pruebas), que fallaba. Uso: python3 tools/patches/patch140.py index.html"""
import sys,os,json
f=sys.argv[1];s=open(f,encoding='utf-8').read();AQ=os.path.dirname(os.path.abspath(__file__));P=lambda n:open(os.path.join(AQ,'p140',n),encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
# ---------- física: cota de partida (la montaña de Sudáfrica no cabe en 16 bits) y viento de cada sitio
R("if(i%W)q[i]+=q[i-1];z[i]=q[i]*.002}\n if(d.pb)","if(i%W)q[i]+=q[i-1];z[i]=q[i]*.002+(d.z0||0)}\n if(d.pb)")
R("d=mar?(q<.75?112+gauss()*20:q<.9?25+gauss()*24:Math.random()*360):","d=mar===2||mar===3?Math.random()*360:mar?(q<.75?112+gauss()*20:q<.9?25+gauss()*24:Math.random()*360):")
R("Math.max(mar?7:3,(mar?18:15)*","Math.max(mar&&mar!==3?7:3,(mar&&mar!==3?18:mar===3?12:15)*")
R("Golf.windNew(HN>400));if(RND.imp)","Golf.windNew(HN>400&&HN<500));if(RND.imp)")
R("RND.rid=uid();RND.real=1;RND.recs={}}$('mulB').hidden=true;","RND.rid=uid();RND.real=1;RND.recs={}}if(HN>500)RND.w=seeded(RND.seed+'w'+HN,()=>Golf.windNew(MUV.includes(HN-500)?2:3));$('mulB').hidden=true;")
# la montaña (18): por debajo de la salida la bola cae a plomo, frenada por el aire, en vez de planear 500 metros. Solo en esa tesela
R("t.wet=(pf,pr)=>q.roja(...at(pf,pr))","t.wet=(pf,pr)=>q.roja(...at(pf,pr)),t.caida=q.d.mu===18")
R("  b.w*=1-h/24;b.W=b.ax.map(x=>x*b.w);","  b.w*=1-h/24;if(b.gnd&&b.gnd.caida&&b.p[1]<-12){const k=1-h*.07;b.v[0]*=k;b.v[2]*=k;b.w*=1-h/2.5}b.W=b.ax.map(x=>x*b.w);")
R("E=D+dh,max=lie==='tee'","E=dh<-250&&G.f&&G.f.d.mu===18?D-165:D+dh,max=lie==='tee'")
R("function aimCam(){","function aimCam(){if(HN===518&&lie==='tee'&&G.f&&G.f.d.mu===18){mP.set(0,36,12);mL.set(0,-21,-38);return}")
# ---------- teselas
R("TDIR=k=>k[0]==='M'?'pb'","TDIR=k=>k[0]==='W'?'mu':k[0]==='M'?'pb'")
R("d.data=null;await q_;\n","d.data=null;await q_;if(d.mu)await muBaja(d);\n")
R("marH=()=>zone==='hole'&&HO.tile[0]==='M',","marH=()=>zone==='hole'&&'MW'.includes(HO.tile[0]),marS=()=>zone==='hole'&&(HO.tile[0]==='M'||!!(C16&&C16.f&&C16.f.d.agu===2)),")
R("const marZ=(X,F)=>{const g=MR.j.n,","const marZ=(X,F,M=MR)=>{const g=M.j.n,")
R("return b(g,u,v);const l=MR.j.l;","return b(g,u,v);const l=M.j.l;")
R("AC.state==='running'&&marH()&&","AC.state==='running'&&marS()&&")
R("if(marZ(X+Math.cos(a)*r,F+Math.sin(a)*r)<-.6)","if(marZ(X+Math.cos(a)*r,F+Math.sin(a)*r,D.mr||MR)<-.6)")
R("function pbDeco(d,f,root,at,V_){",P('mundo.js')+P('mundo2.js')+"function pbDeco(d,f,root,at,V_){")
R(" if(d.pb)an.push(...pbDeco(d,f,root,at,V_));"," if(d.pb)an.push(...(d.mu?muDeco:pbDeco)(d,f,root,at,V_));")
R("k=clamp(Math.hypot(X-x,F-y)/190);if(d.pb)return k?lerp(f.hr(x,y)[0],marZ(X+d.o[0],F+d.o[1])+d.hz,","k=clamp(Math.hypot(X-x,F-y)/190);if(d.pb)return k?lerp(f.hr(x,y)[0],marZ(X+d.o[0],F+d.o[1],d.mr||MR)+d.hz,")
R("if(eV||eP)g.va=vaDeco(d,f,root,at);else{","if(d.mu)g.fin=()=>d.mr.t.forEach(t=>t.dispose());if(eV||eP)g.va=vaDeco(d,f,root,at);else{")
# ---------- terreno: el mismo sombreado que Pebble, con el suelo, la roca y la arena de cada sitio
R("ME:409,MF:411}[d.id]","ME:409,MF:411}[d.id]||d.mu&&500+d.mu")
R("if(d.pb)Object.assign(hU,{xm:{value:0},tC:{value:MR.t[0]},tD:{value:MR.t[1]},og:{value:new T.Vector2(...d.o)},hz_:{value:d.hz}});",
  "if(d.pb)Object.assign(hU,{xm:{value:0},tC:{value:(d.mr||MR).t[0]},tD:{value:(d.mr||MR).t[1]},og:{value:new T.Vector2(...d.o)},hz_:{value:d.hz},ar_:{value:new T.Vector4(...(d.ar_||[-100,-150,2500,2050]))},mo_:{value:d.agu===1||d.agu===3?.16:1},rl_:{value:d.mu===18?100:1},sc_:{value:new T.Vector3(...(d.mu&&MUA[d.mu]||[1,1,1]))},r1_:{value:d.mu?colr(d.pal.r[0]):new T.Color(.86,.73,.53)},r2_:{value:d.mu?colr(d.pal.r[1]):new T.Color(.63,.51,.39)}});")
R("uniform sampler2D tC,tD;uniform vec2 og;uniform float hz_,time;\n#endif\nuniform sampler2D tA,tB,rz;","uniform sampler2D tC,tD;uniform vec2 og;uniform vec4 ar_;uniform vec3 sc_,r1_,r2_;uniform float hz_,time,mo_,rl_;\n#endif\nuniform sampler2D tA,tB,rz;")
R("texture2D(tC,(W+100.*vec2(1.,1.5))/vec2(2500.,2050.)+(vec2(n(w*.35),n(w*.35+19.))-.5)*.0013)","texture2D(tC,(W-ar_.xy)/ar_.zw+(vec2(n(w*.35),n(w*.35+19.))-.5)*3.2/ar_.zw)")
R("float ti=texture2D(tD,(W+100.*vec2(1.,1.5))/vec2(2500.,2050.)).g*100.,rk=","float ti=texture2D(tD,(W-ar_.xy)/ar_.zw).g*100.,rk=")
R("vec3 ro=mix(vec3(.86,.73,.53),vec3(.63,.51,.39),smoothstep(.30,.70,ve));","vec3 ro=mix(r1_,r2_,smoothstep(.30,.70,ve));")
R("rkk=rk*(1.-smoothstep(24.,44.,hs))","rkk=rk*(1.-smoothstep(24.*rl_,44.*rl_,hs))")
R("float moj=(1.-smoothstep(.35,1.15,hs+.22*sin(time*.85+n(W*.07)*8.)));","float moj=(1.-smoothstep(.35*mo_,1.15*mo_,hs+.22*mo_*sin(time*.85+n(W*.07)*8.)));")
R("#ifdef MAR\nc=mix(c,pr,pl);\n#endif\n","#ifdef MAR\nc*=mix(vec3(1.),sc_,in_(a.w,0.));c=mix(c,pr,pl);\n#endif\n")
R("const v=ho&&'VKM'.includes(HO.tile[0])","const v=ho&&'VKMW'.includes(HO.tile[0])")
R("let C16=null; /* bloque en el que se está jugando */","let C16=null; /* bloque en el que se está jugando */\n/* pares 3 junto al mar o en links: ahí sopla más */\nconst MUV=[2,3,5,8,11,15,16],colr=c=>new T.Color(c);")
# ---------- flores y plantas: abeto y saguaro; en Yale, otoño
R("const p=d.pb?rnd()<.8?6:rnd()<.5?3:1:","const p=d.mu?(d.mu===1||d.mu===10||d.mu===18?(rnd()<.6?2:6):rnd()<.45?2:rnd()<.6?1:d.mu===4?3:5):d.pb?rnd()<.8?6:rnd()<.5?3:1:")
R("for(let i=0,n=0;n<(d.va?3400:1300)&&i<80000;i++)","for(let i=0,n=0;n<(d.mu?900:d.va?3400:1300)&&i<80000;i++)")
R("if(d.cc&&q[3]===12)return col.setRGB(","if(d.mu===9){const k=q[8]===undefined?v:(v*7+w*3)%1;return k<.34?col.setRGB(1.75+.4*w,.72+.2*w,.38):k<.62?col.setRGB(1.9+.3*w,1.18+.2*w,.45):k<.80?col.setRGB(1.35+.3*w,.50,.36):col.setRGB(1.05+.2*w,1.0,.75)}if(d.cc&&q[3]===12)return col.setRGB(")
a=",16:[.12,.9,[[1.72,.98,.48,1.05]]]};";assert s.count(a)==1
s=s.replace(a,",16:[.12,.9,[[1.72,.98,.48,1.05]]],17:[.10,.45,[[1.25,.92,.80,.9],[2.75,.55,.95,.9]]],18:[.17,2.6,[]]};")
a="[.12,1.80,.02,.76,.26,.62],[.26,2.08,0,.44,.15,.38]],'#1f4030','#5d8a49',.22)])]];";assert s.count(a)==1
s=s.replace(a,a[:-2]+""",
  /* abeto: conos en pisos */
  [J([[cy(.09,.16,.8,6),'#6a4a34','#8a644a'],...[[.55,1.0,1.25],[1.25,.82,1.15],[1.95,.62,1.05],[2.6,.42,1.05]].map(([y,r,h],i)=>[new T.ConeGeometry(r,h,8),'#1f4a36',i%2?'#4d8a58':'#437c50',[0,y+h*.32,0],[1,1,1],[0,i*.7,0]])]),
   J([[cy(.09,.16,.8,5),'#6a4a34','#8a644a'],...[[.6,1.0,1.7],[1.7,.70,1.6],[2.6,.42,1.2]].map(([y,r,h],i)=>[new T.ConeGeometry(r,h,6),'#1f4a36',i%2?'#4d8a58':'#437c50',[0,y+h*.32,0]])])],
  /* saguaro */
  [J([[cy(.15,.17,2.5,9),'#4f8a4a','#7ab563'],[oc,'#7ab563','#8cc474',[0,2.5,0],[.15,.17,.15]],...[[1,.95,.75],[-1,1.25,.60]].flatMap(([e,y,h])=>[[cy(.09,.09,.42,7),'#4f8a4a','#6aa557',[e*.10,y,0],[1,1,1],[0,0,-e*1.45]],[cy(.095,.10,h,7),'#5f9a54','#7ab563',[e*.46,y,0]],[oc,'#7ab563','#8cc474',[e*.46,y+h,0],[.095,.11,.095]]]),[oc,'#fff6e2','#ffffff',[0,2.68,0],[.09,.06,.09]]]),
   J([[cy(.15,.17,2.6,6),'#4f8a4a','#7ab563'],[cy(.09,.10,1.0,5),'#5f9a54','#7ab563',[.42,.95,0]],[cy(.09,.10,.8,5),'#5f9a54','#7ab563',[-.42,1.2,0]]])]];""")
# ---------- hoyos y recorridos
H=json.loads(P('hoyosW.json'));EN={'El estadio':'The Stadium','El faro':'The Lighthouse','El búnker en el green':'The bunker in the green','El cortito sobre el mar':'The short one over the sea','El búnker del diablo':"The Devil's bunker",'El green que flota':'The floating green','Por encima del Pacífico':'Over the Pacific','El green isla':'The island green','El hoyo 19':'The 19th hole'}
for e in H.values():
    if e['sub'] in EN:e['sen']=EN[e['sub']]
H['518']['nen']='Legend, South Africa'
R("const HOLES={\n","const HOLES={\n"+',\n'.join(f'{k}:'+json.dumps(H[k],ensure_ascii=False,separators=(',',':')) for k in sorted(H))+',\n')
R("l:'los 18 hoyos de Pebble Beach'}},PBM=c=>","l:'los 18 hoyos de Pebble Beach'},f:{hs:HL.slice(0,9).map(h=>h+500),k:'rF',n:'Los 18 pares 3, 1 a 9',l:'los primeros nueve de los 18 pares 3'},g:{hs:HL.slice(9).map(h=>h+500),k:'rG',n:'Los 18 pares 3, 10 a 18',l:'los segundos nueve de los 18 pares 3'},h:{hs:HL.map(h=>h+500),k:'rH',n:'Los 18 pares 3',l:'los 18 pares 3 más famosos'}},MUN=c=>'fgh'.includes(c||'-'),PBM=c=>")
R("CAMP=h=>h>400?'m'","CAMP=h=>h>500?'y':h>400?'m'");R("DE=h=>h>400?' de Pebble Beach'","DE=h=>h>500?' de los 18 pares 3':h>400?' de Pebble Beach'");R("hn=n=>n>400?n-400:","hn=n=>n>500?n-500:n>400?n-400:")
R("donde=c=>PED(c)||VAL(c)||CCM(c)||PBM(c)?","donde=c=>PED(c)||VAL(c)||CCM(c)||PBM(c)||MUN(c)?")
R("pillT((PBM(R.c)?{","pillT((MUN(R.c)?{f:'Los 18 pares 3, hoyos 1 a 9',g:'Los 18 pares 3, hoyos 10 a 18',h:'Los 18 pares 3'}[R.c]:PBM(R.c)?{")
R("(RND.ev?CO.e:HN>409?","(RND.ev?CO.e:HN>509?CO.g:HN>500?CO.f:HN>409?")
R("PBM(q.c)?'Pebble Beach':CCM(q.c)","MUN(q.c)?L('Los 18 pares 3','The 18 par 3s'):PBM(q.c)?'Pebble Beach':CCM(q.c)")
R("camp:HN>400?'Pebble Beach':","camp:HN>500?LX(HO.nom,HO.nen||HO.nom):HN>400?'Pebble Beach':")
R("const s=PN_[PBM(z.q.c)?'m':","const s=PN_[MUN(z.q.c)?'y':PBM(z.q.c)?'m':")
R("RND.xr?'x':HN>400?'m':","RND.xr?'x':HN>500?'y':HN>400?'m':")
R("$('iX').textContent=(HO.name?HO.name+'. ':'')+HO.txt;","$('iX').textContent=HO.en?LX(`${HO.nom}, ${HO.sub}. ${HO.txt}`,`${HO.nen||HO.nom}, ${HO.sen||HO.sub}. ${HO.en}`):(HO.name?HO.name+'. ':'')+HO.txt;")
# ---------- elegir campo, en pruebas
a='<span id="e4m"></span><span><b class="big">Pebble Beach</b><small id="s4m"></small></span></span></button>\n';assert s.count(a)==1
s=s.replace(a,a+'    <button type="button" class="pill crs" data-c="y" id="crY" hidden><img data-s="pares3" data-v="1" alt="" width="800" height="444" decoding="async"><span class="cb"><span id="e4y"></span><span><b class="big">Los 18 pares 3</b><small id="s4y"></small></span></span></button>\n')
R("v:'Valderrama',m:'Pebble Beach'}","v:'Valderrama',m:'Pebble Beach',y:'Los 18 pares 3'}")
R("function cpo(){return cfg.campo==='m'&&pru('pb')?'m':","function cpo(){return cfg.campo==='y'&&pru('p3')?'y':cfg.campo==='m'&&pru('pb')?'m':")
R("v:'x',m:'u'},mejorV","v:'x',m:'u',y:'h'},mejorV");R("{n:'ab',p:'pq',k:'jk',v:'vw',m:'st'}[q]","{n:'ab',p:'pq',k:'jk',v:'vw',m:'st',y:'fg'}[q]")
R("RND.c=cfg.modo==='9'?{n:'ab',p:'pq',k:'jk'}[cpo()]","RND.c=cfg.modo==='9'?{n:'ab',p:'pq',k:'jk',v:'vw',m:'st',y:'fg'}[cpo()]")
R("q==='v'||q==='m'?LX('En pruebas","q==='v'||q==='m'||q==='y'?LX('En pruebas")
R("{p:101,k:301,v:201,m:401}[cpo()]","{p:101,k:301,v:201,m:401,y:501}[cpo()]")
R("crsPon('crM',pru('pb'));if(cfg.campo==='v'&&!pru('va')||cfg.campo==='m'&&!pru('pb'))","crsPon('crM',pru('pb'));crsPon('crY',pru('p3'));if(cfg.campo==='v'&&!pru('va')||cfg.campo==='m'&&!pru('pb')||cfg.campo==='y'&&!pru('p3'))")
R("mull:1,pb:0,va:0}","mull:1,pb:0,va:0,p3:0}")
R("const PRUL=[['pb',","const PRUL=[['p3','Los 18 pares 3','Los 18 pares 3 más famosos del mundo, uno detrás de otro. Con esto encendido sale en Jugar, con los demás campos. No nieva y no guarda resultados.'],['pb',")
R("pb: Pebble Beach · va: Valderrama · app:","p3: los 18 pares 3 · pb: Pebble Beach · va: Valderrama · app:")
R("${EMB[c==='m'||c&&PBM(c)?'m':","${EMB[c==='y'||c&&MUN(c)?'y':c==='m'||c&&PBM(c)?'m':")
i=s.index("const EMB={m:'");s=s[:i]+"const EMB={y:'<svg viewBox=\"0 0 32 32\" aria-hidden=\"true\"><circle cx=\"16\" cy=\"17\" r=\"12\" fill=\"#3cb4e0\" stroke=\"#16324a\" stroke-width=\"1.800\"/><path d=\"M7.500 12c3-3 6-2 7 0s-1.500 3-.5 5-1 4-2.500 6c-2-2-5-3-6-6.500-.2-1.800.8-3.500 2-4.500zM18.500 14c2-2 5.500-2.500 8 .5 1 3 .5 6-1.500 8.500-2-.5-2-3-4-3.500s-4-3-2.500-5.500z\" fill=\"#7ec850\" stroke=\"#16324a\" stroke-width=\"1.300\" stroke-linejoin=\"round\"/><path d=\"M18 13V2.500l7.500 2.800L18 8.200\" fill=\"#ff5a3c\" stroke=\"#16324a\" stroke-width=\"1.600\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>',m:'"+s[i+len("const EMB={m:'"):]
# ---------- inglés
T={'Los 18 pares 3':'The 18 par 3s','Los 18 pares 3, 1 a 9':'The 18 par 3s, 1 to 9','Los 18 pares 3, 10 a 18':'The 18 par 3s, 10 to 18','Los 18 pares 3, hoyos 1 a 9':'The 18 par 3s, holes 1 to 9','Los 18 pares 3, hoyos 10 a 18':'The 18 par 3s, holes 10 to 18','los primeros nueve de los 18 pares 3':'the front nine of the 18 par 3s','los segundos nueve de los 18 pares 3':'the back nine of the 18 par 3s','los 18 pares 3 más famosos':'the 18 most famous par 3s','Los 18 pares 3 más famosos del mundo, uno detrás de otro. Con esto encendido sale en Jugar, con los demás campos. No nieva y no guarda resultados.':'The 18 most famous par 3s in the world, one after another. With this on, it shows up in Play with the other courses. No snow, and results are not saved.'}
a="var D={";assert s.count(a)==1;s=s.replace(a,a+json.dumps(T,ensure_ascii=False)[1:-1]+', ',1)
open(f,'w',encoding='utf-8').write(s);print('ok 140',len(s))
