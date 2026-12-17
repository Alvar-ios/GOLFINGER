s=open('p21.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
r("""    <button id="bPra" class="pill one"><b class="big">Práctica</b></button>""","""    <div id="m1r"><button id="bPra" class="pill one"><b class="big">Práctica</b></button><button id="bEq" class="pill one"><b class="big">Equipo</b></button></div>""")
r("#bPra{background:var(--hot);color:#fff}","#m1r{display:grid;grid-template-columns:1fr 1fr;gap:12px}#m1r .one{padding:8px 4px}#m1r b{font-size:27px}\n#bPra{background:var(--hot);color:#fff}")
r("""<style>
.ov{position:fixed;""","""<style>
#eqp{position:fixed;inset:0;z-index:3;display:none;pointer-events:none;padding:12px}
body.gear #eqp{display:block}body.gear #menu{display:none}
#eqT{display:flex;align-items:center;gap:12px}#eqT button{pointer-events:auto}#eqT h2{margin:0;font-size:34px;line-height:1;-webkit-text-stroke-width:7px}
#eqP{position:absolute;left:12px;right:12px;bottom:14px;max-width:440px;margin:0 auto;padding:10px 12px 12px;display:grid;gap:10px;pointer-events:auto}
#eqV{position:absolute;left:0;right:0;display:flex;justify-content:center;gap:8px;pointer-events:none}
#eqV button{pointer-events:auto;min-height:36px;padding:2px 12px;font-size:14px;border-radius:13px;border-width:2.5px;box-shadow:0 3px 0 var(--ink)}#eqV button[aria-pressed=true]{background:var(--sun)}
#eqG{display:grid;grid-auto-flow:column;grid-auto-columns:auto;justify-content:space-between;border-bottom:2.5px solid #16324a22}
#eqG button{border:0;background:none;padding:6px 3px 8px;font-size:15px;opacity:.55;border-bottom:4px solid transparent;margin-bottom:-2.5px;min-height:42px}#eqG button[aria-pressed=true]{opacity:1;border-color:var(--hot)}
#eqO{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:8px}
#eqO button{border:3px solid var(--ink);border-radius:15px;background:#fff;min-height:56px;padding:4px;font-size:19px;line-height:1.02;box-shadow:0 3px 0 var(--ink)}#eqO button[aria-pressed=true]{background:var(--sun)}
#eqO button:active{transform:translateY(2px);box-shadow:0 1px 0 var(--ink)}
#eqD{margin:0;font-size:15px;line-height:1.28;min-height:39px;text-align:center;display:grid;place-items:center}
#eqS{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;text-align:center}#eqS b{display:block;font-size:21px;line-height:1.1;white-space:nowrap}#eqS small{font-size:13px}
#eqS i{display:inline-block;width:11px;height:13px;margin:4px 1px 3px;border:2px solid var(--ink);border-radius:4px;background:#fff}#eqS i.on{background:#8fe06a}
#eqF{display:flex;gap:12px;align-items:center;justify-content:space-between}#eqF #eqY{height:48px;padding:0 24px;background:var(--hot);color:#fff;font-size:21px}
.dots{display:flex;gap:7px;align-items:center}.wr .dots{gap:6px}.wr .dots button{width:28px;height:28px}.dots button{width:30px;height:30px;padding:0;border-radius:50%;border:3px solid var(--ink);position:relative}.dots button[aria-pressed=true]{outline:3px solid var(--hot);outline-offset:2px}.dots button::after{content:"";position:absolute;inset:-8px -4px}
.wr{display:grid;grid-template-columns:1fr auto;gap:6px 8px;align-items:center}.wr>span{grid-column:1/-1;font-size:14px;margin-bottom:-2px}.wr .sg{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;border:3px solid var(--ink);border-radius:13px;overflow:hidden}.wr .sg button{border:0;background:#fff;height:36px;font-size:13.500px;padding:0 2px}.wr .sg button+button{border-left:3px solid var(--ink)}.wr .sg button[aria-pressed=true]{background:var(--sun)}
@media(max-width:379px){.wr .dots{gap:4px}.wr .dots button{width:25px;height:25px}.wr .sg button{font-size:13px}#eqW{gap:6px}}
#eqW{display:grid;gap:9px}#eqW[hidden],#eqK[hidden],#eqV[hidden]{display:none}#eqK{display:grid;gap:10px}
@media(max-height:520px),(min-aspect-ratio:1/1){#eqP{left:auto;right:14px;top:12px;bottom:12px;width:min(400px,50%);margin:0;align-content:safe center;overflow:auto}#eqV{right:min(414px,52%)}}
.ov{position:fixed;""")
r("""<style>
#eqp{""","""<div id="eqp"><div id="eqT"><button type="button" id="eqB" class="pill ic" aria-label="Volver"><svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="#16324a" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3 5 11l9 8"/></svg></button><h2 class="out">Equipo</h2></div>
 <div id="eqV"></div>
 <div id="eqP" class="pill"><div id="eqG"></div><div id="eqK"><div id="eqO"></div><p id="eqD"></p><div id="eqS"></div><div id="eqF"><div class="dots" id="eqC" role="group" aria-label="Color de los palos"></div><button type="button" id="eqY" class="pill big">Probar</button></div></div><div id="eqW"></div></div></div>
<style>
#eqp{""")
r("$('bPra').onclick=()=>{tock();page(2)};","""/* ---------- Equipo ---------- */
/* GE: 0 fuera, 'wood' 'iron' 'wedge' 'putt' o 'ropa'. geI: palo que se enseña */
let GE=0,geI=0,geT=0,geK=0,geD=3.35;const geC=V(0,0,0),geL=V(0,0,0),EQ={
 wood:{n:'Maderas',i:[0,1,2],o:{max:['Max','Centro enorme: si fallas, casi no lo notas. Sale alta, con más spin y un poco más corta.',5],std:['Standard','Equilibrada. Ni castiga ni regala.',3],low:['Low spin','Si no le das en el centro, lo pagas. Si le das, sale más fuerte, baja y con poco spin.',1]}},
 iron:{n:'Hierros',i:[3,4,5,6],o:{pd:['Players distance','Centro grande y mucho perdón. Altos, más largos y con menos spin.',5],cav:['Cavity back','Equilibrio entre control y perdón.',3],blade:['Blades','Exigen el centro: más rectos y con más spin. Responden mucho al efecto y a la altura.',1]}},
 wedge:{n:'Wedges',i:[7,8],o:{rust:['Rusty','La cara sin cromar agarra más: más spin y unos metros menos.'],chrome:['Cromados','Los normales, con su distancia completa.']}},
 putt:{n:'Putter',i:[9],o:{blade:['Blade','Perdona más la fuerza, pero nota más los fallos de línea.',2,5],mallet:['Mallet','Los putts salen más rectos. La fuerza cuesta un poco más de controlar.',5,2]}}},
 SW=['#fffdf6','#23282e','#16324a','#3f8fe0','#ff5a3c','#ffc93c','#3fa05a','#c9b48a'],ROPA=[['Zapatos','z','zc',['Clásicos','Deportivas'],[0,1,2,4,7]],['Pantalón','p','pc',['Largo','Corto'],[0,1,'#2c5a86',6,7]],['Parte de arriba','t','tc',['Jersey','Polo'],[0,3,4,5,6]],['Guante','g','gc',['No','Sí'],[0,1,3,4,5]]],PIEL=['#ffdcc2','#f3b98c','#c98a5c','#8a5636','#5a3622'];
const stC={},flyOf=c=>{const k=c.id+c.g.id;if(stC[k])return stC[k];const x=Golf.shot(c,1,1,0,0),q=Golf.launch(x,0);Golf.run(q);return stC[k]=[q.carry,q.apex,x.rpm]};
const COLS=['Coral','Negro y oro','Cobre'],esc=(t,a,on,h)=>`<button type="button" ${a} aria-pressed="${on}">${h||t}</button>`,bars=n=>Array.from({length:5},(_,i)=>`<i${i<n?' class="on"':''}></i>`).join('');
function eqUI(){const M=cfg.ch;$('eqG').innerHTML=[...Object.keys(EQ).map(k=>esc(EQ[k].n,`data-g="${k}"`,GE===k)),esc('Ropa','data-g="ropa"',GE==='ropa')].join('');const w=GE==='ropa';$('eqK').hidden=w;$('eqW').hidden=!w;$('eqV').hidden=w||EQ[GE].i.length<2;
 if(w){$('eqW').innerHTML=ROPA.map(([n,k,c,o,p])=>`<div class="wr"><span>${n}</span><div class="sg">${o.map((t,i)=>esc(t,`data-w="${k}" data-v="${i}"`,M[k]===i)).join('')}</div><div class="dots">${p.map(i=>{const q=typeof i==='number'?SW[i]:i;return`<button type="button" data-w="${c}" data-v="${q}" style="background:${q}" aria-label="Color ${q}" aria-pressed="${M[c]===q}"></button>`}).join('')}</div></div>`).join('')+`<div class="wr"><span style="grid-column:1;margin:0">Piel</span><div class="dots">${PIEL.map(q=>`<button type="button" data-w="s" data-v="${q}" style="background:${q}" aria-label="Tono ${q}" aria-pressed="${M.s===q}"></button>`).join('')}</div></div>`}
 else{const e=EQ[GE],o=e.o[cfg.eq[GE]],c=CLUBS[geI];$('eqO').innerHTML=Object.keys(e.o).map(k=>esc('',`data-o="${k}" class="big"`,cfg.eq[GE]===k,e.o[k][0])).join('');$('eqD').textContent=o[1];$('eqV').innerHTML=e.i.map(i=>`<button type="button" class="pill" data-i="${i}" aria-pressed="${i===geI}">${CLUBS[i].name}</button>`).join('');
  if(GE==='putt')$('eqS').innerHTML=[['Línea',o[2]],['Fuerza',o[3]]].map(([n,v])=>`<div>${bars(v)}<br><small>${n}: perdón</small></div>`).join('');else{const f=flyOf(c);$('eqS').innerHTML=[[num(D(f[0]))+' '+U(),'Vuelo'],[num(D(f[1]))+' '+U(),'Altura'],[String(Math.round(f[2]/50)*50).replace(/\\B(?=(\\d{3})$)/,'.'),'Spin, rpm']].map(([v,n])=>`<div><b class="big">${v}</b><small>${n}</small></div>`).join('')+(o[2]?`<div>${bars(o[2])}<br><small>Perdón</small></div>`:'')}
  $('eqC').innerHTML=COLS.map((n,i)=>`<button type="button" data-c="${i}" style="background:linear-gradient(135deg,${SETS[i].a} 50%,${i===1?'#26323d':i===2?'#c98a5c':SETS[i].pt} 50%)" aria-label="${n}" aria-pressed="${(cfg.set||0)===i}"></button>`).join('')}
 eqLay()}
/* el panel tapa parte de la pantalla: la cámara centra en lo que queda libre */
function eqLay(){const q=$('eqP').getBoundingClientRect(),land=q.left>W*.35;$('eqV').style.top=land?'auto':q.top-50+'px';$('eqV').style.bottom=land?'18px':'auto';geD=land?2.7:1.36/(Math.max(160,q.top-8)/H)/.849;geK=land?[(W-q.left)/2,0]:[0,(H-q.top)/2-18]}
function eqShow(g,i){GE=g;geT=clock;if(g!=='ropa'){geI=i??(EQ[g].i.includes(geI)?geI:EQ[g].i[0]);cfg.club=geI}refit();for(const k in MOD)MOD[k].g.visible=k===CLUBS[cfg.club].id;shaft.material=shaftT[MOD[CLUBS[cfg.club].id].sh];const w=g==='ropa';torso.visible=w;[hands,grip,...arms,...shoes].forEach(o=>o.visible=w);eqUI()}
function eqOpen(){body.add('gear');fP.ok=0;eqShow('wood',0);eqCam(1)}
function eqClose(){GE=0;body.remove('gear');torso.visible=false;[hands,grip,...arms,...shoes].forEach(o=>o.visible=true);cam.clearViewOffset();cam.up.copy(up);cfg.club=9;save();setN='';refit();for(const k in MOD)MOD[k].g.visible=k==='PT'}
function eqCam(now){const t=clock-geT,w=GE==='ropa',c=club(),pt=W<H,fr=pt?1:1.12,p=V(0,0,0),l=V(0,0,0),h=cfg.hand;
 if(w){const a=-.62+Math.sin(clock*.35)*.38;l.set(-.62*h,.58,0);p.set((-.62+Math.cos(a)*geD)*h,1.30,Math.sin(a)*geD)}
 else{const a=.35+Math.sin(clock*.45)*1.15,R_=(c.kind==='wood'?1.12-(c.id==='DR'?0:.16):c.kind==='putt'?1.02:.86)*(pt?1:.78),e=c.kind==='putt'?.80:c.kind==='wood'?.62:.52;l.set(head.position.x*h,head.position.y+.035,head.position.z+(c.kind==='wood'?.045:.0));p.set(l.x+Math.cos(e)*Math.cos(a)*R_*h,l.y+Math.sin(e)*R_,l.z+Math.cos(e)*Math.sin(a)*R_)}
 const k=now?1:1-Math.exp(-7*now_);geC.lerp(p,k);geL.lerp(l,k);cam.up.copy(up);cam.position.copy(geC);cam.lookAt(geL);cam.fov=w?pt?46:34:30;if(geK&&(geK[0]||geK[1]))cam.setViewOffset(W,H,geK[0],geK[1],W,H);else cam.clearViewOffset();cam.updateProjectionMatrix()}
let now_=.016;
$('bEq').onclick=()=>{tock();wipe(eqOpen)};$('eqB').onclick=()=>{tock();wipe(eqClose)};
$('eqY').onclick=()=>{tock();const g=GE,i=geI;wipe(()=>{eqClose();cfg.cl.range=g==='putt'?cfg.cl.range:i;if(i>=7&&i<9)cfg.cl.chip=i;enter(g==='putt'?'putt':'range')})};
$('eqp').onclick=e=>{const q=e.target.closest('button');if(!q)return;const d=q.dataset;if(d.g){tock();eqShow(d.g)}else if(d.i){tock();eqShow(GE,+d.i)}else if(d.o){cfg.eq[GE]=d.o;tone(520,780,.07,.14,'triangle');eqShow(GE,geI);save()}else if(d.c){cfg.set=+d.c;tone(520,780,.07,.14,'triangle');eqShow(GE,geI);save()}else if(d.w){cfg.ch[d.w]=/^[zptg]$/.test(d.w)?+d.v:d.v;tone(520,780,.07,.14,'triangle');eqShow('ropa');save()}};
$('bPra').onclick=()=>{tock();page(2)};""")
r("rig.visible=!mn&&kAim<.3;","rig.visible=!!GE||!mn&&kAim<.3;")
r(" if(mn){const a=Math.sin(clock*.11)*.55"," if(GE){now_=dt;S.dx=0;ball.visible=blob.visible=GE==='ropa';cup.f.visible=cup.p.visible=tee.visible=false;eqCam();ren.render(scene,cam);return}blob.visible=true;\n if(mn){const a=Math.sin(clock*.11)*.55")
r("const aP","const aP") if 0 else None
r("window.lab={","window.lab={eqOpen,eqClose,eqShow,refit,buildMan,get GE(){return GE},")
import re
i=s.index("function size(){");j=s.index("\n",s.index("aimCam()}",i));s=s[:j].rstrip()+"\naddEventListener('resize',()=>{if(GE)eqLay()});"+s[j:]
open('index.html','w').write(s)
