"""127 · Ropa de RING, FingerMade y Feetleist (pedido por Álvaro, 28 dic). Solo con «eq» encendido; está en equipo/ropa.js y aquí van los enganches.
CHM() es lo que se lleva puesto: la ropa de siempre (cfg.ch) o, con el equipo nuevo, la ropa con las prendas de marca encima."""
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("function buildMan(){const M=cfg.ch,","const CHM=()=>window.EQN&&EQN.on()?EQN.ropa():cfg.ch;\nfunction buildMan(){const M=CHM(),")
r("nk.position.set(-.672,1.49,0);nk.rotation.z=-.35}","nk.position.set(-.672,1.49,0);nk.rotation.z=-.35;if(M.b)EQN.marca(M,{hands,arms,shoes,torso})}")
r("const look_=()=>JSON.stringify([EQA(),cfg.ch]);","const look_=()=>JSON.stringify([EQA(),CHM()]);")
r("const m=JSON.stringify(cfg.ch);if(m!==famN.ch)","const m=JSON.stringify(CHM());if(m!==famN.ch)")
r("function tvCara(){const M=cfg.ch,","function tvCara(){const M=CHM(),")
r(" if(XM){const c=part(new T.ConeGeometry(.122,.22,20)"," if(M.b&&EQN.gorra(tvH,M));else if(XM){const c=part(new T.ConeGeometry(.122,.22,20)")
# en la pestaña Ropa del equipo nuevo se ve el jugador entero, con la gorra
r("p.set((-.62+Math.cos(a)*geD)*h,1.30,Math.sin(a)*geD)}","p.set((-.62+Math.cos(a)*geD)*h,1.30,Math.sin(a)*geD);if(eqOn()){l.y=.89;tvCara();tvH.position.copy(tvN);tvH.rotation.set(0,Math.sin(clock*.6)*.22,-.10)}}")
r("stage.visible=!w;eqUI()}","stage.visible=!w;tvH.visible=w&&eqOn();eqUI()}")
r("function eqClose(){if(eqOn())EQN.cierra();","function eqClose(){tvH.visible=false;if(eqOn())EQN.cierra();")
r("pide('bolsa',()=>pide('pantalla',()=>{EQNinit({cam,shaft,","pide('bolsa',()=>pide('ropa',()=>pide('pantalla',()=>{EQNinit({toon,shade,lum,cam,shaft,")
r("listo:eqPon});eqPon()})));return}","listo:eqPon});eqPon()}))));return}")
r("equipo/'+f+'.js?v=4'","equipo/'+f+'.js?v=5'")
r("bolsa de hasta 14 palos y fitting.","bolsa de hasta 14 palos, fitting y ropa de las tres marcas.")
open(p,'w',encoding='utf-8').write(s);print('ok')
