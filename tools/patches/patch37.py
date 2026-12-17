# v2.0: Pedreña 10 a 18 (110 a 118), recorridos de Pedreña 1 a 9, 10 a 18 y 18 hoyos
import json
s=open('v19q.html',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
H=json.load(open('hoyosP.json'));q=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
i=s.index('<script type="application/json" id="campoA">');s=s[:i]+'<script type="application/json" id="campoR">'+open('campoR.json').read()+'</script>\n'+s[i:]
r("const HOLES={\n","const HOLES={\n"+''.join(f" {n}:"+q(h)+",\n" for n,h in H.items() if int(n)>=110))
r("eD='DEPQ'.includes(d.id),eP=d.id==='P'||d.id==='Q',W0={D:1,E:2,P:101,Q:108}[d.id],","eD='DEPQR'.includes(d.id),eP='PQR'.includes(d.id),W0={D:1,E:2,P:101,Q:108,R:110}[d.id],")
r("for(const k of ['D','E','C','B','A','P','Q'])","for(const k of ['D','E','C','B','A','P','Q','R'])")
# recorridos
r("p:{hs:[101,102,103,104,105,106,107,108,109],k:'rP',n:'Pedreña 1 a 9',l:'los primeros nueve de Pedreña'}},","p:{hs:[101,102,103,104,105,106,107,108,109],k:'rP',n:'Pedreña 1 a 9',l:'los primeros nueve de Pedreña'},q:{hs:[110,111,112,113,114,115,116,117,118],k:'rQ',n:'Pedreña 10 a 18',l:'los segundos nueve de Pedreña'},r:{hs:[101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118],k:'rR',n:'Pedreña 18 hoyos',l:'los 18 hoyos de Pedreña'}},PED=c=>'pqr'.includes(c),CMAP=(cm,c)=>cm==='p'&&'abc'.includes(c)?{a:'p',b:'q',c:'r'}[c]:c,")
r("donde=c=>c==='p'?CO.p.l:CO[c||'b'].l+' del Centro Nacional',","donde=c=>PED(c)?CO[c].l:CO[c||'b'].l+' del Centro Nacional',")
r("$('eR').innerHTML=(HN>100?CO.p:HN<10?CO.a:CO.b).hs","$('eR').innerHTML=(HN>109?CO.q:HN>100?CO.p:HN<10?CO.a:CO.b).hs")
r("pillT((R.c==='p'?'Pedreña, hoyos 1 a 9':","pillT((PED(R.c)?{p:'Pedreña, hoyos 1 a 9',q:'Pedreña, hoyos 10 a 18',r:'Pedreña, los 18 hoyos'}[R.c]:")
r("<p>${mName(m)}${(m.course==='p'||m.hole>100)?'':' del Centro Nacional'}, barras","<p>${mName(m)}${(PED(m.course||'')||m.hole>100)?'':' del Centro Nacional'}, barras")
# menú Jugar
r('<button class="pill" data-h="p"><b class="big">Hoyos 1 a 9</b><small id="vp"></small></button></div>','<button class="pill" data-h="p"><b class="big">1 a 9</b><small id="vp"></small></button><button class="pill" data-h="q"><b class="big">10 a 18</b><small id="vq"></small></button><button class="pill" data-h="r"><b class="big">Los 18</b><small id="vr"></small></button></div>')
r('<small id="h109"></small></button>','<small id="h109"></small></button>'+''.join(f'<button class="pill" data-h="{100+k}"><b class="big">{k}</b><small id="h{100+k}"></small></button>' for k in range(10,19)))
r("#hs[data-v=p]>:nth-child(-n+18){display:none!important}#m3:not([data-c=p]) #vs>[data-h=p],#m3[data-c=p] #vs>:not([data-h=p]),#m3[data-c=p] #hv{display:none!important}#m3[data-c=p] #vs{grid-template-columns:1fr}",
  "#hs[data-v=p]>:nth-child(-n+18),#hs[data-v=p]>:nth-child(n+28),#hs[data-v=q]>:nth-child(-n+27){display:none!important}#m3:not([data-c=p]) #vs>:is([data-h=p],[data-h=q],[data-h=r]),#m3[data-c=p] #vs>:is([data-h=a],[data-h=b],[data-h=c]){display:none!important}")
r("for(const h of [...HL,...CO.p.hs]){","for(const h of CO.c.hs.concat(CO.r.hs)){")
r("for(const c of 'abcp'){","for(const c of 'abcpqr'){")
r("const q=cp_?'p':cfg.half==='b'?'b':'a';$('hs').dataset.v=q;document.querySelectorAll('#hv button').forEach(e=>e.setAttribute('aria-pressed',e.value===q))};",
  "const hb=cfg.half==='b';$('hs').dataset.v=cp_?(hb?'q':'p'):hb?'b':'a';document.querySelectorAll('#hv button').forEach(e=>e.setAttribute('aria-pressed',(e.value==='b')===hb))};")
# Competir: campo + recorrido
r("chipsH=o=>`<div class=\"hl\">${(o>100?CO.p.hs:HL).map(h=>btn(`data-h=\"${h}\"`,o===h,hn(h))).join('')}</div>${btn(`data-h=\"${o>100?1:101}\"`,0,o>100?'Ver hoyos del Centro Nacional':'Ver hoyos de Pedreña','lnk')}`;",
  "chipsH=o=>`<div class=\"hl\">${(o>100?CO.r.hs:HL).map(h=>btn(`data-h=\"${h}\"`,o===h,hn(h))).join('')}</div>`,campoSg=(cm,a)=>`<div class=\"sg\">${[['n','Centro Nacional'],['p','Pedreña']].map(([k,t])=>btn(`${a}=\"${k}\"`,(cm==='p'?'p':'n')===k,t)).join('')}</div>`;")
r("filt=()=>`<div class=\"sg\">${[['a','1 a 9'],['b','10 a 18'],['c','Los 18'],['p','Pedreña'],['h','Un hoyo']].map(([k,t])=>btn(`data-m=\"${k}\"`,CP.m===k,t)).join('')}</div>",
  "filt=()=>{if(PED(CP.m||'')){CP.cm='p';CP.m={p:'a',q:'b',r:'c'}[CP.m]}return campoSg(CP.cm,'data-cm')+`<div class=\"sg\">${[['a','1 a 9'],['b','10 a 18'],['c','Los 18'],['h','Un hoyo']].map(([k,t])=>btn(`data-m=\"${k}\"`,CP.m===k,t)).join('')}</div>")
r("${CP.m==='h'?chipsH(CP.hole):''}<div class=\"fl\"><div class=\"sg\">${btn('data-y=\"0\"',!CP.days,'Siempre')}${btn('data-y=\"7\"',CP.days===7,'7 días')}</div><div class=\"dots\">","${CP.m==='h'?chipsH(CP.hole):''}<div class=\"fl\"><div class=\"sg\">${btn('data-y=\"0\"',!CP.days,'Siempre')}${btn('data-y=\"7\"',CP.days===7,'7 días')}</div><div class=\"dots\">")
# cerrar la función filt (pasa de expresión a bloque)
i=s.index("filt=()=>{if(PED(CP.m||'')){");j=s.index("</div></div>`;",i);s=s[:j]+"</div></div>`};"+s[j+len("</div></div>`;"):]
r("else if(has('m')){CP.m=d.m;cpDraw()}","else if(has('cm')){CP.cm=d.cm;if(CP.m==='h')CP.hole=d.cm==='p'?101:1;cpDraw()}else if(has('m')){CP.m=d.m;if(d.m==='h'&&(CP.cm==='p')!==(CP.hole>100))CP.hole=CP.cm==='p'?101:1;cpDraw()}")
r("p_course:hole?(hole>100?'p':'b'):c.m});","p_course:hole?(hole>100?'p':'b'):CMAP(c.cm,c.m)});")
r("'Juega '+CO[CP.m].l+' seguidos'","'Juega '+donde(CMAP(CP.cm,CP.m))+' seguidos'")
# mundial: Centro Nacional 18 y Pedreña 18
r("const filtW=()=>`<div class=\"sg\">${[['c','Centro Nacional, 18 hoyos'],['p','Pedreña, 1 a 9']].map(([k,t])=>btn(`data-m=\"${k}\"`,(CP.m==='p'?'p':'c')===k,t)).join('')}</div>",
  "const filtW=()=>`<div class=\"sg\">${[['c','Centro Nacional, 18 hoyos'],['r','Pedreña, 18 hoyos']].map(([k,t])=>btn(`data-m=\"${k}\"`,(CP.wm==='r'?'r':'c')===k,t)).join('')}</div>")
r("if(c.tab==='w'){const wm=c.m==='p'?'p':'c';c.m=wm;const ","if(c.tab==='w'){const wm=c.wm==='r'?'r':'c';const ")
r("else if(has('cm')){","else if(has('m')&&CP.tab==='w'){CP.wm=d.m;cpDraw()}else if(has('cm')){")
r("put(filtW()+rows(bw,null).replace('desde '+(c.tee||cfg.tee),'desde negras'));","put(filtW()+(bw.rows.length?rows(bw,null):`<p class=\"mt\">Todavía no hay nadie en esta tabla. Juega ${wm==='r'?'los 18 hoyos de Pedreña':'los 18 hoyos del Centro Nacional'} seguidos desde negras y la estrenas.</p>`));")
# nueva partida
r("${row('Recorrido',sg('c',[['a','1 a 9'],['b','10 a 18'],['c','Los 18'],['p','Pedreña'],['h','Un hoyo']],o.c))}","${row('Campo',sg('cm',[['n','Centro Nacional'],['p','Pedreña']],o.cm==='p'?'p':'n'))}${row('Recorrido',sg('c',[['a','1 a 9'],['b','10 a 18'],['c','Los 18'],['h','Un hoyo']],o.c))}")
r("const o=Object.assign({c:'a',hole:1,fmt:'stroke',pairs:false,wind:2,swing:'mid',hcp:false},cfg.nm,{tee:cfg.tee}),","const o=Object.assign({c:'a',cm:'n',hole:1,fmt:'stroke',pairs:false,wind:2,swing:'mid',hcp:false},cfg.nm,{tee:cfg.tee});if(PED(o.c)){o.cm='p';o.c={p:'a',q:'b',r:'c'}[o.c]}if((o.cm==='p')!==(o.hole>100))o.hole=o.cm==='p'?101:1;const ")
r("else if(d.o){o[d.o]=d.o==='pairs'||d.o==='hcp'?d.x==='true':d.o==='wind'?+d.x:d.x;dr()}","else if(d.o){o[d.o]=d.o==='pairs'||d.o==='hcp'?d.x==='true':d.o==='wind'?+d.x:d.x;if(d.o==='cm')o.hole=o.cm==='p'?101:1;dr()}")
r("p_course:o.c==='h'?(o.hole>100?'p':'b'):o.c,","p_course:o.c==='h'?(o.hole>100?'p':'b'):CMAP(o.cm,o.c),")
r("#cmp .sg:has(>[data-m=p]) button,#bx .sg:has(>[data-x=p]) button{font-size:13px;padding:0 2px}","#cmp .sg:has(>[data-m=h]) button,#bx .sg:has(>[data-x=h]) button{font-size:14px;padding:0 3px}")
s=s.replace("y los nueve primeros del Real Golf de Pedreña","y los 18 del Real Golf de Pedreña")
r("score=(v,h)=>`<b class=\"big\">${v}</b><small>${toPar(v-parOf(h,CP.m))}</small>`","score=(v,h)=>`<b class=\"big\">${v}</b><small>${toPar(v-parOf(h,CP.tab==='w'?(CP.wm==='r'?'r':'c'):CMAP(CP.cm,CP.m)))}</small>`")
open('index.html','w',encoding='utf8').write(s);print('ok')
