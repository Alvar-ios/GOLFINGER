# v1.6: estadísticas (golpes por hoyo al servidor) y hándicap en la pestaña Yo
s=open('index.html',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r("if(cfg.q.length>40)cfg.q.shift();save()};",
  "if(cfg.q.length>40)cfg.q.shift();const H0=holeStats();(cfg.q=cfg.q||[]).push({hs:1,p_rid:RND.rid,p_hole:HN,p_putts:H0.p,p_gir:H0.g,p_drive:Math.round(H0.d),p_chip:hstatsChip()?1:0,p_chipd:hstatsChip()?Math.round(RD.h[RD.h.length-1].d||0):0,p_plong:Math.round(Math.max(0,...RD.h.filter(q=>q.c==='Putter').map(q=>q.d||0)))});save()};\n"
  "function hstatsChip(){const L=RD.h[RD.h.length-1];return!!L&&L.c!=='Putter'&&L.to==='Dentro'}\n"
  "const yoStats=async()=>{try{const[st,hc]=await Promise.all([api('stats',{p_code:ME()}),api('hcp',{p_code:ME()})]);return statHtml(st,hc)}catch(e){return''}};\n"
  "function statHtml(st,hc){const v=(x,u='')=>x==null?'—':x+u,pm=x=>x==null?'—':(x>0?'+':'')+x;\n"
  " const rows=(a)=>a.map(([k,x])=>`<div class=\"st\"><span>${k}</span><b>${x}</b></div>`).join('');\n"
  " const rd=(hc&&hc.rounds||[]).slice(0,8).map(q=>`<span>${q.total} (dif ${q.diff})</span>`).join(' · ');\n"
  " return `<div class=\"jn stp\"><h3>Hándicap: ${v(hc&&hc.index)}</h3><small>Regla de la casa con CR y Slope estimados. Hacen falta 3 rondas de 18 hoyos.</small>`+\n"
  "  `<h3>Medias por ronda</h3>`+rows([['Rondas',v(st&&st.rounds)],['Resultado medio',v(st&&st.avg_total)],['Mejor ronda',v(st&&st.best_round)],['Scoring (vs par)',pm(st&&st.avg_vs_par)],['Greens (GIR)',v(st&&st.gir_pct,'%')],['Putts por ronda',v(st&&st.putts_per_round)],['Calles',\"sin datos aún\"]])+\n"
  "  `<h3>Totales</h3>`+rows([['Drive más largo',v(st&&st.drive_max,' m')],['Hoyo en uno',v(st&&st.aces)],['Albatros',v(st&&st.albatros)],['Eagles',v(st&&st.eagles)],['Birdies',v(st&&st.birdies)],['Pares',v(st&&st.pares)],['Bogeys',v(st&&st.bogeys)],['+Bogeys',v(st&&st.mas_bogeys)],['Chip-ins',v(st&&st.chip_ins)],['Chip-in más largo',v(st&&st.chip_max,' m')],['Putt más largo',v(st&&st.putt_max,' m')],['Media par 3 / 4 / 5',`${pm(st&&st.par3_avg)} / ${pm(st&&st.par4_avg)} / ${pm(st&&st.par5_avg)}`]])+\n"
  "  (rd?`<h3>Últimas rondas</h3><small>${rd}</small>`:'')+`</div>`}\n")
r("let flushing=null;","let flushing=null;")
r("o=await api('hole',{p_code:ME(),...q})",
  "o=await api(q.hs?'hstat':'hole',{p_code:ME(),...(({hs,...b})=>b)(q)})")
r("if(c.tab==='y'){put(`<div class=\"jn\"><label>Nombre",
  "if(c.tab==='y'){const sx=await yoStats();put(`<div class=\"jn\">${sx}<label>Nombre")
r("#cpB>*{opacity:.5}","#cpB>*{opacity:.5}\n.stp .st{display:flex;justify-content:space-between;gap:8px;border-bottom:1.5px solid #16324a22;padding:4px 0;font-size:15px}.stp h3{margin:10px 0 4px;font-size:18px}.stp small{font-size:13px;opacity:.8}")
open('index.html','w',encoding='utf8').write(s)
print('ok')
