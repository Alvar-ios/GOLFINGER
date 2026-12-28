"""131: no perder la cuenta. Se recuerda también en una cookie del servidor (api/yo.js), pasa sola del navegador de Instagram a Safari y al icono,
avisa en las ventanas privadas y deja mandarse la cuenta a otro móvil con un enlace.
Uso: python3 tools/patches/patch131.py index.html"""
import sys
f=sys.argv[1];s=open(f,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# si el móvil no tiene sitio, antes se perdía todo sin avisar: se tiran primero las repeticiones, que es lo que ocupa
R("const save=()=>{try{localStorage.setItem('golpeo',JSON.stringify(cfg))}catch(e){}};",
  "const save=()=>{const j=JSON.stringify(cfg);try{localStorage.setItem('golpeo',j)}catch(e){try{localStorage.removeItem('golfRecs');localStorage.setItem('golpeo',j)}catch(x){}}};")
# ---- la cuenta, recordada en dos sitios ----
R("let wP_=null;const ME=()=>cfg.me&&cfg.me.code,","""/* La cuenta vive en el navegador, y cada uno guarda la suya: Safari, el de Instagram y el icono no se ven entre ellos, y Safari borra lo guardado a los 7 días sin jugar.
   Por eso se recuerda también en una cookie que pone el servidor (api/yo.js), que no caduca a la semana y que el iPhone copia al crear el icono. #yo=CÓDIGO trae la cuenta de otro navegador */
const YOR=/[0-9A-F]{4}(?:-[0-9A-F]{4}){3}/,YO={on:!window.GAPP,
 pide(m,b){return fetch('/api/yo',{method:m,cache:'no-store',headers:b?{'Content-Type':'application/json'}:{},body:b?JSON.stringify(b):undefined})},
 pon(){if(!this.on||!cfg.me)return;cfg.yoc=Date.now();save();this.pide('POST',{c:cfg.me.code}).catch(()=>{})},
 quita(){if(this.on)this.pide('DELETE').catch(()=>{})},
 async entra(c){const o=await api('home',{p_code:c});cpH={};cfg.me={code:c,name:o.name,world:o.world};cfg.bien=1;save();this.pon();return o},
 url(){return location.pathname+location.search+'#yo='+cfg.me.code}};
/* YOL se cumple cuando ya se sabe si hay cuenta: la bienvenida y los enlaces esperan a esto */
const YOL=(async()=>{const h=/^#yo=(.+)$/.exec(location.hash||''),k=h&&(YOR.exec(decodeURIComponent(h[1]).toUpperCase())||[])[0];if(h)try{history.replaceState(null,'',location.pathname+location.search)}catch(e){}
 await 0;if(k&&k!==(cfg.me&&cfg.me.code)){const icono=navigator.standalone===true||matchMedia('(display-mode: standalone)').matches;
  if(icono&&!cfg.me){try{await YO.entra(k);return}catch(e){}}
  else if(!icono){try{const o=await api('home',{p_code:k});await new Promise(ok=>{const ve=()=>{if(S.ph!=='menu'||$('bx').classList.contains('on')){setTimeout(ve,600);return}
    box(`<h2 class="big">${LX('¿Eres ','Are you ')}${hx(o.name)}?</h2><p>${cfg.me?LX('Este navegador pasa a jugar con esa cuenta en vez de con ','This browser will switch to that account instead of ')+hx(cfg.me.name)+'.':LX('Sigues aquí con tu nombre, tus resultados y tus partidas.','Carry on here with your name, your scores and your matches.')}</p><button class="pill big go" style="width:100%">${LX('Sí, soy yo','Yes, that\\'s me')}</button><button class="pill x" style="width:100%">${LX('No, soy otra persona','No, I\\'m someone else')}</button>`,q=>{q.onclick=null;q.querySelector('.x').onclick=()=>{tock();unbox();ok()};q.querySelector('.go').onclick=async()=>{tock();busy(1);try{await YO.entra(k)}catch(e){}busy(0);unbox();meLoad();ok()}})};ve()})}catch(e){}if(cfg.me)return}}
 if(cfg.me){if(YO.on&&!(Date.now()-(cfg.yoc||0)<5*864e5))YO.pon();return}
 if(!YO.on)return;try{const r=await YO.pide('GET'),j=r.ok?await r.json():null;if(j&&YOR.test(j.c||'')&&!cfg.me)try{await YO.entra(j.c)}catch(e){if(e.gone)YO.quita()}}catch(e){}})();
const yoL=(t=3000)=>Promise.race([YOL,new Promise(r=>setTimeout(r,t))]);
/* ventana privada: al cerrarla se pierde la cuenta, y cada enlace que se abre parece un jugador nuevo */
const PRV=(async()=>{if(window.GAPP)return false;try{const u=navigator.userAgent;if(/Safari\\//.test(u)&&!/Chrome|CriOS|Android/.test(u)){if(!(navigator.storage&&navigator.storage.getDirectory))return false;try{await navigator.storage.getDirectory();return false}catch(e){return /unknown transient reason/i.test(String(e&&e.message||e))}}
 if(/Chrome\\//.test(u)&&!/; wv\\)/.test(u)&&navigator.storage&&navigator.storage.estimate&&performance.memory){const q=(await navigator.storage.estimate()).quota;return q<performance.memory.jsHeapSizeLimit*2}}catch(e){}return false})();
const prvUI=()=>PRV.then(v=>{if(v)document.querySelectorAll('.pvn').forEach(p=>p.hidden=false)});
let wP_=null;const ME=()=>cfg.me&&cfg.me.code,""")
R("if(!cfg.nom)cfg.nom=o.name;save();flush();busy(0);visP('alta');return 1","if(!cfg.nom)cfg.nom=o.name;save();YO.pon();flush();busy(0);visP('alta');return 1")
R("await api('forget',{p_code:ME()});cpH={};cfg.me=null;","await api('forget',{p_code:ME()});cpH={};cfg.me=null;YO.quita();")
R("""const nameForm=t=>`<p>${hx(t)}</p><input""","""const nameForm=t=>(setTimeout(prvUI,30),`<p>${hx(t)}</p><p class="pvn" hidden>${LX('Estás en una ventana privada: al cerrarla, el juego no se acordará de ti. Ábrelo en una ventana normal para no perder tu nombre.','You\\'re in a private window: once you close it, the game will forget you. Open it in a normal window to keep your name.')}</p><input""")
R("con mi nombre y mis resultados</span></label><p class=\"er\" role=\"alert\"></p>`;","con mi nombre y mis resultados</span></label><p class=\"er\" role=\"alert\"></p>`);")
# ---- entrar con la cuenta de siempre: código o enlace ----
R("""box(`<h2 class="big">Tu código</h2><p>Está en Competir, en la pestaña Yo, del móvil donde ya juegas.</p><input class="pill in" id="cdI" type="text" maxlength="24" placeholder="XXXX-XXXX-XXXX-XXXX\"""","""box(`<h2 class="big">${LX('Entra con tu cuenta','Use your account')}</h2><p>${LX('Donde ya juegas, abre tu perfil y baja hasta el final: puedes mandarte un enlace o copiar tu código. Pega aquí cualquiera de los dos.','Where you already play, open your profile and scroll to the bottom: you can send yourself a link or copy your code. Paste either one here.')}</p><input class="pill in" id="cdI" type="text" maxlength="90" placeholder="XXXX-XXXX-XXXX-XXXX\"""")
R("""const c=q.querySelector('#cdI').value.toUpperCase().trim();busy(1);try{const o=await api('home',{p_code:c});cpH={};cfg.me={code:c,name:o.name,world:o.world};save();unbox();then?then():cpDraw()}""","""const t=q.querySelector('#cdI').value.toUpperCase().trim(),c=(YOR.exec(t)||[t])[0];busy(1);try{await YO.entra(c);unbox();then?then():cpDraw()}""")
n=s.count('Ya tengo un código</button>');assert n==6,n
s=s.replace('Ya tengo un código</button>','Ya juego en otro móvil o navegador</button>')
R('"Ya tengo un código": "I already have a code"','"Ya juego en otro móvil o navegador": "I already play on another phone or browser"')
R("""<button type="button" class="pill sm" data-copy>Copiar código</button></div>""","""<div class="cta"><button type="button" class="pill sm" data-copy>Copiar código</button><button type="button" class="pill sm" data-pasa>${LX('Pasar a otro móvil','Move to another phone')}</button></div></div>""")
R(" else if(has('copy')){"," else if(has('pasa'))shareBox(LX('Tu cuenta en otro móvil','Your account on another phone'),LX('Mándatelo a ti y ábrelo donde quieras jugar. No se lo pases a nadie: quien lo abra juega como tú.','Send it to yourself and open it where you want to play. Don\\'t share it: whoever opens it plays as you.'),LX('Mi cuenta de Golfinger:','My Golfinger account:'),WEB+'#yo='+ME());\n else if(has('copy')){")
# ---- enlaces: primero se mira si ya hay cuenta ----
R("async function openLink(){const q=new URLSearchParams(location.search),","async function openLink(){const q=new URLSearchParams(location.search);if(!ME()&&(q.has('d')||q.has('g')||q.has('f')))await yoL();const ")
R("z.querySelector('.go').onclick=async()=>{tock();if(ME()||await join(z))play()}","""z.querySelector('.go').onclick=async()=>{tock();const ni=z.querySelector('#nmI'),nv=ni?ni.value.trim().toLowerCase():'';if(!ME()&&nv&&z.dataset.ya!==nv&&m.entries.some(e=>(e.name||'').toLowerCase()===nv)){z.dataset.ya=nv;z.querySelector('.er').textContent=LX('Ya hay alguien con ese nombre en esta partida. Si eres tú, entra con tu cuenta, abajo. Si no, vuelve a pulsar Jugar.','Someone with that name is already in this match. If it\\'s you, use your account below. If not, tap Play again.');return}if(ME()||await join(z))play()}""")
R("if(cfg.bien||ME()||CONQ)return;if(S.ph!=='menu'","if(cfg.bien||ME()||CONQ)return;if(!bienve.v){bienve.v=1;yoL().then(bienve);return}if(S.ph!=='menu'")
R("apply();fonts.then(layout);openLink();flush();meLoad();","apply();fonts.then(layout);openLink();flush();meLoad();YOL.then(()=>{if(ME()&&$('meH').textContent==='Entrar'){flush();meLoad()}});")
# ---- instalar: el icono y el navegador de fuera se abren ya con la cuenta ----
R("<p>${iOS?'Si ya tienes perfil, ten a mano tu código personal: te hará falta la primera vez.':'Se abre a pantalla completa, como una app.'}</p>","<p>${ME()?LX('Tu cuenta va incluida: se abrirá con tu nombre.','Your account comes with it: it will open with your name.'):'Se abre a pantalla completa, como una app.'}</p>")
R("q=>{q.querySelector('.go').onclick=unbox})}})();\n/* jugadores con","""q=>{q.querySelector('.go').onclick=unbox;
   /* mientras se ven los pasos, la dirección lleva la cuenta: es la que abre Safari desde Instagram y la que se queda el icono. Al cerrar, se quita */
   if(ME()&&(APP||iOS)){try{history.replaceState(null,'',YO.url())}catch(e){return}const ml=iOS&&!APP&&document.querySelector('link[rel=manifest]');if(ml)ml.remove();
    const v=setInterval(()=>{if($('bx').classList.contains('on')&&$('bxI').querySelector('.ins'))return;clearInterval(v);try{history.replaceState(null,'',location.pathname+location.search)}catch(e){}if(ml)document.head.append(ml)},400)}})}})();
/* jugadores con""")
# ---- estilo ----
R("\n.er{color:#c22d14;","\n.pvn{background:#ffe3a3;border:2.5px solid #16324a;border-radius:14px;padding:9px 12px;font-size:14.5px;line-height:1.3;text-align:left;margin:0}.pvn[hidden]{display:none}\n.er{color:#c22d14;")
open(f,'w',encoding='utf-8').write(s);print('ok',len(s))
