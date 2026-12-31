# Parche 145: niveles, rachas y regalos (modo pruebas, pru('ni')) y una sola bola por marca. Uso: python3 patch145.py index.html equipo/avatar-ui.js equipo/bolas.js
import sys,re
def abre(f):return open(f,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
f=sys.argv[1];s=abre(f)
# ---------- interruptor, descarga y ganchos
R("cu:0,bo:0}","cu:0,bo:0,ni:0}")
R("const PRUL=[","const PRUL=[['ni','Niveles, rachas y regalos','Jugar da puntos y sube de nivel. Cada nivel, un regalo a elegir entre tres piezas. Lo básico es libre y lo demás sale con candado en Jugador. Enciende también «Tu jugador» y «Bolas de marca».'],")
R("Siete bolas en Equipo, pestaña Bolas. Cada una vuela distinto, y se pueden personalizar con color, línea y tus iniciales.","Una por marca y la de siempre, en Equipo, pestaña Bolas. Cada una vuela distinto, y se pueden personalizar con color, dibujo, línea y tus iniciales.")
R("PRU[k]=PRU[k]?0:1;pruPon()","PRU[k]=PRU[k]?0:1;if(k==='ni'&&PRU.ni)PRU.cu=PRU.bo=1;pruPon()")
R("q.src='equipo/'+f+'.js?v=11'","q.src='equipo/'+f+'.js?v=12'");R("q.src='equipo/'+f+'.js?v=3'","q.src='equipo/'+f+'.js?v=4'")
R("XL});avPon()}))","XL});avPon()}))",1)
R("premPon();if(!on)bolaM.map=BMAP}}","premPon();if(!on)bolaM.map=BMAP}nivPon()}\n/* niveles, rachas y regalos: necesitan las piezas del editor */\nfunction nivPon(){const v=pru('ni')&&avOn()?1:0;if(v&&!window.NIVEL){if(nivPon.p)return;nivPon.p=1;const f=()=>{const q=document.createElement('script');q.src='equipo/nivel.js?v=1';q.onload=()=>{NIVinit({cfg,LX,LZ,num,save,tock,tone,toast,box,unbox,E:AVA,TRO,ganados,cuenta,copaI,$,publicado:()=>PRU_OK.ni});nivPon()};q.onerror=()=>{q.remove();setTimeout(f,4000)};document.head.append(q)};f();return}if(window.NIVEL)NIVEL.ponte(v)}\nconst NVO=()=>window.NIVEL&&NIVEL.on;")
R("function trHoyo(n,last){if(VLD(HN)||RND.ev)return;const k=n-HO.par,h=RD.h;","function trHoyo(n,last){$('eNv').hidden=true;if(VLD(HN)||RND.ev)return;const k=n-HO.par,h=RD.h;")
R("if(q<=0)suma('chalp');gcReto(q)}}trMira();save()}","if(q<=0)suma('chalp');gcReto(q)}}trMira();save();if(NVO())NIVEL.hoyo(k,n,last,RND.all&&RND.sc.length===18,!!MT)}")
R('<p id="eS"></p>','<p id="eS"></p><div id="eNv" hidden></div>')
# ---------- trofeos: con los niveles, cada uno da su pieza y los colores por puntos no salen
R("<small>${LZ(t[3])}</small></div>${ok?'<em>✓</em>'","<small>${LZ(t[3])}</small>${NVO()&&NIVEL.premio(t[0])?`<small class=\"trD\">${LX('Da','Gives')}: ${NIVEL.premio(t[0])}</small>`:''}</div>${ok?'<em>✓</em>'")
R("<h3 class=\"ph\">${LX('Tu bola','Your ball')}</h3>","${NVO()?`<button type=\"button\" class=\"pill\" style=\"width:100%;min-height:52px;margin-top:10px\" onclick=\"NIVEL.hoja()\">${LX('Tu nivel, racha y regalos','Your level, streak and gifts')}</button>`:`<h3 class=\"ph\">${LX('Tu bola','Your ball')}</h3>")
R("${PREM.filter(q=>q[0]==='es').map(sw).join('')}</div>\n","${PREM.filter(q=>q[0]==='es').map(sw).join('')}</div>`}\n")
R("<small>${sg?LX(`Con ${sg[3]}","<small>${NVO()?LX('Cada trofeo da su pieza','Each trophy gives its own piece'):sg?LX(`Con ${sg[3]}")
R("<style id=\"ui\">","<style id=\"ui\">.tro .trD{color:#8a5a00;font-weight:800}")
open(f,'w',encoding='utf-8').write(s)
# ---------- editor: candados
f=sys.argv[2];s=abre(f)
R("H=`<div class=\"avE${s.an?' dos':''}\">${s.ops.map(([i,a,b])=>ofe(i,LX(a,b),!M&&(s.multi?v.includes(i):v===i))).join('')}</div>`;","const NV=window.NIVEL&&NIVEL.on,ce=i=>NV?NIVEL.cerrada(s.r,i):'',op=NV?[...s.ops.filter(q=>!ce(q[0])),...s.ops.filter(q=>ce(q[0]))]:s.ops;/* primero lo que se tiene */\n  H=`<div class=\"avE${s.an?' dos':''}\">${op.map(([i,a,b])=>{const z=ce(i);return ofe(i,LX(a,b),!M&&(s.multi?v.includes(i):v===i),'data-o',z?NIVEL.de(z)?'lk ws':'lk':'',z?NIVEL.can(z):'')}).join('')}</div>`;")
R("ofe=(v,n,on,att='data-o',cl='')=>`<button type=\"button\" class=\"avI ${cl}\" ${att}=\"${h_(v)}\" aria-pressed=\"${!!on}\"><i></i><small>${n}</small></button>`","ofe=(v,n,on,att='data-o',cl='',mas='')=>`<button type=\"button\" class=\"avI ${cl}\" ${att}=\"${h_(v)}\" aria-pressed=\"${!!on}\"><i></i>${mas}<small>${n}</small></button>`")
R(" else if(d.o!==undefined){const op=s.ops.find(q=>String(q[0])===d.o)[0];antes();"," else if(d.o!==undefined&&NVc(s.r,s.ops.find(q=>String(q[0])===d.o)[0]))return;\n else if(d.o!==undefined){const op=s.ops.find(q=>String(q[0])===d.o)[0];antes();")
R("else if(d.cj){antes();E.nuevo(conj(CJ[+d.cj]));","else if(d.cj){const a=conj(CJ[+d.cj]);if(NVf(a))return;antes();E.nuevo(a);")
R("else if(d.mi){antes();E.nuevo(JSON.parse(JSON.stringify(cfg.avl[+d.mi].a)));","else if(d.mi){const a=JSON.parse(JSON.stringify(cfg.avl[+d.mi].a));if(NVf(a))return;antes();E.nuevo(a);")
R("E.nuevo(azar());","const a=azar();if(window.NIVEL)NIVEL.limpia(a);E.nuevo(a);")
R("/* ---------- Toques ---------- */","""/* ---------- Candados ---------- lo que aún no se tiene no se pone: se apunta para el próximo regalo o dice qué trofeo lo da */
const NVc=(r,v)=>{const i=window.NIVEL?NIVEL.cerrada(r,v):'';if(!i)return 0;if(NIVEL.toca(i))pinta(1);return 1},NVf=a=>{const f=window.NIVEL?NIVEL.limpia(a):[];if(!f.length)return 0;tone(300,240,.08,.10,'triangle');toast(LX(f.length===1?'Te falta una pieza':`Te faltan ${f.length} piezas`,f.length===1?'One piece missing':`${f.length} pieces missing`),f.map(NIVEL.nom).join(', ')+'.',3400);return 1};
/* ---------- Toques ---------- */""")
R("else if(d.cj)pide(0,conj(CJ[+d.cj]),'todo',el);","else if(d.cj){const a=conj(CJ[+d.cj]);pide(0,a,'todo',el);if(window.NIVEL&&NIVEL.limpia(JSON.parse(JSON.stringify(a))).length&&!b.querySelector('.cn')){b.classList.add('lk');el.insertAdjacentHTML('afterend',NIVEL.can(''))}}")
R("<div id=\"avG\"></div>\n","<button type=\"button\" id=\"avNv\" class=\"pill\" data-x=\"n\" hidden></button><div id=\"avG\"></div>\n")
R(" else if(d.x==='u'){"," else if(d.x==='n'){tock();NIVEL.hoja()}\n else if(d.x==='u'){")
R("Object.assign(E,{TABS,","/* lo que usa nivel.js; puesto, para cuando se pone una pieza desde fuera */\nObject.assign(E,{est,esc,visto,puesto(){if(abierta){hecho();pinta(1)}else{E.toca();k.premPon();save()}},TABS,")
R("abierta=1;foc=null;pinta();mira();","abierta=1;foc=null;pinta();mira();if(window.NIVEL)NIVEL.pinta();")
open(f,'w',encoding='utf-8').write(s)
# ---------- bolas: una por marca, y los dibujos encima de cualquiera
f=sys.argv[3];s=abre(f)
s=re.sub(r"\n globo:\{.*|\n dardo:\{.*|\n toex:\{.*","",s);assert s.count('\n toe:{')==1
a=s.index(" fp5:{");b=s.index("\n",a)
s=s[:a]+" fp5:{n:['FP5','FP5'],m:'finger',t:['La más larga. Y la que más se tuerce.','The longest. Also the most crooked.'],c:'#2b8fe0',f:{v:1.02,la:0,sl:.94,sw:.98,cur:1.18,wd:.97,pl:1}},"+s[b:]
R("wd:.96,pl:1}}, KS" if "wd:.96,pl:1}}, KS" in s else "wd:.96,pl:1}},\n KS","wd:.96,pl:1}}},\n KS") if "wd:.96,pl:1}}}" not in s else None
R("({k:'#ffffff',l:'1',n:'',...bl().p[id]})","({k:'#ffffff',l:'1',n:'',d:'',...bl().p[id]}),hayD=()=>window.AVA&&AVA.BO,DIS=()=>hayD()?Object.keys(AVA.BO).filter(d=>!/^(clasica|lisa|linea)$/.test(d)):[],COL=d=>AVA.BN[d]||0,candado=d=>window.NIVEL&&NIVEL.on&&!NIVEL.abierta('b:'+d)")
R("x.fillStyle=o.k;x.fillRect(0,0,w,h);\n","x.fillStyle=o.k;x.fillRect(0,0,w,h);const dd=o.d&&hayD()&&AVA.BO[o.d]&&!candado(o.d)?o.d:'';if(dd){const z=COL(dd);x.save();AVA.BO[dd][1](x,w,h,o.k,z?z[1]:lum(o.k)>.45?c:'#fffdf6');x.restore()}\n")
R("for(const X of[0,w*.5,w]){x.fillStyle=c;if(o.l==='1')","for(const X of[0,w*.5,w]){x.fillStyle=c;if(dd);else if(o.l==='1')")
R("o.l==='0'?h*.5+2:","dd||o.l==='0'?h*.5+2:")
R(" if(q.m)for(const X of[w*.25,w*.75]){"," /* con dibujo, el nombre baja para no taparlo */\n if(q.m&&dd)for(const X of[w*.25,w*.75])txt(x,L2(q.n),X,h*.76,24,110,c,o.k);else if(q.m)for(const X of[w*.25,w*.75]){")
R("return[id,o.k,o.l,o.n,cfg.lang]","return[id,o.k,o.l,o.n,o.d&&!candado(o.d)&&hayD()?o.d:'',cfg.lang]")
R("const cara=(el,id)=>{const c=document.createElement('canvas');c.width=512;c.height=256;pinta(c.getContext('2d'),512,256,id);","const cara=(el,id)=>esfera(el,x=>pinta(x,512,256,id)),mini=(el,d)=>esfera(el,x=>{const z=COL(d)||['#fffdf6','#ff5a3c'];x.fillStyle=z[0];x.fillRect(0,0,512,256);AVA.BO[d][1](x,512,256,z[0],z[1])}),esfera=(el,f)=>{const c=document.createElement('canvas');c.width=512;c.height=256;f(c.getContext('2d'));")
R("<div class=\"blF\"><span>${LX('Línea','Line')}</span>","${DIS().length?`<div class=\"blF\"><span>${LX('Dibujo','Design')}</span><div class=\"blD\"><button type=\"button\" data-bd=\"\" aria-pressed=\"${!o.d}\" aria-label=\"${LX('Sin dibujo','No design')}\"><svg viewBox=\"0 0 40 40\" width=\"30\" height=\"30\" fill=\"none\" stroke=\"#16324a\" stroke-width=\"4\" stroke-linecap=\"round\" opacity=\".45\"><circle cx=\"20\" cy=\"20\" r=\"13\"/><path d=\"M11 29 29 11\"/></svg></button>${[...DIS().filter(d=>!candado(d)),...DIS().filter(candado)].map(d=>`<button type=\"button\" data-bd=\"${d}\" aria-pressed=\"${o.d===d}\" aria-label=\"${L2(AVA.BO[d][0])}\" class=\"${candado(d)?'lk':''}\"><canvas data-bm=\"${d}\"></canvas>${candado(d)?NIVEL.can('b:'+d):''}</button>`).join('')}</div></div>`:''}<div class=\"blF\"${o.d&&!candado(o.d)?' hidden':''}><span>${LX('Línea','Line')}</span>")
R("forEach(c=>cara(c,c.dataset.bk));","forEach(c=>cara(c,c.dataset.bk)),MN={};\nconst caras2=R=>R.querySelectorAll('canvas[data-bm]').forEach(c=>{const d=c.dataset.bm,z=MN[d]=MN[d]||(()=>{const q=document.createElement('canvas');mini(q,d);return q})();c.width=z.width;c.height=z.height;c.getContext('2d').drawImage(z,0,0)}),dis=d=>mia({d,...(d&&COL(d)?{k:COL(d)[0]}:{})});let sx=0;")
R("if(d.bv!==undefined){","if(d.bd!==undefined){if(d.bd&&candado(d.bd)){NIVEL.toca('b:'+d.bd);return 1}dis(d.bd);return 1}if(d.bv!==undefined){")
R("repeat(7,minmax(0,1fr))","repeat(4,minmax(0,1fr))");R(".blR canvas{width:34px;height:34px;display:block;margin-top:-8px}",".blR canvas{width:40px;height:40px;display:block;margin-top:-8px}\n.blD{display:flex;gap:7px;overflow-x:auto;margin:0 -14px;padding:1px 14px 4px;scrollbar-width:none}.blD::-webkit-scrollbar{display:none}#eqn .blD button{position:relative;flex:0 0 50px;height:50px;padding:0;display:grid;place-items:center;border:2.5px solid var(--ink);border-radius:13px;background:#fff}#eqn .blD [aria-pressed=true]{background:var(--sun)}.blD canvas{width:38px;height:38px;display:block}.blD .lk canvas{opacity:.55}.blD .cn{position:absolute;top:-2px;right:-2px;width:21px;height:21px;display:grid;place-items:center;border-radius:7px;background:#fffdf6;border:2px solid var(--ink);box-sizing:border-box}.blD .cn svg{width:13px;height:13px}.blF[hidden]{display:none}")
R(".blR canvas{width:30px;height:30px}",".blR canvas{width:34px;height:34px}")
R("html,caras,toca,","html,mini,dis,caras(R){caras(R);const e=R.querySelector('.blD');if(e){e.scrollLeft=sx;e.onscroll=()=>sx=e.scrollLeft;caras2(R)}},toca,")
open(f,'w',encoding='utf-8').write(s);print('ok 145')
