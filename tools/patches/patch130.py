"""130: recorrido de la visita (sin nombre ni IP), dispositivo y campo de verdad en las medidas, y versión de cada publicación.
Uso: python3 tools/patches/patch130.py index.html"""
import sys,re
f=sys.argv[1];s=open(f,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
# ---- de dónde llega y con qué juega: se mira nada más cargar, antes de que se limpie la dirección ----
R("const SBU=API.split('/rest/')[0];","""const SBU=API.split('/rest/')[0];
/* con qué se juega. Un iPad dice que es un Mac, y un iPhone en «sitio para ordenador» también: lo delata la pantalla táctil */
const EQU=(()=>{const u=navigator.userAgent,t=/Macintosh/.test(u)&&navigator.maxTouchPoints>1,l=Math.min(screen.width||0,screen.height||0);return{d:/iPhone|iPod/.test(u)||t&&l<600?'iphone':/iPad/.test(u)||t?'ipad':/Android/.test(u)?'android':/Windows/.test(u)?'windows':/Macintosh/.test(u)?'mac':/Linux|CrOS/.test(u)?'linux':'otro',b:/Instagram/.test(u)?'Instagram':/TikTok|musical_ly|Bytedance/i.test(u)?'TikTok':/FBAN|FBAV|FB_IAB/.test(u)?'Facebook':/Edg\\//.test(u)?'Edge':/OPR\\//.test(u)?'Opera':/SamsungBrowser/.test(u)?'Samsung':/CriOS|Chrome\\//.test(u)?'Chrome':/FxiOS|Firefox\\//.test(u)?'Firefox':/Safari\\//.test(u)?'Safari':'?'}})();
const GFI=(()=>{let z='';try{z=Intl.DateTimeFormat().resolvedOptions().timeZone||''}catch(e){}return'gf;'+EQU.d+';'+(/^[A-Za-z_/+-]{3,40}$/.test(z)?z:'')})();
const VSRC=(()=>{try{const q=new URLSearchParams(location.search),u=(q.get('utm_source')||'').toLowerCase(),r=(document.referrer||'').toLowerCase(),i=k=>u===k||r.includes(k);if(q.has('d'))return'enlace de partida';if(q.has('g'))return'enlace de grupo';if(q.has('f'))return'enlace de amigo';if(q.has('h'))return'enlace de hoyo';if(q.has('reto'))return'enlace del reto';if(u==='ig'||i('instagram')||EQU.b==='Instagram')return'instagram';if(i('tiktok')||EQU.b==='TikTok')return'tiktok';if(u==='fb'||i('facebook')||EQU.b==='Facebook')return'facebook';if(i('reddit'))return'reddit';if(i('whatsapp'))return'whatsapp';if(i('google')||i('bing.')||i('duckduckgo'))return'buscador';if(matchMedia('(display-mode: standalone)').matches||navigator.standalone===true)return'instalada';return r&&!r.includes(location.host)?'otra web':'directo'}catch(e){return'directo'}})();""")
R("const api=async(f,b={})=>{let r;try{r=await fetch(API+f,{method:'POST',headers:{apikey:KEY,'Content-Type':'application/json'}","const api=async(f,b={})=>{let r;try{r=await fetch(API+f,{method:'POST',headers:{apikey:KEY,'Content-Type':'application/json','x-client-info':GFI}")
# ---- medidas de rendimiento: campo de verdad (el Club de Campo salía como Nacional) y dispositivo de verdad ----
a=s.index("function pfInfo(){");b=s.index("function pfSend(o)")
s=s[:a]+"""const pfCampo=()=>{try{return S.ph==='menu'?'m':zone!=='hole'?'r':RND.ev?'e':RND.xr?'x':HN>300?'k':HN>200?'v':HN>100?'p':'n'}catch(e){return'm'}};
function pfInfo(){let m=0;try{m=Math.round(performance.memory.usedJSHeapSize/1048576)}catch(e){}
 return {dev:matchMedia('(pointer:coarse)').matches?'movil':'pc',os:{iphone:'iOS',ipad:'iOS',android:'Android',windows:'Windows',mac:'macOS',linux:'Linux'}[EQU.d]||'?',br:EQU.b,scr:innerWidth+'x'+innerHeight+'@'+(window.devicePixelRatio||1).toFixed(1).replace('.0',''),ver:PFM.ver,course:pfCampo(),mem:m,sid:PFM.sid}}
"""+s[b:]
# ---- recorrido de la visita ----
R("addEventListener('error',e=>pfErr(e.message","""/* Recorrido de la visita: qué pantallas se pisan, cuándo y dónde se deja. Una fila por visita, sin nombre, sin código y sin IP. En la app de iPhone y en local no se manda */
const VIS={p:{},h:0,g:0,f:'cargando',s:0,d:0,t:0,l:0,on:!window.GAPP&&!navigator.webdriver&&!/headless|vercel|bot\\b|crawl|spider|lighthouse|preview/i.test(navigator.userAgent)&&(!!DBO||!/^(localhost|127\\.|\\[)/.test(location.hostname)),nu:(()=>{try{const n=!localStorage.getItem('gfV')&&!cfg.shots&&!ME();localStorage.setItem('gfV','1');return n}catch(e){return false}})()};
function visS(){clearTimeout(VIS.t);VIS.t=0;if(!VIS.on||!VIS.d)return;VIS.d=0;try{fetch(API+'visita',{method:'POST',keepalive:true,headers:{apikey:KEY,'Content-Type':'application/json'},body:JSON.stringify({p:{sid:PFM.sid,disp:EQU.d,br:EQU.b,src:VSRC,nuevo:VIS.nu,nombre:!!ME(),ver:PFM.ver,carga:VIS.p.listo||null,pasos:VIS.p,hoyos:VIS.h,golpes:VIS.g,fin:VIS.f.slice(0,24),segs:Math.round(VIS.s)}})}).catch(()=>{})}catch(e){}}
function visP(k){if(VIS.p[k])return;VIS.p[k]=Math.max(1,Math.round(performance.now()));VIS.d=1;if(!VIS.t)VIS.t=setTimeout(visS,k==='listo'?400:4000)}
function visF(){const on=i=>$(i).classList.contains('on');if(on('man'))return'manual';if(body.contains('gear'))return'equipo';if(on('bx'))return cfg.bien&&!VIS.g&&!ME()&&VIS.p.bienve&&!VIS.p.jugar?'bienvenida':'ventana';if(on('dv'))return'reto';if(TU.on)return'tutorial';if(on('set'))return'ajustes';if(body.contains('cmp'))return'competir';
 if(S.ph==='menu')return{m1:'menu',m2:'practica',m3:'elegir hoyo',m4:'campos',m5:'vuelta',m6:'partida'}[Object.values(PG).find(i=>!$(i).hidden)]||'menu';if(zone!=='hole')return zone;return'hoyo '+HN+(S.ph==='end'?' acabado':RD&&RD.n?' golpe '+(RD.n+1):' en el tee')}
if(VIS.on)setInterval(()=>{if(document.hidden||!VIS.p.listo)return;VIS.s+=.7;try{const f=visF();if(f!==VIS.f){VIS.f=f;const k={campos:'jugar',vuelta:'jugar',partida:'jugar','elegir hoyo':'jugar',practica:'practica',range:'practica',chip:'practica',putt:'practica',manual:'manual',equipo:'equipo',reto:'reto',tutorial:'tutorial',ajustes:'ajustes',competir:'competir'}[f]||(/^hoyo/.test(f)?'tee':'');if(k)visP(k)}if(VIS.s-VIS.l>90){VIS.l=VIS.s;VIS.d=1;visS()}}catch(e){}},700);
{const fin=()=>{if(VIS.p.listo||performance.now()>3000){VIS.d=1;visS()}};document.addEventListener('visibilitychange',()=>{if(document.hidden)fin()});addEventListener('pagehide',fin)}
addEventListener('error',e=>pfErr(e.message""")
R("const b=$('boot');if(!b)return;b.className='x';","const b=$('boot');if(!b)return;b.className='x';visP('listo');")
R("drawLast(path,strike);cfg.shots++;","drawLast(path,strike);cfg.shots++;VIS.g++;visP('golpe');")
R("S.ph='end';construye();","S.ph='end';construye();VIS.h++;visP('hoyo');if(VIS.h===3)visP('hoyo3');if(RND.all&&lastH())visP('vuelta');")
R("save();flush();busy(0);return 1}","save();flush();busy(0);visP('alta');return 1}")
R("cfg.bien=1;save();box(","cfg.bien=1;save();visP('bienve');box(")
open(f,'w',encoding='utf-8').write(s);print('ok',len(s))
