"""124 · Reiniciar la vuelta, para todos (pedido por Álvaro, 28 dic). Vale en cualquier vuelta de uno solo, también The Challenge y el Reto Navideño:
siempre se empieza desde el primer hoyo, con viento y banderas nuevos (en el Reto son los de siempre). En partidas con más gente, no.
Está en la pausa, en la ficha de fin de hoyo y en la ✕ de «Sigue tu vuelta»."""
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("cc:1,rei:0,mull:1}","cc:1,rei:1,mull:1}")
r(",['rei','Reiniciar la vuelta','En el menú de pausa, en las vueltas a tu bola: empieza otra desde el primer hoyo.']]","]")
r("/* vuelta a tu bola: ni partida, ni reto, ni The Challenge, ni evento. Solo en ella se puede reiniciar o pedir mulligan */\nconst libre=()=>!!RND.all&&!MT&&!RND.xr&&!RND.imp&&!RND.ev;",
"/* vueltas de uno solo (a tu bola, The Challenge y Reto Navideño): se pueden reiniciar, siempre desde el primer hoyo. Partidas y evento, no */\nconst reiOk=()=>pru('rei')&&!!RND.all&&!MT&&!RND.ev&&zone==='hole';")
r("RND.sc=[];RND.st=[];RND.pre=0;save();$('set').classList.remove('on');$('mulB').hidden=true;go(RH()[0])}",
"RND.sc=[];RND.st=[];RND.recs={};RND.pre=0;if(RND.xr){RND.rid=uid();RND.pre=1}if(b&&!idle())S.ph='addr';b=null;save();$('set').classList.remove('on');$('mulB').hidden=true;go(RH()[0])}\nfunction reiBox(){box(`<h2 class=\"big\">${LX('¿Reiniciar la vuelta?','Restart the round?')}</h2><p>${LX('Se borra lo que llevas y empiezas en el primer hoyo.','Your current round is deleted and you start on the first hole.')}</p><div class=\"cta\"><button class=\"pill x\">${LX('Volver','Back')}</button><button class=\"pill big go\">${LX('Reiniciar','Restart')}</button></div>`,q=>{q.querySelector('.x').onclick=()=>{tock();unbox()};q.querySelector('.go').onclick=()=>{tock();unbox();reinicia()}})}")
i=s.index("$('reiB').onclick=()=>{tock();$('set').classList.remove('on');box(");j=s.index("$('mulB').onclick=()=>{tock();mulligan()};",i)
s=s[:i]+"$('reiB').onclick=()=>{tock();$('set').classList.remove('on');reiBox()};$('eRe').onclick=()=>{tock();reiBox()};"+s[j:]
r("r.hidden=m||!(pru('rei')&&libre()&&zone==='hole'&&S.ph!=='end');r.textContent=LX('Reiniciar vuelta','Restart round')}","r.hidden=m||!reiOk();r.innerHTML=REI+'<span>'+LX('Reiniciar vuelta','Restart round')+'</span>'}")
r("const openSet=()=>{audio();","const REI='<svg width=\"20\" height=\"20\" viewBox=\"0 0 20 20\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"3.2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M4 10.500A6.200 6.200 0 1 0 6.200 5.300\"/><path d=\"M6.800 1.500 6 5.600l4 .8\"/></svg>',openSet=()=>{audio();")
# pausa: el botón ocupa su propia fila
r("#pz button{height:50px}","#pz button{height:50px}#reiB{grid-column:1/-1;display:flex;align-items:center;justify-content:center;gap:9px}#reiB[hidden]{display:none}#eRe{display:block;margin:12px auto -4px;min-height:36px}#eRe[hidden]{display:none}")
# fin de hoyo
r('<button id="eA" class="pill big go">Otra vez</button></div></div></div>','<button id="eA" class="pill big go">Otra vez</button></div><button id="eRe" type="button" class="lnk" hidden></button></div></div>')
r("curSave(last);save();trHoyo(n,last);","curSave(last);save();$('eRe').hidden=last||!reiOk();$('eRe').textContent=LX('Reiniciar vuelta','Restart round');trHoyo(n,last);")
# la ✕ de «Sigue tu vuelta»: reiniciarla o dejarla, también con un hoyo a medias
i=s.index("$('bCurX').onclick=()=>{");j=s.index("$('bBack3').onclick",i)
s=s[:i]+"""$('bCurX').onclick=()=>{tock();if(!curOk(cfg.cur))return;box(`<h2 class="big">${LX('Tu vuelta a medias','Your round in progress')}</h2><p>${LX('Puedes empezarla otra vez desde el primer hoyo o dejarla. En los dos casos se borra lo que llevas.','You can start it again from the first hole or drop it. Either way, what you have so far is deleted.')}</p><div class="cta"><button class="pill dj">${LX('Dejarla','Drop it')}</button><button class="pill big go">${LX('Reiniciar','Restart')}</button></div><button class="lnk x">${LX('Volver','Back')}</button>`,q=>{q.querySelector('.x').onclick=()=>{tock();unbox()};q.querySelector('.go').onclick=()=>{tock();if(wiping)return;unbox();ponCur(cfg.cur);reinicia()};q.querySelector('.dj').onclick=()=>{tock();const c=cfg.cur;if(c){delete (cfg.pend||{})[curK(c)];cfg.mids=(cfg.mids||[]).filter(m=>!m.k.startsWith(c.rid+':'))}cfg.cur=null;curUI();save();unbox()}})};"""+s[j:]
open(p,'w',encoding='utf-8').write(s);print('ok')
