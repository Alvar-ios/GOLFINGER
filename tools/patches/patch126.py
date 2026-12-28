"""126 · La bolsa en 3D del menú de Equipo nuevo (idea del menú de otra app de Alfredo, pedido por Álvaro, 28 dic). Solo con «eq» encendido.
La bolsa está en equipo/bolsa.js; aquí van los enganches: se baja con lo demás y se dibuja en lugar de la cabeza suelta."""
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("pide('nuevo',()=>pide('pantalla',()=>{EQNinit({T,V,Golf,","pide('nuevo',()=>pide('bolsa',()=>pide('pantalla',()=>{EQNinit({cam,shaft,T,V,Golf,")
r("listo:eqPon});eqPon()}));return}","listo:eqPon});eqPon()})));return}")
r("function eqStage(p,l){if(eqOn())EQN.gira(clock);","function eqStage(p,l){if(eqOn()){if(EQN.saca(p,l,clock))return;EQN.gira(clock)}")
open(p,'w',encoding='utf-8').write(s);print('ok')
