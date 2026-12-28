"""128 · Equipo por marcas, ropa y tipos de golpe, para todos (pedido por Álvaro, 28 dic).
- PRU_OK.eq y PRU_OK.tg a 1 y fuera del panel de pruebas. En la app de iPhone el equipo sigue apagado: los nombres imitan a marcas reales y está por decidir.
- El equipo se baja aparte, después del primer hoyo, y solo la marca que lleva cada uno; las otras dos, al abrir Equipo. Entra con el juego parado, nunca a mitad de un golpe.
- Los golpes con los palos nuevos (del 10 al 21) se mandan con el número del palo de siempre más parecido (c) y el suyo aparte (n), para que los entiendan las versiones anteriores y la app.
- Página «La bolsa» del manual, puesta al día. Botón de Equipo en verde hasta que se abre una vez."""
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("const PRU_OK={eq:0,app:0,tg:0,","const PRU_OK={eq:window.GAPP?0:1,app:0,tg:1,")
r("   Para publicar uno: PRU_OK.nombre=1. app:","   Para publicar uno: PRU_OK.nombre=1. eq, el equipo por marcas, está publicado en la web pero no en la app de iPhone (sus nombres imitan a marcas reales: por decidir) · app:")
r("/* equipo por marcas, en modo pruebas: equipo/nuevo.js","/* equipo por marcas: equipo/nuevo.js")
r("/* ---------- Tipos de golpe (modo pruebas, «tg») ----------","/* ---------- Tipos de golpe («tg») ----------")
a=s.index("['eq','Equipo nuevo','RING");b=s.index("['app','Approach en swing Real'");s=s[:a]+s[b:]
a=s.index(",['tg','Chip y barras de putt'");b=s.index("]];",a)+1;s=s[:a]+s[b:]
# bajada: aparte, sin estorbar al primer hoyo, y sin entrar a mitad de un golpe
r("/* equipo por marcas: se baja la primera vez que se enciende; al encender o apagar se vuelven a montar los palos */",
"""/* equipo por marcas: se baja aparte, un poco después de abrir (o en cuanto se entra en Equipo), y entra con el juego parado; al entrar se vuelven a montar los palos */
const eqCalma=()=>GE||S.ph==='menu'||S.ph==='aim'||S.ph==='end'||S.ph==='addr'&&S.drag===null&&!(S.x>.02);let eqW=0;""")
r("function eqPon(){const on=pru('eq');if(on&&!window.EQN){if(eqPon.p)return;eqPon.p=1;","function eqPon(ya){const on=pru('eq');if(on&&!window.EQN){if(eqPon.p)return;if(!ya&&!eqPon.y){eqPon.y=1;setTimeout(eqPon,2600,1);return}eqPon.p=1;")
r("if(on){if(!EQN.listo())return;EQN.pon()}","if(on){if(!EQN.listo())return;if(!eqCalma()){clearTimeout(eqW);eqW=setTimeout(eqPon,400,1);return}EQN.pon()}")
r("listo:eqPon});eqPon()}))));return}","listo:()=>eqPon(1)});eqPon(1)}))));return}")
r(".js?v=5'",".js?v=6'")
r("$('bEq').onclick=()=>{tock();wipe(eqOpen)};",
"""/* al entrar en Equipo tienen que estar las tres marcas: si falta alguna, se espera a que llegue */
let eqE=0;const eqVa=()=>{if(!pru('eq')||eqOn()&&EQN.listo(1)){wipe(eqOpen);return}if(eqE)return;eqE=Date.now();busy(1);eqPon(1);const f=()=>{const ok=eqOn()&&EQN.listo(1);if(!ok&&Date.now()-eqE<20000){setTimeout(f,120);return}eqE=0;busy(0);if(ok)wipe(eqOpen);else note(LX('El equipo no ha terminado de bajar. Mira la conexión y prueba otra vez.','Your gear has not finished downloading. Check your connection and try again.'))};f()};
if(pru('eq')&&!cfg.eqv)$('bEq').classList.add('new');$('bEq').onclick=()=>{tock();if(pru('eq')&&!cfg.eqv){cfg.eqv=1;save();$('bEq').classList.remove('new')}eqVa()};""")
# golpes con palos nuevos: número de siempre + el suyo
r("const sendLive=done=>","""/* un palo nuevo (del 10 al 21) viaja como el de siempre más parecido, y el suyo va en n: así lo entienden las versiones anteriores */
const PAR=[1,2,2,3,3,3,4,7,7,8,8,8],recOut=l=>l.map(s=>s.c>9?{...s,c:PAR[s.c-10]??4,n:s.c}:s),recIn=l=>(l||[]).map(s=>s.n!=null&&CLUBS[s.n]?{...s,c:s.n}:s);
const sendLive=done=>""")
r("p_shots:RD.rec,p_st:","p_shots:recOut(RD.rec||[]),p_st:")
r("p_shots:RD.rec.slice(),","p_shots:recOut(RD.rec),")
r("return{...q,col,at:a?a.at:0}","return{...q,shots:recIn(q.shots),col,at:a?a.at:0}")
# manual
r("{t:'La bolsa',h:()=>P(","{t:'La bolsa',h:()=>pru('eq')?P(LX('En Equipo eliges qué palos llevas, hasta 14, y de qué marca. Puedes mezclar:','In Gear you choose which clubs you carry, up to 14, and their brand. Mix them if you like:'))+DL([['RING',LX('La que más perdona. A cambio vuela algo menos y la bola rueda más en el green.','The most forgiving. In return it flies a bit shorter and the ball rolls out more on the green.')],['FingerMade',LX('El término medio: ni castiga ni regala.','The middle ground: no punishment, no freebies.')],['Feetleist',LX('Para quien le da siempre en el centro. La más larga y la que más para, pero el fallo se paga.','For those who always find the middle. The longest and the one that stops best, but misses cost you.')],['Fitting',LX('Pegas 14 bolas y el juego te dice qué palos te van mejor.','Hit 14 balls and the game tells you which clubs suit you best.')],[LX('Ropa','Outfits'),LX('Tres conjuntos por marca, y puedes mezclar prendas. No cambia el juego.','Three outfits per brand, and you can mix pieces. It does not change how you play.')]])+TI('Cambia un solo palo cada vez y pruébalo en el Range antes de sacarlo al campo.')+'<button type=\"button\" class=\"go\" data-a=\"range\">Al Range</button>':P(")
open(p,'w',encoding='utf-8').write(s)
# módulos de equipo/
q=p.replace('index.html','')+'equipo/nuevo.js';t=open(q,encoding='utf-8').read()
def n(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:90]);t=t.replace(a,b)
n("Solo se baja y se usa con el interruptor «eq» del modo pruebas.","Publicado para todos en la web; en la app de iPhone, apagado (PRU_OK.eq).")
n(" TRES=['ring','finger','feet'],listo_=()=>TRES.map(baja).every(o=>o.ok);listo_();"," /* para jugar basta con las marcas que lleva cada uno; listo(1): las tres, para entrar en Equipo */\n TRES=['ring','finger','feet'],mias=()=>[...new Set([...Object.keys(P).map(f=>P[f][eq[f]].marca),...Object.entries(cfg.eqm).map(([i,m])=>Q[i]&&P[Q[i].kind][m]&&P[Q[i].kind][m].marca)])].filter(Boolean),listo_=t=>(t?TRES:mias()).map(baja).every(o=>o.ok);listo_();")
open(q,'w',encoding='utf-8').write(t)
q=q.replace('nuevo.js','pantalla.js');t=open(q,encoding='utf-8').read()
n("Solo con el interruptor «eq» del modo pruebas; nuevo.js","nuevo.js")
open(q,'w',encoding='utf-8').write(t);print('ok')
