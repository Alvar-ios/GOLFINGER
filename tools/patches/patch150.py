# Parche 150: «Tu jugador» y los niveles, para todos; más piezas con candado y camino de niveles; aspecto y nivel en el servidor; HUD nuevo como opción de Ajustes.
# Uso: python3 patch150.py index.html equipo/nivel.js equipo/avatar.js equipo/avatar-ui.js
import sys,re
def abre(f):return open(f,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
f=sys.argv[1];s=abre(f)
R("p3:0,hu:0,cu:0,bo:0,ni:0}","p3:0,hu:1,cu:window.GAPP?0:1,bo:0,ni:window.GAPP?0:1}")
s,n=re.subn(r"const PRUL=\[\['ni',.*?\],\['bo',","const PRUL=[['bo',",s,count=1,flags=re.S);assert n==1
s,n=re.subn(r"\['cu','Tu jugador',[^\]]*\],","",s);assert n==1
s,n=re.subn(r"\['hu','HUD nuevo',[^\]]*\],","",s);assert n==1
i=s.index("&&PRU.ni)PRU.cu=PRU.bo=1;");j=s.rindex(";",0,i);print('quito:',s[j+1:i+26]);s=s[:j+1]+s[i+len("&&PRU.ni)PRU.cu=PRU.bo=1;"):]
# ---------- HUD: opción
R("const HU=()=>pru('hu')","const HU=()=>!!+cfg.hun")
R("...(pru('hu')?[[LX('Abierta, cerrada'","...(HU()?[[LX('Abierta, cerrada'")
R('''    <div class="rw"><span>Datos en pantalla</span><div class="seg" data-k="hud">''','''    <div class="rw"><span>HUD</span><div class="seg" data-k="hun"><button type="button" value="0">Clásico</button><button type="button" value="1">Nuevo</button></div></div>
    <div class="rw" id="rwD"><span>Datos en pantalla</span><div class="seg" data-k="hud">''')
R("document.body.classList.toggle('all',TD());","document.body.classList.toggle('all',TD());$('rwD').hidden=HU();if(document.body.classList.contains('hu')!==HU())setTimeout(()=>huVe());")
# ---------- el editor entra con el juego parado, y avisa la primera vez
R("if(window.AVA&&AVA.listo&&on!==AVA.on){","if(window.AVA&&AVA.listo&&on!==AVA.on){if(!eqCalma()){clearTimeout(avPon.w);avPon.w=setTimeout(avPon,400);return}")
R("q.src='equipo/'+f+'.js?v=4'","q.src='equipo/'+f+'.js?v=5'");R("equipo/nivel.js?v=3'","equipo/nivel.js?v=4'")
R("$,hcp:()=>meUI.h,publicado","$,PREM,trPts,hcp:()=>meUI.h,publicado")
R("$('bAv').onclick=()=>{tock();","const avNu=()=>{const b=$('bAv');let e=b.querySelector('.nu');if(cfg.avV||!pru('cu')){if(e)e.remove();return}if(!e){e=document.createElement('i');e.className='nu';b.append(e)}e.textContent=LX('Nuevo','New')};setTimeout(avNu);$('bAv').onclick=()=>{tock();if(!cfg.avV){cfg.avV=1;save();avNu()}")
# ---------- aspecto y nivel en el servidor: se guardan al cambiar y vienen al entrar en otro móvil
R("const NVO=()=>window.NIVEL&&NIVEL.on;","""const NVO=()=>window.NIVEL&&NIVEL.on;
/* aspecto y nivel en el servidor (golf.looks). cfg.avS: la huella de lo último que quedó igual en los dos sitios. Si aquí no ha cambiado nada, manda lo del servidor; del nivel, siempre el que más puntos lleva, con las piezas de los dos */
const aspH=()=>{const s_=JSON.stringify([cfg.av,cfg.nv]);let h=7;for(let i=0;i<s_.length;i++)h=h*31+s_.charCodeAt(i)|0;return h+':'+s_.length};let aspO='',aspT=0;
async function aspTrae(){const yo=ME();if(!yo||!avOn()||!NVO()||aspO===yo)return;aspO=yo;try{const o=await api('look_get',{p_code:yo});if(ME()!==yo)return;let c=0;if(o.av&&(cfg.avS==null||cfg.avY!==yo||cfg.avS===aspH())){AVA.nuevo(o.av);c=1}if(o.nv&&o.nv.z===cfg.nv.z&&NIVEL.junta(o.nv))c=1;
  if(c){save();if(eqCalma()){setN='';refit();tvHk='';premPon()}NIVEL.pinta()}cfg.avY=yo;aspManda(1)}catch(e){aspO='';aspT=Date.now()+6e4}}
async function aspManda(ya){const yo=ME();if(!yo||aspO!==yo||!avOn()||!NVO())return;const h=aspH();if(h===cfg.avS)return;if(ya!==1&&Date.now()<aspT)return;aspT=Date.now()+15e3;const{o:_o,...nv}=cfg.nv;try{await api('look_put',{p_code:yo,p_av:cfg.av,p_nv:nv});cfg.avS=h;save()}catch(e){aspT=Date.now()+12e4}}
setInterval(()=>{if(document.hidden||S.ph==='fly'||S.ph==='hit')return;if(ME()&&aspO!==ME()){if(Date.now()>aspT)aspTrae()}else aspManda()},5000);document.addEventListener('visibilitychange',()=>{if(document.hidden)aspManda(1)});""")
R("/* insignias del perfil */","#bAv .nu{position:absolute;top:-9px;right:-5px;padding:4px 8px;border-radius:10px;background:#ff5a3c;color:#fffdf6;border:2.5px solid var(--ink);font:800 12px/1 Nunito,sans-serif;font-style:normal}#bAv .bub+.nu,#bAv .nu+.bub{top:auto;bottom:-8px}\n/* insignias del perfil */")
open(f,'w',encoding='utf-8').write(s)
# ---------- niveles
f=sys.argv[2];s=abre(f)
R("En modo pruebas: pru('ni').","Para todos desde el 1 de enero de 2027, sin las bolas de marca; en la app de iPhone, apagado.")
R("   Lo llama avPon","   Camino (LV): piezas que se abren solas al llegar a un nivel, sin regalo: calcetines, dos guantes, nombre en la espalda, marca en la bola y pieles de colores.\n   Lo llama avPon")
R("ce:'anime gato bizco estrella corazon equis espiral'","ce:'anime gato bizco estrella corazon equis espiral cansado enfado sorpresa guino'")
R("ce:'rayo uni'","ce:'rayo uni corte sube'");R("ce:'lengua paletas colmillo'","ce:'lengua paletas colmillo beso silba onda'");R("ce:'pintura estrellas corazones crema elfo'","ce:'pintura estrellas corazones crema elfo cicatriz tirita'")
R("b:{r:'',v:'',li:''}},","b:{r:'',v:'',li:''},cs:{r:'q.d',v:'piernas',li:'0'},gu:{r:'g.n',v:'manos',li:'0 1'},pi:{r:'s',v:'busto',li:''},tn:{r:'t.n',v:'espalda',li:''},on:{r:'o.n',v:'',li:''}},\n LV={'cs:1':2,'tn:1':4,'gu:2':6,'on:1':7,'cs:2':8,'pi:#9fd873':10,'cs:3':12,'pi:#7cc4f0':14,'pi:#c79bf0':16,'pi:#ff9fb6':18,'pi:#c9d1d6':24,'pi:#ffc93c':30},")
R("b:['Bola','Ball']};","b:['Bola','Ball'],cs:['Calcetines','Socks'],gu:['Guantes','Gloves'],pi:['Piel','Skin'],tn:['Espalda','Back'],on:['Bola','Ball']};")
R("const RK={'p.d':'d','a.se':'e'}","const RK={'p.d':'d','a.se':'e','o.d':'b'}");R("s.r==='o.d'||s.r==='o.es'?0:RK[s.r]","s.r==='o.d'||s.r==='o.es'||s.r==='g.n'?0:RK[s.r]")
R("for(const[v,n]of E.ES)if(v)P['s:'+v]={q:'s',v,n};","for(const[v,n]of E.ES)if(v)P['s:'+v]={q:'s',v,n};\nfor(const[i,v,a,b]of[['cs:1',1,'De rayas','Striped'],['cs:2',2,'De rombos','Argyle'],['cs:3',3,'De vichy','Gingham'],['gu:2',2,'Los dos guantes','Both gloves'],['tn:1','TÚ 7','Nombre y número','Name and number'],['on:1','7','Tu marca','Your mark'],['pi:#9fd873',0,'Verde','Green'],['pi:#7cc4f0',0,'Azul','Blue'],['pi:#c79bf0',0,'Morada','Purple'],['pi:#ff9fb6',0,'Rosa','Pink'],['pi:#c9d1d6',0,'De plata','Silver'],['pi:#ffc93c',0,'De oro','Gold']])P[i]={q:i.slice(0,2),v:v||i.slice(3),n:[a,b]};\nconst BOn=()=>window.BOLAS&&BOLAS.on;")
R("const RA=i=>CT[i]","const RA=i=>LV[i]?LV[i]>=18?2:LV[i]>=10?1:0:CT[i]")
R("{z:2,x:0","{z:3,x:0")
R("abierta=i=>!P[i]||!!N().g[i]||!!(DT[i]&&ganados()[DT[i]]),idDe=(r,v)=>RK[r]?RK[r]+':'+v:''","abierta=i=>!P[i]||!!N().g[i]||!!(DT[i]&&ganados()[DT[i]])||!!LV[i]&&nivel(N().x)>=LV[i],idDe=(r,v)=>r==='o.d'&&BOn()?'':r==='t.n'||r==='o.n'?v?RK[r]+':1':'':RK[r]?RK[r]+':'+v:''")
R("Object.keys(P).filter(i=>!DT[i]&&!abierta(i)","Object.keys(P).filter(i=>!DT[i]&&!LV[i]&&!abierta(i)")
R("const pon=(a,p)=>{const o=K[p.q];if(p.q==='b')return;","const pon=(a,p)=>{const o=K[p.q];if(p.q==='b'){a.o.d=p.v;if(E.BN[p.v])[a.o.k,a.o.a]=E.BN[p.v];return}if(p.q==='cs'){if(a.q.c<1)a.q.c=2;if(a.p.c===0||a.p.c===4)a.p.c=1;a.p.m=''}if(p.q==='tn'){a.t.m='';if(a.t.n)return}if(p.q==='on'&&a.o.n)return;")
R("if(p.q==='s'){E.est(el,p.v);return}","if(p.q==='s'){E.est(el,p.v);return}if(p.q==='on'){const c=document.createElement('canvas');c.width=c.height=120;const x=c.getContext('2d');x.fillStyle='#fff';x.strokeStyle=INK;x.lineWidth=7;x.beginPath();x.arc(60,60,46,0,7);x.fill();x.stroke();x.fillStyle=INK;x.font='34px \"Lilita One\",Nunito,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('ABC',60,63);el.replaceChildren(c);return}")
R("if(p.q==='b'){if(window.BOLAS&&BOLAS.on)BOLAS.dis(p.v);return}","if(p.q==='b'&&BOn()){BOLAS.dis(p.v);return}")
R("if(CT[i]>cat()){tone","if(LV[i]){tone(300,240,.08,.10,'triangle');toast(L2(TI[P[i].q])+': '+L2(P[i].n),LX(`Se abre en el nivel ${LV[i]}. Vas por el ${nivel(N().x)}.`,`Opens at level ${LV[i]}. You are on ${nivel(N().x)}.`),3000);return 0}if(CT[i]>cat()){tone")
R("if(!q||q==='b')continue;","if(!q||q==='b'&&BOn())continue;if(q==='tn'||q==='on'){const w=r.split('.');if(a[w[0]].n&&!abierta(q+':1')){f.push(q+':1');a[w[0]].n=''}continue}")
# hoja: lo próximo del camino
R(" <section><h3><span>${LX('Tu colección'"," ${cam.length?`<section><h3><span>${LX('Lo próximo del camino','Next on the road')}</span></h3><div class=\"nvM\">${cam.map(i=>`<div><i data-nm=\"${i}\"></i><small><b>${LX('Nivel','Level')} ${LV[i]}</b><br>${L2(TI[P[i].q])}</small></div>`).join('')}</div></section>`:''}\n <section><h3><span>${LX('Tu colección'")
R("sg=ca?CA[ca][1]:0;","cam=Object.keys(LV).filter(i=>!abierta(i)).sort((a,b)=>LV[a]-LV[b]).slice(0,4);")
# al subir de nivel, lo que se abre
R("</small>`:''}${nue>0?`<p>","</small>`:''}${Object.keys(LV).filter(i=>LV[i]>a&&LV[i]<=b.n).map(i=>`<small class=\"nvQ\" style=\"--r:#2f8f2c\">${LX('Se abre: ','Unlocked: ')}${L2(TI[P[i].q])}, ${L2(P[i].n).toLowerCase()}</small>`).join('')}${nue>0?`<p>")
# siembra: quien ya tenía estelas de los trofeos las conserva
R("cfg.nv.z!==2","cfg.nv.z!==3")
R("const a=JSON.parse(JSON.stringify(E.A));for(const i of limpia(a))o.g[i]=1;save()}","const a=JSON.parse(JSON.stringify(E.A));for(const i of limpia(a))o.g[i]=1;if(k.PREM)for(const q of k.PREM)if(q[0]==='es'&&q[1]>2&&q[3]<=k.trPts()&&P['s:'+q[1]])o.g['s:'+q[1]]=1;save()}")
R("window.NIVEL={get on(){return on},","""/* junta lo de este móvil con lo del servidor: manda el que más puntos lleva y se suman las piezas. Devuelve 1 si ha cambiado algo aquí */
function junta(s){const o=N();if(!s||typeof s.x!=='number')return 0;const g={...s.g,...o.g},n0=Object.keys(o.g).length,hb=[s.hb,o.hb].filter(v=>typeof v==='number');let c=Object.keys(g).length>n0;if(s.x>o.x){cfg.nv={...N(),...s,o:0};c=1}cfg.nv.g=g;if(hb.length)cfg.nv.hb=Math.min(...hb);cfg.nv.ct=Math.max(s.ct||0,o.ct||0);return c?1:0}
window.NIVEL={get on(){return on},junta,LV,""")
open(f,'w',encoding='utf-8').write(s)
# ---------- editor: candados en calcetines, piel, nombre y marca; estela heredada
f=sys.argv[3];s=abre(f)
R("||[])[4]||'#ffffff';return a}","||[])[4]||'#ffffff';const e_=k.PREM.find(q=>q[0]==='es'&&q[1]===(cfg.es||0));if(e_){if(e_[1]>2)a.o.es=e_[1];else a.o.ek=e_[4]}return a}")
R("EN PRUEBAS (interruptor «cu»). ","Para todos desde el 1 de enero de 2027. ")
open(f,'w',encoding='utf-8').write(s)
f=sys.argv[4];s=abre(f)
R("else if(s.pal)H=`<div class=\"avPi\">${s.p.map(q=>`<button type=\"button\" data-pi=\"${q}\" style=\"background:${q}\" aria-label=\"${q}\" aria-pressed=\"${q===lee(s.pal)}\"></button>`)","else if(s.pal)H=`<div class=\"avPi\">${s.p.map(q=>{const z=cerr(s.pal,q);return`<button type=\"button\" data-pi=\"${q}\" style=\"background:${q}\" aria-label=\"${q}\" aria-pressed=\"${q===lee(s.pal)}\" class=\"${z?'lk':''}\">${z?NIVEL.can(z):''}</button>`})")
R("else if(s.txt){const[r,n,a,b]=s.txt;H=","else if(s.txt&&cerr(s.txt[0],1)){const i=cerr(s.txt[0],1);H=`<div class=\"avLk\">${NIVEL.can(i)}<p><b>${LX('Se abre en el nivel '+NIVEL.LV[i],'Opens at level '+NIVEL.LV[i])}</b><small>${L2(s.txt[2])}</small></p><button type=\"button\" class=\"pill\" data-x=\"n\">${LX('Ver mi nivel','See my level')}</button></div>`}\n else if(s.txt){const[r,n,a,b]=s.txt;H=")
R("s.r2[1].map(([i,a,b])=>ofe(i,LX(a,b),w===i,'data-o2')).join('')","s.r2[1].map(([i,a,b])=>{const z=cerr(s.r2[0],i);return ofe(i,LX(a,b),w===i,'data-o2',z?'lk':'',z?NIVEL.can(z):'')}).join('')")
R("else if(d.pi){antes()","else if(d.pi&&NVc(s.pal,d.pi))return;\n else if(d.pi){antes()");R("else if(d.o2!==undefined){antes()","else if(d.o2!==undefined&&NVc(s.r2[0],+d.o2))return;\n else if(d.o2!==undefined){antes()")
R("const VI={cara:","const cerr=(r,v)=>window.NIVEL&&NIVEL.on?NIVEL.cerrada(r,v):'';\nconst VI={cara:")
i=s.index(".avPi");s=s[:i]+".avLk{display:flex;align-items:center;gap:12px;padding:6px 4px}.avLk .cn{position:static!important;flex:none}.avLk p{margin:0;flex:1;display:grid;gap:3px;font:700 15px/1.25 Nunito,sans-serif}.avLk small{font-size:13.5px}.avLk .pill{padding:0 14px;min-height:44px;font:800 14px/1 Nunito,sans-serif}.avPi button{position:relative}.avPi button.lk .cn{position:absolute;right:-5px;top:-5px;width:22px;height:22px;display:grid;place-items:center;border-radius:8px;background:#fffdf6;border:2px solid #16324a;box-sizing:border-box}\n"+s[i:]
R("todo:[.45,.905,1.0,.03]","espalda:[3.7,1.250,.330,.02],todo:[.45,.905,1.0,.03]");R("vi==='torso'||vi==='cuello'","vi==='torso'||vi==='espalda'||vi==='cuello'")
open(f,'w',encoding='utf-8').write(s)
