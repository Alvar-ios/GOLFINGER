# patch112: repaso del inglés. Avisos de golpe que salían en español (sin el punto final no los encontraba el diccionario), caja del hándicap,
# grupos y perfil; y singulares (1 round, 1 stroke, 1 hole)
import json,re
s=open('/home/claude/golf/v112.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
# 1. diccionario: con o sin punto final es la misma frase
rep("var o=D[s];if(o!==undefined)return o;","var o=D[s];if(o!==undefined)return o;o=D[s+'.'];if(o!==undefined)return o.replace(/\\.$/,'');")
en={"Anterior":"Previous","Siguiente":"Next","Invitar":"Invite","Salir del grupo":"Leave the group","Nombre del grupo nuevo":"New group name","Código de 6 letras":"6-letter code","Código del grupo":"Group code","1 vuelta":"1 round","1 golpe":"1 stroke","1 hoyo":"1 hole","1 día":"1 day","diferencial":"differential","pura":"pure","Punta, arriba":"Toe, high","Punta, abajo":"Toe, low","Talón, arriba":"Heel, high","Talón, abajo":"Heel, low"}
i=s.index('var D={')+len('var D={');assert not any(json.dumps(k,ensure_ascii=False)+': ' in s for k in en),[k for k in en if json.dumps(k,ensure_ascii=False)+': ' in s]
s=s[:i]+''.join(json.dumps(k,ensure_ascii=False)+': '+json.dumps(v,ensure_ascii=False)+', ' for k,v in en.items())+s[i:]
# 2. restos que se componen con números o nombres
rep("var POST=[[","var POST=[[/^de (\\d+)$/,'of $1'],[/\\(hándicap /g,'(handicap '],[/^Tú(?=[ ,])/,'You'],[/^Camino(?=,)/,'Path'],[/\\bfrom (yellow|white|black|red)\\b(?! tees)/g,'from the $1 tees'],[/\\b1 strokes\\b/g,'1 stroke'],[/\\b1 rounds\\b/g,'1 round'],[/\\b1 vuelta\\b/g,'1 round'],[/\\b1 golpe\\b/g,'1 stroke'],[")
rep("[/\\blleva (\\d+) holes?\\b/g,'$1 holes played']","[/\\blleva 1 holes?\\b/g,'1 hole played'],[/\\blleva (\\d+) holes?\\b/g,'$1 holes played']")
rep("[/\\bplayed (\\d+) days\\b/g,'played $1 days ago'],[/\\bhace (\\d+) days\\b/g,'$1 days ago']","[/\\bplayed 1 (?:day|días?|days)\\b/g,'played yesterday'],[/\\bplayed (\\d+) days\\b/g,'played $1 days ago'],[/\\bhace 1 days?\\b/g,'yesterday'],[/\\bhace (\\d+) days\\b/g,'$1 days ago']")
rep('"Arriba": "Up"','"Arriba": "High"');rep('"Abajo": "Down"','"Abajo": "Low"');rep('"por vuelta de 18": "per 18-hole round"','"por vuelta de 18": "per 18 holes"')
rep("['Tres puras','Three pures']","['Tres puras','Pure hat-trick']")
rep("return w+' '+{flojo:'light',medio:'medium',fuerte:'strong','fácil':'easy',normal:'normal',real:'real'}[v]","return {flojo:'light',medio:'medium',fuerte:'strong','fácil':'easy',normal:'normal',real:'real'}[v]+' '+w")
# 3. caja del hándicap, en los dos idiomas
a=s.index("${o.hcp==null?'Hace falta jugar 3 vueltas de 18 hoyos (o seis de 9).'");b=s.index("</p>${h.pending?`<p class=\"hx\">Tienes una vuelta de 9 (",a)
s=s[:a]+"""${o.hcp==null?LX('Hace falta jugar 3 vueltas de 18 hoyos (o seis de 9).','You need to play 3 rounds of 18 holes (or six of 9).'):(h.k===1?LX(`Sale del <b>mejor</b> diferencial de tus últimas <b>${h.m}</b> vueltas, el marcado con ✓`,`It comes from the <b>best</b> differential of your last <b>${h.m}</b> rounds, the one marked ✓`):LX(`Es la media de los <b>${h.k}</b> mejores diferenciales de tus últimas <b>${h.m}</b> vueltas, los marcados con ✓`,`It is the average of the <b>${h.k}</b> best differentials of your last <b>${h.m}</b> rounds, the ones marked ✓`))+(h.m<7?LX(', con el ajuste de las pocas vueltas.',', adjusted for having few rounds.'):'.')} ${LX('Cada hoyo cuenta como mucho doble bogey neto y las vueltas de 9 se juntan de dos en dos.','Each hole counts as net double bogey at most, and 9-hole rounds are paired up.')}"""+s[b:]
rep("Tienes una vuelta de 9 (${CNAM[h.pending.c]}, ${h.pending.total} golpes) esperando a la siguiente para contar.","${LX(`Tienes una vuelta de 9 (${CNAM[h.pending.c]}, ${h.pending.total} golpes) esperando a la siguiente para contar.`,`You have a 9-hole round (${CNAM[h.pending.c].replace(' a ',' to ')}, ${h.pending.total} strokes) waiting for the next one to count.`)}")
rep("c.split('+').map(k=>CNAM[k]).join(' y ')","c.split('+').map(k=>CNAM[k]).join(LX(' y ',' and '))")
# 4. las calles ya llevan ocho días contándose
rep("${s.fw==null?'; las calles, desde hoy':''}","")
rep("and the front nine of Real Golf de Pedreña with your finger or mouse.","and Real Golf de Pedreña with your finger or mouse.")
rep('sbHtml,mbUI,curUI','sbHtml,mLine,mbUI,curUI')
# 5. cómo va el cruce (presentación y final de cada hoyo)
a=s.index("function duelT(m,A,B){");b=s.index("/* estado de un cruce para el marcador",a)
s=s[:a]+"""function duelT(m,A,B){const q=duel(m,A,B),nm=E=>LX(sideN(E),sideN(E).replace(/^Tú(?= |$)/,'You').replace(/ y /g,' and ')),mz=E=>E.map(whoN).join(LX(' y ',' and '));if(q.no)return LX('Falta rival','No opponent yet');const fl=q.miss.length?LX(' · falta ',' · waiting for ')+mz(q.miss):'';
 if(!q.n){const P=[...A,...B].filter(e=>e.sc.length);return P.length?LX('Esperando a ','Waiting for ')+mz([...A,...B].filter(e=>!e.sc.length)):LX('Sin empezar','Not started')}
 const w=nm(q.d>0?A:B),k=Math.abs(q.d),yo=/^(Tú|You)$/.test(w),va=LX(`${w}, ${k} arriba tras ${q.n}`,`${w} ${k} up thru ${q.n}`)+fl;if(q.pv&&k>q.left)return va;
 if(q.fin)return!q.d?LX('Empate','Halved'):LX(`${w} ${yo?'ganas':/ y /.test(w)?'ganan':'gana'} ${q.left?k+' y '+q.left:'por '+k}`,`${w} ${yo||/ and /.test(w)?'win':'wins'} ${q.left?k+'&'+q.left:k+' up'}`);return q.d?va:LX('Empatados tras ','All square thru ')+q.n+fl}
"""+s[b:]
rep("`${sideN(p.E)} ${p.t}${p.fin?'':' tras '+p.n}`","`${LX(sideN(p.E),sideN(p.E).replace(/^Tú(?= |$)/,'You').replace(/ y /g,' and '))} ${p.t}${p.fin?'':LX(' tras ',' thru ')+p.n}`")
rep("return`Rojos ${half(a)}, Azules ${half(b)}. ${t}`","return LX(`Rojos ${half(a)}, Azules ${half(b)}. ${t}`,`Reds ${half(a)}, Blues ${half(b)}. ${t}`)")
open('/home/claude/golf/index.html','w',encoding='utf-8').write(s);print(len(s))
