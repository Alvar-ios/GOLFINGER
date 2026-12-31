# Parche 146: contraseña del modo pruebas y regalos más trabajados. Uso: python3 patch146.py index.html equipo/nivel.js
import sys
def abre(f):return open(f,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
f=sys.argv[1];s=abre(f)
# ---------- contraseña: en el código solo está su huella (PBKDF2). Al cambiarla, los móviles que ya habían entrado vuelven a pedirla
HU='8883ac06e3d6976cf4877e7d49a571af6024d62d587034c6f3fcf494ba1ec1a8'
R("PRU=(()=>{if(window.GAPP)return{};try{return","PRUH='"+HU+"',pruLib=()=>{try{return localStorage.getItem('golfPruL')===PRUH}catch(e){return false}},PRU=(()=>{if(window.GAPP||!pruLib())return{};try{return")
R("try{if(!window.GAPP)localStorage.setItem('golfPru',","try{if(!window.GAPP&&pruLib())localStorage.setItem('golfPru',")
R("function pruOpen(){const dr=","""/* la puerta: contraseña, sin distinguir mayúsculas. Vale también para la entrada escondida de Valderrama */
const pruHu=async t=>{const e=new TextEncoder(),k=await crypto.subtle.importKey('raw',e.encode(t.trim().toLowerCase()),'PBKDF2',false,['deriveBits']),b=await crypto.subtle.deriveBits({name:'PBKDF2',hash:'SHA-256',salt:e.encode('golfinger·pruebas'),iterations:310000},k,256);return[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('')};
function pruPide(ok){box(`<h2 class="big">${LX('¡Me has pillado!','You got me!')}</h2><p>${LX('Has entrado al modo de pruebas de Golfinger.','You have found Golfinger\\'s test mode.')}</p><p>${LX('Si adivinas la contraseña, te mereces jugar a toooodo el contenido de Golfinger. ¡Mucho ánimo!','Guess the password and you deserve to play aaaall of Golfinger. Good luck!')}</p><input class="pill in" id="pruC" type="text" maxlength="40" placeholder="${LX('Contraseña','Password')}" aria-label="${LX('Contraseña','Password')}" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="go"><p id="pruM" role="status" hidden></p><div class="cta"><button type="button" class="pill x">${LX('Me rindo','I give up')}</button><button type="button" class="pill big go">${LX('Probar','Try')}</button></div>`,q=>{const i=q.querySelector('#pruC'),m=q.querySelector('#pruM'),g=q.querySelector('.go');let n=0,oc=0;q.onclick=null;
 const va=async()=>{if(oc||!i.value.trim())return;oc=1;g.disabled=true;let h='';try{h=await pruHu(i.value)}catch(e){}oc=0;g.disabled=false;if(!i.isConnected)return;if(h===PRUH){try{localStorage.setItem('golfPruL',PRUH)}catch(e){}[523,659,784,1047].forEach((f,j)=>tone(f,f,.35,.07,'triangle',.07*j));i.blur();ok();return}
  n++;tone(300,220,.12,.10,'triangle');m.hidden=false;m.textContent=n<3?LX('No es esa. Prueba otra vez.','Not that one. Try again.'):n<6?LX('Tampoco. Vas con más moral que puntería.','Nope. More heart than aim.'):LX(`${n} intentos ya. Esto es peor que un búnker.`,`${n} tries already. This is worse than a bunker.`);i.select()};
 g.onclick=()=>{tock();va()};q.querySelector('.x').onclick=()=>{tock();unbox()};i.onkeydown=e=>{e.stopPropagation();if(e.key==='Enter')va()}})}
function pruOpen(){if(!pruLib()){pruPide(()=>pruOpen());return}const dr=""")
R("EMB.v=EMV;function vaOpen(){","EMB.v=EMV;function vaOpen(){if(!pruLib()){pruPide(()=>vaOpen());return}")
R("equipo/nivel.js?v=1'","equipo/nivel.js?v=2'")
R("Jugar da puntos y sube de nivel. Cada nivel, un regalo a elegir entre tres piezas.","Jugar da puntos y sube de nivel. Cada nivel, un regalo a elegir entre tres piezas; los raros y los épicos piden además una prueba.")
open(f,'w',encoding='utf-8').write(s)
# ---------- niveles y regalos
f=sys.argv[2];s=abre(f)
R("""   Lo llama avPon""","""   Que cueste (pedido por Álvaro el 31 de diciembre): el nivel n pide 100·(n+1) puntos más que el anterior, hasta 1.000; una vuelta de 18 da unos 300.
   Regalos: normal en casi todos los niveles, raro en los múltiplos de 3 y épico en los de 5. Los raros y épicos de nivel vienen cerrados y se abren con una prueba de golf (PRB).
   Lo llama avPon""")
R("u regalos ya abiertos · q regalos de racha · o los tres","z versión · v último nivel premiado · l regalos pendientes [{r rareza, p 1 si le falta la prueba}] · t prueba en curso {i cuál, n cuánto lleva} · hj y hd hoyos de hoy · o los tres")
R("{x:0,g:{},u:0,q:0,d:0,n:0,m:0,c:1,k:0};o.g=o.g||{};return o}","{z:2,x:0,g:{},v:0,l:[],t:{i:0,n:0},d:0,n:0,m:0,c:1,k:0};return o}")
a=s.index("/* ---------- Niveles ----------");b=s.index("/* al acabar un hoyo:")
s=s[:a]+"""/* ---------- Niveles ---------- */
const pide=n=>n<=9?50*n*(n+3):5400+1000*(n-9),nivel=x=>{let n=0;while(pide(n+1)<=x)n++;return n},tipo=n=>n%5===0?2:n%3===0?1:0;
const quedan=r=>Object.keys(P).filter(i=>!DT[i]&&!abierta(i)&&(r===undefined||RA(i)===r)),regalos=()=>Math.min(quedan().length,N().l.filter(q=>!q.p).length),sube=()=>{const o=N();while(o.v<nivel(o.x)){o.v++;const r=tipo(o.v);o.l.push({r,p:r?1:0})}};
/* ---------- Pruebas ---------- la del primer regalo cerrado; se puede cambiar por otra, pero vuelve a empezar */
const PRB={1:[['bir',3,'3 birdies o mejor','3 birdies or better'],['par',10,'Par o mejor en 10 hoyos','Par or better on 10 holes'],['seg',4,'4 hoyos seguidos al par o mejor','4 straight holes at par or better'],['v18',2,'2 vueltas de 18 hoyos','2 rounds of 18 holes']],2:[['bir',8,'8 birdies o mejor','8 birdies or better'],['par',30,'Par o mejor en 30 hoyos','Par or better on 30 holes'],['seg',7,'7 hoyos seguidos al par o mejor','7 straight holes at par or better'],['eag',1,'Un eagle o un hoyo en uno','An eagle or a hole in one'],['v18',5,'5 vueltas de 18 hoyos','5 rounds of 18 holes']]};
const cer=()=>N().l.find(q=>q.p),prb=()=>{const c=cer();return c?PRB[c.r][N().t.i%PRB[c.r].length]:0};
function prueba(q,n,v18){const o=N(),c=cer(),p=prb();if(!p)return 0;const t=p[0];if(t==='bir')o.t.n+=q<0||n===1?1:0;else if(t==='par')o.t.n+=q<=0?1:0;else if(t==='seg')o.t.n=q<=0?o.t.n+1:0;else if(t==='eag')o.t.n+=q<=-2||n===1?1:0;else o.t.n+=v18?1:0;if(o.t.n<p[1])return 0;abreP(c);return 1}
const abreP=c=>{c.p=0;const o=N();o.t={i:(Math.random()*4)|0,n:0}};
/* ---------- Rachas ---------- un día cuenta con terminar 3 hoyos. Cada 7 días, regalo raro y un protector (hasta 2), que salva solo un día sin jugar; cada 30, regalo épico. Los de racha no piden prueba */
const hoy=()=>{const d=new Date();return Math.floor(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())/864e5)},viva=()=>{const o=N(),g=hoy()-o.d;return o.n&&g<=1+o.c?o.n:0},DH=3;
function dia(){const o=N(),h=hoy(),g=h-o.d;if(!g||g<0&&o.d)return 0;if(o.d&&g-1<=o.c){o.c-=g-1;o.n++}else o.n=1;o.d=h;o.m=Math.max(o.m||0,o.n);if(o.n%7===0){o.c=Math.min(2,o.c+1);o.l.push({r:1,p:0})}if(o.n%30===0)o.l.push({r:2,p:0});return o.n}
const deHoy=()=>{const o=N();return o.hj===hoy()?o.hd||0:0},cuentaH=()=>{const o=N(),n=deHoy()+1;o.hj=hoy();o.hd=n;return n>=DH?dia():0};
"""+s[b:]
R("const d=dia();if(d)mas(d>1?LX('Racha de '+d+' días',d+'-day streak'):LX('Primer hoyo de hoy','First hole today'),10+5*Math.min(4,d-1));\n save();fin(L,a,regalos()-r0);pinta()}","const d=cuentaH();if(d)mas(d>1?LX('Racha de '+d+' días',d+'-day streak'):LX('3 hoyos hoy','3 holes today'),10+5*Math.min(4,d-1));\n /* la prueba, antes de subir de nivel: un regalo nuevo no aprovecha el hoyo en que llega */\n const ab=prueba(q,n,last&&vuelta);sube();\n save();fin(L,a,regalos()-r0,ab);pinta()}")
R("function fin(L,a,nue){","const NR=r=>L2([['normal','common'],['raro','rare'],['épico','epic']][r]),lin=()=>{const p=prb(),o=N();return p?LX(p[2],p[3])+`: ${Math.min(o.t.n,p[1])} ${LX('de','of')} ${p[1]}`:''};\nfunction fin(L,a,nue,ab){")
R("</small>${nue>0?`<p>","</small>${prb()?`<small class=\"nvQ\" style=\"--r:${RC[cer().r]}\">${LX('Regalo '+NR(cer().r),NR(cer().r)[0].toUpperCase()+NR(cer().r).slice(1)+' gift')} · ${lin()}</small>`:''}${nue>0?`<p>")
R("${sube?LX(`¡Nivel ${b.n}! `,`Level ${b.n}! `):''}","${ab?LX('¡Prueba superada! ','Challenge done! '):sube?LX(`¡Nivel ${b.n}! `,`Level ${b.n}! `):''}")
a=s.index("function oferta(){");b=s.index("const carta=")
s=s[:a]+"""const sig=()=>N().l.find(q=>!q.p),pool=r=>{for(const x of[r,r-1,r+1,r-2,r+2])if(x>=0&&x<3){const L=quedan(x);if(L.length)return L}return[]};
function oferta(){const o=N(),L=pool((sig()||{r:0}).r),w=o.w&&L.includes(o.w)?o.w:'';if(o.o){const q=o.o.filter(i=>L.includes(i));if(q.length===o.o.length&&(!w||q.includes(w)))return q}
 const s=w?[w]:[];
 while(s.length<Math.min(3,L.length)){let C=L.filter(i=>!s.includes(i)&&!s.some(j=>P[j].q===P[i].q));if(!C.length)C=L.filter(i=>!s.includes(i));/* primero se sortea el tipo de pieza, para que los dibujos, que son muchos, no salgan siempre */
  const T=[...new Set(C.map(i=>P[i].q))],t=T[Math.random()*T.length|0];C=C.filter(i=>P[i].q===t);s.push(C[Math.random()*C.length|0])}
 if(s.length>1&&s[0]===w&&Math.random()<.66)s.push(s.shift());o.o=s;save();return s}
const coge=i=>{const o=N();o.g[i]=1;o.l.splice(o.l.indexOf(sig()),1);o.o=0;if(o.w===i)o.w=''};
"""+s[b:]
R("""<h2 class="big">${LX('Elige tu regalo','Pick your gift')}</h2>""","""<h2 class="big">${LX('Elige tu regalo','Pick your gift')}${sig().r?LX(' '+NR(sig().r),''):''}</h2>""")
R("""${n>4?`<button type="button" class="lnk" data-nt>${LX(`Abrir los ${n} al azar`,`Open all ${n} at random`)}</button>`:n>1?""","""${n>1?""")
a=s.index("const t=q.querySelector('[data-nt]')");b=s.index("function tuya(i)");s=s[:a]+"})}\n"+s[b:]
a=s.index("function todas(S)");b=s.index("function viste(i)");s=s[:a]+s[b:]
R("m=v<3?3:7,hechos=v<3?v:v%7||(v?7:0),","m=7,hechos=v%7||(v&&h?7:0),fh=Math.max(1,DH-deHoy()),")
R("F=v<3?3-v:7-v%7;","F=7-v%7,p=prb(),c=cer(),mc=o.l.filter(q=>q.p).length;")
R("puntos para el ${b.n+1}`,`${num(b.t)} points to level ${b.n+1}`)}</small>","puntos para el ${b.n+1}: regalo ${NR(tipo(b.n+1))}`,`${num(b.t)} points to level ${b.n+1}: ${NR(tipo(b.n+1))} gift`)}</small>")
R(" <section><h3>${fueI("," ${p?`<section class=\"nvR\" style=\"--r:${RC[c.r]}\"><h3>${regI(26)}<span>${LX('Regalo '+NR(c.r)+', cerrado','Locked '+NR(c.r)+' gift')}</span>${mc>1?`<em>${LX(`y ${mc-1} más`,`and ${mc-1} more`)}</em>`:''}</h3><small>${LX('Para abrirlo','To open it')}: <b>${LX(p[2],p[3])}</b>. ${LX('Llevas','You have')} ${o.t.n} ${LX('de','of')} ${p[1]}.</small><div class=\"nvB\"><i style=\"width:${Math.max(3,o.t.n/p[1]*100)}%\"></i></div><button type=\"button\" class=\"lnk\" data-no>${LX('Cambiar de prueba (empieza de cero)','Swap challenge (starts over)')}</button></section>`:''}\n <section><h3>${fueI(")
R("LX('Termina un hoyo hoy para que cuente.','Finish a hole today to make it count.')","LX(`Termina ${fh} ${fh===1?'hoyo':'hoyos'} más hoy para que cuente.`,`Finish ${fh} more ${fh===1?'hole':'holes'} today to make it count.`)")
R("Regalo en ${F} ${F===1?'día':'días'}.`,`Today counts. Gift in","Regalo raro en ${F} ${F===1?'día':'días'}.`,`Today counts. Rare gift in")
R("`En el próximo regalo te saldrá: ${L2(P[o.w].n)}.`,`Coming in your next gift: ${L2(P[o.w].n)}.`","`En el próximo regalo ${NR(RA(o.w))} te saldrá: ${L2(P[o.w].n)}.`,`Coming in your next ${NR(RA(o.w))} gift: ${L2(P[o.w].n)}.`")
R("y te saldrá en el próximo regalo.','Tap a locked piece in Player and it will show up in your next gift.'","y te saldrá en el próximo regalo de su rareza.','Tap a locked piece in Player and it will show up in your next gift of that rarity.'")
R("LX('Primer hoyo del día, según la racha','First hole of the day, by streak')","LX('3 hoyos en un día, según la racha','3 holes in a day, by streak')")
R("""</b></li>`).join('')}</ul></details>""","""</b></li>`).join('')}</ul><ul>${[[LX('Regalo raro','Rare gift'),LX('Niveles múltiplos de 3 y cada 7 días de racha','Levels in multiples of 3, and every 7 streak days')],[LX('Regalo épico','Epic gift'),LX('Niveles múltiplos de 5 y cada 30 días de racha','Levels in multiples of 5, and every 30 streak days')]].map(([a,n])=>`<li><b>${a}</b><span>${n}</span></li>`).join('')}</ul></details>""")
R("""<button type="button" data-nz="0">""","""<button type="button" data-nz="p">${LX('Pasar prueba','Pass challenge')}</button><button type="button" data-nz="0">""")
R("if(z==='n')o.x=pide(nivel(o.x)+1);","if(z==='n'){o.x=pide(nivel(o.x)+1);sube()}else if(z==='p'){if(cer())abreP(cer())}")
R("else{cfg.nv=null;N()}save();pinta();hoja()})","else{cfg.nv=null;N()}save();pinta();hoja()});const no=q.querySelector('[data-no]');if(no)no.onclick=()=>{tock();o.t={i:(o.t.i+1)%PRB[c.r].length,n:0};save();hoja()}")
R("LX('Te saldrá en el próximo regalo.','It will show up in your next gift.')","LX(`Te saldrá en el próximo regalo ${NR(RA(i))}.`,`It will show up in your next ${NR(RA(i))} gift.`)")
R("if(on&&!cfg.nv){const o=N(),","if(on&&(!cfg.nv||cfg.nv.z!==2)){cfg.nv=null;const o=N(),")
R("lo jugado hasta ahora cuenta, y lo que se lleva puesto no se quita */","lo jugado hasta ahora cuenta para el nivel, con tres regalos de bienvenida como mucho, y lo que se lleva puesto no se quita */")
R("+n('vu18')*50;","+n('vu18')*50;o.v=nivel(o.x);for(let i=Math.min(3,o.v);i--;)o.l.push({r:0,p:0});")
R(".nvZ div{display:grid;grid-template-columns:repeat(3,1fr)",".nvR{border-left:7px solid var(--r);border-top:0!important;padding:4px 0 4px 12px!important}.nvR .nvB i{background:var(--r)}.nvR .lnk{justify-self:start}.nvQ{color:var(--r);font-weight:800!important;opacity:1!important}.nv ul+ul{border-top:2px solid #16324a22;padding-top:9px}.nv ul+ul span{text-align:right}.nvZ div{display:grid;grid-template-columns:repeat(2,1fr)")
open(f,'w',encoding='utf-8').write(s)
