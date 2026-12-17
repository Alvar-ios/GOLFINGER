import json
s=open('v04.html').read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:120]);s=s.replace(a,b)
def cut(a,z,n):
    global s
    i=s.index(a);j=s.index(z,i);s=s[:i]+n+s[j:]
# ---------- física del campo: límites por hoyo y varias láminas de agua
r("nm=['fairway','green','water','bunker','path','inb','tee']","nm=['fairway','green','water','bunker','path','inb','tee','in16']")
r("lvl=X=>X<-34?d.pond:0;\n return{d,S,","lvl=(X,F)=>{for(const[a,b,c,e,y]of d.waters)if(X>=a&&X<=b&&F>=c&&F<=e)return y;return 0};\n /* h16: el fuera de límites interno de la izquierda del lago solo cuenta jugando el 16 */\n const me={h16:0,d,S,")
r("out:(X,F)=>sd('inb',X,F)<0||X<x0+1","out:(X,F)=>sd('inb',X,F)<0||(me.h16&&sd('in16',X,F)<0)||X<x0+1")
r("sd('fairway',X,F)>-3.2?'semi':'rough'}}\nconst H=","sd('fairway',X,F)>-3.2?'semi':'rough'};return me}\nconst H=")
r("w?[q.lvl(X),0,0]","w?[q.lvl(X,F),0,0]");r("q.wet(X,F)?q.lvl(X):","q.wet(X,F)?q.lvl(X,F):")
r("X=P.x+x*c-z*q;return Math.max(h,G.f.wet(X,P.f-x*q-z*c)?G.f.lvl(X)-H0+.05:h)","X=P.x+x*c-z*q,F=P.f-x*q-z*c;return Math.max(h,G.f.wet(X,F)?G.f.lvl(X,F)-H0+.05:h)")
# ---------- datos dentro del propio HTML
r("const loadHole=fetch('hole16.json').then(q=>q.json()).then(async d=>{const t=atob","const loadHole=Promise.resolve().then(async()=>{const d=JSON.parse($('campo').textContent),t=atob")
r("/* ---------- Hoyo 16: terreno, agua y decorado ---------- */","/* ---------- Centro Nacional: terreno, agua y decorado de los hoyos 16, 17 y 18 ---------- */")
r("fg:{value:1},lv:{value:0}};","fg:{value:1},ih:{value:1}};")
r("B[i*4+3]=255}","B[i*4+3]=S.in16[i]}")
r("?1:2.5}o.push(b,","?1.3:2.5}o.push(b,")
r("xs=ax(d.x0,d.x0+d.w,[[-27,55],[79,97]]),fs=ax(d.f0,d.f0+d.h,[[205,228],[350,424]])","xs=ax(d.x0,d.x0+d.w,[[-78,55],[79,97]]),fs=ax(d.f0,d.f0+d.h,[[105,142],[203,228],[350,424]])")
r("uniform vec3 haze;uniform float fg;\n float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.5);}\n float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}\n float st(float x,float p){float a=abs(fract(x/p)-.5)*2.,e=max(fwidth(x/p)*2.,.01);return smoothstep(.5-e,.5+e,a);}\n float in_","uniform vec3 haze;uniform float fg,ih;\n float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.5);}\n float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}\n float st(float x,float p){float a=abs(fract(x/p)-.5)*2.,e=max(fwidth(x/p)*2.,.01);return smoothstep(.5-e,.5+e,a);}\n float in_")
r("b=(texture2D(tB,uv)*255.-128.)/10.;\n","b=(texture2D(tB,uv)*255.-128.)/10.;b.y=min(b.y,mix(99.,b.a,ih));\n")
r("for(const[x,F,w,l,y]of[[14,218,96,312,0],[-49,339,34,46,d.pond]]){","for(const[a,b_,c_,e_,y]of d.waters){const x=(a+b_)/2,F=(c_+e_)/2,w=b_-a,l=e_-c_;")
r("w=vec2(q.x+'+x+'.,-q.z+'+F+'.);","w=vec2(q.x+('+x.toFixed(2)+'),-q.z+('+F.toFixed(2)+'));")
i=s.index(" const ob=[],red=[],near=");j=s.index(" const O=new T.Object3D(),pole=",i)
s=s[:i]+""" const ob=[],red=[],w16=[],r17=[];let acc=0;const I=d.inb;for(let i=0;i<I.length;i++){const a=I[i],b=I[(i+1)%I.length],L=Math.hypot(b[0]-a[0],b[1]-a[1]);for(;acc<L;acc+=14){const X=lerp(a[0],b[0],acc/L),F=lerp(a[1],b[1],acc/L);if(X>-206&&F>-88)ob.push([X,F])}acc-=L}
 for(const K of [d.lake,...d.ponds]){acc=0;for(let i=0;i<K.length;i++){const a=K[i],b=K[(i+1)%K.length],L=Math.hypot(b[0]-a[0],b[1]-a[1]);for(;acc<L;acc+=13){let X=lerp(a[0],b[0],acc/L),F=lerp(a[1],b[1],acc/L);const e=.8,gx=f.sd('water',X+e,F)-f.sd('water',X-e,F),gf=f.sd('water',X,F+e)-f.sd('water',X,F-e),l=Math.hypot(gx,gf)||1;X-=gx/l*4.4;F-=gf/l*4.4;if(X<-206||F<-90||f.sd('green',X,F)>-3)continue;if(f.sd('in16',X-gx/l*2,F-gf/l*2)<0){w16.push([X,F]);r17.push([X,F])}else red.push([X,F])}acc-=L}}
"""+s[j:]
r("m.frustumCulled=o.frustumCulled=false;root.add(m)};pole(ob,'#ffffff');pole(red,'#ff4030');","m.frustumCulled=o.frustumCulled=false;root.add(m,o);return v=>{m.visible=o.visible=v}};pole(ob,'#ffffff');pole(red,'#ff4030');const s16=pole(w16,'#ffffff'),s17=pole(r17,'#ff4030');\n /* qué hoyo se juega: cambia estacas y límites */\n g.set=n=>{f.h16=n===16?1:0;hU.ih.value=f.h16;s16(n===16);s17(n!==16)};")
r("for(let i=0;i<60;i++){const X=-150-rnd()*180,","for(let i=0;i<60;i++){const X=-232-rnd()*170,")
r("for(const[X,F]of[[-104,372],[-110,352],[-103,395],[-116,384],[-98,404],[-112,402],[-112,330]])tr.push([X,F,1]);","for(const[X,F,k]of[[-93,408,1],[-92,398,.9],[-97,386,1.05],[-97,377,.9],[-104,370,.9],[-100,352,1.1],[-98,357,.9],[-135,384,1],[-128,378,.9],[-132,366,1],[-130,354,1],[-136,342,1.1],[-138,330,1],[-136,318,.9],[-142,306,1.1],[-146,294,1],[-154,280,1],[-158,266,.9],[-132,434,1],[-170,132,1.1],[-45,-12,1],[-38,-2,.8],[-42,20,.7],[-47,-36,1],[-9,88,.5]])tr.push([X,F,k]);")
r("tuft.length<3400&&i<40000;i++){const X=-70+rnd()*205,F=-70+rnd()*510;","tuft.length<5200&&i<60000;i++){const X=-130+rnd()*265,F=-80+rnd()*520;")
r("house(-49,474,92,34,10,.16,'#f3e3c3','#c96f4a');","house(-48,469,100,38,10,.16,'#f3e3c3','#c96f4a');for(const[X,F,a]of[[-148,345,1.45],[-154,317,1.25],[-166,292,1.0],[-184,271,.75]])house(X,F,29,6,4,a,'#f4efe2','#3fa79a');")
i=s.index("root.visible=false;world.add(root);g.root=root;g.CL=");j=s.index("return g}",i);s=s[:i]+"root.visible=false;world.add(root);g.root=root;"+s[j:]
# ---------- fondo también al mirar hacia atrás (el 17 se juega al revés)
r("grove.visible=!!G&&!ho;","grove.visible=!!G&&!ho;hills2.visible=clouds2.visible=ho;")
r("const balloon=new T.Group();world.add(balloon);","const hills2=hills.clone(),clouds2=clouds.clone();hills2.rotation.y=clouds2.rotation.y=Math.PI;hills2.position.set(-60,4,40);clouds2.position.z=60;hills2.visible=clouds2.visible=false;world.add(hills2,clouds2);\nconst balloon=new T.Group();world.add(balloon);")
r("balloon.visible=clouds.visible=kMap<.05;","balloon.visible=clouds.visible=kMap<.05;clouds2.visible=zone==='hole'&&kMap<.05;")
# ---------- hoyos
cut("const CARD={","function teeOff(){","""const CARD={rojas:'#ff4030',amarillas:'#ffc93c',blancas:'#ffffff',negras:'#16324a'},ORD=['rojas','amarillas','blancas','negras'];
/* salidas, centro de green, línea de juego y vuelo de presentación: [x, avance, altura] en metros del campo */
const HOLES={
 16:{par:5,hcp:1,txt:'Hándicap 1. Lago por toda la izquierda y fuera de límites a los dos lados.',card:[378,430,454,482],tees:[[26,44],[-8,-4],[-21,-25],[-31,-49]],gc:[0,385],T:13,
  CL:[[46,112],[56,140],[68,165],[62,190],[62,215],[58,245],[50,270],[44,300],[39,330],[27,353],[6,376]],
  fly:[[-34,-70,7],[-2,10,8],[44,86,14],[80,160,15],[80,235,14],[60,300,12],[34,346,9.5],[8,352,9],[-14,372,6]]},
 17:{par:3,hcp:15,txt:'Par 3 largo, con el lago por toda la izquierda y un green amplio.',card:[110,150,165,188],tees:[[-27.5,236],[-22.5,276],[-20.5,291],[-20.3,311]],gc:[-21,124],T:8.5,
  CL:[[-29,150],[-21,124]],
  fly:[[-13,352,12],[-22,305,9],[-30,250,10],[-38,195,10],[-36,158,8],[-27,134,6.5],[-12,112,6]]},
 18:{par:4,hcp:7,txt:'Salida en alto, búnker a la derecha de la calle y laguna pegada al green.',card:[295,336,358,397],tees:[[-68.3,74],[-60,30],[-56,12],[-52,-27]],gc:[-58,369],T:11.5,
  CL:[[-85,168],[-86,185],[-84,205],[-82,225],[-81,245],[-81,270],[-80,300],[-77,325],[-73,345]],
  fly:[[-47,-72,9],[-54,-20,8],[-64,60,11],[-76,140,13],[-84,215,13],[-82,280,12],[-78,325,10],[-70,352,8],[-50,384,6]]}};
let HO=HOLES[16],HN=16,FLY=null;const RND={all:0,sc:[]};
function teeUI(){$('iN').textContent=HN;$('iP').textContent='Par '+HO.par;$('iX').textContent=HO.txt;$('iT').innerHTML=ORD.map((k,i)=>`<button class="pill" data-t="${k}" aria-pressed="${cfg.tee===k}"><b class="big">${Math.round(D(HO.card[i]))}<i style="background:${CARD[k]}"></i></b>${k[0].toUpperCase()+k.slice(1)}</button>`).join('')}
function startHole(n){HN=n||HN;HO=HOLES[HN];C16.c=HO.gc;C16.set(HN);setZone('hole');if(!CARD[cfg.tee])cfg.tee='amarillas';RD={n:0,h:[]};
 FLY=new T.CatmullRomCurve3(HO.fly.map(([x,f,h])=>V(x,Math.max(G.f.H(x,f),G.f.wet(x,f)?G.f.lvl(x,f):-99)+h,-f)));
 /* bandera nueva cada vez, en una zona del green con poca caída */
 const[cx,cf]=HO.gc;let c=HO.gc;for(let i=0;i<500;i++){const X=cx+(Math.random()-.5)*36,F=cf+(Math.random()-.5)*36;if(G.f.sd('green',X,F)>3.2&&Math.hypot(...G.f.grad(X,F))<.03){c=[X,F];break}}
 P={x:0,f:0,a:0,c};atTee();S.ph='intro';body.remove('menu','aim');body.add('intro');S.t0=clock;teeUI();$('word').classList.remove('go')}
function atTee(){const t=HO.tees[ORD.indexOf(cfg.tee)];P.x=t[0];P.f=t[1];setSpot(t[0],t[1]);if(lie!=='tee'){lie='tee';tbKey='';pose()}}
""")
r("for(const q of G.CL){","for(const q of HO.CL){")
r("G.f.sd('bunker',X,F)>-.5||","G.f.sd('bunker',X,F)>-.5||G.f.sd('green',X,F)>-1||")
cut("function endHole(){","$('iT').onclick=","""const toPar=k=>k?(k>0?'+':'−')+Math.abs(k):'par';
function endHole(){S.ph='end';body.add('end');body.remove('aim');const n=RD.n,k=n-HO.par,bk='b'+HN+cfg.tee,old=cfg[bk];if(!old||n<old)cfg[bk]=n;$('card').classList.remove('on');
 $('eN').textContent=n===1?'¡Hoyo en uno!':NAMES[k]||'+'+k;let t=`Hoyo ${HN}, ${n} ${n===1?'golpe':'golpes'} desde ${cfg.tee}. `+(old?n<old?'Tu mejor resultado.':'Tu mejor: '+old+'.':'Primer resultado desde estas barras.');
 $('eL').innerHTML=RD.h.map((h,i)=>`<li><b>${i+1}</b><span>${h.c}</span><span>${num(D(h.d||0),h.c==='Putter'?1:0)} ${U()}, ${h.to||''}</span></li>`).join('');
 const last=RND.all&&HN===18;if(RND.all){RND.sc[HN-16]=n;const p=[5,3,4],g=RND.sc.reduce((a,b)=>a+b,0),q=RND.sc.reduce((a,b,i)=>a+b-p[i],0);
  $('eR').innerHTML=[16,17,18].map((h,i)=>`<div><small>${h}</small><b class="big">${RND.sc[i]||'·'}</b></div>`).join('')+`<div class="t"><small>Total</small><b class="big">${g}</b></div>`;
  if(last){const rk='r3'+cfg.tee,o=cfg[rk];if(!o||g<o)cfg[rk]=g;t=`Vuelta de ${g} golpes, ${q?toPar(q):'al par'}. `+(o?g<o?'Tu mejor vuelta.':'Tu mejor: '+o+'.':'')}}
 $('eR').hidden=!RND.all;$('eS').textContent=t;$('eA').textContent=RND.all?last?'Otra vuelta':'Al '+(HN+1):'Otra vez';save();
 if(k<0)[784,988,1175,1568].forEach((f,i)=>tone(f,f,.4,.07,'sine',.1*i))}
const again=()=>{if(RND.all){if(HN<18)startHole(HN+1);else{RND.sc=[];startHole(16)}}else startHole(HN)};
const bests=()=>{for(const h of [16,17,18]){const b=cfg['b'+h+(cfg.tee||'amarillas')];$('h'+h).textContent=b?'Mejor: '+b:'Par '+HOLES[h].par}const b=cfg['r3'+(cfg.tee||'amarillas')];$('h3').textContent=b?'Par 12. Tu mejor vuelta: '+b:'Par 12, con tarjeta'};
""")
r("wipe(()=>{menu();page(1)})};$('eA').onclick=()=>{tock();wipe(startHole)};","wipe(()=>{menu();page(3)})};$('eA').onclick=()=>{tock();wipe(again)};")
cut("const FLY=new T.CatmullRomCurve3(","function flyCam(){","")
r("function flyCam(){const L=13,","function flyCam(){const L=HO.T,")
r("const page=n=>{$('m1').hidden=n!==1;$('m2').hidden=n!==2}","const page=n=>{for(const i of [1,2,3])$('m'+i).hidden=n!==i;if(n===3)bests()}")
cut("$('bJug').onclick=()=>","$('mapB').onclick=","""$('bJug').onclick=()=>{tock();page(3)};$('bBack3').onclick=()=>{tock();page(1)};
document.querySelectorAll('[data-h]').forEach(q=>q.onclick=()=>{tock();const h=q.dataset.h,go=()=>wipe(()=>{RND.all=h==='all'?1:0;RND.sc=[];startHole(RND.all?16:+h)});if(C16){go();return}$('h3').textContent='Cargando el campo';loadHole.then(go).catch(()=>$('h3').textContent='No se ha podido cargar el campo')});
""")
r("const p=zone==='hole'?1:2;","const p=zone==='hole'?3:2;")
# ---------- pantallas
r('<small id="jT">Hoyo 16 del Centro Nacional</small>','<small>Hoyos 16, 17 y 18 del Centro Nacional</small>')
r('    <button id="bBack" class="pill">Volver</button>\n  </nav>','''    <button id="bBack" class="pill">Volver</button>
  </nav>
  <nav class="nav" id="m3" hidden>
    <button class="pill one" data-h="all" id="bAll"><span><b class="big">Los tres seguidos</b><small id="h3">Par 12, con tarjeta</small></span></button>
    <div id="hs"><button class="pill" data-h="16"><b class="big">16</b><small id="h16">Par 5</small></button><button class="pill" data-h="17"><b class="big">17</b><small id="h17">Par 3</small></button><button class="pill" data-h="18"><b class="big">18</b><small id="h18">Par 4</small></button></div>
    <button id="bBack3" class="pill">Volver</button>
  </nav>''')
r("#bBack{min-height:48px;justify-content:center;font-size:17px}","#bBack,#bBack3{min-height:48px;justify-content:center;font-size:17px}\n#bAll{background:var(--hot);color:#fff}.nav #bAll b{font-size:30px}\n#hs{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.nav #hs button{display:grid;justify-items:center;align-content:center;text-align:center;gap:2px;min-height:96px;padding:6px}.nav #hs b{font-size:42px;line-height:1}")
r("#bBack{min-height:42px}","#bBack,#bBack3{min-height:42px}.nav #hs button{min-height:78px}")
r('<b class="big">16</b><div><h2 class="big">Par 5</h2><p>Centro Nacional de Golf, hándicap 1. Lago por toda la izquierda y fuera de límites a la derecha.</p></div>','<b class="big" id="iN">16</b><div><h2 class="big" id="iP">Par 5</h2><p id="iX"></p></div>')
r('<p id="eS"></p><ol id="eL"></ol>','<p id="eS"></p><div id="eR" hidden></div><ol id="eL"></ol>')
r("#eS{margin:4px 0 0;font-size:16px}","#eS{margin:4px 0 0;font-size:16px}\n#eR{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-top:10px;text-align:center}#eR[hidden]{display:none}#eR div{border:2.5px solid var(--ink);border-radius:12px;padding:2px 0 4px}#eR .t{background:var(--sun)}#eR b{display:block;font-size:26px;line-height:1;font-weight:400}#eR small{font-size:13px}")
r("<p id=\"cred\">Hoyo 16: relieve","<p id=\"cred\">Hoyos 16, 17 y 18: relieve")
i=s.index('<meta name="claude:search"');j=s.index('\n',i);s=s[:i]+'<meta name="claude:search" content="Golfinger, juego de golf en 3D con estilo cartoon que se juega con el dedo o el ratón: se lleva el palo atrás y se barre a través de la bola. Se juegan los hoyos 16, 17 y 18 del Centro Nacional de Golf de Madrid, sueltos o seguidos con tarjeta, y hay práctica de campo, chip y putt. Cartoon golf game with three real holes, lake, bunkers and rough.">'+s[j:]
r("window.lab={","window.lab={RND,HOLES,get HN(){return HN},")
d=open('campo.json').read();assert '<' not in d
i=s.index('<script src="https://cdn.jsdelivr.net/npm/three');s=s[:i]+'<script type="application/json" id="campo">'+d+'</script>\n'+s[i:]
open('index.html','w').write(s);print(len(s))
