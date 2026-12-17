s=open('p3.html').read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:120]);s=s.replace(a,b)
def cut(a,z,n):
    global s
    i=s.index(a);j=s.index(z,i);s=s[:i]+n+s[j:]
r("/* ---------- Estado ---------- */",open('holefn.js').read()+"/* ---------- Estado ---------- */")
r("ZC={range:[0,1,2,3,4,5,6,7,8],chip:[6,7,8],putt:[9]}","ZC={range:[0,1,2,3,4,5,6,7,8],chip:[6,7,8],putt:[9],hole:[0,1,2,3,4,5,6,7,8,9]}")
r("idle=()=>S.ph==='addr'||S.ph==='aim'||S.ph==='menu';","idle=()=>S.ph==='addr'||S.ph==='aim'||S.ph==='menu'||S.ph==='intro'||S.ph==='end',still=()=>S.ph==='menu'||S.ph==='intro'||S.ph==='end';\n/* en el hoyo, cada golpe se siente como la zona de práctica que le toca */\nconst pinD=()=>Math.hypot(cupL.x,cupL.z),ST=()=>zone!=='hole'?zone:putt()?'putt':club().kind==='wedge'&&pinD()<46?'chip':'range';\nlet lie='tee',kMap=0,RD={n:0,h:[],tee:'amarillas'};const onTee=()=>zone==='range'||(zone==='hole'&&lie==='tee');")
r("ballY=()=>BR+(club().tee&&(!b||b.p[0]<.05)?.05:0)","ballY=()=>BR+(club().tee&&onTee()&&(!b||b.p[0]<.05)?.05:0)")
r("function aimCam(){const D=-cupL.z,R=zone==='range',z=R?3.8:zone==='putt'?2.4:3.4,y=R?1.9:Math.max(0,gy(0,z))+(zone==='putt'?1.25+D*.045:1.8)","function aimCam(){const t=ST(),D=pinD(),R=t==='range',z=R?3.8:t==='putt'?2.4:3.4,y=Math.max(0,gy(0,z),gy(0,z*.5))+(R?1.9:t==='putt'?1.25+Math.min(D,14)*.045:1.8)")
# aimCam usa 't' como ángulo más abajo: se renombra
i=s.index("function aimCam(){");j=s.index("\n/* ---------- Colocar",i);blk=s[i:j]
blk=blk.replace("const q=(H-(H<520?138:200))/H,t=Math.atan2(y,z)","const q=(H-(H<520?138:200))/H,e=Math.atan2(y,z)").replace("mL.set(0,y-20*Math.tan(t),z-20)","mL.set(0,y-20*Math.tan(e),z-20)");s=s[:i]+blk+s[j:]
r("const D=P.c?Math.hypot(cupL.x,cupL.z):club().carry*YD,n=Math.min(44,Math.max(8,Math.round(D/(zone==='putt'?.24:.6))));","const sty=ST(),mp=S.map&&zone==='hole',D=P.c&&sty!=='range'?pinD():reach(),n=mp?22:Math.min(44,Math.max(8,Math.round(D/(sty==='putt'?.24:.6))));")
r("i<n?pO.scale.set(.018+f*.0032,1,(D-.3)/n*.5):pO.scale.setScalar(0)","i<n?pO.scale.set(mp?pinD()*.004+.5:.018+f*.0032,1,(D-.3)/n*.5):pO.scale.setScalar(0)")
r("pO.position.set(0,i<n?gy(0,-f)+.03+f*.0006:0,-f)","pO.position.set(0,i<n?gy(0,-f)+(mp?1.2:.03+f*.0006):0,-f)")
r("aimR.scale.setScalar(P.c?.1+D*.006:4.5);aimA.D=D;aimA.scale.setScalar(D*.0125);aimCam();label()}","aimR.scale.setScalar(sty!=='range'?.1+D*.006:mp?3+pinD()*.02:4.5);if(mp)aimR.position.y+=1.2;aimA.D=D;aimA.g=gy(0,-D);aimA.scale.setScalar(D*.0125);aimCam();label()}\nconst reach=()=>club().carry*YD*Math.pow(zone==='hole'?Golf.LIE[lie][0]:1,1.6);")
r("aimA.position.set(0,aimA.D*(.02+.004*Math.sin(clock*4)),-aimA.D)","aimA.position.set(0,aimA.g+aimA.D*(.02+.004*Math.sin(clock*4)),-aimA.D)")
r("aimA.visible=S.ph==='aim'&&zone==='range'","aimA.visible=S.ph==='aim'&&ST()==='range'&&kMap<.1")
r("min=isFull()&&zone==='range'?.1:.03","min=isFull()&&ST()==='range'?.1:.03")
# ---- golpe
r("const p=res.power,q=Math.min(1,Math.abs(strike)),J=cfg.juice*1;","const p=res.power,q=Math.min(1,Math.abs(strike)),J=cfg.juice*1,sty=ST();\n if(zone==='hole'&&!res.whiff)lieFx(res,c);")
i=s.index("function hit(bs,sp");j=s.index("/* Qué ha pasado con el hoyo",i);blk=s[i:j]
blk=blk.replace("zone!=='range'||(bs>.9","sty!=='range'||(bs>.9").replace("zone==='chip'?.5:1)","sty==='chip'?.5:1)").replace("if(pure&&zone==='range')","if(pure&&sty==='range')").replace("b.pole=zone==='chip';","b.pole=!putt();").replace("zone==='putt'?'':q>.62","sty==='putt'?'':q>.62").replace("zone==='chip'?'':pure","sty==='chip'?'':pure").replace("zone!=='range'?'':a>2","sty!=='range'?'':a>2")
blk=blk.replace("['#4ea23c','#7fce55','#7a5233']","lie==='sand'&&zone==='hole'?['#f5dd9b','#fdebb8','#e9cf8a']:lie==='rough'&&zone==='hole'?['#d9c871','#8fac4c','#7a5233']:['#4ea23c','#7fce55','#7a5233']")
blk=blk.replace("b=Golf.launch(res,putt());","if(zone==='hole'){RD.n++;RD.h.push({c:club().name,k:lie})}\n b=Golf.launch(res,putt());")
s=s[:i]+blk+s[j:]
r("/* Qué ha pasado con el hoyo, contado","""/* el sitio y la cuesta cambian el golpe: rough y arena frenan, la pendiente sube o baja la bola y la curva */
function lieFx(o,c){if(c.kind==='putt')return;const[kv,ks]=Golf.LIE[lie],g=Golf.terrain(G,P.x,P.f,P.a)(0,0),sand=lie==='sand'&&c.id==='SW';o.v*=sand?.9:kv;o.rpm*=ks;
 if(c.tee&&lie!=='tee'){o.v*=.9;o.la-=3.5}o.la=clamp(o.la+Math.atan(g.hf)*57.3*.7,3,62);o.tilt=clamp(o.tilt-Math.atan(g.hr)*57.3*.9,-45,45);o.dir-=g.hr*6}
/* Qué ha pasado con el hoyo, contado""")
# ---- veredicto
r("function verdict(){\n if(zone==='range'||res.told)return;","""const WHERE={green:'En green',fringe:'En el antegreen',fairway:'En calle',semi:'En el semirough',rough:'En el rough',sand:'Al búnker',path:'En el camino',tee:'En un tee',stone:'En las piedras del lago'};
function holeVerdict(){const L=res.left=b.mode==='hole'?0:Math.hypot(b.p[0]-b.cup[0],b.p[2]-b.cup[1]),q=b.gnd.at(b.p[0],b.p[2]),e=RD.h[RD.h.length-1];res.at=q;e.d=Math.hypot(b.p[0],b.p[2]);
 if(b.mode==='hole'){e.to='Dentro';res.msg='Embocada desde '+far(b.D)+'.';return}
 if(b.mode==='water'){res.out='water';RD.n++;e.to='Agua, +1';res.msg='Al agua: un golpe de penalidad. Dropas por donde entró.';return}
 if(G.f.out(...q)){res.out='ob';RD.n++;e.to='Fuera de límites, +1';res.msg='Fuera de límites: repites desde el mismo sitio, con un golpe más.';word('¡Fuera!');return}
 const k=G.f.surf(...q);res.k=k;e.to=WHERE[k].replace(/^(En el |En las |En un |En |Al )/,'').replace(/^./,c=>c.toUpperCase());res.msg=(res.keep?res.msg+' ':'')+WHERE[k]+', a '+far(L)+' del hoyo.'+(res.keep||putt()?'':res.word==='¡Pura!'?' Golpe perfecto.':'');if(k==='green'&&!putt()&&!res.keep)word('¡A green!')}
function verdict(){
 if(zone==='range'||res.told)return;if(zone==='hole'){res.told=1;holeVerdict();return}""")
r("function rest(){if(b.kept||b.mode==='hole')return;","function rest(){if(b.kept||b.mode==='hole'||zone==='hole')return;")
# ---- bola nueva
r("function newBall(){const won=b&&b.mode==='hole';","""/* dropaje: el punto seco más cercano a donde entró, sin acercarse al hoyo */
function dropAt(){const q=b.dry?b.gnd.at(...b.dry):[P.x,P.f],D=Math.hypot(q[0]-P.c[0],q[1]-P.c[1]),o={};let best=1e9;
 for(let t=1;t<26;t+=1)for(let i=0;i<24;i++){const a=i/24*6.283,X=q[0]+Math.cos(a)*t,F=q[1]+Math.sin(a)*t;if(G.f.out(X,F)||G.f.sd('water',X,F)>-4.4||G.f.sd('bunker',X,F)>-.5||Math.hypot(X-P.c[0],F-P.c[1])<D-.5)continue;const k=G.f.surf(X,F),v=t+(k==='fairway'||k==='semi'?0:3)+Math.hypot(...G.f.grad(X,F))*12;if(v<best){best=v;o.x=X;o.f=F}}
 return best<1e9?o:{x:P.x,f:P.f}}
function setSpot(x,f){const D=Math.hypot(P.c[0]-x,P.c[1]-f);P={...P,x,f,a:Math.atan2(P.c[0]-x,P.c[1]-f)};lie=G.f.surf(x,f);if(lie==='water')lie='stone';G.clear(x,f);
 /* palo recomendado: el más corto que llega, contando sitio y desnivel */
 const dh=Golf.H(G,...P.c)-Golf.H(G,x,f),E=D+dh,max=lie==='tee'?0:lie==='fairway'||lie==='path'?1:lie==='semi'||lie==='stone'?2:lie==='sand'?5:3;let c=9;
 if(!(lie==='green'||(lie==='fringe'&&D<14))){c=max;for(let i=8;i>=max;i--)if(CLUBS[i].carry*YD*Math.pow(Golf.LIE[lie][0],1.6)*1.03>=E){c=i;break}if(lie==='sand'&&E<52)c=8}
 cfg.club=c;pose();
 /* si no llega a green, apunta a la calle que queda a su distancia */
 const R=reach()*1.07;if(c!==9&&E>R*1.06){let w=null;for(const q of G.CL){const t=Math.hypot(q[0]-x,q[1]-f);if(t<=R+6&&(!w||Math.hypot(q[0]-P.c[0],q[1]-P.c[1])<Math.hypot(w[0]-P.c[0],w[1]-P.c[1])))w=q}if(w)P.a=Math.atan2(w[0]-x,w[1]-f)}
 setClub(c)}
function holeNext(){const was=b,o=res.out,q=res.at;kCam0=kCam;calmClub();S.dx=0;back=0;doneT=0;sunk=0;b=null;body.remove('fly','sw');
 if(was.mode==='hole'){endHole();return}
 let t=[q[0],q[1]];if(o==='water'){b=was;const d=dropAt();b=null;t=[d.x,d.f]}else if(o==='ob')t=[P.x,P.f];
 S.ph='addr';setSpot(t[0],t[1]);toAim();show2()}
const show2=()=>{$('card').classList.add('on');$('tip').textContent=res.msg};
function newBall(){if(zone==='hole'&&b){holeNext();return}const won=b&&b.mode==='hole';""")
r("S.ph='aim';if(j)kAim=1;S.armed=false;body.add('aim');","S.ph='aim';if(j)kAim=1;S.armed=false;body.add('aim');if(zone==='hole')pose();")
r("$('aimT').textContent=zone==='putt'?'Arrastra","const sy=ST();$('aimT').textContent=S.map?'Toca o arrastra en el mapa para elegir a dónde va la bola':sy==='putt'?'Arrastra")
r(":zone==='chip'?'Arrastra para apuntar a donde quieras botarla':",":sy==='chip'?'Arrastra para apuntar a donde quieras botarla':")
r("function toAddr(){S.ph='addr';tick();","function toAddr(){S.map=0;body.remove('map');S.ph='addr';if(zone==='hole')pose();tick();")
r("function tick(){const t=$('tick');if(!G||cfg.assist==='real'||S.ph==='menu')","function tick(){const t=$('tick');if(!G||cfg.assist==='real'||still()||ST()==='range')")
r("const g=Golf.terrain(G,P.x,P.f,P.a);for(let i=0;i<10;i++){k=(lo+hi)/2;const q=Golf.launch(Golf.shot(club(),.5,k,0,0),0);","const g=Golf.terrain(G,P.x,P.f,P.a);for(let i=0;i<10;i++){k=(lo+hi)/2;const o=Golf.shot(club(),.5,k,0,0);if(zone==='hole')lieFx(o,club());const q=Golf.launch(o,0);")
# ---- zonas
r("function setZone(z){zone=z;G=Golf.GR[z]||null;","function setZone(z){zone=z;G=z==='hole'?C16:Golf.GR[z]||null;const ho=z==='hole';plane.visible=trees.visible=!ho;if(C16)C16.root.visible=ho;hills.position.z=ho?-560:0;hills.position.x=ho?-40:0;hills.position.y=ho?4:0;scene.fog.near=ho?180:120;scene.fog.far=ho?800:620;S.map=0;kMap=0;body.remove('map','intro','end');")
r("grove.visible=cup.visible=!!G;","grove.visible=!!G&&!ho;cup.visible=!!G;")
r("if(G){gU.gr.value.set(","if(G&&!ho){gU.gr.value.set(")
r("for(let j=-13;j<=13;j++)for(let i=-13;i<=13;i++){const X=G.c[0]+(i+(j&1)*.5)*.86,F=G.c[1]+j*.8;if(Golf.rr(G,X,F)>.97||flowA.length>=FN)continue;","const e=ho?1.14:.86;for(let j=-17;j<=17;j++)for(let i=-17;i<=17;i++){const X=G.c[0]+(i+(j&1)*.5)*e,F=G.c[1]+j*e*.93;if((ho?G.f.sd('green',X,F)<.3:Golf.rr(G,X,F)>.97)||flowA.length>=FN)continue;")
r("function menu(){","""/* ---------- Jugar el hoyo ---------- */
const CARD={rojas:[378,'#ff4030'],azules:[387,'#4aa3e8'],amarillas:[430,'#ffc93c'],blancas:[454,'#ffffff'],negras:[482,'#16324a']},ORD=['rojas','amarillas','blancas','negras'];
function teeUI(){$('iT').innerHTML=ORD.map(k=>`<button data-t="${k}" aria-pressed="${cfg.tee===k}"><b class="big">${Math.round(D(CARD[k][0]))}</b><i style="background:${CARD[k][1]}"></i>${k[0].toUpperCase()+k.slice(1)}</button>`).join('')}
function startHole(){setZone('hole');if(!CARD[cfg.tee])cfg.tee='amarillas';RD={n:0,h:[]};
 /* bandera nueva cada vez, en una zona del green con poca caída */
 let c=[-1,386];for(let i=0;i<300;i++){const X=-8+Math.random()*16,F=374+Math.random()*23;if(G.f.sd('green',X,F)>3.2&&Math.hypot(...G.f.grad(X,F))<.03){c=[X,F];break}}
 P={x:0,f:0,a:0,c};atTee();S.ph='intro';body.remove('menu','aim');body.add('intro');S.t0=clock;teeUI();$('word').classList.remove('go')}
function atTee(){const t=G.f.d.tees[cfg.tee];P.x=t[0];P.f=t[1];lie='tee';setSpot(t[0],t[1]);lie='tee'}
function teeOff(){body.remove('intro');atTee();S.ph='addr';kCam=kCam0=0;back=1;$('card').classList.remove('on');toAim();kAim=1}
const NAMES={'-4':'Cóndor','-3':'¡Albatros!','-2':'¡Eagle!','-1':'¡Birdie!',0:'Par',1:'Bogey',2:'Doble bogey',3:'Triple bogey'};
function endHole(){S.ph='end';body.add('end');body.remove('aim');const n=RD.n,k=n-5,bk='b16'+cfg.tee,old=cfg[bk];if(!old||n<old)cfg[bk]=n;save();$('card').classList.remove('on');
 $('eN').textContent=n===1?'¡Hoyo en uno!':NAMES[k]||'+'+k;$('eS').textContent=n+(n===1?' golpe':' golpes')+' desde '+cfg.tee+'. '+(old?n<old?'Tu mejor resultado.':'Tu mejor: '+old+'.':'Primer resultado desde estas barras.');
 $('eL').innerHTML=RD.h.map((h,i)=>`<li><b>${i+1}</b><span>${h.c}</span><span>${num(D(h.d||0),h.c==='Putter'?1:0)} ${U()}, ${h.to||''}</span></li>`).join('');
 if(k<0)[784,988,1175,1568].forEach((f,i)=>tone(f,f,.4,.07,'sine',.1*i))}
$('iT').onclick=e=>{const q=e.target.closest('button');if(!q)return;tock();cfg.tee=q.dataset.t;save();teeUI();atTee();S.ph='intro';body.remove('aim')};
$('iG').onclick=()=>{tock();wipe(teeOff)};$('iB').onclick=$('eM').onclick=()=>{tock();wipe(()=>{menu();page(1)})};$('eA').onclick=()=>{tock();wipe(startHole)};
const FLY=new T.CatmullRomCurve3([[-34,-70,15],[-2,10,15],[44,86,17],[80,160,17],[80,235,15],[60,300,13],[34,346,11],[8,352,9.5],[-14,372,8]].map(q=>V(q[0],q[2],-q[1])));
function flyCam(){const L=13,t=clock-S.t0,k=Math.min(1,t/L),u=ease(k)*.5+k*.5;let a,l;if(S.ph==='end'||k>=1){const w=(S.ph==='end'?clock*.22:(t-L)*.16)-2.6,R=S.ph==='end'?9:17;a=V(cup.position.x+Math.cos(w)*R,cup.position.y+(S.ph==='end'?3.4:6.5),cup.position.z-Math.sin(w)*R);const y=Golf.H(G,a.x,-a.z)+1.6;if(a.y<y)a.y=y;l=cup.position.clone().add(V(0,S.ph==='end'?(W<H?-.6:.6):-1.5,0));if(S.ph!=='end'){const m=ease(clamp((t-L)/3));a.lerpVectors(FLY.getPoint(1),a,m)}}
 else{a=FLY.getPoint(u);const q=FLY.getPoint(Math.min(1,u+.17));l=q.clone();l.y-=9.5;l.lerp(cup.position,smooth(.55,.95,u))}
 cam.up.copy(up);cam.position.copy(a.applyMatrix4(world.matrix));cam.lookAt(l.applyMatrix4(world.matrix));cam.fov=W<H?66:46;cam.updateProjectionMatrix()}
const smooth=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)};
function menu(){""")
r("$('bJug').onclick=e=>{tock();const t=e.currentTarget;$('jT').textContent='Lo siguiente que montamos';t.classList.remove('no');void t.offsetWidth;t.classList.add('no')};","$('bJug').onclick=()=>{tock();if(C16){wipe(startHole);return}$('jT').textContent='Cargando el hoyo';loadHole.then(()=>{$('jT').textContent='Hoyo 16 del Centro Nacional';wipe(startHole)}).catch(()=>$('jT').textContent='No se ha podido cargar. Toca otra vez')};\n$('mapB').onclick=()=>{audio();const on=!(S.ph==='aim'&&S.map);S.map=on?1:0;body.toggle('map',on);if(S.ph!=='aim')toAim();else{pose();toAim()}};")
r("if(b&&!idle())S.ph='addr';menu();page(2)","if(b&&!idle())S.ph='addr';const p=zone==='hole'?1:2;b=null;menu();page(p)")
# ---- tarjeta y textos
r("L=zone==='range'?['Vuelo','Total','Desvío']:zone==='chip'?","L=zone==='hole'?(putt()?['Recorrido','Al hoyo','Golpes']:['Vuelo','Total','Al hoyo']):zone==='range'?['Vuelo','Total','Desvío']:zone==='chip'?")
r("const v=zone==='range'?","const v=zone==='hole'?(putt()?[num(D(tot),1),far(lf),RD.n]:[num(D(car)),num(D(tot))+' '+U(),far(lf)]):zone==='range'?")
r("const far=m=>m<1&&cfg.unit==='m'?","const far=m=>m>=20?num(D(m))+' '+U():m<1&&cfg.unit==='m'?")
r("function label(){const d=Math.hypot(cupL.x,cupL.z),u=Math.round(cupL.y*100);$('cName').textContent=club().name;","""const SITE={tee:'Tee',fairway:'Calle',semi:'Semirough',rough:'Rough',sand:'Búnker',green:'Green',fringe:'Antegreen',path:'Camino',stone:'Piedras'};
function label(){const d=Math.hypot(cupL.x,cupL.z),u=Math.round(cupL.y*100);$('cName').textContent=club().name;
 if(zone==='hole'){const p=putt(),g=Golf.terrain(G,P.x,P.f,P.a)(0,0),v=Math.atan(g.hf)*57.3,l=Golf.LIE[lie][0];$('cDist').textContent=p?num(D(d),1)+' '+U()+(Math.abs(u)<2?', llano':u>0?`, sube ${u} cm`:`, baja ${-u} cm`):(isFull()?'':'hasta ')+num(D(reach()))+' '+U();
  $('info').textContent='Golpe '+(RD.n+(S.ph==='fly'||S.ph==='hit'?0:1))+' · '+SITE[lie]+(p?'':(Math.abs(v)>3?v>0?' cuesta arriba':' cuesta abajo':'')+' · hoyo a '+num(D(d))+' '+U()+(Math.abs(cupL.y)>1.4?cupL.y>0?` (+${num(cupL.y)} m)`:` (−${num(-cupL.y)} m)`:''));return}""")
r("tee.visible=!!c.tee;bU.len.value=putt()?.28:zone==='chip'?1.25:1;","const ho=zone==='hole';tee.visible=!!c.tee&&onTee();bU.len.value=ho?{green:.28,fringe:.7,tee:.6,fairway:.75,semi:1.35,rough:2.3,sand:0,path:0,stone:0}[lie]:putt()?.28:zone==='chip'?1.25:1;bU.dry.value=ho&&lie==='rough'?.6:0;")
r("if(S.ph!=='menu')cfg.cl[zone]=i;","if(S.ph!=='menu'&&zone!=='hole')cfg.cl[zone]=i;")
r("if(S.ph!=='menu')setClub(cfg.club);","if(!still())setClub(cfg.club);")
r("pose();tick();save()}","pose();tick();if(S.ph==='aim')toAim();save()}")
# ---- eventos
r("if(S.ph==='menu')return;\n if(S.ph==='aim'){if(S.drag===null){S.drag=e.pointerId;S.lx=e.clientX;","if(still())return;\n if(S.ph==='aim'){if(S.drag===null){S.drag=e.pointerId;S.lx=e.clientX;if(S.map)mapAim(e);")
r("if(S.ph==='aim')turn((e.clientX-S.lx)*SENS[zone]);","if(S.ph==='aim')S.map?mapAim(e):turn((e.clientX-S.lx)*SENS[ST()]);")
r("const turn=d=>{P.a+=d;pose()}","const ray=new T.Raycaster(),mapAim=e=>{ray.setFromCamera(new T.Vector2(e.clientX/W*2-1,1-e.clientY/H*2),cam);const o=ray.ray,t=(-o.origin.y)/o.direction.y,q=o.at(t,V(0,0,0));if(Math.hypot(q.x,q.z)>3)turn(Math.atan2(q.x,-q.z))};\nconst turn=d=>{P.a+=d;pose()}")
r("if(S.ph==='menu'||n-wl<140","if(still()||n-wl<140")
r("turn(d*(zone==='putt'?.0022:.005))","turn(d*(ST()==='putt'?.0022:.004))")
r("return}if(S.ph==='menu')return;const k=e.key.toLowerCase()","return}if(still())return;const k=e.key.toLowerCase()")
r("else if(k==='m')mover();","else if(k==='m')zone==='hole'?$('mapB').click():mover();")
r("if(/^[1-9]$/.test(k))setClub(+k-1);","if(/^\\d$/.test(k))setClub((+k+9)%10);")
r("M mover la bola,","M mapa o mover la bola,")
# ---- sucesos
r(" else if(e.type==='hole'){sunk=.001;"," else if(e.type==='water'){const Q=V(b.p[2],b.p[1]+.05,-b.p[0]);word('¡Al agua!');puff('lowpass',900,.45,.34);puff('highpass',2400,.3,.10);tone(240,70,.22,.2);if(J)burst(Q,34*J|0,['#ffffff','#bfeaf5','#5fc4dd'],2.2,6.5,.17,V(0,0,-.3));for(let i=0;i<3;i++){const r=rings[ri++%3];r.t=-i*.14;r.position.copy(Q);r.s=1.5+i*.9}}\n else if(e.type==='hole'){sunk=.001;")
i=s.index("function events(){");j=s.index("function frame(dt){",i);blk=s[i:j]
blk=blk.replace("['#7fce55','#4ea23c','#fffdf6']","e.k==='rough'?['#d9c871','#a9b653','#fffdf6']:e.k==='path'||e.k==='stone'?['#efe2c0','#d8c79c']:['#7fce55','#4ea23c','#fffdf6']").replace("zone==='chip'?.05:.1","ST()==='chip'?.05:.1").replace("zone==='chip'?.45:1","ST()==='chip'?.45:1");s=s[:i]+blk+s[j:]
# ---- bucle
i=s.index("function frame(dt){");j=s.index("let last=0,run=true;",i);blk=s[i:j]
def b(a,c,n=1):
    global blk
    assert blk.count(a)==n,(blk.count(a),a[:110]);blk=blk.replace(a,c)
b("I=idle(),mn=S.ph==='menu';","I=idle(),mn=still(),sty=ST();")
b("zone==='chip'?.6:.28,zone==='chip'?1:1.2","sty==='chip'?.6:.28,sty==='chip'?1:1.2")
b("(zone==='range'?.0072:.0058)","(sty==='range'?.0072:.0058)")
b("ball.visible=!(sunk>.3);","ball.visible=!(sunk>.3)&&!(b&&b.mode==='water')&&S.ph!=='end';if(S.map&&kMap>.5){ball.scale.setScalar(pinD()*.011+1.2);ball.position.y+=2}")
b("blob.material.opacity=sunk?0:","blob.material.opacity=sunk||(b&&b.mode==='water')||S.ph==='end'?0:")
b("flow.visible=!!G&&S.ph==='aim'&&zone!=='range';","flow.visible=!!G&&S.ph==='aim'&&sty!=='range'&&!S.map;")
b("zone==='chip'?.01:.16","sty==='chip'?.01:.16")
b("r.visible=k<1;","r.visible=k>=0&&k<1;")
b("/* cámara */\n if(mn){","/* cámara */\n if(zone==='hole'){const t=cam.position.distanceTo(cupL),k=kMap>.4?pinD()*.035+4:Math.min(4,Math.max(1,t*.02));cup.p.scale.set(k,k,k);cup.p.position.y=.95*k;cup.f.scale.setScalar(.36*k);cup.f.position.y=1.36*k}\n hU.fg.value=1-kMap;if(zone==='hole'){scene.fog.near=180+kMap*3000;scene.fog.far=800+kMap*6000}\n $('tgC').style.display=$('tgP').style.display='none';\n if(S.ph==='intro'||S.ph==='end'){flyCam();ren.render(scene,cam);return}\n if(mn){")
b("kAim+=clamp(d-kAim,-dt/.42,dt/.42)}","kAim+=clamp(d-kAim,-dt/.42,dt/.42);const m=S.map&&S.ph==='aim'?1:0;kMap+=clamp(m-kMap,-dt/.55,dt/.55)}")
b("else if(S.ph==='fly')kCam=","else if(S.ph==='fly')kMap=0,kCam=")
b("ch=zone==='chip',","ch=sty==='chip',")
b(":1.7+u*.97+Math.min(1.6,f*.03)+(dn?1:0)",":Math.max(u*.97,gy(r,-(f-g)),gy(r,-f))+1.7+Math.min(1.6,Math.max(0,f)*.03)+(dn?1:0)")
b("if(b.cup)fT.lerp(cupL,putt()?.3:.22);","if(b.cup&&sty!=='range')fT.lerp(cupL,putt()?.3:.22);")
b("if(doneT>(b.mode==='hole'?1.5:zone==='range'?1.5:1.7))newBall()","if(doneT>(b.mode==='hole'?1.5:b.mode==='water'?1.9:zone==='hole'&&res.out?2:zone==='range'?1.5:1.7))newBall()")
b("(putt()?0:zone==='chip'?.5:1)","(putt()?0:sty==='chip'?.5:1)")
b(" if(b&&S.ph==='fly'&&!res.shown)",""" if(kMap>0&&I){ /* mapa: desde arriba, con la línea bola-bandera ocupando la pantalla */
  const e=ease(kMap),c=V(cupL.x/2,0,cupL.z/2),dr=V(cupL.x,0,cupL.z).normalize(),pt=W<H,D=pinD()+26,h=D/(2*Math.tan(cam.fov/114.59)*(pt?.58:cam.aspect*.74)),u=pt?dr:V(dr.z,0,-dr.x);
  M4.lookAt(V(c.x,h,c.z),c,u);fQ.setFromRotationMatrix(M4);cam.position.lerp(V(c.x-(pt?0:0),h,c.z),e);cam.quaternion.slerp(fQ,e)}
 if(S.ph==='aim'&&zone==='hole'&&sty!=='putt'){cam.updateMatrixWorld();const tg=(id,p,t)=>{const q=p.clone().project(cam),el=$(id);if(q.z>1||Math.abs(q.x)>1.05||Math.abs(q.y)>1)return;el.style.display='block';el.textContent=t;const x=clamp((q.x+1)/2*W,44,W-44),y=clamp((1-q.y)/2*H,150,H-(H<520?120:190));el.style.transform=`translate(${x}px,${y}px) translate(-50%,-135%)`};
  if(sty==='range'&&(kMap>.9||kMap===0))tg('tgC',V(0,aimA.g+aimA.D*(kMap>.5?.02:.052),-aimA.D),num(D(aimA.D))+' '+U());if(kMap>.9)tg('tgP',V(cupL.x,cupL.y+6,cupL.z),num(D(pinD()))+' '+U())}
 if(b&&S.ph==='fly'&&!res.shown)""")
s=s[:i]+blk+s[j:]
r("window.lab={","window.lab={startHole,teeOff,setSpot,get RD(){return RD},get C16(){return C16},loadHole,get lie(){return lie},mapOn:()=>$('mapB').click(),ST,")
r("shots:0,cl:{","shots:0,tee:'amarillas',cl:{")
open('index.html','w').write(s);print(len(s))
