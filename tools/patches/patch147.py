# Parche 147: categorías por hándicap en los niveles. Uso: python3 patch147.py index.html equipo/nivel.js
import sys
def abre(f):return open(f,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
f=sys.argv[1];s=abre(f)
R("function meUI(o){if(o&&o.tag)myTag=o.tag;","function meUI(o){if(o&&o.tag)myTag=o.tag;if(o&&'hcp'in o){meUI.h=o.hcp;if(NVO())NIVEL.hcp(o.hcp)}")
R("$,publicado:()=>PRU_OK.ni}","$,hcp:()=>meUI.h,publicado:()=>PRU_OK.ni}")
# al acabar una vuelta se vuelve a pedir el perfil, con el juego parado, para ver si ha bajado el hándicap
R("if(NVO())NIVEL.hoyo(k,n,last,RND.all&&RND.sc.length===18,!!MT)}","if(NVO()){NIVEL.hoyo(k,n,last,RND.all&&RND.sc.length===18,!!MT);if(last&&ME()){const f=()=>eqCalma()?meLoad():setTimeout(f,2000);setTimeout(f,8000)}}}")
R("equipo/nivel.js?v=2'","equipo/nivel.js?v=3'")
R("los raros y los épicos piden además una prueba.","los raros y los épicos piden además una prueba. Al bajar de hándicap se sube de categoría, y cada una tiene sus piezas.")
open(f,'w',encoding='utf-8').write(s)
f=sys.argv[2];s=abre(f)
R("   Lo llama avPon","   Categorías (idea de Álvaro): las da el mejor hándicap que se ha tenido y no se pierden. Cada una abre cuatro piezas que no salen de otra forma, y un regalo a elegir entre ellas. Los cortes son de los hándicaps de Golfinger (mediana −1 el 31 de diciembre), no los del golf de verdad. Bajar el hándicap da puntos.\n   Lo llama avPon")
R("hj y hd hoyos de hoy ·","hj y hd hoyos de hoy · hb mejor hándicap · ct última categoría premiada ·")
R("const RA=i=>R3","""/* categorías: nombre, corte de hándicap y sus piezas. A Caddie se entra sin hándicap; a Socio, al tenerlo */
const CA=[[['Caddie','Caddie']],[['Socio','Member'],99,'so:pescador d:pina b:bicho cu:bufanda'],[['Amateur','Amateur'],6,'so:vaquero d:leopardo ga:esqui b:ocho'],[['Scratch','Scratch'],0,'ga:tresd d:flamenco e:llama s:6'],[['Pro','Pro'],-4,'d:llamas e:calavera ga:pixel s:3'],[['Leyenda','Legend'],-7,'e:rey d:galaxia s:5 oj:estrella']],CT={};CA.forEach((c,n)=>c[2]&&c[2].split(' ').forEach(i=>CT[i]=n));
const catDe=h=>{let c=0;if(typeof h==='number')CA.forEach((q,n)=>{if(n&&h<=q[1])c=n});return c},cat=()=>catDe(N().hb),hT=h=>String(h).replace('.',LX(',','.')).replace('-','−'),corte=n=>n===1?LX('Al tener hándicap','Once you have a handicap'):LX(`Con hándicap ${hT(CA[n][1])} o mejor`,`With a handicap of ${hT(CA[n][1])} or better`);
const RA=i=>CT[i]?CT[i]>3?2:1:R3""")
R("&&(r===undefined||RA(i)===r))","&&!(CT[i]>cat())&&(r===undefined||RA(i)===r))")
R("const pool=r=>" if "const pool=r=>" in s else "pool=r=>{for","pool=(r,c)=>{if(c){const L=quedan().filter(i=>CT[i]===c);if(L.length)return L}for")
R("L=pool((sig()||{r:0}).r)","L=pool((sig()||{r:0}).r,(sig()||{}).k)")
R("function oferta(){","""/* el hándicap, cada vez que lo da el servidor: categoría nueva, regalo; y 100 puntos por cada punto que baja el mejor, con 300 como mucho de una vez */
function hcp(h){if(!on||typeof h!=='number')return;const o=N(),a=o.hb,c0=o.ct||0;if(typeof a==='number'&&h>=a)return;o.hb=h;const b=typeof a==='number'?Math.min(3,Math.max(0,Math.floor(a)-Math.floor(h))):0;if(b){o.x+=100*b;sube()}const c=cat();if(c>c0){o.ct=c;o.o=0;o.l.unshift({r:c>3?2:1,p:0,k:c})}save();pinta();
 if(c>c0)toast(LX('Categoría ','Category: ')+L2(CA[c][0]),LX('Tienes un regalo suyo en Jugador, y cuatro piezas nuevas.','A gift from it is waiting in Player, plus four new pieces.'),4200);else if(b)toast(LX('Has bajado de hándicap','Your handicap went down'),`${hT(h)} · +${100*b}`,3000)}
function oferta(){""")
R("${sig().r?LX(' '+NR(sig().r),''):''}","${sig().k?LX(' de '+L2(CA[sig().k][0]),''):sig().r?LX(' '+NR(sig().r),''):''}")
R("function toca(i){","function toca(i){if(CT[i]>cat()){tone(300,240,.08,.10,'triangle');toast(LX('Pieza de ','For ')+L2(CA[CT[i]][0]),corte(CT[i])+'.',3200);return 0}")
R("mc=o.l.filter(q=>q.p).length;","mc=o.l.filter(q=>q.p).length,ca=cat(),px=CA[ca+1],hb=typeof o.hb==='number',sg=ca?CA[ca][1]:0;")
R(" ${p?`<section class=\"nvR\""," <section class=\"nvK\"><h3>${copaI(['#e4e6e4','#dd9455','#c3cfda','#ffc93c','#7fe0ff','#c99bf0'][ca],26)}<span>${LX('Categoría','Category')} ${L2(CA[ca][0])}</span>${hb?`<em>${LX('Hándicap','Handicap')} ${hT(o.hb)}</em>`:''}</h3>${px?`<small>${LX('Siguiente','Next')}: <b>${L2(px[0])}</b>. ${ca?LX(`Baja tu hándicap a ${hT(px[1])} y se abren estas cuatro piezas:`,`Bring your handicap down to ${hT(px[1])} to open these four pieces:`):LX('Pon tu nombre en el perfil y acaba 3 vueltas para tener hándicap. Se abren estas cuatro piezas:','Set your name in your profile and finish 3 rounds to get a handicap. It opens these four pieces:')}</small><div class=\"nvM\">${px[2].split(' ').map(i=>`<div><i data-nm=\"${i}\"></i><small>${L2(P[i].n)}</small></div>`).join('')}</div>`:`<small>${LX('La más alta. Tienes abiertas las piezas de todas.','The highest one. Every piece is open to you.')}</small>`}<small>${LX('Cuenta el mejor que has tenido: no se baja de categoría.','Your best ever counts: you never drop a category.')}</small></section>\n ${p?`<section class=\"nvR\"")
R("[LX('3 hoyos en un día, según la racha'","[LX('Cada punto que baja tu hándicap','Every point off your handicap'),100],[LX('3 hoyos en un día, según la racha'")
R("LX('Niveles múltiplos de 5 y cada 30 días de racha','Levels in multiples of 5, and every 30 streak days')]]","LX('Niveles múltiplos de 5 y cada 30 días de racha','Levels in multiples of 5, and every 30 streak days')],[LX('Regalo de categoría','Category gift'),LX('Al llegar a cada una','When you reach each one')]]")
R("""<button type="button" data-nz="0">""","""<button type="button" data-nz="h">${LX('Bajar hándicap','Lower handicap')}</button><button type="button" data-nz="0">""")
R("else if(z==='p'){","else if(z==='h'){hcp(typeof o.hb==='number'?Math.round((o.hb-3.1)*10)/10:8.4)}else if(z==='p'){")
R("cfg.nv=null;N()}save();pinta();hoja()});","cfg.nv=null;N()}save();pinta();hoja()});minis(q);")
R("save()}\n if(!on)","save()}\n /* quien ya tiene hándicap entra en su categoría, con el regalo de esa y no los de las anteriores */\n if(on&&k.hcp)hcp(k.hcp());\n if(!on)")
R("window.NIVEL={get on(){return on},","window.NIVEL={get on(){return on},hcp,cat,CA,CT,")
R(".nvR{border-left",".nvK h3 svg{flex:none}.nvM{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}.nvM div{display:grid;gap:4px;justify-items:center;text-align:center}.nvM i{border:2.5px solid ${INK};border-radius:12px;overflow:hidden}.nvM small{font-size:12px!important;line-height:1.1!important}.nvR{border-left")
open(f,'w',encoding='utf-8').write(s)
