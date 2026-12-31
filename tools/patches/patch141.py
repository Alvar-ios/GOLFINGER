"""141: «Tu jugador», el editor de cara, cuerpo, ropa, gorras, accesorios, bola y estela, SIN PUBLICAR: sale con el interruptor «cu» del modo pruebas.
Todo lo nuevo está en equipo/avatar.js (datos, cara, pelo, prendas, bola) y equipo/avatar-ui.js (la pantalla), que solo se bajan con el interruptor encendido.
Aquí van los enganches: con él apagado, CHM(), buildMan(), tvCara() y premPon() hacen exactamente lo de antes. Uso: python3 tools/patches/patch141.py index.html equipo/ropa.js"""
import sys
def abre(f):return open(f,encoding='utf-8').read()
f=sys.argv[1];s=abre(f)
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
# ---------- qué lleva puesto: con el editor, lo que diga AVA
R("const CHM=()=>window.EQN&&EQN.on()?EQN.ropa():cfg.ch;","""const avOn=()=>!!(window.AVA&&AVA.on),CHM=()=>avOn()?AVA.M():window.EQN&&EQN.on()?EQN.ropa():cfg.ch;
/* cortes. m, manga: 0 larga, 1 corta, 2 sin · j, bajo de jersey · c, cuello: r redondo, p polo, a alto, v pico. v, pernera: 0 larga, 1 corta, 2 falda. Los tres primeros son los de siempre; los demás, solo del editor */
const TPS=[{m:0,j:1,c:'r'},{m:1,j:0,c:'p'},{m:2,j:0,c:'p'},{m:1,j:0,c:'r'},{m:0,j:1,c:'r',cap:1},{m:0,j:1,c:'a'},{m:0,j:1,c:'v',cha:1},{m:1,j:0,c:'p',bot:1},{m:2,j:0,c:'r'}],BTS=[{v:0},{v:1},{v:2},{v:1,bom:1},{v:0,jog:1},{v:1,ber:1}];
/* medidas del cuerpo: alto, ancho, barriga, brazos, piernas y cabeza. A 1 y 0, las de siempre */
let CPZ={y:1,w:1,p:0,b:1,l:1,h:1};const CPZ0=CPZ;""")
R("const hands=new T.Group(),arms=","let hands=new T.Group(),arms=")
R("function shoe(g,k,c){","function shoe(g,k,c,a_){");R("ac=k?(dk?K.a:'#fffdf6'):dk?shade(c,.66):shade(c,1.6)","ac=a_||(k?(dk?K.a:'#fffdf6'):dk?shade(c,.66):shade(c,1.6))")
R("tvM=new T.Matrix4(),tvN=V(-.615,1.612,0),pel=new T.Group(),fal=new T.Group(),pelQ=new T.Quaternion(),pelM=new T.Matrix4();","tvM=new T.Matrix4(),pelQ=new T.Quaternion(),pelM=new T.Matrix4();let tvN=V(-.615,1.612,0),pel=new T.Group(),fal=new T.Group(),TRz=null;")
R("function cuerpo(R,mat,g,ol=.005,tab){","function cuerpo(R,mat,g,ol=.005,tab){if(CPZ!==CPZ0)R=R.map(([x,y,a,b,e=0,pl=0])=>[x,y*CPZ.y,a*CPZ.w,b*CPZ.w,e+(a>.05?CPZ.p*Math.exp(-(((y-1.115)/.085)**2)):0),pl]);")
# ---------- cuerpo
R("function buildMan(){const M=CHM(),sk=piel(M),X=M.x?1:0;","function buildMan(M=CHM()){const sk=piel(M),X=M.x?1:0,tp=TPS[M.t||0],bt=BTS[M.p||0],D_=(c,...a)=>M.ta||osc(c,...a);CPZ=M.cu||CPZ0;tvN.set(-.615,1.612*CPZ.y,0);")
R("[[.012,-.030,-.012,M.g?M.gc:sk],[.028,-.104,.010,sk]]","[[.012,-.030,-.012,M.g?M.gc:sk],[.028,-.104,.010,M.g===2?M.gc:sk]]")
R("lum(M.gc)>.5?K.a:'#fffdf6',hands,.002)","M.ga||(lum(M.gc)>.5?K.a:'#fffdf6'),hands,.002)")
R("const kb=X?.84:1,mk=(m,k)=>{m.userData.k=k;return m},tc=toon(M.tc);","const kb=(X?.84:1)*CPZ.b,mk=(m,k)=>{m.userData.k=k;return m},tc=toon(M.tc),mc=tp.cha?M.ta||'#fffdf6':M.tc;")
R("if(M.t){const z=M.t===2;ad(sk,","if(tp.m){const z=tp.m===2;ad(sk,")
R("if(!z){ad(M.tc,[[0,0],[0,.046]","if(!z){ad(mc,[[0,0],[0,.046]");R("ad(osc(M.tc,.82,1.35),[[.372,","ad(D_(M.tc,.82,1.35),[[.372,")
R("ad(M.tc,[[0,0],[0,.046],[.02,.064],[.09,.0710]","ad(mc,[[0,0],[0,.046],[.02,.064],[.09,.0710]");R("ad(osc(M.tc),[[.880,.048]","ad(tp.cha?osc(mc):D_(M.tc),[[.880,.048]")
R("const kl=X?.88:1;shoes.forEach((g,i)=>{shoe(g,M.z,M.zc);","const kl=(X?.88:1)*CPZ.l;shoes.forEach((g,i)=>{shoe(g,M.z===2?1:M.z===3?0:M.z,M.zc,M.za);")
R("if(!M.p){ad(M.pc,","if(!bt.v){ad(M.pc,")
R("[.90,.0700],[.985,.0725],[.987,.054]],.005,'pata');ad(osc(M.pc),[[.950,.070],[.952,.0745],[.988,.0755],[.990,.056]],.0035)}","...(bt.jog?[[.885,.0690],[.905,.0560],[.925,.046]]:[[.90,.0700],[.985,.0725],[.987,.054]])],.005,'pata');ad(M.pa||osc(M.pc),bt.jog?[[.898,.050],[.900,.0560],[.950,.0530],[.955,.040]]:[[.950,.070],[.952,.0745],[.988,.0755],[.990,.056]],.0035)}")
R("ad('#fffdf6',X?[[.905,.036],[.907,.0435],[.930,.0435],[.96,.041],[1,.044]]:[[.835,.040],[.837,.0480],[.862,.0480],[.89,.0415],[1,.045]],.0035);","if(M.ca>0){const t0=M.ca>1?.585:.72,r=t=>[[.57,.0590],[.68,.0632],[.80,.0520],[.92,.0415],[1,.0430]].reduce((a,q,i,L)=>i&&t>L[i-1][0]?lerp(L[i-1][1],q[1],Math.min(1,(t-L[i-1][0])/(q[0]-L[i-1][0]))):a,.0590);ad(M.cc,[[t0,r(t0)-.012],[t0+.002,r(t0)+.0035],[t0+.035,r(t0+.035)+.0035],[t0+.040,r(t0+.04)],...[.68,.74,.80,.86,.92,1].filter(t=>t>t0+.05).map(t=>[t,r(t)])],.0035,'media')}else if(M.ca!==-1)ad(M.cc||'#fffdf6',X?[[.905,.036],[.907,.0435],[.930,.0435],[.96,.041],[1,.044]]:[[.835,.040],[.837,.0480],[.862,.0480],[.89,.0415],[1,.045]],.0035);")
R("if(M.p===1){const f=X?.30:.44;ad(M.pc,","if(bt.bom){ad(M.pc,[[0,0],[0,.060],[.02,.088],[.12,.107],[.28,.113],[.42,.116],[.52,.110],[.57,.090],[.590,.070],[.592,.05]],.005,'pata');ad(M.pa||osc(M.pc),[[.578,.062],[.580,.0735],[.612,.0700],[.614,.055]],.0035)}else if(bt.v===1){const f=bt.ber?.50:X?.30:.44;ad(M.pc,")
R("ad(osc(M.pc),[[f-.030,.1015]","ad(M.pa||osc(M.pc),[[f-.030,.1015]")
R(" if(M.p===2){const F="," if(bt.v===2){const F=")
R("[-.806,.720,0,0]].reverse();\n  {const m=mk(cuerpo(F,telaFalda(M),fal,.005,18),'falda');","[-.806,.720,0,0]].reverse();\n  {const m=mk(cuerpo(F,telaFalda(M,M.pa?{a:M.pa}:{}),fal,.005,18),'falda');")
R("b:Float32Array.from(m.geometry.attributes.position.array),r:kl}","b:Float32Array.from(m.geometry.attributes.position.array),r:kl,y:CPZ.y}")
R("const jer=!M.t,y0=","const jer=!!tp.j,y0=")
R(" mk(cuerpo(Tr,tc,torso),'tronco');"," TRz=Tr;mk(cuerpo(Tr,tc,torso),'tronco');const dx=y=>{const i=Tr.findIndex(q=>q[1]>y),A=Tr[i-1],B=Tr[i],u=(y-A[1])/(B[1]-A[1]);return lerp(A[2],B[2],u)*(CPZ.w-1)+CPZ.p*Math.exp(-(((y-1.115)/.085)**2))};")
R("[-.8125,1.062,w[0]+.010,w[1]+.010],[-.812,1.062,0,0]],osc(M.tc),torso,.0035);\n else if(M.p<2){","[-.8125,1.062,w[0]+.010,w[1]+.010],[-.812,1.062,0,0]],D_(M.tc),torso,.0035);\n else if(bt.v<2){")
R("b.position.set(-.813+w[0]+.012,1.026,0);b.rotation.z=-.22}","b.position.set(-.813+w[0]+.012+dx(1.056),1.026*CPZ.y,0);b.rotation.z=-.22}")
R("sk,torso,.004);nq.position.set(-.668,1.492,0);","sk,torso,.004);nq.position.set(-.668,1.492*CPZ.y,0);")
R(" if(jer){const c=part(new T.TorusGeometry(nk+.012,.0155,10,26),osc(M.tc),torso,.003);c.position.set(-.692,1.438,0);"," if(tp.c==='r'){const c=part(new T.TorusGeometry(nk+(jer?.012:.008),jer?.0155:.0095,10,26),D_(M.tc),torso,.003);c.position.set(-.692,(jer?1.438:1.434)*CPZ.y,0);")
R(" else{const cl=osc(M.tc,.88),g=new T.Group();torso.add(g);g.position.set(-.690,1.441,0);"," else if(tp.c==='p'){const cl=D_(M.tc,.88),g=new T.Group();torso.add(g);g.position.set(-.690,1.441*CPZ.y,0);")
R("[[-.645,1.408],[-.612,1.352],[-.603,1.300]];for(let i=0;i<2;i++){","[[-.645,1.408],[-.612,1.352],[-.603,1.300]];if(CPZ!==CPZ0)for(const q of pc){q[0]+=dx(q[1]);q[1]*=CPZ.y}for(let i=0;i<2;i++){")
R(" if(M.b)EQN.marca(M,{hands,arms,shoes,torso,pel,fal});cPose='';postura(0,0)}"," if(M.b)EQN.marca(M,{hands,arms,shoes,torso,pel,fal});if(M.av)AVA.viste(M,{hands,arms,shoes,torso,pel,fal,ARM,LEG,Tr,w,hp,nk,dx,CPZ});cPose='';postura(0,0)}")
# ---------- postura
R("S_=V(-.672,1.322,s*(X?.160:.190)).applyMatrix4(tvM)","S_=V(-.672,1.322*CPZ.y,s*(X?.160:.190)*CPZ.w).applyMatrix4(tvM)")
R("function brazos(ha,dir){const X=CHM_X;","const HAz=[V(0,0,0),V(0,1,0)];function brazos(ha,dir){const X=CHM_X;HAz[0].copy(ha);HAz[1].copy(dir);")
R("H_=V(-.822,.955,s*.092).applyMatrix4(pelM)","H_=V(-.822,.955*CPZ.y,s*.092*CPZ.w).applyMatrix4(pelM)");R("kn=dobla(H_,A,.456,.456,V(1,0,q*-.9+s*.10),V(0,0,0))","kn=dobla(H_,A,.456*CPZ.y,.456*CPZ.y,V(1,0,q*-.9+s*.10),V(0,0,0))")
R("const y=b[i*k*3+1];if(y>.955){","const y=b[i*k*3+1];if(y>.955*FAL.y){");R("m=r+(m-r)*sl_(.955,.90,y);","m=r+(m-r)*sl_(.955*FAL.y,.90*FAL.y,y);")
R("function postura(f,zo){ZO=zo;CHM_X=CHM().x?1:0;","function postura(f,zo){ZO=zo;if(!enOtro.on)CHM_X=CHM().x?1:0;")
# segundo muñeco, para las miniaturas: se cambia de grupos, se construye, se fotografía y se vuelve
R("/* hombros girados t; las caderas acompañan a la mitad. Sin t, recto */","""/* segundo juego de grupos, para dibujar las miniaturas sin tocar al jugador: f recibe los grupos ya vestidos con M */
let OTR=null;function enOtro(M,f){OTR=OTR||{g:[new T.Group(),[new T.Group(),new T.Group()],[new T.Group(),new T.Group()],new T.Group(),new T.Group(),new T.Group(),new T.Group(),new T.Group()]};const G=OTR.g,A=[hands,arms,shoes,torso,pel,fal,tvH,tvZ,ARM,LEG,PIE,FAL,cPose,tvHk,tvCol,tvN,crX,crF,CPZ,CHM_X,TRz];
 [hands,arms,shoes,torso,pel,fal,tvH,tvZ]=G;tvN=V(0,0,0);tvHk='';enOtro.on=1;CHM_X=M.x?1:0;let r;try{if(!tvZ.parent)tvH.add(tvZ);torso.position.set(0,0,0);buildMan(M);hands.position.copy(A[0].position);hands.quaternion.copy(A[0].quaternion);brazos(HAz[0].clone(),HAz[1].clone());tvCara(M);tvH.position.copy(tvN);tvH.position.z+=ZO;tvH.rotation.set(0,0,-.10);pelo();r=f([hands,...arms,...shoes,torso,pel,fal,tvH])}finally{enOtro.on=0;for(const g of[hands,...arms,...shoes,torso,pel,fal,tvZ])empty(g);
 [hands,arms,shoes,torso,pel,fal,tvH,tvZ,ARM,LEG,PIE,FAL,cPose,tvHk,tvCol,tvN,crX,crF,CPZ,CHM_X,TRz]=A}return r}
/* hombros girados t; las caderas acompañan a la mitad. Sin t, recto */""")
# ---------- cabeza
R("const tvH=new T.Group(),tvZ=new T.Group(),tvS=flat(","let tvH=new T.Group(),tvZ=new T.Group();const tvS=flat(")
R("let tvHk='',tvCol=null,crX=0;","let tvHk='',tvCol=null,crX=0,crF=null;/* crF, la forma de la cara del editor */")
R("r*=1-s*(crX?.115:.045)+(x>0?s*x*(crX?.10:.16):0)}return r};","r*=1-s*(crX?.115:.045)+(x>0?s*x*(crX?.10:.16):0)}return crF?r*crF(x,y,z):r};")
R("function gorro(g,c,v,tipo=0,al=.0125){const rim=f=>","function gorro(g,c,v,tipo=0,al=.0125,rim_){const rim=rim_||(f=>");R("[1.9,1.32],[Math.PI,1.03]],az(f));\n if(tipo)","[1.9,1.32],[Math.PI,1.03]],az(f)));\n if(tipo)")
R("function tvCara(){const M=CHM(),k=JSON.stringify(M)+(XM?1:0);if(k===tvHk)return;tvHk=k;empty(tvZ);tvCol=null;","function tvCara(M=CHM()){const k=JSON.stringify(M)+(XM?1:0);if(k===tvHk)return;tvHk=k;empty(tvZ);tvCol=null;crF=null;tvZ.scale.setScalar(1.19);if(M.av){crX=M.x?1:0;AVA.cara(M,tvZ);tvZ.scale.setScalar(1.19*(M.cu?M.cu.h:1));pelo();return}")
R("function pelo(){if(!tvCol)return;","function pelo(){if(tvZ.mv){tvG.set(0,-1,0).applyQuaternion(tvQ2.copy(tvH.quaternion).invert());for(const m of tvZ.mv)m.mueve(tvG);return}if(!tvCol)return;")
R("tvHk=k;empty(tvZ);tvCol=null;crF=null;","tvHk=k;empty(tvZ);tvZ.mv=null;tvCol=null;crF=null;")
# ---------- bola y estela
R("fragmentShader:'uniform vec3 c;uniform float o,k,t;varying float q;void main(){vec3 d=k>3.5?","fragmentShader:'uniform vec3 c,e;uniform float o,k,t;varying float q;void main(){vec3 d=k>7.5?mix(e,c,smoothstep(.1,.95,q)):k>6.5?mix(vec3(.16,.08,.42),vec3(.55,.25,.95),.5+.5*sin(q*14.-t*4.))+vec3(1.)*step(.93,fract(sin(floor(q*70.)*12.9898+floor(t*7.))*43758.5453)):k>5.5?mix(c,e,step(.5,fract(q*9.-t*1.5))):k>4.5?mix(vec3(.35,.72,1.),vec3(1.),smoothstep(.35,1.,q+.10*sin(q*46.-t*9.))):k>3.5?")
R("const trU={c:{value:new T.Color('#fff')},","const trU={e:{value:new T.Color('#fff')},c:{value:new T.Color('#fff')},")
R("trU.k.value=pure||res.shank||q>.75?0:EST.i;","trU.k.value=pure||res.shank||q>.75?0:EST.i;if(EST.e)trU.e.value.set(EST.e);")
R("function premPon(){const p=trPts()","function premPon(){if(avOn()){AVA.bola(bolaM,EST);return}const p=trPts()")
# ---------- pantalla
R("let eqRg='yo';function eqUI(){if(eqOn())","let avA=0;/* 1: abierta la pantalla «Tu jugador» */\nlet eqRg='yo';function eqUI(){if(avA)return;if(eqOn())")
R("function eqLay(){if(eqOn())","function eqLay(){if(avA){geK=AVA.lay();return}if(eqOn())")
R("p=V(0,0,0),l=V(0,0,0),h=cfg.hand;\n if(w){","p=V(0,0,0),l=V(0,0,0),h=cfg.hand;\n if(w&&avA){tvCara();AVA.cam(p,l,h,t,now);tvH.position.copy(tvN);tvH.position.z+=ZO;pelo()}\n else if(w){")
R("cam.fov=w?pt?46:34:30;","cam.fov=avA?30:w?pt?46:34:30;")
R("function eqClose(){tvH.visible=false;","function avAbre(z){body.add('gear','ava');fP.ok=0;avA=1;eqShow('ropa');AVA.abre(z);eqCam(1)}\nfunction eqClose(){if(avA){avA=0;AVA.cierra();body.remove('ava');cam.near=NEARz;cam.updateProjectionMatrix()}tvH.visible=false;")
R("let now_=.016;","let now_=.016;const NEARz=cam.near;")
# ---------- interruptor y descarga
R("EQNinit({toon,","EQNinit({TPS,BTS,toon,");R("q.src='equipo/'+f+'.js?v=9'","q.src='equipo/'+f+'.js?v=10'")
R("p3:0,hu:0}","p3:0,hu:0,cu:0}")
R("const PRUL=[['hu',","const PRUL=[['cu','Tu jugador','Editor de cara, cuerpo, pelo, ropa, gorras, gafas, bola y estela. Sale en la portada, y también en Equipo, en Ropa. Es solo aspecto: no cambia ningún golpe.'],['hu',")
R("function pruPon(){huVe();icPon();eqPon();","""/* editor del jugador: se baja con el interruptor encendido, cuando ya está el equipo por marcas (la ropa de marca es suya) */
function avPon(){const on=pru('cu');$('bAv').hidden=!on;document.querySelector('.r3').classList.toggle('r4',on);if(on&&!window.AVA){if(avPon.p)return;avPon.p=1;const pide=(f,ok)=>{const q=document.createElement('script');q.src='equipo/'+f+'.js?v=2';q.onload=ok;q.onerror=()=>{q.remove();setTimeout(()=>pide(f,ok),4000)};document.head.append(q)},f=()=>{if(!window.EQN||!EQN.ropa){eqPon(1);setTimeout(f,200);return}
  pide('avatar',()=>pide('avatar-ui',()=>{AVAinit({toon,shade,lum,osc,part,hull,tex,paint,loft,malla,casq,gorro,tubo,cr,az,tramo,telaFalda,piel,cuerpo,shoe,between,cose,T,V,cfg,LX,$,ren,scene,cam,ball,spinN,hemi,sun,grad,body,XM,TPS,BTS,feo,save,tock,tone,wipe,box,unbox,toast,clamp,lerp,damp,num,INK,crPon:(x,f)=>{crX=x;crF=f},enOtro,eqShow,eqClose,avAbre,eqLay,size:()=>[W,H],head,shaft,grip,rig,trail,trU,EST,bolaM,trPts:()=>trPts(),PREM,premPon:()=>premPon(),tvH:()=>tvH,ZO:()=>ZO,XL});avPon()}))};f();return}
 if(window.AVA&&AVA.listo&&on!==AVA.on){if(!BMAP)BMAP=bolaM.map;AVA.on=on;setN='';refit();tvHk='';premPon();if(!on)bolaM.map=BMAP}}
let BMAP=null;$('bAv').onclick=()=>{tock();if(avOn())wipe(()=>avAbre());else{busy(1);const t0=Date.now(),f=()=>{if(avOn()){busy(0);wipe(()=>avAbre())}else if(Date.now()-t0<20000)setTimeout(f,120);else{busy(0);note(LX('El editor no ha terminado de bajar. Mira la conexión y prueba otra vez.','The editor has not finished downloading. Check your connection and try again.'))}};f()}};
function pruPon(){huVe();icPon();eqPon();avPon();""")
R('<style id="ui">','<style id="ui">#bAv[hidden]{display:none!important}')
R('<div class="r3"><button id="bEq" class="pill">','<div class="r3"><button id="bAv" class="pill" hidden><svg width="34" height="34" viewBox="0 0 34 34" fill="none" stroke="#16324a" stroke-width="2.400" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M5 31c0-6.500 5-9.500 12-9.500S29 24.500 29 31z" fill="#ff5a3c"/><path d="M9.500 13.500c0 5.500 3 9 7.500 9s7.500-3.500 7.500-9z" fill="#f3b98c"/><path d="M8 13.500C8 7 11.500 3 17 3s9 4 9 9l4.500 1c0 1.800-1.500 2.500-3.500 2.500z" fill="#ffc93c"/><path d="M14 17.200v.1M20 17.200v.1" stroke-width="2.800"/></svg><span id="bAvT">Jugador</span></button><button id="bEq" class="pill">')
open(f,'w',encoding='utf-8').write(s)
# ---------- la ropa de marca entiende los cortes nuevos y presta sus telas
g=sys.argv[2];s=abre(g)
R("arms.forEach(a=>{const T_=M.t,f=","arms.forEach(a=>{const T_=k.TPS?k.TPS[M.t||0].m:M.t,f=")
R("es(fal,'pata').forEach((q,i)=>{const C=M.p===1;","es(fal,'pata').forEach((q,i)=>{const C=k.BTS?k.BTS[M.p||0].v===1:M.p===1;")
R("function gorra(H,M){const o=pz('c',M.b.c);if(!o)return 0;const X=M.x?1:0,al=X?","function gorra(H,M){const o=pz('c',M.b.c);if(!o)return 0;const X=M.av?M.vis:M.x?1:0,al=M.av?M.al:X?")
R("Object.assign(E,{ropa,","Object.assign(E,{pz,RL,ropa,")
open(g,'w',encoding='utf-8').write(s)
print('ok 141')
