s=open('index.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a));s=s.replace(a,b)
rep("""</div><div class="fl"><div class="sg">${btn('data-y="0"',!CP.days,'Siempre')}${btn('data-y="7"',CP.days===7,'7 días')}</div><span class="wn"><i class="dt" style="background:#16324a"></i> Desde negras</span></div>`,filt=""","""</div><div class="fl"><span class="wn"><i class="dt" style="background:#16324a"></i> Negras · Real · desde el 19 dic</span></div>`,filt=""")
rep("api('board',{p_code:ME()||null,p_group:null,p_hole:null,p_tee:'negras',p_days:c.days||null,p_course:wm})","api('board_challenge',{p_code:ME()||null,p_course:wm})")
rep("`<p class=\"mt\">Todavía no hay nadie en esta tabla. Juega ${wm==='r'?'los 18 hoyos de Pedreña':'los 18 hoyos del Centro Nacional'} seguidos desde negras y la estrenas.</p>`","`<p class=\"mt\">Todavía no hay nadie en The Challenge. Juega los 18 hoyos seguidos desde negras, con viento y swing Real, y la estrenas.</p>`")
open('index.html','w').write(s)
