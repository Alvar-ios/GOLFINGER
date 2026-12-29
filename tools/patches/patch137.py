"""137: muñecos afinados (cuerpo continuo, codos, rodillas, cara y gorra nuevas) y opción de chica, con falda, polo sin mangas y visera.
Uso: python3 tools/patches/patch137.py index.html"""
import sys,os
f=sys.argv[1];s=open(f,encoding='utf-8').read();AQ=os.path.dirname(os.path.abspath(__file__));P=lambda n:open(os.path.join(AQ,'p137',n),encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
def corta(a,b,x):
    global s
    assert s.count(a)==1,(s.count(a),a[:120]);i=s.index(a);j=s.index(b,i);s=s[:i]+x+s[j:]
corta("const cyl=(a,b,h,c,g,y,ol)=>{","const PIV=V(-.55,1.35,0)",P('cuerpo.js'))
# postura
R("if(TVP)tvGiro(pt_?t*.35:t);","tvGiro(TVP?pt_?t*.35:t:0);")
R("ha.z+=zo*.75;shoes.forEach((g,i)=>g.position.z=(i?.19:-.19)+zo);head.position.copy(h);","ha.z+=zo*.75;torso.position.z+=zo;postura(TVP&&!pt_&&t<0?sl_(.25,1.5,-t):0,zo);head.position.copy(h);")
corta(" arms.forEach((m,i)=>between(m,TVP?","\n return h}"," brazos(ha,dir);")
# el golpe visto desde fuera: arriba, las manos suben y el codo de atrás se dobla; en el final, el palo acaba detrás de la espalda
R("addScaledVector(D0,(RAD-.62)*Math.cos(t*1.42)).add(V(0,0,(RAD-.62)*Math.sin(t*1.42))):at(RAD,t)","addScaledVector(D0,(RAD-.62)*Math.cos(t*(1.42+fn*.72))).add(V(0,0,(RAD-.62)*Math.sin(t*(1.42+fn*.72)))):at(RAD,t)")
R("const h=TVP&&!pt_?at(.62,t)","const su=TVP&&!pt_?sl_(.45,1.5,t):0,fn=TVP&&!pt_?sl_(.55,1.7,-t):0,of=V(-.05*su-.10*fn,.17*su+.17*fn,-.04*su+.20*fn),h=TVP&&!pt_?at(.62,t)")
R("h.z+=REST;h.x+=lat;","if(TVP)h.add(of);h.z+=REST;h.x+=lat;")
R("const ha=at(.62,t*kA-lag),","const ha=at(.62,t*kA-lag).add(of),")
R("between(grip,g0,ha.clone().addScaledVector(dir,.08))","between(grip,g0,ha.clone().addScaledVector(dir,.060))")
# cabeza
corta("const tvH=new T.Group(),tvS=flat(","function tvMira(",P('cara.js'))
R("tvH.position.copy(tvN);tvH.quaternion.setFromRotationMatrix(M4.makeBasis(f,y,z))}","tvH.position.copy(tvN);tvH.position.z+=ZO;tvH.quaternion.setFromRotationMatrix(M4.makeBasis(f,y,z));pelo()}")
R("/* giro de hombros sobre el eje de la espalda; brazos y cabeza van con él */\n","") if s.count("/* giro de hombros sobre el eje de la espalda; brazos y cabeza van con él */\n") else None
# lo que se ve en cada momento
R("torso.visible=tvH.visible=tvS.visible","torso.visible=pel.visible=tvH.visible=tvS.visible",3)
R("torso.visible=w;[hands,grip,...arms,...shoes].forEach(o=>o.visible=w);stage.visible=!w;tvH.visible=w&&eqOn();","torso.visible=pel.visible=w;[hands,grip,...arms,...shoes,fal].forEach(o=>o.visible=w);stage.visible=!w;tvH.visible=w;")
R("body.remove('gear');torso.visible=false;[hands,grip,...arms,...shoes].forEach(o=>o.visible=true);","body.remove('gear');torso.visible=pel.visible=false;[hands,grip,...arms,...shoes,fal].forEach(o=>o.visible=true);")
R("if(eqOn()){l.y=.89;tvCara();tvH.position.copy(tvN);tvH.rotation.set(0,Math.sin(clock*.6)*.22,-.10)}}","l.y=.89;tvCara();tvH.position.copy(tvN);tvH.position.z+=ZO;tvH.rotation.set(0,Math.sin(clock*.6)*.22,-.10);pelo()}")
# ropa: opciones de cada uno
corta(" SW=['#fffdf6','#23282e',","const stC={},flyOf=",P('ropa.js'))
corta("const eqRopa=()=>{const M=cfg.ch;","function eqUI(){",'''const eqRopa=()=>{const M=cfg.ch;return ropaL().map(([r,n,k,c,o,p])=>`<div class="wr" data-r="${r}"><span${o.length&&p.length?'':' style="grid-column:1;margin:0"'}>${n}</span>${o.length?`<div class="sg">${o.map(([t,i])=>esc(t,`data-w="${k}" data-v="${i}"`,(M[k]||0)===i)).join('')}</div>`:''}${p.length?`<div class="dots">${p.map(i=>{const q=typeof i==='number'?SW[i]:i;return`<button type="button" data-w="${c}" data-v="${q}" style="background:${q}" aria-label="Color ${q}" aria-pressed="${(M[c]||(c==='hc'?PELO:''))===q}"></button>`}).join('')}</div>`:''}</div>`).join('')};
''')
R("else if(d.w){cfg.ch[d.w]=/^[zptg]$/.test(d.w)?+d.v:d.v;","else if(d.w){chPon(d.w,d.v);")
# el panel de siempre (el de la app de iPhone): por partes, para que quepa el muñeco entero
R("if(w)$('eqW').innerHTML=eqRopa();","if(w){$('eqW').innerHTML=`<div class=\"sg eqRg\">${[['yo','Tú'],['t',LX('Arriba','Top')],['p',cfg.ch.p===2?'Falda':'Pantalón'],['g','Guante'],['z','Zapatos']].map(([q,t])=>esc(t,`data-rg=\"${q}\"`,q===eqRg)).join('')}</div>`+eqRopa();$('eqW').querySelectorAll('.wr').forEach(e=>e.hidden=eqRg==='yo'?!/[xhs]/.test(e.dataset.r):e.dataset.r!==eqRg)}")
R("function eqUI(){","let eqRg='yo';function eqUI(){")
R("if(d.g){tock();eqShow(d.g)}","if(d.g){tock();eqShow(d.g)}else if(d.rg){tock();eqRg=d.rg;eqUI()}")
R("[0,(H-q.top)/2-(GE==='ropa'?18:26)]}","[0,(H-q.top)/2-26];if(GE==='ropa'){const h=land?H-30:Math.max(140,q.top-92);geD=1.98/(land?.611:.849)/(h/H);if(!land)geK=[0,H/2-(82+h/2)]}}")
R('</style><!-- valderrama-2 -->','''/* ropa en el panel de la app (29 dic, parche 137) */
.eqRg{display:grid;grid-auto-flow:column;grid-auto-columns:auto;border:2.5px solid var(--ink);border-radius:14px;overflow:hidden}.eqRg button{border:0;background:#fff;height:40px;padding:0 4px;font:800 13.5px/1 Nunito,sans-serif;color:var(--ink);cursor:pointer}.eqRg button+button{border-left:2.5px solid var(--ink)}.eqRg [aria-pressed=true]{background:var(--sun)}.wr[hidden]{display:none}.wr:has(.sg>:nth-child(3)){grid-template-columns:1fr;gap:9px}.wr:has(.sg>:nth-child(3)) .dots{justify-content:space-around}
</style><!-- valderrama-2 -->''')
R('var D={','var D={"Tú": "You", "Arriba": "Top", ') if '"Arriba": ' not in s else None
R("eqLay,eqRopa,re:eqRe,","eqLay,eqRopa,chPon,gorro,telaFalda,malla,cr,az,tramo,osc,re:eqRe,")
R("q.src='equipo/'+f+'.js?v=8'","q.src='equipo/'+f+'.js?v=9'")
R('var D={','var D={"Persona": "Player", "Chico": "Guy", "Chica": "Girl", "Pelo": "Hair", "Coleta": "Ponytail", "Moño": "Bun", "Melena": "Bob", "Rizado": "Curly", "Rapado": "Buzz cut", "Falda": "Skirt", "Falda y pantalón": "Skirt and pants", "Sin mangas": "Sleeveless", ')
open(f,'w',encoding='utf-8').write(s);print('ok',len(s))
