# Parche 144: bolas de marca con físicas propias (modo pruebas, pru('bo')). Uso: python3 patch144.py index.html equipo/pantalla.js equipo/avatar-ui.js
import sys
def abre(f):return open(f,encoding='utf-8').read()
f=sys.argv[1];s=abre(f)
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# ---------- físicas
R("const launch=(o,green)=>newBall(o.v,o.la,o.dir,o.rpm,o.tilt,green);","""/* ---------- La bola ----------
   Lo que cambia cada bola respecto a la de siempre. v: velocidad en palos largos · la: grados de más · sl y sw: spin con palos largos y con wedges
   cur: cuánto curva · wd: cuánto la mueve el viento · pl: cuánto se nota abrir o cerrar la cara del putter. bola(null), la de siempre.
   Los palos largos y los wedges no van por nombre sino por el ángulo de salida, con paso suave de unos a otros.
   Se aplica una sola vez a cada golpe (o.bl), para que la velocidad y el spin que se enseñan sean los que lleva la bola */
const BL0={id:'',v:1,la:0,sl:1,sw:1,cur:1,wd:1,pl:1},BL={...BL0},bola=o=>{Object.assign(BL,BL0,o||{});MD.c={};for(const k in PC)delete PC[k]};
const launch=(o,green)=>{if(BL.id&&!o.bl&&!o.whiff){o.bl=1;if(green)o.dir*=BL.pl;else{const q=ss(16,30,o.la);o.v*=1+(BL.v-1)*(1-q);o.rpm*=BL.sl+(BL.sw-BL.sl)*q;o.tilt*=BL.cur;if(o.la>4)o.la+=BL.la*(1-.5*q)}}return newBall(o.v,o.la,o.dir,o.rpm,o.tilt,green)};""")
R("const lejos=c=>MD.g===1?c.carry*YD:MD.c[c.id+c.g.id]??=run(newBall(c.vmax,c.la,0,c.spin,0)).carry;","const lejos=c=>MD.g===1&&!BL.id?c.carry*YD:MD.c[c.id+c.g.id]??=run(launch({v:c.vmax,la:c.la,dir:0,rpm:c.spin,tilt:0},0)).carry;")
R("return{freeze,","return{bola,BL,freeze,")
R("[q.p[0],q.p[2]];b.wind=wv}","[q.p[0],q.p[2]];b.wind=Golf.BL.id?wv.map(x=>x*Golf.BL.wd):wv}")
# ---------- interruptor, descarga y piezas
R("cu:0}","cu:0,bo:0}")
R("const PRUL=[","const PRUL=[['bo','Bolas de marca','Siete bolas en Equipo, pestaña Bolas. Cada una vuela distinto, y se pueden personalizar con color, línea y tus iniciales. Cambia los golpes: no guarda resultados.'],")
R("pide('ropa',()=>pide('pantalla',()=>{EQNinit({","pide('ropa',()=>pide('bolas',()=>pide('pantalla',()=>{EQNinit({premPon:()=>premPon(),bolaCambia,feo,")
R("listo:()=>eqPon(1)});eqPon(1)}))));return}","listo:()=>eqPon(1)});eqPon(1)})))));return}")
R("q.src='equipo/'+f+'.js?v=10'","q.src='equipo/'+f+'.js?v=11'");R("q.src='equipo/'+f+'.js?v=2'","q.src='equipo/'+f+'.js?v=3'")
R("EQN.pon()}else EQN.quita();eqRe()}}","EQN.pon()}else EQN.quita();eqRe()}if(window.BOLAS)BOLAS.pon()}\n/* al cambiar de bola, fuera lo que estaba calculado con la de antes */\nfunction bolaCambia(){for(const o of[stC,NOTA])for(const k in o)delete o[k];tbKey='';if(window.EQN&&EQN.borra)EQN.borra()}")
R("function premPon(){if(avOn()){AVA.bola(bolaM,EST);return}","const BM0=bolaM.map;function premPon(){premPon_();if(window.BOLAS&&BOLAS.on)BOLAS.viste(bolaM)}\nfunction premPon_(){if(avOn()){AVA.bola(bolaM,EST);return}bolaM.map=BM0;")
open(f,'w',encoding='utf-8').write(s)
# ---------- pantalla de Equipo
g=sys.argv[2];s=abre(g)
R("let tab='bolsa',sel='DR'","let BO=null,tab='bolsa',sel='DR'")
R("/* ---------- Fichas de los palos ---------- */","BO=EQNbolas(k,E,{MA,bar,L2});E.borra=()=>{for(const q in DT)delete DT[q]};\n/* ---------- Fichas de los palos ---------- */")
R("['ropa','Ropa','Outfit']].map(","...(BO.on?[['bolas','Bolas','Balls']]:[]),['ropa','Ropa','Outfit']].map(")
R("R.dataset.t=tab;","if(tab==='bolas'&&!BO.on)return abre('bolsa');BO.on?R.dataset.b5=1:delete R.dataset.b5;R.dataset.t=tab;")
R("tab==='palos'?nom(sel):'';","tab==='palos'?nom(sel):tab==='bolas'?BO.nom():'';")
R("else if(tab==='fit')p.innerHTML=fitHtml();","else if(tab==='fit')p.innerHTML=fitHtml();else if(tab==='bolas'){p.innerHTML=BO.html(GO(PR_));BO.caras(p)}")
R("const x=marca(sel);if(rosa!==x)","const x=tab==='bolas'?BO.marca()||'cubo':marca(sel);if(rosa!==x)")
R("const[a,b]=MA[x].r;","const[a,b]=x==='cubo'?['#cfe6b4','#eff8e2']:MA[x].r;")
R("function saca(p,l,t){const b=","function saca(p,l,t){const bo=tab==='bolas'&&k.GE()!=='ropa';BO.G.visible=bo;if(bo){if(B3)B3.ve(false);k.head.visible=k.shaft.visible=false;const d=BO.mueve(p,l,t,gA);stage.position.set(0,1.5,-.42);stage.scale.setScalar(gA*(d+.42)*.455);stage.lookAt(p);gira(t);return 1}const b=")
R("function abre(t='bolsa'){","function abre(t='bolsa'){BO.sal();")
R("function cierra(){E.zonas();","function cierra(){BO.sal();E.zonas();")
R("const d=b.dataset;\n if(d.tab)","const d=b.dataset;\n if(tab==='bolas'&&BO.toca(d)){clin();ui();return}\n if(d.tab)")
R("function prueba(id,mo,e,n=130){","function prueba(...a){const v=BO.on?{...Golf.BL}:null;if(v)Golf.bola(null);/* los palos se comparan con la bola de siempre */const r=prueba_(...a);if(v)Golf.bola(v);return r}\nfunction prueba_(id,mo,e,n=130){")
R("addEventListener('keydown',e=>{if(!E.on()","R.addEventListener('input',e=>{if(e.target.classList.contains('blN'))BO.mia({n:k.feo(e.target.value)?'':e.target.value})});\naddEventListener('keydown',e=>{if(!E.on()")
open(g,'w',encoding='utf-8').write(s)
# ---------- con las bolas de marca, el editor del jugador solo lleva la estela
g=sys.argv[3];s=abre(g)
R("E.abre=z=>{abierta=1;","const tBo=TABS.find(t=>t.id==='bola'),tB0=[tBo.n,tBo.subs];\nE.abre=z=>{const bo=window.BOLAS&&BOLAS.on;tBo.n=bo?['Estela','Trail']:tB0[0];tBo.subs=bo?tB0[1].slice(2):tB0[1];if(sub.bola&&!tBo.subs.some(q=>q.id===sub.bola))sub.bola=tBo.subs[0].id;abierta=1;")
open(g,'w',encoding='utf-8').write(s)
print('ok 144')
