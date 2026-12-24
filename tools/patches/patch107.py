# patch107: modo pruebas. Lo que cambia el balance del juego no se publica: se enciende solo en el móvil de quien prueba
#   Entrar: 3 toques seguidos en Manual (en la home), o golfinger.vercel.app/?pruebas=1
#   Con algo encendido no se guarda ningún resultado. Para publicar un cambio, ponerlo a 1 en PRU_OK
#   El approach nuevo de swing Real (patch100) pasa a este modo: en la web vuelve el de antes
s=open('/home/claude/golf/v107.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:160]);s=s.replace(a,b)
rep("real:{w:.42,dead:.18,mis:1}}","real:{w:.75,dead:.10,mis:1}}")
rep("const NOTA={},nota=c=>","""/* ---------- Modo pruebas ----------
   Los cambios de balance se prueban aquí antes de publicarlos. Cada uno se enciende por separado y solo en este móvil (localStorage golfPru).
   Para publicar uno: PRU_OK.nombre=1. app: approach de swing Real con el ritmo más suave y la chuleta en la barra */
const PRU_OK={app:0},PRU=(()=>{if(window.GAPP)return{};try{return JSON.parse(localStorage.getItem('golfPru'))||{}}catch(e){return{}}})(),pru=k=>!!(PRU_OK[k]||PRU[k]),pruOn=()=>Object.keys(PRU).some(k=>PRU[k]&&PRU_OK[k]===0);
const NOTA={},nota=c=>""")
rep("const nt=cfg.assist==='real'&&sh()&&!still();","const nt=pru('app')&&cfg.assist==='real'&&sh()&&!still();")
# manual: la chuleta solo se explica si está
rep(",['Swing Real','La barra lleva tu chuleta: a dónde llegas en llano con media subida, tres cuartos y entera. Con el wedge es dónde bota; con el putter, dónde para.']])",",...(pru('app')?[['Swing Real','La barra lleva tu chuleta: a dónde llegas en llano con media subida, tres cuartos y entera. Con el wedge es dónde bota; con el putter, dónde para.']]:[])])")
# en pruebas no cuenta nada
rep("if(cfg.wind<1&&!MT||RND.xr)RND.real=0;","if(cfg.wind<1&&!MT||RND.xr||pruOn())RND.real=0;")
rep("if(!RND.real){e.textContent='Con el viento en Real, tus resultados cuentan para las tablas.';","if(!RND.real){e.textContent=pruOn()?'Modo pruebas: este resultado no cuenta.':'Con el viento en Real, tus resultados cuentan para las tablas.';")
rep("async function playMatch(code){","async function playMatch(code){if(pruOn()){note('Estás en modo pruebas y aquí no se guardan resultados. Apágalo para jugar con tus colegas.');return}")
rep("async function retoHole(last,e,hn){if(!last)return;const L=(a,b)=>cfg.lang==='es'?a:b;","async function retoHole(last,e,hn){if(!last)return;if(pruOn()){e.textContent='Modo pruebas: este resultado no cuenta.';e.hidden=false;return}const L=(a,b)=>cfg.lang==='es'?a:b;")
# panel, aviso y entrada
rep('<div id="xrB">','<button type="button" id="pruB" hidden>Modo pruebas</button>\n<div id="xrB">')
rep("#xrB{position:fixed;","#pruB{position:fixed;left:50%;top:calc(3px + env(safe-area-inset-top));transform:translateX(-50%);z-index:4;margin:0;padding:1px 9px 2px;border:2px solid var(--ink);border-radius:9px;background:#ffc93c;color:var(--ink);font:900 10px/1.2 Nunito,sans-serif;white-space:nowrap;pointer-events:none;opacity:.9}#pruB[hidden]{display:none}body.menu #pruB{pointer-events:auto;cursor:pointer}#pruB::after{content:\"\";position:absolute;inset:-3px -22px}\n.prL{display:grid;gap:9px;text-align:left}.prL>div{display:grid;grid-template-columns:1fr auto;gap:2px 12px;align-items:center;border:2.5px solid var(--ink);border-radius:15px;background:#fffdf6;padding:9px 11px}.prL b{font:400 18px/1.1 \"Lilita One\",Nunito,sans-serif}.prL small{font:700 13.5px/1.35 Nunito,sans-serif;grid-column:1/-1}.prL .sg{grid-column:1/-1;margin-top:5px;flex-wrap:wrap}.prL [data-pr]{min-width:62px;min-height:40px;border:2.5px solid var(--ink);border-radius:20px;background:#e6ece4;font:900 14px/1 Nunito,sans-serif;color:var(--ink);cursor:pointer}.prL [data-pr][aria-pressed=true]{background:#8fe06a}\n#xrB{position:fixed;")
rep("/* Valderrama (prueba escondida): Ajustes → tocar 3 veces seguidas la esquina superior derecha */","""/* Modo pruebas: 3 toques seguidos en Manual, en la home, o ?pruebas=1 */
const PRUL=[['app','Approach en swing Real','El ritmo mueve menos la distancia y la barra lleva la chuleta del palo: dónde bota con media subida, tres cuartos y entera. Apagado, como está en la web.']];
function pruPon(){Object.assign(Golf.TEMPO.real,pru('app')?{w:.42,dead:.18}:{w:.75,dead:.10});dKey='';$('pruB').hidden=!pruOn();try{if(!window.GAPP)localStorage.setItem('golfPru',JSON.stringify(PRU))}catch(e){}}
function pruOpen(){const dr=()=>box(`<h2 class="big">Modo pruebas</h2><p>Solo en este móvil. Mientras haya algo encendido, tus resultados no entran en ninguna tabla.</p><div class="prL">${PRUL.map(([k,t,d])=>`<div><b>${t}</b><button type="button" data-pr="${k}" aria-pressed="${pru(k)}">${pru(k)?'Sí':'No'}</button><small>${d}</small></div>`).join('')}</div><div class="cta"><button class="pill big go">Listo</button></div>`,q=>{q.querySelector('.go').onclick=()=>{tock();unbox()};q.querySelectorAll('[data-pr]').forEach(e=>e.onclick=()=>{tock();const k=e.dataset.pr;PRU[k]=PRU[k]?0:1;pruPon();dr()})});dr()}
pruPon();$('pruB').onclick=()=>{tock();pruOpen()};
if(!window.GAPP){if(/[?&]pruebas=1\\b/.test(location.search))setTimeout(pruOpen,900)}
/* Valderrama (prueba escondida): Ajustes → tocar 3 veces seguidas la esquina superior derecha */""")
# el gesto de 3 toques en Manual ya no hacía falta para el reto (está publicado): ahora abre el modo pruebas
i=s.index("/* 3 toques seguidos en Manual: enciende o apaga la prueba del reto");j=s.index("window.lab={newMatch",i)
s=s[:i]+"""/* 3 toques seguidos en Manual: abre el modo pruebas */
if(!window.GAPP){let n=0,t=0;addEventListener('pointerdown',e=>{if(!document.body.classList.contains('menu')||$('bx').classList.contains('on'))return;const r=$('bMan').getBoundingClientRect(),k=performance.now();if(!r.width||e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom){n=0;return}n=k-t<900?n+1:1;t=k;if(n>=3){n=0;e.stopPropagation();try{navigator.vibrate&&navigator.vibrate(60)}catch(_){}setTimeout(()=>{manX();pruOpen()},260)}},{capture:true})}
"""+s[j:]
def en(d):
    global s
    import json
    k=s.index('var D={');cab=s[k:s.index('};',k)];n={a:b for a,b in d.items() if json.dumps(a,ensure_ascii=False)+': ' not in cab}
    s=s[:k]+'var D={'+''.join(json.dumps(a,ensure_ascii=False)+': '+json.dumps(b,ensure_ascii=False)+', ' for a,b in n.items())+s[k+len('var D={'):]
en({"Modo pruebas":"Test mode","Modo pruebas: este resultado no cuenta.":"Test mode: this result does not count.","Estás en modo pruebas y aquí no se guardan resultados. Apágalo para jugar con tus colegas.":"You are in test mode and results are not saved. Turn it off to play with your mates.","Solo en este móvil. Mientras haya algo encendido, tus resultados no entran en ninguna tabla.":"Only on this phone. While anything is on, your results do not go on any table.","Approach en swing Real":"Approach with Real swing","El ritmo mueve menos la distancia y la barra lleva la chuleta del palo: dónde bota con media subida, tres cuartos y entera. Apagado, como está en la web.":"Tempo moves the distance less and the bar carries the club's yardage notes: where it lands with a half, three-quarter and full backswing. Off, as on the live site.","Listo":"Done","Sí":"Yes","No":"No"})
open('/home/claude/golf/index.html','w',encoding='utf-8').write(s);print(len(s))
