s=open('v58.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90])
    s=s.replace(a,b)
rep('<div class="fw hs"><div class="fire" aria-hidden="true"></div><button id="bImp" class="pill one imp">','<div class="fw hs"><div class="fire" aria-hidden="true"></div><button id="bImpL" class="pill shb" aria-label="Clasificación mundial"><svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M7 4h10v5a5 5 0 0 1-10 0z"/><path d="M7 6H4v1.5A3.5 3.5 0 0 0 7.5 11M17 6h3v1.5a3.5 3.5 0 0 1-3.5 3.5"/><path d="M12 14v4M8.5 20h7"/></svg></button><button id="bImp" class="pill one imp">')
rep("bImpS').onclick=shareReto;","bImpS').onclick=shareReto;$('bImpL').onclick=()=>{tock();cpOpen('w')};")
open('index.html','w',encoding='utf-8').write(s)
