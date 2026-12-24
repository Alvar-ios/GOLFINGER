# interfaz del Recorrido Negro (se ejecuta dentro de patch115.py: usa s y rep). Todo detrás de pru('cc')
hk=list(range(301,319))
# --- modo pruebas
rep("const PRU_OK={app:0,ev:0},","const PRU_OK={app:0,ev:0,cc:0},")
rep("const PRUL=[","const PRUL=[['cc','Club de Campo Villa de Madrid','El Recorrido Negro entero, los 18 hoyos. Sale en Jugar, junto a los otros dos campos.'],")
rep("function pruPon(){","function pruPon(){if(!pru('cc')&&cfg.campo==='k'){cfg.campo='n';save()}$('crK').hidden=$('cvK').hidden=!pru('cc');")
# --- combinaciones de hoyos
rep("l:'los 18 hoyos de Valderrama'}},VAL=","l:'los 18 hoyos de Valderrama'},j:{hs:HL.slice(0,9).map(h=>h+300),k:'rJ',n:'Club de Campo 1 a 9',l:'los primeros nueve del Club de Campo'},k:{hs:HL.slice(9).map(h=>h+300),k:'rK',n:'Club de Campo 10 a 18',l:'los segundos nueve del Club de Campo'},l:{hs:HL.map(h=>h+300),k:'rL',n:'Club de Campo 18 hoyos',l:'los 18 hoyos del Club de Campo'}},CCM=c=>'jkl'.includes(c||'-'),VAL=")
rep("hn=n=>n>200?n-200:","hn=n=>n>300?n-300:n>200?n-200:")
rep("donde=c=>PED(c)||VAL(c)?CO[c].l","donde=c=>PED(c)||VAL(c)||CCM(c)?CO[c].l")
rep("HN>209?CO.w:HN>200?CO.v:","HN>309?CO.k:HN>300?CO.j:HN>209?CO.w:HN>200?CO.v:")
rep("pillT((VAL(R.c)?","pillT((CCM(R.c)?{j:'Club de Campo, hoyos 1 a 9',k:'Club de Campo, hoyos 10 a 18',l:'Club de Campo, los 18 hoyos'}[R.c]:VAL(R.c)?")
rep("VAL(q.c)?'Valderrama':'Centro Nacional'","VAL(q.c)?'Valderrama':CCM(q.c)?'Club de Campo':'Centro Nacional'")
rep("camp:cfg.campo==='p'?'Pedreña':'Centro Nacional'}","camp:HN>300?'Club de Campo':HN>200?'Valderrama':HN>100?'Pedreña':'Centro Nacional'}")
# en los vídeos de Pedreña salía «Hoyo 103»
rep("m.camp+' · Hoyo '+m.hole:","m.camp+' · Hoyo '+hn(m.hole):")
# rendimiento: las métricas del servidor solo distinguen dos campos; mientras esté en pruebas, este no manda
rep("function pfSend(o){try{","function pfSend(o){if(typeof cfg!=='undefined'&&cfg.campo==='k')return;try{")
# --- escudo propio (una bellota): no es el del club
rep(",emb=c=>`<span class=\"em\">${EMB[c&&PED(c)?'p':'n']}</span>`;",""";EMB.k='<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M3.500 3.500h25v13.500c0 7.500-6 12-12.500 14.300C9.500 29 3.500 24.500 3.500 17z" fill="#22303c" stroke="#16324a" stroke-width="2.200" stroke-linejoin="round"/><path d="M5.900 5.900h20.200v11c0 6-4.700 9.500-10.100 11.700C10.600 26.400 5.900 22.900 5.900 16.900z" fill="#3d9a4e" stroke="#ffd23f" stroke-width="1.300" stroke-linejoin="round"/><path d="M16 10.500c-1-3.200-4.300-4.300-8.200-3.200.2 3.900 3.200 6.200 7.200 5zM16 10.500c1-3.200 4.300-4.300 8.200-3.200-.2 3.900-3.200 6.200-7.200 5z" fill="#b8ec7c" stroke="#16324a" stroke-width="1.200" stroke-linejoin="round"/><path d="M10.200 16.200c-.3 5.200 2.700 8.300 5.800 10.300 3.100-2 6.100-5.100 5.800-10.300z" fill="#ffb84a" stroke="#16324a" stroke-width="1.500" stroke-linejoin="round"/><path d="M12.800 18.300c.1 2 .8 3.500 1.900 4.700" stroke="#fff0c4" stroke-width="1.500" fill="none" stroke-linecap="round"/><path d="M8.700 16.300c-.7-4 2.900-6.200 7.300-6.200s8 2.200 7.300 6.200c-4.300 1.500-10.300 1.500-14.600 0z" fill="#a9683a" stroke="#16324a" stroke-width="1.500" stroke-linejoin="round"/><path d="M11 13.200c3.200 1 6.800 1 10 0M13.800 11l-1.300 5.300M18.200 11l1.300 5.300" stroke="#7d4a26" stroke-width="1" fill="none" stroke-linecap="round"/><path d="M16 10.200V7.600" stroke="#16324a" stroke-width="1.900" stroke-linecap="round"/></svg>';const emb=c=>`<span class="em">${EMB[c&&PED(c)?'p':c&&CCM(c)?'k':'n']}</span>`;""")
# --- menú de campos
rep('<img data-s="pedrena" alt="" width="800" height="444" decoding="async"></span></button>\n    </div>','<img data-s="pedrena" alt="" width="800" height="444" decoding="async"></span></button>\n    <button class="pill crs" data-c="k" id="crK" hidden><span class="ch"><span id="e4k"></span><b class="big">Club de Campo</b></span><span class="ci"><img data-s="clubcampo" alt="" width="800" height="444" decoding="async"></span></button>\n    </div>')
rep("#crw{display:grid;grid-template-columns:1fr 1fr;gap:10px}","#crw{display:grid;grid-template-columns:1fr 1fr;gap:10px}#crw #crK{grid-column:1/-1}#crw #crK[hidden],#cv [hidden]{display:none!important}#crw #crK .ci{aspect-ratio:400/112}#crw:has(#crK:not([hidden])) .crs:not(#crK) .ci{aspect-ratio:16/9}")
rep("$('e4p').innerHTML=emb('p')}}","$('e4p').innerHTML=emb('p');$('e4k').innerHTML=emb('k')}}")
rep("PN_={n:'Centro Nacional',p:'Pedreña'}","PN_={n:'Centro Nacional',p:'Pedreña',k:'Club de Campo'}")
rep("function c5(){const p=cfg.campo==='p',k=p?'r':'c',b=cfg[CO[k].k+(cfg.tee||'amarillas')];$('c5e').innerHTML=emb(p?'p':'n');$('c5n').textContent=PN_[p?'p':'n'];$('s18').textContent=b?'Mejor: '+b:'Par '+parC(k);$('s9').textContent='Par '+parC(p?'p':'a')}",
"function cpo(){return cfg.campo==='k'&&pru('cc')?'k':cfg.campo==='p'?'p':'n'}\nfunction c5(){const q=cpo(),k={n:'c',p:'r',k:'l'}[q],b=cfg[CO[k].k+(cfg.tee||'amarillas')];$('c5e').innerHTML=emb(q);$('c5n').innerHTML=PN_[q]+(q==='k'?`<small>${LX('Recorrido Negro','Black Course')}</small>`:'');$('s18').textContent=b?'Mejor: '+b:'Par '+parC(k);$('s9').textContent=q==='k'?'Par '+parC('j')+LX(' y ',' and ')+parC('k'):'Par '+parC(q==='p'?'p':'a');$('m5').querySelector('.fw').hidden=q==='k'}")
rep("function o6(r){OPT.r=r;const p=cfg.campo==='p';if(p&&cfg.tee==='negras')cfg.tee='blancas';$('c6e').innerHTML=emb(p?'p':'n');$('c6n').textContent=r+' hoyos';$('c6c').textContent=PN_[p?'p':'n'];","function o6(r){OPT.r=r;const p=cfg.campo==='p';if(p&&cfg.tee==='negras')cfg.tee='blancas';$('c6e').innerHTML=emb(cpo());$('c6n').textContent=r+' hoyos';$('c6c').textContent=PN_[cpo()]+(cpo()==='k'?LX(', Recorrido Negro',', Black Course'):'');")
# el selector «1 a 9 / 10 a 18» salía también al elegir 18 hoyos: el display de .op6 mandaba sobre hidden
rep('.op6{display:grid;gap:6px}','.op6{display:grid;gap:6px}.op6[hidden]{display:none}')
rep("$('wN').textContent=OPT.wr?","$('wN').textContent=cpo()==='k'?LX('Este campo está en pruebas: tus resultados no entran en las tablas.','This course is being tested: your results do not count for the leaderboards.'):OPT.wr?")
rep("RND.c=OPT.r===18?(p?'r':'c'):p?(b?'q':'p'):b?'b':'a';","RND.c=cpo()==='k'?(OPT.r===18?'l':b?'k':'j'):OPT.r===18?(p?'r':'c'):p?(b?'q':'p'):b?'b':'a';")
rep("document.querySelectorAll('.crs').forEach(q=>q.onclick=()=>{tock();cfg.campo=q.dataset.c;save();page(3)});","document.querySelectorAll('.crs').forEach(q=>q.onclick=()=>{tock();cfg.campo=q.dataset.c;save();if(cfg.campo==='k')ccPre();page(3)});\nconst ccPre=async()=>{for(const k of['KK','KL','KM','KN']){await loadTile(k).catch(()=>{});await new Promise(q=>setTimeout(q,200))}};")
# --- un hoyo suelto
i=s.index('<div id="hs">');j=s.index('</div>',s.index('id="h118"',i));s=s[:j]+''.join(f'<button class="pill" data-h="{h}"><b class="big">{h-300}</b><small id="h{h}"></small></button>' for h in hk)+s[j:]
i=s.index('<div id="vs">');j=s.index('</div>',i);s=s[:j]+''.join(f'<button class="pill" data-h="{c}"><b class="big">{t}</b><small id="v{c}"></small></button>' for c,t in(('j','1 a 9'),('k','10 a 18'),('l','Los 18')))+s[j:]
i=s.index('id="cv"');j=s.index('</div>',i);s=s[:j]+'<button type="button" id="cvK" value="k" hidden>Club de Campo</button>'+s[j:]
rep("#hs[data-v=q]>:nth-child(-n+27){display:none!important}","#hs[data-v=q]>:nth-child(-n+27),#hs[data-v=q]>:nth-child(n+37),#hs[data-v=j]>:nth-child(-n+36),#hs[data-v=j]>:nth-child(n+46),#hs[data-v=k]>:nth-child(-n+45){display:none!important}")
rep("#m3[data-c=p] #vs>:is([data-h=a],[data-h=b],[data-h=c]){display:none!important}","#m3[data-c=p] #vs>:is([data-h=a],[data-h=b],[data-h=c]),#m3[data-c=k] #vs>:is([data-h=a],[data-h=b],[data-h=c]),#m3:not([data-c=k]) #vs>:is([data-h=j],[data-h=k],[data-h=l]){display:none!important}")
rep("for(const h of CO.c.hs.concat(CO.r.hs)){","for(const h of CO.c.hs.concat(CO.r.hs,CO.l.hs)){")
rep("for(const c of 'abcpqr'){","for(const c of 'abcpqrjkl'){")
rep("const cp_=cfg.campo==='p';$('m3').dataset.c=cp_?'p':'n';document.querySelectorAll('#cv button').forEach(e=>e.setAttribute('aria-pressed',(e.value==='p')===cp_));const hb=cfg.half==='b';$('hs').dataset.v=cp_?(hb?'q':'p'):hb?'b':'a';","const cp_=cpo();$('m3').dataset.c=cp_;document.querySelectorAll('#cv button').forEach(e=>e.setAttribute('aria-pressed',e.value===cp_));const hb=cfg.half==='b';$('hs').dataset.v={n:'ab',p:'pq',k:'jk'}[cp_][+hb];")
# --- inglés
EN=json.load(open(R+'ref/ccv/en_cc.json'))
EN.update({'Club de Campo':'Club de Campo','Club de Campo Villa de Madrid':'Club de Campo Villa de Madrid','El Recorrido Negro entero, los 18 hoyos. Sale en Jugar, junto a los otros dos campos.':'The whole Black Course, all 18 holes. Find it under Play, next to the other two courses.',
 'los primeros nueve del Club de Campo':'the front nine at Club de Campo','los segundos nueve del Club de Campo':'the back nine at Club de Campo','los 18 hoyos del Club de Campo':'all 18 holes at Club de Campo',
 'Club de Campo, hoyos 1 a 9':'Club de Campo, holes 1 to 9','Club de Campo, hoyos 10 a 18':'Club de Campo, holes 10 to 18','Club de Campo, los 18 hoyos':'Club de Campo, all 18 holes',
 'Club de Campo 1 a 9':'Club de Campo 1 to 9','Club de Campo 10 a 18':'Club de Campo 10 to 18','Club de Campo 18 hoyos':'Club de Campo 18 holes'})
i=s.index('"Valderrama, hoyos 1 a 9":');s=s[:i]+''.join(json.dumps(a,ensure_ascii=False)+': '+json.dumps(b,ensure_ascii=False)+', ' for a,b in EN.items())+s[i:]
