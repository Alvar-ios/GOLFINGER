"""153: lo que se comparte, al día (pedido por Álvaro el 1 de enero). Cada enlace lleva su título, su texto y su imagen (api/enlace.js, compartir/), los vídeos y las tarjetas llevan el logo de la época
y el Reto de Reyes tiene su enlace (/reyes). Va después del 152. Uso: python3 tools/patches/patch153.py index.html"""
import sys
f=sys.argv[1];s=open(f,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:150]);s=s.replace(a,b)
# portada: la imagen cambia sola con la época (api/enlace.js, t=img)
R('<meta property="og:title" content="Golfinger"><meta property="og:description" content="One-finger golf: Centro Nacional and Pedreña. How many strokes will it take you?">','<meta property="og:site_name" content="Golfinger"><meta property="og:title" content="Golfinger: one-finger golf"><meta property="og:description" content="Real Spanish courses on your phone: Centro Nacional, Pedreña and Club de Campo. Free, nothing to download.">')
R('https://golfinger.vercel.app/preview2.jpg','https://golfinger.vercel.app/compartir/portada-en.jpg')
R("Play all 18 holes of Centro Nacional de Golf in Madrid and Real Golf de Pedreña with your finger or mouse.","Play Centro Nacional de Golf, Real Golf de Pedreña and Club de Campo Villa de Madrid with one finger or your mouse.")
# enlaces
R("async function clipUp(file){","""/* enlaces con su propia vista previa: lo que va detrás de ? solo sirve para pintarla (api/enlace.js) */
const enl=(t,id,o={})=>{const q=new URLSearchParams({l:cfg.lang==='es'?'es':'en'});for(const k in o)if(o[k]!=null&&o[k]!=='')q.set(k,o[k]);return WEB+t+(id?'/'+id:'')+'?'+q},yoN=()=>cfg.me&&cfg.me.name||'',
 enR=()=>RND.xr?'x':RND.bf?'r':RND.imp?'i':'',dnd=h=>h>600?LX(' del Reto de Reyes',' of the Three Kings Challenge'):LX(h>100?DE(h):' del Centro Nacional',' at '+PN_[CAMP(h)]),
 /* el logo de los vídeos: del 1 al 6 de enero, el de los Reyes */ lgV=()=>REYES?'navidad/reyes-logo.webp':'brand/svg/golfinger-logo.svg';
async function clipUp(file,mt){""")
R("return WEB+'v/?c='+id}","return enl('v',id,mt)}")
R("lnU=await clipUp(file);","lnU=await clipUp(file,o.mt);")
R("navigator.share({url:lnU,title:'Golfinger',text:txt})","navigator.share({url:lnU,title:'Golfinger',text:txt.split(' · ')[0]})",2)
R("hx(url.replace('https://',''))","hx(url.replace('https://','').split('?l=')[0])")
R("WEB+'?d='+m.code)}catch","enl('d',m.code,{j:yoN(),h:m.hole||'',c:m.hole?'':CAMP(CO[m.course||RND.c].hs[0]),n:t}))}catch")
R("WEB+'?d='+d.inv)","enl('d',d.inv,{j:yoN(),h:d.ih||'',c:d.ih?'':d.ic}))")
R('data-inv="${m.code}"','data-inv="${m.code}" data-ih="${m.hole||\'\'}" data-ic="${CAMP(CO[m.course||\'b\'].hs[0])}"')
R("WEB+'?g='+d.ginv)","enl('g',d.ginv,{j:yoN(),n:d.gn}))")
R("WEB+'?f='+d.ftag)","enl('f',d.ftag,{j:yoN()}))")
R("'https://golfinger.vercel.app/reto/')","WEB+'reto/'+(cfg.lang==='es'?'es':'en'))")
R("'https://golfinger.vercel.app/putt')","WEB+'putt/'+(cfg.lang==='es'?'es':'en'))")
R("'Fancy a round of golf? You play with one finger and it is free:'),WEB)","'Fancy a round of golf? You play with one finger and it is free:'),WEB+(cfg.lang==='es'?'es':'en'))")
# /reyes abre el reto
R("const CONQ_=/[?&](d|g|f|h|reto)\\b/","const CONQ_=/[?&](d|g|f|h|reto|reyes)\\b/")
R("async function openLink(){const q=new URLSearchParams(location.search);","async function openLink(){const q=new URLSearchParams(location.search);if(q.has('reyes')){try{history.replaceState(null,'',location.pathname)}catch(e){}setTimeout(()=>{if(bfV())bfOpen();else{CP.xm=3;cpOpen('w')}},700);return}")
R("""onclick=()=>{unbox();bfTabla()};L('[data-c]')""","""onclick=()=>{unbox();bfTabla()};if(L('[data-s]'))L('[data-s]').onclick=bfReta;L('[data-c]')""")
R("""data-l>${LX('Ver la clasificación','See the leaderboard')}</button>`:''}""","""data-l>${LX('Ver la clasificación','See the leaderboard')}</button><button type="button" class="lk2" data-s>${LX('Retar a un amigo','Challenge a friend')}</button>`:''}""")
R("/* la historia */\nfunction bfOpen(){","""const bfReta=()=>{tock();const y=bfYo();shareBox(LX('Retar a un amigo','Challenge a friend'),LX('Abre el Reto de Reyes directamente.','It opens the Three Kings Challenge directly.'),y&&y.v?LX(`Llevo ${y.v} golpes en el Reto de Reyes de Golfinger. ¿Me ganas?`,`I shot ${y.v} in the Golfinger Three Kings Challenge. Can you beat me?`):LX('El Reto de Reyes de Golfinger: 18 hoyos con solo tres palos. ¿Te atreves?','The Golfinger Three Kings Challenge: 18 holes, only three clubs. Do you dare?'),enl('reyes','',{j:y&&y.v?yoN():'',n:y&&y.v||''}))};
/* la historia */
function bfOpen(){""")
# texto de la tarjeta
R("m=R.xr?LT(`${t} golpes en el Reto Navideño","m=R.c==='o'?LT(`${t} golpes en el Reto de Reyes de Golfinger, con solo tres palos. ¿Me ganas? ${WEB}reyes`,`${t} strokes in the Golfinger Three Kings Challenge, with only three clubs. Can you beat me? ${WEB}reyes`):R.xr?LT(`${t} golpes en el Reto Navideño")
# vídeos: logo de la época, texto de cada uno y datos para la vista previa
R("srImg('brand/svg/golfinger-logo.svg')","srImg(lgV())",2)
R("SR.m={name:","SR.m={r_:zone==='hole'?enR():'',name:")
R(" return{big,sm}}"," return{big,sm,dn:b.mode==='hole'||b.in?1:'',mt:b.mode==='hole'||b.in||res.out?'':D(d).toFixed(pt?1:0)+(U()==='m'?'m':'yd')}}")
R("h2:many?'Tu hoyo':'Tu repetición',","h2:many?'Tu hoyo':'Tu repetición',mt:{k:many?'h':'g',h:cur.m.hole||'',j:cur.m.name,r:cur.m.r_,m:many||!cur.r?'':cur.r.mt,b:many||!cur.r?'':cur.r.dn},txt:(cur.m.hole?(many?LX('Así he jugado el hoyo ','How I played hole '):LX('Mi golpe en el hoyo ','My shot on hole '))+hn(cur.m.hole)+dnd(cur.m.hole):LX('Mi golpe en Golfinger','My shot on Golfinger'))+' · golfinger.vercel.app'+(cur.m.r_==='r'?'/reyes':''),")
R("h2:z.tit||LX('Tu vuelta','Your round'),","h2:z.tit||LX('Tu vuelta','Your round'),mt:{k:z.tit?'p':'v',h:z.tit&&z.hs&&z.hs.length===1?z.hs[0]:'',c:CAMP((z.hs&&z.hs[0])||CO[z.q.c||'c'].hs[0]),j:yoN(),r:z.q.xr?'x':z.q.c==='o'?'r':''},")
# en las tablas del Reto de Reyes, corona a los tres primeros. Antes salía el gorro del Reto Navideño de quien lo tuviera, y al acabar la vuelta se veía como un cuadro vacío
R("<span class=\"n\">${HATS.has(q.tag)?HATI(q.tag):''}","<span class=\"n\">${BFQ?q.r<4?coro(q.r-1,27):'':HATS.has(q.tag)?HATI(q.tag):''}")
R("#xrX.rs .bd .n{line-height:1.3}","#xrX.rs .bd .n{line-height:1.3}.bd .n .cor{display:inline-block;vertical-align:-4px;margin-right:7px}")
R("camp:HN>600?'Banff':","camp:HN>600?RND.bf?LX('Reto de Reyes','Three Kings'):'Banff':")
open(f,'w',encoding='utf-8').write(s);print('ok 153',len(s))
