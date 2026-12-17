# v1.7: Real Golf de Pedreña, hoyos 1 a 9 (claves 101 a 109)
import json,re
s=open('v19b.html',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
H=json.load(open('hoyosP.json'));q=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
i=s.index('<script type="application/json" id="campoA">');s=s[:i]+''.join(f'<script type="application/json" id="campo{t}">'+open(f'campo{t}.json').read()+'</script>\n' for t in 'PQ')+s[i:]
r("const HOLES={\n","const HOLES={\n"+''.join(f" {n}:"+q(h)+",\n" for n,h in H.items()))
# ---------- terreno
r("eD=d.id==='D'||d.id==='E',","eD='DEPQ'.includes(d.id),eP=d.id==='P'||d.id==='Q',W0={D:1,E:2,P:101,Q:108}[d.id],")
r("c:eD?HOLES[d.id==='D'?1:2].gc:","c:eD?HOLES[W0].gc:")
r("let woven=eD?(d.id==='D'?1:2):0;","let woven=eD?W0:0;")
r("n<(d.id==='D'?330:190)&&i<9000","n<(d.id==='D'||eP?330:190)&&i<9000")
PH={t:json.load(open(f'ref/pd/meta{t}.json'))['HS'] for t in 'PQ'}
walls=['#f4efe2','#f3e3c3','#e9dcc8'];hl=lambda L:'['+','.join('[%s,%s,%s,%s,%s,%s,"%s","#c96f4a"]'%(x,f,w,l,h,a,walls[k%3]) for k,(x,f,w,l,h,a) in enumerate(L))+']'
r("if(eD){const L=d.id==='D'?","if(eD){const L=eP?(d.id==='P'?"+hl(PH['P'])+":"+hl(PH['Q'])+"):d.id==='D'?")
r("  for(const[a,w,h,c]of [[0,34,235,'#b9d7e6']","  if(!eP)for(const[a,w,h,c]of [[0,34,235,'#b9d7e6']")
r("for(const k of ['D','E','C','B','A'])","for(const k of ['D','E','C','B','A','P','Q'])")
# ---------- campo y numeración: Pedreña usa 101 a 109 y se enseña 1 a 9
r(",c:{hs:HL,k:'rC',n:'18 hoyos',l:'los 18 hoyos'}},",",c:{hs:HL,k:'rC',n:'18 hoyos',l:'los 18 hoyos'},p:{hs:[101,102,103,104,105,106,107,108,109],k:'rP',n:'Pedreña 1 a 9',l:'los primeros nueve de Pedreña'}},hn=n=>n>100?n-100:n,donde=c=>c==='p'?CO.p.l:CO[c||'b'].l+' del Centro Nacional',")
r("function teeUI(){$('iN').textContent=HN;","function teeUI(){$('iN').textContent=hn(HN);")
r("else $('iX').textContent=HO.txt;","else $('iX').textContent=(HO.name?HO.name+'. ':'')+HO.txt;")
r("let t=`Hoyo ${HN}, ${n}","let t=`Hoyo ${hn(HN)}, ${n}")
r("$('eR').innerHTML=(HN<10?CO.a:CO.b).hs.map(h=>`<div${h===HN?' class=\"now\"':''}><small>${h}</small>","$('eR').innerHTML=(HN>100?CO.p:HN<10?CO.a:CO.b).hs.map(h=>`<div${h===HN?' class=\"now\"':''}><small>${hn(h)}</small>")
r("if(!last)t=`Hoyo ${HN} en ${n}.","if(!last)t=`Hoyo ${hn(HN)} en ${n}.")
r("'Al '+(HN+1)","'Al '+hn(HN+1)")
# tarjeta y textos para compartir
r("pillT({a:'Primeros nueve',b:'Segundos nueve',c:'Los 18 hoyos'}[R.c||'b']+' del Centro Nacional, desde '+R.tee,","pillT((R.c==='p'?'Pedreña, hoyos 1 a 9':{a:'Primeros nueve',b:'Segundos nueve',c:'Los 18 hoyos'}[R.c||'b']+' del Centro Nacional')+', desde '+R.tee,")
r("txt(String(rh[i]),X,","txt(String(hn(rh[i])),X,")
r("en ${CO[R.c||'b'].l} del Centro Nacional, en Golfinger.","en ${donde(R.c)}, en Golfinger.")
r("`Te reto en Golfinger: hoyo ${m.hole} en","`Te reto en Golfinger: hoyo ${hn(m.hole)}${m.hole>100?' de Pedreña':''} en")
r("golpes en ${CO[m.course||RND.c].l} del Centro Nacional. ¿Me ganas?`","golpes en ${donde(m.course||RND.c)}. ¿Me ganas?`")
r("<p>${mName(m)} del Centro Nacional, barras","<p>${mName(m)}${(m.course==='p'||m.hole>100)?'':' del Centro Nacional'}, barras")
r("mName=m=>m.hole?'Hoyo '+m.hole:CO[m.course||'b'].n;","mName=m=>m.hole?'Hoyo '+hn(m.hole)+(m.hole>100?' de Pedreña':''):CO[m.course||'b'].n;")
# Competir: Pedreña en tablas y partidas
r("chipsH=o=>`<div class=\"hl\">${HL.map(h=>btn(`data-h=\"${h}\"`,o===h,h)).join('')}</div>`;","chipsH=o=>`<div class=\"hl\">${(o>100?CO.p.hs:HL).map(h=>btn(`data-h=\"${h}\"`,o===h,hn(h))).join('')}</div>${btn(`data-h=\"${o>100?1:101}\"`,0,o>100?'Ver hoyos del Centro Nacional':'Ver hoyos de Pedreña','lnk')}`;")
r("[['a','1 a 9'],['b','10 a 18'],['c','Los 18'],['h','Un hoyo']].map(([k,t])=>btn(`data-m=\"${k}\"`,CP.m===k,t))","[['a','1 a 9'],['b','10 a 18'],['c','Los 18'],['p','Pedreña'],['h','Un hoyo']].map(([k,t])=>btn(`data-m=\"${k}\"`,CP.m===k,t))")
r("Juega el hoyo '+h:","Juega el hoyo '+hn(h)+(h>100?' de Pedreña':''):")
r("${row('Recorrido',sg('c',[['a','1 a 9'],['b','10 a 18'],['c','Los 18'],['h','Un hoyo']],o.c))}","${row('Recorrido',sg('c',[['a','1 a 9'],['b','10 a 18'],['c','Los 18'],['p','Pedreña'],['h','Un hoyo']],o.c))}")
r("p_course:o.c==='h'?'b':o.c,","p_course:o.c==='h'?(o.hole>100?'p':'b'):o.c,")
r("p_course:hole?'b':c.m});","p_course:hole?(hole>100?'p':'b'):c.m});")
# ---------- menú Jugar: elegir campo
r('<nav class="nav" id="m3" hidden>\n    <div id="vs">','<nav class="nav" id="m3" hidden>\n    <div class="seg" id="cv" aria-label="Campo"><button type="button" value="n">Centro Nacional</button><button type="button" value="p">Pedreña</button></div>\n    <div id="vs">')
r('<button class="pill" data-h="c"><b class="big">Los 18</b><small id="vc"></small></button></div>','<button class="pill" data-h="c"><b class="big">Los 18</b><small id="vc"></small></button><button class="pill" data-h="p"><b class="big">Hoyos 1 a 9</b><small id="vp"></small></button></div>')
r('<small id="h18"></small></button></div>','<small id="h18"></small></button>'+''.join(f'<button class="pill" data-h="{100+k}"><b class="big">{k}</b><small id="h{100+k}"></small></button>' for k in range(1,10))+'</div>')
r("#hs[data-v=a]>:nth-child(n+10),#hs[data-v=b]>:nth-child(-n+9){display:none!important}","#hs[data-v=a]>:nth-child(n+10),#hs[data-v=b]>:nth-child(-n+9),#hs[data-v=b]>:nth-child(n+19),#hs[data-v=p]>:nth-child(-n+18){display:none!important}#m3:not([data-c=p]) #vs>[data-h=p],#m3[data-c=p] #vs>:not([data-h=p]),#m3[data-c=p] #hv{display:none!important}#m3[data-c=p] #vs{grid-template-columns:1fr}#cv{box-shadow:0 4px 0 var(--ink)}.nav #cv button{display:block;background:#fffdf6;min-height:40px;padding:0 4px;text-align:center;transform:none;box-shadow:none;font-size:15px}.nav #cv [aria-pressed=true]{background:var(--sun)}")
r("for(const h of HL){const b=cfg['b'+h+(cfg.tee||'amarillas')];$('h'+h).textContent=b?'Mejor: '+b:'Par '+HOLES[h].par}for(const c of 'abc'){","for(const h of [...HL,...CO.p.hs]){const b=cfg['b'+h+(cfg.tee||'amarillas')];$('h'+h).textContent=b?'Mejor: '+b:'Par '+HOLES[h].par}for(const c of 'abcp'){")
r("const q=cfg.half==='b'?'b':'a';$('hs').dataset.v=q;","const cp_=cfg.campo==='p';$('m3').dataset.c=cp_?'p':'n';document.querySelectorAll('#cv button').forEach(e=>e.setAttribute('aria-pressed',(e.value==='p')===cp_));const q=cp_?'p':cfg.half==='b'?'b':'a';$('hs').dataset.v=q;")
r("document.querySelectorAll('#hv button').forEach(q=>q.onclick=()=>{tock();cfg.half=q.value;save();bests()});","document.querySelectorAll('#hv button').forEach(q=>q.onclick=()=>{tock();cfg.half=q.value;save();bests()});document.querySelectorAll('#cv button').forEach(q=>q.onclick=()=>{tock();cfg.campo=q.value;save();bests()});")
s=s.replace("Los 18 hoyos del Centro Nacional</small>","Centro Nacional y Pedreña</small>")
s=s.replace("Se juegan los 18 hoyos del Centro Nacional de Golf de Madrid, sueltos o seguidos con tarjeta","Se juegan los 18 hoyos del Centro Nacional de Golf de Madrid y los nueve primeros del Real Golf de Pedreña, sueltos o seguidos con tarjeta")
r(".nav #hv button{min-height:34px}.nav #hs button{min-height:46px}.nav #hs b{font-size:23px}}",".nav #hv button{min-height:34px}.nav #hs button{min-height:46px}.nav #hs b{font-size:23px}.nav #cv button{min-height:32px;font-size:14px}#m3{gap:6px}#hs{gap:6px}#m3 .seg button{min-height:30px!important;height:32px;padding:0 4px}#m3 #hs button{min-height:0!important;height:44px;padding:2px}.nav #m3 #hs b{font-size:21px}#m3 #vs button{min-height:0!important;height:50px}.nav #bBack3{min-height:34px;height:36px}}")
r("#cmp .sg button,#bx .sg button{border:0;background:#fff;min-height:38px;font-size:15px;padding:0 6px}","#cmp .sg button,#bx .sg button{border:0;background:#fff;min-height:38px;font-size:15px;padding:0 6px}#cmp .sg:has(>[data-m=p]) button,#bx .sg:has(>[data-x=p]) button{font-size:13px;padding:0 2px}")
r("else for(const[X,F,q]of d.tr)tr.push([X,F,clamp(q/2.3,.5,1.7)]);","else for(const[X,F,q]of d.tr)tr.push([X,F,eP?clamp(q/2.5,.6,3.6):clamp(q/2.3,.5,1.7)]);")
r("cs=(eB?['#4f8a45',","cs=(eP?['#2f5a33','#36633a','#2b5230','#3d6b3e','#284d2e']:eB?['#4f8a45',")
r("b.setColorAt(i*2+1,c.clone().lerp(new T.Color('#cfe37a'),.28))});a.frustumCulled=b.frustumCulled=false;root.add(a,b)}","b.setColorAt(i*2+1,c.clone().lerp(new T.Color('#cfe37a'),eP?.14:.28))});a.frustumCulled=b.frustumCulled=false;root.add(a,b)}")
open('index.html','w',encoding='utf8').write(s);print('ok',len(s))
