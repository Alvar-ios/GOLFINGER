"""122 · Equipo nuevo por marcas (RING, FingerMade, Feetleist) en modo pruebas, con el interruptor «eq».
Los palos, sus números y sus modelos van en equipo/ y solo se bajan con el interruptor puesto. Con él apagado no cambia nada."""
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# físicas: cuatro ajustes nuevos, neutros en los palos de siempre
r("   line, rw, rd, jit (putter):","   sc: cuánto spin de menos llevan los hierros cortos; top: a partir de qué vueltas se frena el spin de los wedges\n   cap: máximo de velocidad que se puede perder por el fallo; mh: miss solo para arriba y abajo de la cara (0: el de miss)\n   ex: exigencia; con la cara casi recta curva menos de lo normal y, cuanto más abierta o cerrada, más\n   line, rw, rd, jit (putter):")
r("line:1,rw:1,rd:1,jit:0},GEAR={","line:1,rw:1,rd:1,jit:0,sc:0,cap:9,mh:0,top:0,ex:0},GEAR={")
r("c.spin=c.b.spin*g.spin;","c.spin=c.b.spin*g.spin*(1-g.sc*Math.min(1,Math.max(0,(c.b.la-14.8)/9)));")
r("o.v=c.vmax*o.power*(1-(c.kind==='wood'?.17:.21)*g.miss*Math.min(1.2,q));","o.v=c.vmax*o.power*(1-Math.min(g.cap,(c.kind==='wood'?.17:.21)*g.miss*Math.min(1.2,q)));")
r("o.v*=1-.05*g.miss*h*h;return o}","o.v*=1-.05*(g.mh||g.miss)*h*h;return o}")
r("if(fat){o.v*=1-.35*fat;o.rpm*=1-.4*fat;o.fat=fat}}","if(fat){o.v*=1-.35*fat;o.rpm*=1-.4*fat;o.fat=fat}\n  if(u.top&&o.rpm>u.top)o.rpm=u.top+(o.rpm-u.top)*.2}")
r("const sl=c.sl/g.work;","const sl=c.sl/(g.work*(1+g.ex*(Math.min(2,Math.abs(f2p)/1.6)-1)));")
# qué equipo se lleva puesto: el de siempre o el nuevo
r("let shaftT={};\n","let shaftT={};\n/* equipo por marcas, en modo pruebas: equipo/nuevo.js deja en window.EQN sus palos, textos y modelos */\nconst EQA=()=>window.EQN&&EQN.on()?EQN.eq:cfg.eq,EQT=()=>window.EQN&&EQN.on()?EQN.EQ():EQ;\n")
r("delete MOD[k]}\n const E=cfg.eq,","delete MOD[k]}\n if(window.EQN&&EQN.on())fam=EQN.monta(fam);\n const E=cfg.eq,")
r("const look_=()=>JSON.stringify([cfg.eq,cfg.ch]);","const look_=()=>JSON.stringify([EQA(),cfg.ch]);")
r("for(const q in cfg.eq)Golf.equip(q,cfg.eq[q]);tbKey_=1;const f=Object.keys(FAM).filter(q=>famN[q]!==cfg.eq[q]);f.forEach(q=>famN[q]=cfg.eq[q]);","const E=EQA();for(const q in E)Golf.equip(q,E[q]);tbKey_=1;const f=Object.keys(FAM).filter(q=>famN[q]!==E[q]);f.forEach(q=>famN[q]=E[q]);")
r("v:c.g.id,p,pure","v:c.g.son||c.g.id,p,pure")
r("bg=c.kind==='putt'?'#dde6ec'","bg=c.g.cara?c.g.cara:c.kind==='putt'?'#dde6ec'")
r('r="${c.g.sweet>.15?14:','r="${c.g.aro?c.g.aro:c.g.sweet>.15?14:')
r("cfg.eq.putt==='blade'?.045:.07","club().g.hoja||cfg.eq.putt==='blade'&&!club().g.marca?.045:.07")
r("cfg.eq.putt==='blade'?-.004:.02","club().g.hoja||cfg.eq.putt==='blade'&&!club().g.marca?-.004:.02")
# pantalla de Equipo
r("const x=Golf.shot(c,1,1,0,0),q=Golf.launch(x,0);Golf.run(q);return stC[k]","const x=c.g.top?Golf.short(c,1,0,0,0,1,cfg.assist):Golf.shot(c,1,1,0,0),q=Golf.launch(x,0);Golf.run(q);return stC[k]")
r("else{const e=EQ[GE],o=e.o[cfg.eq[GE]],c=CLUBS[geI];","else{const e=EQT()[GE],A=EQA(),o=e.o[A[GE]],c=CLUBS[geI];")
r("""class="big"`,cfg.eq[GE]===k,e.o[k][0])""","""class="big"`,A[GE]===k,e.o[k][0])""")
r("$('eqC').innerHTML=GE==='putt'?'':e.t+'<br>Datos del '+e.w+'.'}","$('eqC').innerHTML=window.EQN&&EQN.on()?EQN.pie():GE==='putt'?'':e.t+'<br>Datos del '+e.w+'.'}")
r("else if(d.o){cfg.eq[GE]=d.o;","else if(d.set){EQN.todo(d.set);tone(520,780,.07,.14,'triangle');eqShow(GE,geI);save()}else if(d.o){EQA()[GE]=d.o;")
r("geI=EQ[g].i;","geI=EQT()[g].i;")
# modo pruebas
r("const PRU_OK={app:0,","const PRU_OK={eq:0,app:0,")
r("const PRUL=[['app',","const PRUL=[['eq','Equipo por marcas','RING (fácil), FingerMade (medio) y Feetleist (pro), con modelos y balance nuevos. Se eligen en Equipo.'],['app',")
r("function pruPon(){","""/* equipo por marcas: se baja la primera vez que se enciende; al encender o apagar se vuelven a montar los palos */
let eqEst=0;function eqPon(){const on=pru('eq');if(on&&!window.EQN){if(!eqPon.p){eqPon.p=1;const q=document.createElement('script');q.src='equipo/nuevo.js?v=1';q.onload=()=>{EQNinit({T,V,Golf,MOD,CLUBS,MC,steel,paint,tex,part,hull,between,PIV,D0,REST,FAM,cfg,LX,pru,GE:()=>GE,shaftT:()=>shaftT,listo:eqRe});eqPon()};q.onerror=()=>{eqPon.p=0;q.remove();setTimeout(eqPon,4000)};document.head.append(q)}return}if(on!==!!eqEst&&window.EQN){eqEst=on?1:0;eqRe()}}
function eqRe(){for(const q in famN)if(q!=='ch')delete famN[q];setN='';if(GE)eqShow(GE,geI);else{refit();for(const k in MOD)MOD[k].g.visible=k===club().id;shaft.material=shaftT[MOD[club().id].sh]}}
function pruPon(){eqPon();""")
open(p,'w',encoding='utf-8').write(s);print('ok')
