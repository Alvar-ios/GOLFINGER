s=open('v20.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70])
    s=s.replace(a,b)
# 1. jugadores de equipo: nombre+hcp arriba, estado debajo, siempre alineado a la izquierda
rep("""const li=(E,c)=>E.map(e=>`<span class="${e.me?'me':''}">${hx(whoN(e))}${e.hi!=null?`<i class="hi">${String(e.hi).replace('.',',')}</i>`:''}${e.total!=null""",
"""const li=(E,c)=>E.map(e=>`<span class="tp ${e.me?'me':''}"><span class="tn"><span class="tw">${hx(whoN(e))}</span>${e.hi!=null?`<i class="hi">${String(e.hi).replace('.',',')}</i>`:''}</span>${e.total!=null""")
rep("""'<small class="pg no">sin empezar</small>'}</span>`).join('');""","""'<small class="pg no">sin empezar</small>'}</span>`).join('');""")
# 2. cruces de Ryder: parejas arriba pequeñas, resultado debajo
rep("""`<span>${hx(sideN(x[0]))} <i>contra</i> ${hx(sideN(x[1]))}</span>`""","""`<span class="vs">${hx(sideN(x[0]))} <i>vs</i> ${hx(sideN(x[1]))}</span>`""")
# CSS
rep(".tm small{font-size:13px;white-space:nowrap}",
".tm small{font-size:13px;white-space:nowrap}.tm>.tp{display:grid;gap:1px;padding:2px 5px 3px;margin:0 -5px;border-radius:7px}.tm>.tp.me{background:#dff3ff}.tp .tn{display:flex;align-items:center;gap:6px;min-width:0}.tp .tw{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.tp .tn .hi{margin-left:0;flex:none}.tm .tp .pg{margin-left:0;font-size:12px;line-height:1.1}.xs .vs{font-size:13px;opacity:.7}.xs .vs i{opacity:.7;margin:0 2px}")
# 3. sin hándicap por defecto siempre
rep("{c:'a',cm:'n',hole:1,fmt:'stroke',pairs:false,wind:2,swing:'mid',hcp:false},cfg.nm,{tee:cfg.tee})","{c:'a',cm:'n',hole:1,fmt:'stroke',pairs:false,wind:2,swing:'mid'},cfg.nm,{tee:cfg.tee,hcp:false})")

# 4. emblemas propios (diseño original, sin relación con los escudos reales)
INK='#16324a'
EN=('<svg viewBox="0 0 32 32" aria-hidden="true">'
 '<g stroke-linecap="round"><path d="M12 26L5.500 8M20 26L26.500 8" stroke="%s" stroke-width="3.600" fill="none"/><path d="M12 26L5.500 8M20 26L26.500 8" stroke="#ffd23f" stroke-width="1.700" fill="none"/></g>'
 '<ellipse cx="4.400" cy="6.800" rx="3.200" ry="1.900" transform="rotate(-25 4.400 6.800)" fill="#ffd23f" stroke="%s" stroke-width="1.300"/><ellipse cx="27.600" cy="6.800" rx="3.200" ry="1.900" transform="rotate(25 27.600 6.800)" fill="#ffd23f" stroke="%s" stroke-width="1.300"/>'
 '<path d="M3.800 19.500Q5 29.700 16 31.200 27 29.700 28.200 19.500" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round"/><path d="M3.800 19.500Q5 29.700 16 31.200 27 29.700 28.200 19.500" fill="none" stroke="#2f6fd6" stroke-width="2" stroke-linecap="round"/>'
 '<path d="M7.500 11.500h17v7.500c0 4.500-3.800 7.500-8.500 9.500C11.300 26.500 7.500 23.500 7.500 19z" fill="#e5392b" stroke="%s" stroke-width="2" stroke-linejoin="round"/>'
 '<path d="M11.500 11L11 6.200 14 8.600 16 4.800 18 8.600 21 6.200 20.500 11z" fill="#ffd23f" stroke="%s" stroke-width="1.300" stroke-linejoin="round"/>'
 '<circle cx="16" cy="19" r="5" fill="#ffd23f" stroke="%s" stroke-width="1.200"/><circle cx="16" cy="19.400" r="3" fill="#ffe98a"/><circle cx="14.700" cy="18.500" r=".7" fill="%s"/><circle cx="17.300" cy="18.500" r=".7" fill="%s"/><path d="M15 20.300h2l-1 1.200z" fill="%s"/></svg>')%((INK,)*10)
EP=('<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="20" r="10.500" fill="#fff"/>'
 '<path d="M5.83 22.59L22.32 11.62A10.5 10.5 0 0 0 5.83 22.59 z" fill="#7a3b9a"/><path d="M26.17 17.39L9.69 28.39A10.5 10.5 0 0 0 26.17 17.39 z" fill="#e5392b"/>'
 '<path d="M14.200 16.200v8M14.200 16.200h2.600a2.400 2.400 0 0 1 0 4.800h-2.600" fill="none" stroke="%s" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round"/>'
 '<circle cx="16" cy="20" r="10.500" fill="none" stroke="%s" stroke-width="3.600"/><circle cx="16" cy="20" r="10.500" fill="none" stroke="#ffd23f" stroke-width="1.800"/>'
 '<path d="M9.500 10.200L8.700 4.800 12.300 7.300 16 3.200 19.700 7.300 23.300 4.800 22.500 10.200z" fill="#ffd23f" stroke="%s" stroke-width="1.300" stroke-linejoin="round"/><path d="M16 3.200V.8M14.800 1.900h2.400" stroke="%s" stroke-width="1.300" stroke-linecap="round"/></svg>')%((INK,)*4)
rep('<button type="button" value="n">Centro Nacional</button><button type="button" value="p">Pedreña</button>',
    '<button type="button" value="n"><span class="em">'+EN+'</span>Centro Nacional</button><button type="button" value="p"><span class="em">'+EP+'</span>Pedreña</button>')
# helper JS justo antes de btn
rep("const btn=(a,on,t,c='')=>", "const EMB={n:'"+EN+"',p:'"+EP+"'},emb=c=>`<span class=\"em\">${EMB[c&&PED(c)?'p':'n']}</span>`;\nconst btn=(a,on,t,c='')=>")
rep("campoSg=(cm,a)=>`<div class=\"sg\">${[['n','Centro Nacional'],['p','Pedreña']].map(([k,t])=>btn(`${a}=\"${k}\"`,(cm==='p'?'p':'n')===k,t)).join('')}</div>`",
    "campoSg=(cm,a)=>`<div class=\"sg\">${[['n','Centro Nacional'],['p','Pedreña']].map(([k,t])=>btn(`${a}=\"${k}\"`,(cm==='p'?'p':'n')===k,emb(k)+t)).join('')}</div>`")
rep("[['c','Centro Nacional, 18 hoyos'],['r','Pedreña, 18 hoyos']].map(([k,t])=>btn(`data-m=\"${k}\"`,(CP.wm==='r'?'r':'c')===k,t))",
    "[['c','Centro Nacional, 18 hoyos'],['r','Pedreña, 18 hoyos']].map(([k,t])=>btn(`data-m=\"${k}\"`,(CP.wm==='r'?'r':'c')===k,emb(k)+t))")
rep("row('Campo',sg('cm',[['n','Centro Nacional'],['p','Pedreña']],o.cm==='p'?'p':'n'))",
    "row('Campo',sg('cm',[['n',emb('n')+'Centro Nacional'],['p',emb('p')+'Pedreña']],o.cm==='p'?'p':'n'))")
rep("<div class=\"mh\"><b>${mName(m)}</b>","<div class=\"mh\"><b>${emb(m.hole>100?'p':m.hole?'n':m.course)}${mName(m)}</b>")
rep(".tm small{font-size:13px;white-space:nowrap}",".tm small{font-size:13px;white-space:nowrap}.em{display:inline-flex;vertical-align:-5px;margin-right:6px;pointer-events:none}.em svg{width:25px;height:25px}.mh b .em svg{width:28px;height:28px}.mh b .em{vertical-align:-6px}.nav #cv .em{vertical-align:-6px}.sg button:has(.em),.nav #cv button:has(.em){display:flex;align-items:center;justify-content:center;line-height:1.1}.sg .em,.nav #cv .em{vertical-align:0;flex:none}")

open('index.html','w',encoding='utf-8').write(s)
print('ok')
