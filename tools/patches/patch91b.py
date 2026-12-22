css=open('/home/claude/golf/ui91.css').read()
# --- home: Práctica y Competir pasan a Jugar ---
_g=lambda a,b,frm=0:(s.index(a,frm),s.index(b,s.index(a,frm))+len(b))
i,j=_g('<div id="m1r"><button id="bPra"','</div>');s=s[:i].rstrip()+'\n    '+s[j:].lstrip()
_i=lambda p:f'<svg width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="#16324a" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
rep('<div id="m1x"><button id="bTut"','<div id="m1x"><button id="bEq" class="pill">'+_i('<path d="M7 21L15 5"/><path d="M15 5c3-3 6-2 5 1s-5 3-7 2z"/><circle cx="17.500" cy="19" r="2.200"/>')+'<span>Equipo</span></button><button id="bTut"')
rep('<div class="bb"><button id="bBack4"','<div id="m1r"><button id="bPra" class="pill one"><b class="big">Práctica</b></button><button id="bCo" class="pill one"><b class="big">Competir</b></button></div>\n    <div class="bb"><button id="bBack4"')
rep("$('bBack').onclick=()=>{tock();page(1)}","$('bBack').onclick=()=>{tock();page(4)}")
rep('<small>Centro Nacional y Pedreña</small></span></button>\n    <div id="m1x">','<small>Campos, práctica y competir</small></span></button>\n    <div id="m1x">')
# --- tarjeta ---
i=s.index('<button id="bXr" class="pill">');j=s.index('</button>',i)
G='<span class="gui" aria-hidden="true">'+''.join(f'<i style="--c:{c}"></i>' for c in ['#ff5a5a','#ffd23f','#5fe08a','#6cc4ff']*2+['#ff5a5a'])+'</span>'
s=s[:i]+'<button id="bXr" class="pill"><span class="im"></span><span class="sn"></span>'+G+'<span class="tx"><b class="big">Reto Navideño</b><em id="xrD">Hasta el 31 de diciembre</em></span>'+s[j:]
# --- cuadro ---
i=s.index("function retoOpen(){");j=s.index("$('xrc').hidden=!retoOn();",i)
s=s[:i]+r"""const retoDias=()=>{const n=Math.ceil((RETO.fin-Date.now())/864e5);return n<=1?'¡Último día!':'Quedan '+n+' días'};
function retoOpen(){tock();const me=(cfg.me&&cfg.me.name||'').trim()[0]||'',ini=(me||'?').toUpperCase(),bola=(k,f,c)=>`<svg viewBox="0 0 84 46" aria-hidden="true"><path d="M2 41h80" stroke="${c}" stroke-width="7" stroke-linecap="round"/><g class="${k}"><circle cx="10" cy="33" r="5" fill="#fff" stroke="#0f1c4d" stroke-width="2"/></g></svg>`;
 box(`<div id="xrX"><div class="hd"><button type="button" class="cl" data-c aria-label="Cerrar">✕</button><h2 class="big">Reto Navideño</h2></div><div class="bd1"><div class="pz"><span class="ry"></span><span class="av1">${hx(ini)}</span><h3>¡Gánate el gorro!</h3><p>Para los 10 mejores del mundo</p><div class="tn">${[1,2,3,4,5,6,7,8,9,10].map(i=>`<i>${i}</i>`).join('')}</div></div><div class="cd3"><div>${bola('b1','','#8fd0ff')}<b>×3</b><small>bota en calle helada</small></div><div>${bola('b2','','#e9f8ff')}<b>×9</b><small>bota en lago helado</small></div><div><svg viewBox="0 0 84 46" aria-hidden="true"><path d="M8 40h68" stroke="#8fd0ff" stroke-width="7" stroke-linecap="round"/><path d="M42 37V6" stroke="#fff" stroke-width="3.500" stroke-linecap="round"/><path d="M42 6l22 7-22 8z" fill="#ff5a3c" stroke="#0f1c4d" stroke-width="2" stroke-linejoin="round"/></svg><b>18</b><small>hoyos congelados</small></div></div><p class="nt">Amarillas y swing Normal. Mismo viento y banderas para todos.</p><button type="button" class="pill big go">Jugar</button><button type="button" class="lk2" data-l>Ver la clasificación</button></div></div>`,q=>{const L=q.querySelector.bind(q);q.scrollTop=0;L('.go').onclick=()=>{tock();if(wiping)return;unbox();if(!ME()){askName('Para salir en la clasificación del Reto Navideño, ponte un nombre.',retoGo);return}retoGo()};L('[data-l]').onclick=()=>{tock();unbox();CP.xm=1;cpOpen('w')};L('[data-c]').onclick=()=>{tock();unbox()}})}
$('xrD').textContent=retoDias();
"""+s[j:]
s=s.replace(".av.gz::after,.hti{content:\"\";background:url(",":root{--gor:url(",1)
i=s.index(":root{--gor:url(");j=s.index(") center/contain no-repeat}",i)
s=s[:j]+")}.av.gz::after,.hti{content:\"\";background:var(--gor) center/contain no-repeat}"+s[j+len(") center/contain no-repeat}"):]
_=s.index("#cpP.xmc .bd .hi{");_=s.index('</style>',_);s=s[:_]+css+s[_:]
EN={"Campos, práctica y competir":"Courses, practice and compete","¡Gánate el gorro!":"Win the hat!","Para los 10 mejores del mundo":"For the 10 best in the world","bota en calle helada":"bounce on frozen fairway","bota en lago helado":"bounce on frozen lake","hoyos congelados":"frozen holes","Amarillas y swing Normal. Mismo viento y banderas para todos.":"Yellow tees and Normal swing. Same wind and pins for everyone.","¡Último día!":"Last day!","Hasta el 31 de diciembre":"Until December 31"}
_a=s.index('var D={')+6;_D,_b=json.JSONDecoder().raw_decode(s,_a);_D.update(EN);s=s[:_a]+json.dumps(_D,ensure_ascii=False)+s[_b:]
rep('var POST=[',r"var POST=[[/\bQuedan (\d+) (?:días|days)/g,'$1 days left'],")
