# Valderrama rehecho desde cero: teselas VV, VW, VX, VY, VZ (IGN + LiDAR + OSM), ambientación propia y pantalla secreta con el estilo del juego.
# Lee v71.html (el index.html de main tras el commit 62e9650 de Alfredo) y escribe index.html
import re,json
s=open('/home/claude/golf/v71.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# --- teselas: fuera la primera versión
i=s.index('<script type="application/json" id="campoV">');j=s.index('</script>',i)+9
s=s[:i]+'\n'.join(f'<script type="application/json" id="campoV{t}">'+json.dumps({**json.load(open(f'/home/claude/golf/va{t}.json')),'id':'V'+t},separators=(',',':'))+'</script>' for t in 'VWXYZ')+s[j:]
# --- hoyos
H=json.load(open('/home/claude/golf/hoyosV.json'))
a=s.index('201:{"tile":"V"');b=s.index('218:{"tile":"V"');b=s.index('\n',b)
tail=s[b-3:b];print('cola de HOLES',repr(tail))
last=s[b-1:b]
s=s[:a]+',\n'.join(f'{k}:'+json.dumps(H[k],ensure_ascii=False,separators=(',',':')) for k in sorted(H))+(',' if last==',' else '')+s[b:]
# --- terreno
rep("eD='DEPQR'.includes(d.id),eP=","eV=!!d.va,eD=eV||'DEPQR'.includes(d.id),eP=")
rep("W0={D:1,E:2,P:101,Q:108,R:110}[d.id]","W0={D:1,E:2,P:101,Q:108,R:110,VV:203,VW:201,VX:210,VY:211,VZ:212}[d.id]")
rep("sm:{value:eB?1:0},ex:","sm:{value:eB?1:0},va:{value:eV?1:0},ex:")
rep("uniform float fg,ih,sm,ex,xm;","uniform float fg,ih,sm,ex,xm,va;")
rep("  float q=in_(b.y,0.);vec3 ob=","""  /* Valderrama: bajo los alcornoques, hojarasca y tierra cálida con claros de hierba */
  if(va>.5){vec3 v=mix(vec3(.60,.46,.28),vec3(.69,.55,.34),smoothstep(.35,.65,g2));v=mix(v,vec3(.40,.56,.25),smoothstep(.46,.60,g1*.55+g3*.18+g2*.32));v=mix(v,vec3(.80,.66,.40),step(.80,n(w*3.1))*.55*(1.-smoothstep(30.,90.,d)));v=mix(v,vec3(.45,.33,.20),step(.82,n(w*4.3+7.))*.5*(1.-smoothstep(20.,70.,d)));c=mix(v*(1.+.10*(g3-.5)),SN,xm);}
  float q=in_(b.y,0.);vec3 ob=""")
rep("c=mix(mix(ob,ob*.93,st(","if(va>.5)ob=c;c=mix(mix(ob,ob*mix(.93,1.,va),st(")
rep("sm*.55*(1.-xm)*smoothstep(.40,.66,g1))","sm*.55*(1.-va)*(1.-xm)*smoothstep(.40,.66,g1))")
rep("vec3 SR=vec3(.35,.64,.27)*(1.+.07*(g3-.5));","vec3 SR=mix(vec3(.35,.64,.27),mix(vec3(.29,.60,.24),vec3(.36,.67,.27),smoothstep(.35,.65,g2)),va)*(1.+.07*(g3-.5));")
rep("vec3 fw=mix(vec3(.50,.81,.33),vec3(.43,.75,.29),st(w.x*.94-w.y*.34,11.));","vec3 fw=mix(vec3(.50,.81,.33),vec3(.43,.75,.29),st(w.x*.94-w.y*.34,11.));if(va>.5){float k1=st(w.x*.80+w.y*.60,13.),k2=st(w.x*.60-w.y*.80,13.);fw=mix(vec3(.38,.75,.28),vec3(.53,.86,.35),(k1+k2)*.5);}")
rep("in_(a.w,-.75));c=mix(c,mix(vec3(.99,.91,.68),vec3(.95,.85,.60),","in_(a.w,-.75));c=mix(c,mix(mix(vec3(.99,.91,.68),vec3(1.,.985,.93),va),mix(vec3(.95,.85,.60),vec3(.93,.91,.85),va),")
rep("mix(vec3(.66,.66,.46),vec3(.57,.64,.40),smoothstep(.35,.65,n(w*.02))),sm*(1.-smoothstep(ex,ex+150.,w.x)))","mix(mix(vec3(.66,.66,.46),vec3(.57,.64,.40),smoothstep(.35,.65,n(w*.02))),mix(vec3(.40,.56,.29),vec3(.62,.58,.36),smoothstep(.45,.7,n(w*.015))),va),sm*(1.-smoothstep(ex,ex+150.,w.x)))")
# --- decorado: el suyo, y fuera el genérico
rep("else for(const[X,F,q]of d.tr)tr.push(","else if(!eV)for(const[X,F,q]of d.tr)tr.push(")
rep(" if(eD){const far=(X,F)=>"," if(eD&&!eV){const far=(X,F)=>")
rep(" if(eP){const n=tr.length,tk="," if(eV)g.va=vaDeco(d,f,root,at);else if(eP){const n=tr.length,tk=")
rep(" if(eB){const w=eD?[]:[[-22,296]"," if(eB&&!eV){const w=eD?[]:[[-22,296]")
rep("bu.length<d.bu.length+(eC?60:d.id==='V'?0:150)","bu.length<d.bu.length+(eC?60:150)")
rep("tc=['#d9c871','#c5b65c','#a9b653','#e6d88c','#8fac4c']","tc=(eV?['#7fae45','#96bf52','#c9c062','#6b9c3f','#d8c874']:['#d9c871','#c5b65c','#a9b653','#e6d88c','#8fac4c'])")
rep(" if(eD){const L=eP?(d.id==='P'?"," if(eD&&!eV){const L=eP?(d.id==='P'?")
s=s.replace("let C16=null; /* bloque en el que se está jugando */","let C16=null; /* bloque en el que se está jugando */\n"+open('/home/claude/golf/va/deco.js').read(),1)
# --- fondo: colinas, nubes y globo a la altura del campo
rep("for(const k in patches)patches[k].visible=k===z;","{const v=ho&&HO.tile[0]==='V',hz=v?C16.f.d.hz:0;clouds2.position.y=clouds.position.y=v?hz*.8:0;if(v){const D=C16.f.d,cx=D.x0+D.w/2,cz=-(D.f0+D.h/2);for(const g of[hills,hills2,hills3,hills4])g.position.y=-900;balloon.position.set(cx-190,balloon.position.y,cz-430);balloon.h=hz+110}}\n for(const k in patches)patches[k].visible=k===z;")
# --- recorridos
rep("n:'Pedreña 18 hoyos',l:'los 18 hoyos de Pedreña'}}","n:'Pedreña 18 hoyos',l:'los 18 hoyos de Pedreña'},v:{hs:HL.slice(0,9).map(h=>h+200),k:'rV',n:'Valderrama 1 a 9',l:'los primeros nueve de Valderrama'},w:{hs:HL.slice(9).map(h=>h+200),k:'rW',n:'Valderrama 10 a 18',l:'los segundos nueve de Valderrama'},x:{hs:HL.map(h=>h+200),k:'rX',n:'Valderrama 18 hoyos',l:'los 18 hoyos de Valderrama'}},VAL=c=>'vwx'.includes(c||'-')")
rep("donde=c=>PED(c)?CO[c].l:","donde=c=>PED(c)||VAL(c)?CO[c].l:")
rep("pillT((PED(R.c)?","pillT((VAL(R.c)?{v:'Valderrama, hoyos 1 a 9',w:'Valderrama, hoyos 10 a 18',x:'Valderrama, los 18 hoyos'}[R.c]:PED(R.c)?")
rep("(HN>200?{hs:[201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218]}:HN>109?","(HN>209?CO.w:HN>200?CO.v:HN>109?")
# mientras sea secreto, ni resultados al servidor ni retos: la base de datos no conoce estos hoyos
rep("const sendHole=n=>{if(!RND.real)return;","const sendHole=n=>{if(!RND.real||HN>200)return;")
rep("$('eRt').hidden=RND.all&&!last;","$('eRt').hidden=RND.all&&!last||HN>200;$('tjR').hidden=HN>200;")
# --- pantalla secreta
i=s.index("function vaOpen(){");j=s.index("(()=>{let n=0,t=0;const s=document.getElementById('set')")
s=s[:i]+open('/home/claude/golf/va/menu.js').read()+s[j:]
# --- inglés
rep('var POST=[','var POST=[[/\\b(Hole \\d+) en (\\d+)/g,"$1 in $2"],')
rep('"Al tee": "Back to the tee"','"Al tee": "To the tee"')
T=json.load(open('/home/claude/golf/va/en.json'))
a="var D={";assert s.count(a)==1
s=s.replace(a,a+json.dumps(T,ensure_ascii=False)[1:-1]+', ',1)
s=s.replace('</body>','<style id="p71">.vaT{display:grid;justify-items:center;gap:2px}.vaT svg{width:84px;height:84px}</style><!-- valderrama-2 --></body>',1)
open('/home/claude/golf/index.html','w').write(s);print('ok',len(s))
