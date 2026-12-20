s=open('index.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a));s=s.replace(a,b)
rep("""</div><div class="fl"><div class="sg">${btn('data-y="0"',!CP.days,'Siempre')}${btn('data-y="7"',CP.days===7,'7 días')}</div><span class="wn"><i class="dt" style="background:#16324a"></i> Desde negras</span></div>`,filt=""","""</div><div class="fl"><span class="wn"><i class="dt" style="background:#16324a"></i> The Challenge Conditions</span></div>`,filt=""")
rep("api('board',{p_code:ME()||null,p_group:null,p_hole:null,p_tee:'negras',p_days:c.days||null,p_course:wm})","api('board_challenge',{p_code:ME()||null,p_course:wm})")
rep("`<p class=\"mt\">Todavía no hay nadie en esta tabla. Juega ${wm==='r'?'los 18 hoyos de Pedreña':'los 18 hoyos del Centro Nacional'} seguidos desde negras y la estrenas.</p>`","`<p class=\"mt\">Todavía no hay nadie en The Challenge. Juega los 18 hoyos seguidos desde negras, con viento y swing Real, y la estrenas.</p>`")
open('index.html','w').write(s)
s=open('index.html').read()
rep("y la estrenas.</p>`));return}","y la estrenas.</p>`)+'<div class=\"fire wfire\">'+fireH()+'</div>');return}")
rep("document.querySelector('#cpH h2').textContent=c.me?'Perfil':'Competir';","document.querySelector('#cpH h2').textContent=c.me?'Perfil':'Competir';document.getElementById('cpP').classList.toggle('chal',c.tab==='w');")
css="""<style id="p69">#cpP.chal{--ink:#ffe9d6;--paper:#140709;--sun:#e4202c;--hot:#ff7a1a;background:linear-gradient(180deg,#0c0608 0%,#1a0709 62%,#2b0c08 100%);border-color:#d9232e;box-shadow:0 4px 0 #5a0710,0 0 26px #ff3d1a77;color:#ffe9d6}
#cpP.chal #cpT{border-bottom-color:#d9232e66}#cpP.chal #cpT button{color:#ffe9d6}
#cpP.chal .sg{border-color:#d9232e}#cpP.chal .sg button{background:#1c0a0d!important;color:#ffe9d6}#cpP.chal .sg button+button{border-left-color:#d9232e!important}#cpP.chal .sg button[aria-pressed=true]{background:#d9232e!important;color:#fff}
#cpP.chal .bd li+li{border-top-color:#d9232e44}#cpP.chal .bd .me{background:#3a0d12}#cpP.chal .bd .r{color:#ff7a1a;text-shadow:0 0 8px #ff4a1a}
#cpP.chal .bd .v b{color:#fff}#cpP.chal .bd .v small{color:#ffb199}
#cpP.chal .hi{background:#e4202c;color:#fff;border-color:#ff7a1a}#cpP.chal .bd em{background:#1c0a0d;border-color:#d9232e;color:#ffb199}
#cpP.chal .wn{color:#ffb199}#cpP.chal .wn .dt{background:#e4202c!important;box-shadow:0 0 8px #ff4a1a}
#cpP.chal .mt{color:#ffe9d6}
#cpP.chal .fire.wfire{position:relative!important;left:0!important;right:0!important;bottom:0!important;height:78px;margin:44px 0 -10px;pointer-events:none}</style>
"""
rep("</body>",css+"</body>")
open('index.html','w').write(s)
