"""134: la interfaz, repensada y con menos cosas. Menús, ajustes, pausa, ficha del hoyo, fin de hoyo y Competir.
Quita las capas viejas de estilos de los menús y pone una sola hoja (tools/patches/p134/menu.css).
Uso: python3 tools/patches/patch134.py index.html"""
import sys,re,json,os,importlib.util
f=sys.argv[1];s=open(f,encoding='utf-8').read();AQ=os.path.dirname(os.path.abspath(__file__));P=lambda n:open(os.path.join(AQ,'p134',n),encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
def entre(a,b,desde=0):
    i=s.index(a,desde);j=s.index(b,i);return i,j+len(b)
# ---------- 1. fuera los estilos viejos ----------
FUERA=re.compile(r'\.nav\b|#m[1-6]\b|#m1[rx]\b|#cv\b|#vs\b|#hv\b|#hs\b|#b3\b|#bBack\d?\b|\.crs\b|\.c5h\b|#c5g\b|\.bb\b|\.op6\b|#bGo6\b|\.l6\b|#bCo\b|\.cmpB\b|\.fw\b|\.shb\b|(?<!body)(?<!dv )\.imp\b|#bXrL?\b|#xrc\b|\.gui\b|#bJug\b|#bPra\b|#curW\b|#bCurX?\b|#crw\b|#menu(?!\.)|#logo\b|#meB\b|#mNow\b|#bEv\b|#bEq\b|#onl\b|#devX\b|#xmL\b|#mSetB\b|#lgC\b|#lgB\b|#set\b|#sh\b|#pz\b|#reiB\b|#eRe\b|#eR[wch]\b|#redS\b|#mSet\b|#leg\b|#keys\b|#intro\b|#iT\b|#iW\b|\.sx\b|(?<![\w-])\.fire\b(?!\.wfire)')
KF={'fk','emb','nwB','blP','xmB','lgPop','no','jf','sna','gui'}
def reglas(c):
    """parte una hoja en reglas: [(selector o @regla, cuerpo o None)], sin perder nada"""
    o=[];i=0;n=len(c)
    while i<n:
        j=i;q=None
        while j<n:
            h=c[j]
            if q:
                if h=='\\':j+=1
                elif h==q:q=None
            elif h in '"\'':q=h
            elif c.startswith('/*',j):
                e=c.index('*/',j)+2
                if c[i:j].strip()=='':o.append((c[i:e],None));i=e
                j=e;continue
            elif h=='{' :break
            elif h==';' and c[i:j].strip().startswith('@'):break
            j+=1
        if j>=n:
            if c[i:].strip():o.append((c[i:],None))
            break
        if c[j]==';':o.append((c[i:j+1],None));i=j+1;continue
        d=0;k=j;q=None
        while k<n:
            h=c[k]
            if q:
                if h=='\\':k+=1
                elif h==q:q=None
            elif h in '"\'':q=h
            elif c.startswith('/*',k):k=c.index('*/',k)+1
            elif h=='{':d+=1
            elif h=='}':
                d-=1
                if not d:break
            k+=1
        o.append((c[i:j],c[j+1:k]));i=k+1
    return o
def comas(t):
    o=[];d=0;a=''
    for h in t:
        if h in '([':d+=1
        if h in ')]':d-=1
        if h==',' and not d:o.append(a);a='';continue
        a+=h
    return o+[a]
quitadas=0
def limpia(c):
    global quitadas
    r=''
    for a,b in reglas(c):
        if b is None:r+=a;continue
        t=a.strip()
        if t.startswith('@keyframes'):
            if t.split()[1] in KF:quitadas+=1;continue
            r+=a+'{'+b+'}';continue
        if t.startswith('@media') or t.startswith('@supports'):
            x=limpia(b)
            if x.strip():r+=a+'{'+x+'}'
            continue
        if t.startswith('@'):r+=a+'{'+b+'}';continue
        pre=re.match(r'\s*',a).group(0);L=[q for q in comas(t) if not FUERA.search(q)]
        if len(L)<len(comas(t)):quitadas+=1
        if L:r+=pre+','.join(L)+'{'+b+'}'
        else:r+=pre if '\n' in pre and not r.endswith('\n') else ''
    return r
JN=re.search(r'body\.xm #bJug \.jn\{--jn:url\("(data:[^"]+)"\)',s).group(1)
def hoja(m):
    c=m.group(2)
    if 'id="p69"' in m.group(1) or '@font-face' in c:return m.group(0)
    return m.group(1)+limpia(c)+m.group(3)
s=re.sub(r'(<style[^>]*>)([\s\S]*?)(</style>)',hoja,s)
s=re.sub(r'<style[^>]*>\s*</style>\n?','',s);s=re.sub(r'\n{3,}','\n\n',s)
css=P('menu.css').replace('@@JN@@','body.xm #bJug .jn{display:block;position:absolute;left:-5px;right:-5px;top:-9px;height:26px;pointer-events:none;background:url("'+JN+'") left top/100% 100% no-repeat}')
R('</style><!-- valderrama-2 -->','</style><style id="ui">\n'+css+'</style><!-- valderrama-2 -->')
# ---------- 2. menú ----------
i=s.index('<div id="menu">');j=s.index('<div id="cmp">',i);M=s[i:j]
def saca(a,b,t=None):
    t=t or M;x=t.index(a);y=t.index(b,x)+len(b);return t[x:y]
FLE='<svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="#16324a" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3 5 11l9 8"/></svg>'
gear=saca('<button type="button" id="mSetB"','</button>');logo=saca('<div id="logo">','</svg></div>')
xrc=saca('<div id="xrc" hidden>','</button></div>').replace('<div id="xrc" hidden>','<div id="xrc" class="hc_" hidden>').replace('class="pill shb"','class="rnd"')
copo=saca('<i class="jn"','</svg></i>');eq=saca('<button id="bEq"','</button>')
prac=''.join('    '+x+'\n' for x in re.findall(r'<button class="pill" (?:data-go|id="bMr").*?</button>',M))
assert prac.count('<button')==4
prac=prac.replace('<span><b','<b').replace('</small></span>','</small>')
xm=re.search(r'<div id="xmL".*?</div>',M)
h=P('menu.html')
for k,v in {'GEAR':gear,'BACK':FLE,'LOGO':logo,'XRC':xrc,'COPO':copo,'EQ':eq,'PRAC':prac.rstrip('\n')}.items():
    assert '@@'+k+'@@' in h,k;h=h.replace('@@'+k+'@@',v)
s=s[:i]+h+'\n'+s[j:]
R('<div id="cpH"><button type="button" id="cpX"','<div id="cpH" class="hdr"><button type="button" id="cpX"')
# ---------- 3. ajustes y pausa ----------
i=s.index('<div id="set"><form class="pill">');j=s.index('</form></div>',i)+len('</form></div>');A=s[i:j]
red=lambda k,t:'<button type="button" class="pill" id="'+k+'">'+re.search(r'<svg.*?</svg>',A[A.index('id="'+k+'"'):]).group(0)+'<span>'+t+'</span></button>'
h=P('set.html').replace('@@BACK@@',FLE).replace('@@IG@@',red('rIg','Instagram')).replace('@@TT@@',red('rTt','TikTok'))
s=s[:i]+h.rstrip('\n')+s[j:]
# ---------- 4. ficha del hoyo, fin de hoyo y botón de la posición ----------
R('<button id="iB" class="pill sm">Volver</button>','<button id="iB" class="pill" aria-label="Volver">'+FLE+'</button>')
i,j=entre('<div id="eRw" hidden>','</div>')
s=s[:i]+'<div id="eRw" hidden><button id="eRv" type="button" class="pill"><svg width="13" height="15" viewBox="0 0 15 17" aria-hidden="true"><path d="M2 2v13l11-6.500z" fill="#16324a" stroke="#16324a" stroke-width="3" stroke-linejoin="round"/></svg><span>Repetición</span></button><button id="eRc" type="button" class="pill"><svg width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="#16324a" stroke-width="3.400" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 2.500v10M5.500 8.500l4.500 4.500 4.500-4.500M3 17.500h14"/></svg><span>Guardar vídeo</span></button></div>'+s[j:]
R('<button id="eRe" type="button" class="lnk" hidden></button>','')
R('    <button id="movB" class="pill ic"','    <button id="posB" class="pill ic" aria-label="Posición de la bola"><svg width="26" height="26"></svg></button>\n    <button id="movB" class="pill ic"')
# ---------- 5. iconos ----------
sp=importlib.util.spec_from_file_location('ic',os.path.join(AQ,'..','iconos','iconos.py'));ic=importlib.util.module_from_spec(sp);sp.loader.exec_module(ic)
def dentro(k):return re.search(r'<svg[^>]*>([\s\S]*)</svg>',ic.I[k]).group(1)
i=s.index('const ICO={');j=s.index('},',i) if s.index('},',i)<s.index('\n',i) else s.index('}',i)
d=json.loads(s[i+10:j+1])
for k in('cubo','pies','musica','efectos','menu'):d[k]=dentro(k)
for k in('copaN','comparteN'):d.pop(k,None)
s=s[:i+10]+json.dumps(d,ensure_ascii=False)+s[j+1:]
i,j=entre('ICP={',"}")
s=s[:i]+"ICP={mSetB:'ajustes',gear:'pausa',bXrL:'copa',bImpL:'copa',bPra:'cubo',bApr:'dedo',bIns:'instala',mapB:'mapa',aimB:'apunta',grB:'lupa',posB:'pies',movB:'mueve',rcB:'graba',skB:'salta',rInv:'invita',stB:'ajustes',home:'menu',pzM:'musica',pzE:'efectos'}"+s[j:]
s=s.replace('<span><svg id="pzM" width="24" height="24"></svg>Música</span>','<span id="pzM"><svg width="24" height="24"></svg>Música</span>').replace('<span><svg id="pzE" width="24" height="24"></svg>Efectos</span>','<span id="pzE"><svg width="24" height="24"></svg>Efectos</span>')
# ---------- 6. navegación ----------
R("const PG={1:'m1',2:'m2',3:'m5',4:'m4',5:'m3',6:'m6'}","const PG={1:'m1',2:'m2',3:'m3',4:'m4'}")
R("OPT={r:18,wr:0}","OPT={wr:0}")
i=s.index('function c5(){');j=s.index("const page=n=>{",i);k=s.index('},tock=',j)
s=s[:i]+'''/* elegir campo: tres tarjetas con el par y tu mejor vuelta, desde las barras que sea */
const cK={n:'c',p:'r',k:'l'},mejorV=k=>Math.min(...ORD.map(t=>+cfg[CO[k].k+t]||999));
function c4(){for(const q in cK){const b=mejorV(cK[q]);$('e4'+q).innerHTML=emb(q);$('s4'+q).textContent='Par '+parC(cK[q])+(b<999?' · '+LX('tu mejor ','your best ')+b:'')}}
/* preparar la salida: 18, 9 o un hoyo, barras y viento, en un solo panel. Se acuerda de lo último (cfg.modo) */
function c5(){const q=cpo(),m=cfg.modo||'18',u=m==='1',hb=cfg.half==='b',k=m==='9'?{n:'ab',p:'pq',k:'jk'}[q][+hb]:cK[q],pr=(id,v)=>$(id).querySelectorAll('button').forEach(e=>e.setAttribute('aria-pressed',String(e.value===v)));
 if(q==='p'&&!u&&cfg.tee==='negras')cfg.tee='blancas';const t=cfg.tee||'amarillas',b=u?0:cfg[CO[k].k+t],pd=u||pruOn()?null:pendDe(k),im=$('c3i'),f=document.querySelector('.crs[data-c="'+q+'"] img').src;
 if(im.src!==f)im.src=f;$('c3e').innerHTML=emb(q);$('c3n').textContent='Par '+parC(k);$('c3s').textContent=q==='k'?LX('Recorrido Negro','Black Course'):m==='9'?(hb?LX('Hoyos 10 a 18','Holes 10 to 18'):LX('Hoyos 1 a 9','Holes 1 to 9')):LX('18 hoyos','18 holes');
 $('c3b').hidden=!b;$('c3b').textContent=LX('Tu mejor: ','Your best: ')+(b||'');$('m3p').classList.toggle('uno',u);
 pr('sQ',m);pr('sH',hb?'b':'a');$('sH').hidden=m!=='9';pr('sT',t);$('sT').querySelector('[value=negras]').hidden=q==='p'&&!u;pr('sW',OPT.wr?'r':String(+cfg.wind));
 $('wN').hidden=!pd&&!OPT.wr&&+cfg.wind===1;$('wN').textContent=pd?LX('Vuelta empezada: sigues en el hoyo ','Round in progress: you resume on hole ')+hn(CO[k].hs[pd.sc.length])+'.':LX('Para salir en las tablas, viento Real.','Leaderboards need Real wind.');
 $('bGo6').hidden=u;$('bGo6').classList.remove('ld');$('bGo6').textContent=pd?'Seguir':'Jugar';$('hsW').hidden=!u;
 if(u){$('hsT').textContent=LX('Toca un hoyo para jugarlo','Tap a hole to play it');$('hs').innerHTML=CO[cK[q]].hs.map(h=>{const b=cfg['b'+h+t],p=HOLES[h].par;return`<button type="button" data-n="${h}"${b&&b<=p?' class="ok"':''}><b class="big">${hn(h)}</b><small>${b?LX('Mejor ','Best ')+b:'Par '+p}</small></button>`}).join('')}}
let pgN=1;const page=n=>{pgN=n;$('menu').dataset.p=n;$('menu').scrollTop=0;for(const i in PG)$(PG[i]).hidden=+i!==n;$('mHt').textContent=n===2?LX('Práctica','Practice'):n===4?LX('Elige campo','Choose a course'):n===3?PN_[cpo()]:'';if(n===3)c5();if(n===4)c4();if(n===4||n===2)evUI()'''+s[k:]
i=s.index("const bests=()=>{");j=s.index('\n',i);s=s[:i]+"const bests=()=>{if(S.ph==='menu')pgN===3?c5():pgN===4&&c4()};"+s[j:]
R("$('bLast').onclick=()=>{tock();openCard(1)};\n",'')
i=s.index("$('bPra').onclick=");j=s.index("$('bCur').onclick=curGo;",i)
s=s[:i]+"$('bPra').onclick=()=>{tock();page(2)};$('bJug').onclick=()=>{tock();page(4)};\nconst atras=()=>{tock();page(pgN===3?4:1)};$('mBk').onclick=atras;addEventListener('keydown',e=>{if(e.key==='Escape'&&S.ph==='menu'&&pgN>1&&!['set','bx','man','dv'].some(k=>$(k).classList.contains('on'))&&!body.contains('cmp'))atras()});\n"+s[j:]
i=s.index("$('bBack3').onclick=");j=s.index('\n',i);s=s[:i]+s[j:]
i=s.index("$('bOne').onclick=");j=s.index("$('sW').onclick=",i)
s=s[:i]+'''/* preparar la salida */
$('sQ').onclick=e=>{const q=e.target.closest('button');if(!q)return;tock();cfg.modo=q.value;save();c5()};
$('sH').onclick=e=>{const q=e.target.closest('button');if(!q)return;tock();cfg.half=q.value;save();c5()};
$('sT').onclick=e=>{const q=e.target.closest('button');if(!q)return;tock();cfg.tee=q.value;save();c5()};
const vtR=()=>{if(OPT.wr)cfg.wind=[0,.5,1][Math.random()*3|0];RND.imp=0;RND.xr=0;RND.sc=[];RND.st=[];apply()};
$('hs').onclick=e=>{const q=e.target.closest('button');if(!q||wiping)return;tock();vtR();RND.all=0;go(+q.dataset.n,$('hsT'))};
'''+s[j:]
R("OPT.wr=q.value==='r'?1:0;if(!OPT.wr)cfg.wind=+q.value;apply();o6u()};","OPT.wr=q.value==='r'?1:0;if(!OPT.wr)cfg.wind=+q.value;apply();c5()};")
i=s.index("$('bGo6').onclick=");j=s.index('\n',i)
s=s[:i]+"$('bGo6').onclick=()=>{if(wiping)return;tock();vtR();RND.all=1;RND.c=cfg.modo==='9'?{n:'ab',p:'pq',k:'jk'}[cpo()][+(cfg.half==='b')]:cK[cpo()];go(sigue(RND.c)||RH()[0],{set textContent(t){const g=$('bGo6');g.classList.add('ld');g.textContent=t}})};"+s[j:]
i=s.index("document.querySelectorAll('[data-h]').forEach(q=>q.onclick=");j=s.index('\n',i);s=s[:i]+s[j+1:]
i=s.index("$('bImp2').onclick=");j=s.index('\n',i);s=s[:i]+s[j:]
R("'#bImp,#bImp2'","'#bImp'")
i=s.index("$('bImpS').onclick=") if "$('bImpS').onclick=" in s else -1
if i>=0:
    j=s.index(';',i);s=s[:i]+s[j+1:]
R("startImp,o6,OPT","startImp,c5,c4,OPT")
R("m3:'elegir hoyo',m4:'campos',m5:'vuelta',m6:'partida'","m3:cfg.modo==='1'?'elegir hoyo':'partida',m4:'campos'")
# canción: su nombre sale unos segundos cuando empieza, y luego vuelven los jugadores de ahora
R("const songUI=()=>","let sgA='',sgT=0;const sgAv=()=>{const e=$('mNow'),t=SONG[mN].t;if(!e||t===sgA||!document.body.classList.contains('menu'))return;sgA=t;e.classList.add('on');clearTimeout(sgT);sgT=setTimeout(()=>e.classList.remove('on'),5000)},songUI=()=>")
R("pl:pl||1};mBad=0}","pl:pl||1};mBad=0;sgAv()}")
R("$('crK').hidden=$('cvK').hidden=!pru('cc')","$('crK').hidden=!pru('cc')")
R("\n document.querySelectorAll('#cv button').forEach(q=>{const e=q.querySelector('.em');if(e)e.innerHTML=EMB[q.value]})}","}")
R("$('bCo').onclick=()=>{tock();cpOpen(CP.me?'g':null)}","$('bCo').onclick=()=>{tock();cpOpen(CP.tab==='d'?'d':'g')}")
R("$('mrT').textContent=LX('Retos del range','Range challenges')","$('mrT').textContent=LX('Retos','Challenges')")
# en la portada y los menús, con el móvil de pie, la bola asomaba cortada por el borde
R("ball.visible=!(b&&b.mode==='water')&&","ball.visible=!(S.ph==='menu'&&!GE&&W<H)&&!(b&&b.mode==='water')&&")
# ---------- 7. aprender (tutorial y manual) ----------
R("$('bTut').classList.remove('new')","$('bApr').classList.remove('new')")
R("$('bTut').onclick=()=>{tock();audio();tuStart()};if(!cfg.tu&&cfg.shots<3)$('bTut').classList.add('new');","""const aprende=()=>{tock();box(`<h2 class="big">${LX('Aprender a jugar','Learn to play')}</h2><div class="chs"><button type="button" class="pill" data-t>${icoS('dedo',44)}<span><b class="big">Tutorial</b><small>${LX('8 pasos cortos, con golpes de verdad','8 short steps, hitting real shots')}</small></span></button><button type="button" class="pill" data-m>${icoS('manual',44)}<span><b class="big">Manual</b><small>${LX('Todo el juego, explicado con dibujos','The whole game, explained with drawings')}</small></span></button></div><button type="button" class="lnk x">Cerrar</button>`,q=>{q.querySelector('.x').onclick=()=>{tock();unbox()};q.querySelector('[data-t]').onclick=()=>{tock();unbox();audio();tuStart()};q.querySelector('[data-m]').onclick=()=>{tock();unbox();manAbre()}})};$('bApr').onclick=aprende;if(!cfg.tu&&cfg.shots<3)$('bApr').classList.add('new');""")
R("$('bMan').onclick=()=>{tock();$('man').classList.add('on');manGo(0,0)};","const manAbre=()=>{$('man').classList.add('on');manGo(0,0)};")
R("/* 3 toques seguidos en Manual: abre el modo pruebas */","/* 3 toques seguidos en Aprender: abre el modo pruebas */")
R("if(!document.body.classList.contains('menu')||$('bx').classList.contains('on'))return;const r=$('bMan').getBoundingClientRect()","if(!document.body.classList.contains('menu'))return;const r=$('bApr').getBoundingClientRect()")
R("setTimeout(()=>{manX();pruOpen()},260)","setTimeout(()=>{unbox();pruOpen()},260)")
R("3 toques seguidos en Manual, en la home, o ?pruebas=1","3 toques seguidos en Aprender, en la home, o ?pruebas=1")
# el manual, al día
R("P('Debajo de la mira eliges dónde queda la bola entre los pies.')","P(LX('Al apuntar, el botón de los pies enseña dónde queda la bola. Arrástrala.','When aiming, the button with the two feet shows where the ball sits. Drag it.'))")
R("['Ayuda','Normal perdona pequeños desvíos.","['Swing','Normal perdona pequeños desvíos.")
R("a.dataset.a==='set'?$('mSetB').click():","a.dataset.a==='set'?($('mSetB').click(),$('sMas').open=true,setTimeout(()=>$('sGain').scrollIntoView({block:'center'}),60)):")
# ---------- 8. ajustes y pausa ----------
i=s.index("openSet=()=>{audio();const m=");j=s.index("$('ok').onclick=()=>$('set').classList.remove('on');",i)+len("$('ok').onclick=()=>$('set').classList.remove('on');")
s=s[:i]+"""setX=()=>$('set').classList.remove('on','aj'),ajus=()=>{$('set').classList.add('on','aj');$('sF').querySelector('.sP').scrollTop=0},openSet=()=>{audio();if(body.contains('menu')){ajus();return}const r=$('reiB');r.hidden=!reiOk();r.innerHTML=icoS('reinicia',26)+'<span>'+LX('Reiniciar vuelta','Restart round')+'</span>';$('set').classList.remove('aj');$('set').classList.add('on')};$('gear').onclick=openSet;$('mSetB').onclick=()=>{tock();openSet()};$('ok').onclick=()=>{tock();setX()};$('stB').onclick=()=>{tock();ajus()};
/* volver de los ajustes: a la pausa si se está jugando, o a la portada */
$('stX').onclick=()=>{tock();body.contains('menu')?setX():$('set').classList.remove('aj')};$('set').addEventListener('click',e=>{if(e.target===$('set')||e.target===$('sF'))setX()});"""+s[j:]
R("const v=e.target.value;if(!v)return;const k=s.dataset.k;cfg[k]=k==='assist'||k==='unit'||k==='lang'?v:+v;if(!idle())finish();apply();$('card').classList.remove('on');if(k==='snd'||k==='mus')audio();if(k==='mus'&&AC)music()});","const v=e.target.value;if(!v)return;const k=s.dataset.k;ajPon(k,k==='assist'||k==='unit'||k==='lang'?v:+v)});document.querySelectorAll('.tgl').forEach(q=>q.onclick=()=>ajPon(q.dataset.k,cfg[q.dataset.k]?0:1));")
R("document.querySelectorAll('.seg[data-k]').forEach(s=>s.onclick=","const ajPon=(k,v)=>{cfg[k]=v;if(!idle())finish();apply();$('card').classList.remove('on');if(k==='snd'||k==='mus')audio();if(k==='mus'&&AC)music()};document.querySelectorAll('.seg[data-k]').forEach(s=>s.onclick=")
R("String(cfg[s.dataset.k])===q.value)));if(cfg.assist==='easy')","String(cfg[s.dataset.k])===q.value)));document.querySelectorAll('.tgl').forEach(q=>q.setAttribute('aria-checked',String(!!+cfg[q.dataset.k])));$('sgR').hidden=!+cfg.mus;body.toggle('bpos',!!cfg.bpos);if(cfg.assist==='easy')")
R("$('set').classList.contains('on')){if(e.key==='Escape')$('set').classList.remove('on');return}","$('set').classList.contains('on')){if(e.key==='Escape')$('stX').offsetParent?$('stX').click():setX();return}")
R("$('home').onclick=()=>{$('set').classList.remove('on');","$('home').onclick=()=>{setX();")
R("$('reiB').onclick=()=>{tock();$('set').classList.remove('on');reiBox()};$('eRe').onclick=()=>{tock();reiBox()};","$('reiB').onclick=()=>{tock();setX();reiBox()};")
R("b=null;save();$('set').classList.remove('on');","b=null;save();setX();")
R("$('grB').onclick=","$('posB').onclick=()=>{audio();tock();cfg.bpos=cfg.bpos?0:1;save();body.toggle('bpos',!!cfg.bpos)};\n$('grB').onclick=")
# ---------- 9. ficha del hoyo y fin de hoyo ----------
R("$('iP').textContent='Par '+HO.par;","")
R("{const m=midGet();$('iT').style.display=MT||m?'none':'';","{const m=midGet(),sinT=!!(MT||m||RND.all);$('iT').style.display=sinT?'none':'';$('iP').textContent='Par '+HO.par+(sinT?' · '+num(Math.round(D(HO.card[ORD.indexOf(cfg.tee)])))+' '+U():'');")
R("<span>Viento del ${FROM[Math.round(((WN.d+180)%360)/45)%8]} a ${kmh(v)} ${kmU()}, ${GO(windTo())}</span>","<b>${kmh(v)} ${kmU()}</b><span>${GO(windTo())}</span>")
R("$('iW').style.marginBottom=MT||midGet()?'12px':'';","")
R("$('eRe').hidden=last||!reiOk();$('eRe').textContent=LX('Reiniciar vuelta','Restart round');","")
R("$('eRh').hidden=!(ok&&SR.H.length&&SR.H.every(h=>h.key===SR.key))","srHy=!!(ok&&SR.H.length&&SR.H.every(h=>h.key===SR.key))")
R("let srV=0,srO=0,srC=0;","let srV=0,srO=0,srC=0,srHy=0;")
R("$('eRc').onclick=()=>srExport();$('eRh').onclick=()=>srExport(1);","""$('eRc').onclick=()=>{if(!srHy){srExport();return}tock();box(`<h2 class="big">Guardar vídeo</h2><div class="chs"><button type="button" class="pill" data-g="0">${icoS('graba',40)}<span><b class="big">${LX('Último golpe','Last shot')}</b></span></button><button type="button" class="pill" data-g="1">${icoS('mapa',40)}<span><b class="big">${LX('El hoyo entero','The whole hole')}</b></span></button></div><button type="button" class="lnk x">Cerrar</button>`,q=>{q.querySelector('.x').onclick=()=>{tock();unbox()};q.querySelectorAll('[data-g]').forEach(z=>z.onclick=()=>{const g=+z.dataset.g;unbox();srExport(g||undefined)})})};""")
R("$('tjN').value=cfg.nom||'';","$('tjN').value=cfg.nom||'';$('tjN').hidden=!!(ME()&&cfg.nom);")
# ---------- 10. perfil y Competir ----------
R("$('meH').textContent=!ME()?'Entrar':o&&o.hcp!=null?'Hcp '+String(o.hcp).replace('.',','):'Perfil';","$('meH').innerHTML=!ME()?'Entrar':o&&o.hcp!=null?'<i>Hcp</i><b>'+String(o.hcp).replace('.',',').replace('-','−')+'</b>':'Perfil';")
R("[['g','Grupos'],['w','Mundial'],['d','Duelos']]","[['g','Grupos'],['d','Duelos'],['w','Mundial']]")
R("[['c','Centro Nacional, 18 hoyos'],['r','Pedreña, 18 hoyos'],['l','Club de Campo, 18 hoyos']]","[['c','Centro Nacional'],['r','Pedreña'],['l','Club de Campo']]")
R("q.assist==='real'?'<em class=\"rl\">Real</em>':''","q.assist==='real'&&CP.tab!=='w'?'<em class=\"rl\">Real</em>':''")
i=s.index("return`<div class=\"mc\"><div class=\"mh\">");j=s.index("${tm?teamCard(m)",i)
s=s[:i]+"""const dt_=[`${dot(m.tee)} <span>Barras ${m.tee}</span>`,m.group&&(tm||m.wind||m.swing)?`<span class="w">${mInfo(m)}</span>`:'',m.group||m.by&&cfg.me&&m.by===cfg.me.name?'':`<span>Reto de ${hx(m.by||'alguien')}</span>`,`<span>${ago(m.at)}</span>`].filter(Boolean).join(' · ');return`<div class="mc"><div class="mh"><b>${emb(m.hole?CAMP(m.hole):m.course)}${mName(m)}</b><span class="stc ${tt[1]}">${tt[0]}</span></div><p class="mt2">${dt_}</p>"""+s[j:]
R("put(`<p class=\"mt\">Juega un hoyo o una vuelta y, al acabar, pulsa Retar. Quien abra el enlace jugará con tu mismo viento y tus mismas banderas.</p>${o.duels.length?o.duels.map(matchCard).join(''):'<p class=\"mt\">Aún no tienes duelos.</p>'}`)","put(o.duels.length?o.duels.map(matchCard).join('')+`<p class=\"mt sm\">${LX('Para retar a alguien, acaba un hoyo o una vuelta y pulsa Retar.','To challenge someone, finish a hole or a round and tap Challenge.')}</p>`:'<p class=\"mt\">Juega un hoyo o una vuelta y, al acabar, pulsa Retar. Quien abra el enlace jugará con tu mismo viento y tus mismas banderas.</p>')")
R("""hd=`<div class="gh"><b class="big">${hx(g.name)}</b>${btn(`data-ginv="${g.code}" data-gn="${hx(g.name)}"`,0,'Invitar','pill sm')}</div>""","""hd=`<div class="gh">${btn(`data-nm="${g.code}"`,0,'Nueva partida','pill big go')}${btn(`data-ginv="${g.code}" data-gn="${hx(g.name)}"`,0,'Invitar','pill sm')}</div>""")
R("""put(chips+hd+btn(`data-nm="${g.code}"`,0,'Nueva partida','pill big go')+(g.matches.length""","""put(chips+hd+(g.matches.length""")
R("<small>quiere ser tu amigo</small></span>","</span>")
R("return'sin jugar';const d=(Date.now()-new Date(t))/864e5;return d<1?'jugó hoy':d<2?'jugó ayer':'jugó hace '+Math.floor(d)+' días'}","return LX('sin jugar','no rounds yet');const d=(Date.now()-new Date(t))/864e5;return d<1?LX('hoy','today'):d<2?LX('ayer','yesterday'):LX('hace '+Math.floor(d)+' días',Math.floor(d)+' days ago')}")
R("${f.best18?' · mejor 18: '+f.best18:''}","${f.best18?LX(' · mejor ',' · best ')+f.best18:''}")
# la última tarjeta, en el perfil (antes, en Jugar)
R("put(profHtml(pr)+`<div class=\"jn\">","put(profHtml(pr)+ultT()+`<div class=\"jn\">")
R("async function cpDraw(){","const ultT=()=>cfg.last?`<button type=\"button\" class=\"pill sm ult\" data-last>${LX('Ver tu última tarjeta','See your last scorecard')}</button>`:'';\nasync function cpDraw(){")
R("<button type=\"button\" class=\"lnk\" data-code>Ya juego en otro móvil o navegador</button></div>`);","<button type=\"button\" class=\"lnk\" data-code>Ya juego en otro móvil o navegador</button></div>`+(c.tab==='y'?ultT():''));")
R("else if(has('code'))askCode();","else if(has('code'))askCode();else if(has('last'))openCard(1);")
# bienvenida: un botón y dos enlaces
R("<button class=\"pill x\" style=\"width:100%\">${LT('Jugar sin nombre','Play without a name')}</button><button class=\"lnk\" data-k>Ya juego en otro móvil o navegador</button>","<div class=\"lk3\"><button class=\"lnk\" data-k>${LX('Ya tengo cuenta','I have an account')}</button><button class=\"lnk x\">${LT('Jugar sin nombre','Play without a name')}</button></div>")
# ---------- 11. textos nuevos ----------
R("const LX=(a,b)=>cfg.lang==='es'?a:b,LZ=","function LX(a,b){return cfg.lang==='es'?a:b}\nconst LZ=")
R('var D={','var D={"Solicitudes": "Requests", "Colegas": "Friends", "Aprender": "Learn", "Más ajustes": "More settings", "Instalar en tu móvil": "Install on your phone", "Medidor": "Meter", "Cámara": "Camera", "Impacto": "Impact", "Guardar vídeo": "Save video", "Repetición": "Replay", "Posición de la bola": "Ball position", "Qué vas a jugar": "What to play", ')
open(f,'w',encoding='utf-8').write(s);print('ok',len(s),'reglas viejas quitadas:',quitadas)
