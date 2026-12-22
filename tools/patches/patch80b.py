exec(open('/home/claude/golf/en80.py').read())
css=open('/home/claude/golf/ui80.css').read();js=open('/home/claude/golf/ui80.js').read()
rep('const NAVIDAD_ACTIVA=false;',"const NAVIDAD_ACTIVA=false;addEventListener('beforeinstallprompt',e=>{e.preventDefault();window.BIP=e;dispatchEvent(new Event('bip'))});")
_=s.index('.fw{position:relative;isolation');_=s.index('</style>',_);s=s[:_]+css+s[_:]
_i=lambda p:f'<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#16324a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
rep('<span><b class="big">Jugar</b><small>Centro Nacional y Pedreña</small></span></button>\n  </nav>','<span><b class="big">Jugar</b><small>Centro Nacional y Pedreña</small></span></button>\n    <div id="m1x"><button id="bTut" class="pill">'+_i('<path d="M6 21V4l11 4-11 4"/><circle cx="16" cy="19" r="2"/>')+'<span>Tutorial</span></button><button id="bMan" class="pill">'+_i('<path d="M12 6c-2-2-5-2-8-2v14c3 0 6 0 8 2 2-2 5-2 8-2V4c-3 0-6 0-8 2zM12 6v14"/>')+'<span>Manual</span></button><button id="bIns" class="pill" hidden>'+_i('<path d="M12 3v11M7.500 10l4.500 4.500L16.500 10M5 20h14"/>')+'<span>Instalar</span></button></div>\n  </nav>')
rep('<div id="menu"><div id="devX" aria-hidden="true"></div>','<div id="menu"><div id="devX" aria-hidden="true"></div><div id="onl" hidden></div>')
_=s.index('<div id="aimP">');s=s[:_]+'<div id="tuC" class="pill" role="status"></div>\n<div id="man" role="dialog" aria-label="Manual"><article><div class="mh"><b id="maT"></b><button type="button" class="mx" id="maX" aria-label="Cerrar">✕</button></div><div id="maP"></div><div class="mf"><button type="button" id="maL" aria-label="Anterior">◀</button><span id="maN"></span><button type="button" id="maR" aria-label="Siguiente">▶</button></div></article></div>\n'+s[_:]
rep("const page=n=>{","const page=n=>{$('onl').classList.toggle('off',n!==1);")
rep("function newBall(){if(zone===","function newBall(){if(TU.on&&res&&!res.tu){res.tu=1;tuShot()}if(zone===")
rep("function menu(){endMatch();if(RND.imp)","var TU={i:0,n:0,g:0,on:0};\nfunction menu(){endMatch();if(RND.imp)")
rep("function menu(){endMatch();","function menu(){tuEnd();endMatch();")
rep("const fireH=()=>{let h='';","const embH=()=>{let h='';for(let i=0;i<18;i++)h+=`<i style=\"left:${(4+(i*53)%92)}%;--dx:${((i*37)%29)-14}px;animation-delay:${-((i*.41)%2.6).toFixed(2)}s;animation-duration:${(2.1+(i*.37)%1.3).toFixed(2)}s\"></i>`;return h};const fireH=()=>{let h='';")
rep("document.querySelectorAll('.fire').forEach(e=>e.innerHTML=fireH())","document.querySelectorAll('.fire').forEach(e=>e.innerHTML=embH())")
rep("window.lab={","window.lab={tuStart,tuGo,TU,TUS,MAN,manGo,",1)
_=s.index("window.lab={tuStart");s=s[:_]+js+s[_:]
# traducciones: las que ya existan se sustituyen
_a=s.index('var D={')+6;import json as _j
_D,_b=_j.JSONDecoder().raw_decode(s,_a);
for k,v in EN80.items():
    if k in _D and _D[k]!=v and k!='Equipo':continue
    _D[k]=v
s=s[:_a]+_j.dumps(_D,ensure_ascii=False)+s[_b:]
# errores de audio que no lo son: el móvil no deja sonar todavía
rep("if(AC.state!=='running')AC.resume();music()","if(AC.state!=='running')AC.resume().catch(()=>{});music()")
rep("document.hidden?AC.suspend():AC.resume()","(document.hidden?AC.suspend():AC.resume()).catch(()=>{})")

rep('var POST=[',r"var POST=[[/\bhasta (\d+)/g,'up to $1'],")
# tabla mundial: semana a semana e histórico
rep("""The Challenge Conditions</span></div>`,filt=""","""The Challenge Conditions</span></div>${wkUI(q)}`,wkUI=q=>{const w=CP.wk===undefined?0:CP.wk,f=(n)=>{const e=new Date(q.from+'T12:00:00');e.setDate(e.getDate()+n);return e.toLocaleDateString(cfg.lang==='es'?'es-ES':'en-US',{day:'numeric',month:'short'})};return`<div class="sg">${btn('data-wk="0"',w!==null,'Semanal')}${btn('data-wk="h"',w===null,'Histórico')}</div>`+(w===null||!q.from?'':`<div class="wkn"><button type="button" data-wk="${w-1}" aria-label="Semana anterior" ${q.first?'disabled':''}>◀</button><span><b class="big">${w===0?'Esta semana':w===-1?'La semana pasada':'Semana'}</b><small>${f(0)} – ${f(6)}</small></span><button type="button" data-wk="${w+1}" aria-label="Semana siguiente" ${w>=0?'disabled':''}>▶</button></div>`)},filt=""")
rep("const filtW=()=>`","const filtW=q=>`")
rep("{p_code:ME()||null,p_course:wm});put(filtW()+(bw.rows.length?rows(bw,null):`<p class=\"mt\">Todavía","{p_code:ME()||null,p_course:wm,...(c.wk===null?{}:{p_week:c.wk||0})});put(filtW(bw)+(bw.rows.length?rows(bw,null):c.wk!==null?`<p class=\"mt\">${c.wk?'Nadie terminó The Challenge esa semana.':'Nadie ha terminado The Challenge esta semana. Puedes ser el primero.'}</p>`:`<p class=\"mt\">Todavía")
rep("else if(has('m')&&CP.tab==='w')","else if(has('wk')){CP.wk=d.wk==='h'?null:+d.wk;cpDraw()}else if(has('m')&&CP.tab==='w')")
