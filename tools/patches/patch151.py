# Parche 151: los colegas, con su personaje y pegando; y la partida entera en repetición, de todos los jugadores, por hoyos o del tirón.
# Uso: python3 patch151.py index.html
import sys,os
f=sys.argv[1];s=open(f,encoding='utf-8').read();D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'p151/')
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
# el personaje de otro: TVX es su ficha mientras se ve su golpe
R("CHM=()=>avOn()?AVA.M():","CHM=()=>TVX||(avOn()?AVA.M():");R("EQN.ropa():cfg.ch;","EQN.ropa():cfg.ch);let TVX=null;")
# en vivo: la cola de golpes de los demás se ve con las cámaras de la tele
R("if(!L.length){done();return}\n RP={L,","if(!L.length){done();return}\n if(vivo(L,done))return;\n RP={L,")
R("RP=null;pts=[];trU.o.value=0;frBalls()","RP=null;pts=[];trU.o.value=0;frBalls()")
i=s.index("/* nombres junto a las bolas de los demás mientras apuntas */");s=s[:i]+open(D+'partida.js',encoding='utf-8').read()+s[i:]
# motor de televisión: quién pega, colores y trozos nuevos
R("if(q.ty==='golpe'){const c=q.c=tvRec(","if(q.ty==='golpe'){tvViste(q.j);const c=q.c=tvRec(")
R("q.dur=c.dur;tvShot(c,1);if(q.o.k===undefined);}","q.dur=c.dur;if(q.vivo)q.dur=c.T+(c.in?1.2:.85);tvShot(c,1);if(q.j)trU.c.value.set(q.j.col)}")
R("if(q.ty==='ave'){const s=q.o.r[0],","if(q.multi)tvMulti(q);else if(q.ty==='ave'){const s=q.o.r[0],")
R("else if(q.ty==='ave'){ /* recorrido de cada golpe */","else if(q.multi||q.ty==='cla')ptRot(x,OW,OH,q,t,C,z,{u,ink,F,pop,pill,out,at});\n else if(q.ty==='ave'){ /* recorrido de cada golpe */")
R("a_=q.t.t,b_=LX('Hoyo ','Hole ')","a_=q.j?q.j.n:q.t.t,b_=(q.j&&q.t.t?q.t.t+' · ':'')+LX('Hoyo ','Hole ')")
R("pill(14*u,14*u,w,64*u,'#ffc93c');x.fillStyle=ink;F(n);x.fillText(a_,32*u,44*u)","pill(14*u,14*u,w,64*u,q.j?q.j.cf:'#ffc93c');x.fillStyle=ink;F(n);x.fillText(a_,32*u,44*u)")
R("out(LX('Tu vuelta','Your round'),0,0,54,'#ffc93c')","out(z.tit||LX('Tu vuelta','Your round'),0,0,z.tit?44:54,'#ffc93c')")
R("const nm=(cfg.nom||cfg.me&&cfg.me.name||'').slice(0,18)","const nm=z.sub||(cfg.nom||cfg.me&&cfg.me.name||'').slice(0,18)")
R("function tvSig(){const o=TV;if(!o)return;o.i++;","function tvSig(){const o=TV;if(!o)return;{const a=o.z.L[o.i];if(a&&a.ya)a.ya()}o.i++;")
R("if(!q){tvEnd();return}o.wait=1;const mine=o.i;","if(!q){tvEnd();return}o.wait=1;const mine=o.i;$('tvX').textContent=o.vivo?LX('Saltar todos','Skip all'):LX('Cerrar','Close');")
R("function tvEnd(){const o=TV;if(!o||o.fin)return;o.fin=1;","function tvEnd(){const o=TV;if(!o||o.fin)return;o.fin=1;if(o.vivo){o.fin_();return}")
R("$('tvC').getContext('2d').clearRect(0,0,9e3,9e3);tvFuera();hBlob.visible=true;body.remove('tv');","$('tvC').getContext('2d').clearRect(0,0,9e3,9e3);tvViste(0);tvFuera();hBlob.visible=true;body.remove('tv');")
R("fin:()=>{TV=null;kMap=0;tvFuera();","fin:()=>{TV=null;kMap=0;tvViste(0);tvFuera();")
R("S.ph=ph;if(v){menu();openCard(1)}else tvCasa(o)}})}","S.ph=ph;if(z.casa)z.casa(o);else if(v){menu();openCard(1)}else tvCasa(o)}})}")
R("h:LX('Creando el vídeo de tu vuelta','Making the video of your round')","h:z.tit?LX('Creando el vídeo','Making the video'):LX('Creando el vídeo de tu vuelta','Making the video of your round')")
R("h2:LX('Tu vuelta','Your round'),txt:LX(","h2:z.tit||LX('Tu vuelta','Your round'),txt:z.txt||LX(")
R("FN:'Golfinger-vuelta.mp4'","FN:z.tit?'Golfinger-partida.mp4':'Golfinger-vuelta.mp4'")
R("o.t+=dt;const t=o.t;tee.visible=false;hBlob","{const c=q.ty==='golpe'&&q.c,F=c?c.T-c.th:0;o.t+=dt*(c&&q.j&&o.t>c.th&&o.t<c.T?Math.max(1,F/(q.vivo?3.2:4.2)):1)}const t=o.t;tee.visible=false;hBlob")
R("o.i!==mine)return;o.t=0;","o.i!==mine)return;o.t=q.vivo?.3:0;")
R("v:K_.g.id,p:clamp(c.pw,.15,1)","v:K_.g.son||K_.g.id,p:clamp(c.pw,.15,1)")# con las marcas, los putts de las repeticiones no sonaban
R("S.ph='end';body.add('tv');body.remove('menu');tvFam()","S.ph='end';body.add('tv');body.remove('menu','cmp');tvFam()")
# las listas también tienen .entries: desde el 29 de diciembre los golpes de los demás y los audios de la partida fallaban al llegar
R("const L=j.entries?[j]:","if(Array.isArray(j))return j;const L=j.entries?[j]:")
R("FCOLS=['#3f8fe0','#ffc93c','#b06be0','#ff8a3c','#2fb7b0','#f06aa0','#8a5a3c','#3fa05a']","FCOLS=['#3f8fe0','#ff7a4d','#8fe06a','#b06be0','#2fb7b0','#f06aa0','#8a5a3c','#3fa05a']")# el amarillo queda para ti
R("!TV&&RD.rec&&RD.rec.length>0","!TV&&(RD.rec&&RD.rec.length>0||MT&&ME()&&FR.length>0)")
R("if(S.ph==='intro'||S.ph==='end'){flyCam();","if(S.ph==='intro'||S.ph==='end'){if(S.ph==='end')srUI();flyCam();")# el botón «Repetición» del final del hoyo no llegaba a salir
# botones
R("<div id=\"mhB\"></div><div class=\"cta\">","<div id=\"mhB\"></div>${ptPuede(m,jug)?`<button type=\"button\" class=\"pill ptV\" data-ptv>${icoS('graba',26)}<span>${LX('Ver la repetición','Watch the replay')}</span></button>`:''}<div class=\"cta\">")
R("q.querySelector('.go').onclick=()=>{tock();clearInterval(mbT);unbox()};pinta()});\n const ve=","q.querySelector('.go').onclick=()=>{tock();clearInterval(mbT);unbox()};const pv=q.querySelector('[data-ptv]');if(pv)pv.onclick=()=>{clearInterval(mbT);ptMenu(m)};pinta()});\n const ve=")
R("$('eRv').onclick=()=>{tock();tvEste()};","$('eRv').onclick=()=>{tock();if(MT&&ME()&&FR.length)ptMenu(MT,HN);else tvEste()};")
R("/* insignias del perfil */",".ptV{display:flex;align-items:center;justify-content:center;gap:9px;width:100%;min-height:52px;font:800 17px/1 Nunito,sans-serif;margin:10px 0 2px}.ptH{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px;margin:4px 0 2px}#bxI .ptH button{min-height:46px;padding:0;font-size:19px}.ptT{margin:6px 0 0;font:800 15px/1.2 Nunito,sans-serif;text-align:left}\n/* insignias del perfil */")
R('window.lab={get TV(){return TV},','window.lab={get TV(){return TV},ptMenu,ptVe,ptLista,ptBaja,vivo,replay,tvSig,tvEnd,mBox,watch,aspTrae,aspManda,setFR:v=>{FR=v;frK="t";frBalls()},')
open(f,'w',encoding='utf-8').write(s)
