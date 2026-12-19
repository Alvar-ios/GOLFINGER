s=open('v34.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70])
    s=s.replace(a,b)
# 1) button in the home, same look as the in-game one
rep('<div id="menu"><div id="devX" aria-hidden="true"></div>',
 '<div id="menu"><div id="devX" aria-hidden="true"></div>\n  <button type="button" id="mSetB" class="pill ic" aria-label="Ajustes"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#16324a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3.4"/><path d="M12 2.6v3M12 18.4v3M2.6 12h3M18.4 12h3M5.35 5.35l2.12 2.12M16.53 16.53l2.12 2.12M5.35 18.65l2.12-2.12M16.53 7.47l2.12-2.12"/></svg></button>')
rep('#devX{position:absolute;left:0;top:0;width:96px;height:96px;z-index:6;',
 '#mSetB{position:absolute;left:max(10px,env(safe-area-inset-left));top:max(10px,env(safe-area-inset-top));z-index:7}@media(max-height:520px){#menu:has(#m3:not([hidden])) #mSetB,#menu:has(#m2:not([hidden])) #mSetB{display:none}}\n#mNow{max-width:calc(100vw - 150px);overflow:hidden;text-overflow:ellipsis}\nbody.menu #home{display:none}body.menu #pz{grid-template-columns:1fr}\n#devX{position:absolute;left:0;top:0;width:96px;height:96px;z-index:6;')
# 2) open/close the panel with the right wording for home or game
rep("$('gear').onclick=()=>{audio();$('set').classList.add('on')};",
 "const openSet=()=>{audio();const m=document.body.classList.contains('menu');document.querySelector('#sh h2').textContent=m?'Ajustes':'Pausa';$('ok').textContent=m?'Cerrar':'Seguir';$('set').classList.add('on')};$('gear').onclick=openSet;$('mSetB').onclick=()=>{tock();openSet()};")
# 3) the 3-tap dev switch: counts taps in the top-left square wherever they land (the button sits in that corner)
rep("$('devX').addEventListener('pointerdown',e=>{e.preventDefault();const k=performance.now();",
 "addEventListener('pointerdown',e=>{if(!document.body.classList.contains('menu')||e.clientX>96||e.clientY>96)return;const k=performance.now();")
rep("location.replace(location.pathname)}})}","location.replace(location.pathname)}},{capture:true,passive:true})}")
open('index.html','w',encoding='utf-8').write(s);print('ok')
