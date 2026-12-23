s=open('/home/claude/golf/v98.html',encoding='utf-8').read()
def rep(a,b):
    global s
    n=s.count(a)
    assert n==1,(n,a[:80])
    s=s.replace(a,b)
# ---- gorros por puesto ----
rep("const HATS=new Set(),gz=t=>t&&HATS.has(t)?' gz':'',HATI='<i class=\"hti\" role=\"img\" aria-label=\"Gorro de Navidad\"></i>',",
"""const HATS=new Map(),htier=n=>n===1?'g':n===2?'s':n===3?'b':n<=7?'r':'e',gz=t=>t&&HATS.has(t)?' gz h-'+HATS.get(t):'',HATI=t=>`<i class="hti h-${HATS.get(t)}" role="img" aria-label="Gorro de Navidad"></i>`,""")
rep("HATS.clear();t.forEach(x=>HATS.add(x));$('meI').classList.toggle('gz',!!myTag&&HATS.has(myTag))","HATS.clear();t.forEach((x,i)=>HATS.set(x,htier(i+1)));meHat()")
rep("$('meI').classList.toggle('gz',!!myTag&&HATS.has(myTag));const n=","meHat();const n=")
rep("${HATS.has(q.tag)?HATI:''}","${HATS.has(q.tag)?HATI(q.tag):''}")
rep("function meUI(o){","function meHat(){const el=$('meI'),h=myTag&&HATS.get(myTag);el.classList.remove('h-g','h-s','h-b','h-r','h-e');el.classList.toggle('gz',!!h);if(h)el.classList.add('h-'+h)}\nfunction meUI(o){")
rep("R.pos<=10)kHat(x,KW/2+40+w/2-8,716,.62,.24)}","R.pos<=10){const im=HIMG[htier(R.pos)];if(im.complete&&im.naturalWidth){x.save();x.translate(KW/2+40+w/2-6,706);x.rotate(.24);x.drawImage(im,-52,-48,104,82);x.restore()}}}")
rep("let myTag='';","""let myTag='';
/* gorros del Reto: 1.º oro, 2.º plata, 3.º bronce; 4.º a 7.º rojo; 8.º a 10.º de paje, verde */
const HIMG={};{const I='%2316324a',svg=b=>"data:image/svg+xml,"+("<svg xmlns='http://www.w3.org/2000/svg' width='192' height='152' viewBox='0 0 48 38'>"+b+"</svg>").replace(/</g,'%3C').replace(/>/g,'%3E').replace(/#/g,'%23'),
 star=(x,y,r,f='#fff')=>`<path d='M${x} ${y-r}Q${x} ${y} ${x+r} ${y}Q${x} ${y} ${x} ${y+r}Q${x} ${y} ${x-r} ${y}Q${x} ${y} ${x} ${y-r}z' fill='${f}'/>`,
 metal=(a,b,c,trim)=>svg(`<defs><linearGradient id='m' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='${b}'/><stop offset='.28' stop-color='${a}'/><stop offset='.45' stop-color='${b}'/><stop offset='.62' stop-color='${c}'/><stop offset='.8' stop-color='${a}'/><stop offset='1' stop-color='${c}'/></linearGradient></defs><g stroke='#16324a' stroke-width='2.6' stroke-linejoin='round'><path d='M8 27C10 11 24 2 38 9l-3 3c3 4 4 9 4 15z' fill='url(#m)'/><rect x='4' y='24' width='38' height='10' rx='5' fill='${trim}'/><circle cx='40' cy='11' r='5' fill='url(#m)'/></g>`+star(17,16,6.5)+star(29,29,4,c)+star(14,29,3,c)+star(44,26,4.5,a)+star(6,9,5,a)),
 red=svg(`<g stroke='#16324a' stroke-width='3' stroke-linejoin='round'><path d='M8 27C10 11 24 2 38 9l-3 3c3 4 4 9 4 15z' fill='#e23b3f'/><rect x='4' y='24' width='38' height='10' rx='5' fill='#fff'/><circle cx='40' cy='11' r='5' fill='#fff'/></g>`),
 elf=svg(`<g stroke='#16324a' stroke-width='2.6' stroke-linejoin='round'><path d='M9 28C15 14 22 3 30 2C36 2 41 8 43 15C38 12 34 12 33 14L37 28z' fill='#2fa84f'/><path d='M5 25L11 33L17 27L23 34L29 27L35 33L41 25L40 36H6z' fill='#e23b3f'/><path d='M6 24H40V29H6z' fill='#ffc93c'/><circle cx='43' cy='17' r='4' fill='#ffc93c'/></g>`);
 const all={g:metal('#fff6a8','#ffc51f','#c77f00','#fffdf6'),s:metal('#ffffff','#c3d2df','#6f879d','#eef7ff'),b:metal('#ffd9b0','#d9813f','#8a3f12','#fffdf6'),r:red,e:elf};
 const st=document.createElement('style');st.textContent=Object.entries(all).map(([k,u])=>{const im=HIMG[k]=new Image();im.src=u;return`.av.h-${k},.hti.h-${k}{--gor:url("${u}")}`}).join('')+'.av.h-g::after,.av.h-s::after,.av.h-b::after{top:-50%;left:-6%;width:112%;height:89%}.hti.h-g,.hti.h-s,.hti.h-b{width:29px;height:23px}.av.h-g::after{filter:drop-shadow(0 0 4px #ffd23f)}.av.h-s::after{filter:drop-shadow(0 0 4px #e8f6ff)}.av.h-b::after{filter:drop-shadow(0 0 4px #ffa45c)}';document.head.appendChild(st)}
""")
assert s.count("Los 10 primeros se llevan el gorro. Se cierra el 31 de diciembre.")==2
s=s.replace("Los 10 primeros se llevan el gorro. Se cierra el 31 de diciembre.","Podio con gorro de oro, plata y bronce; rojo del 4.º al 7.º y de paje del 8.º al 10.º. Cierra el 31 de diciembre.")
# ---- arrastrar para apuntar: una sola vez por fotograma ----
rep("if(S.drag===e.pointerId){if(S.ph==='aim')S.map?mapAim(e):turn((e.clientX-S.lx)*SENS[ST()]);S.lx=e.clientX;return}",
"if(S.drag===e.pointerId){if(S.ph==='aim'){if(S.map)S.mp={clientX:e.clientX,clientY:e.clientY};else S.dd=(S.dd||0)+(e.clientX-S.lx)*SENS[ST()]}S.lx=e.clientX;return}")
rep("const end=e=>{if(S.drag===e.pointerId){S.drag=null;pose();return}","const aimNow=()=>{if(S.ph==='aim'){if(S.mp)mapAim(S.mp);else if(S.dd)turn(S.dd)}S.mp=null;S.dd=0};\nconst end=e=>{if(S.drag===e.pointerId){aimNow();S.drag=null;pose();return}")
rep("if(S.drag===null){S.drag=e.pointerId;S.lx=e.clientX;if(S.map)mapAim(e);","if(S.drag===null){S.drag=e.pointerId;S.lx=e.clientX;S.dd=0;S.mp=S.map?{clientX:e.clientX,clientY:e.clientY}:null;")
rep("if(Math.hypot(q.x,q.z)>3)turn(","if(Math.hypot(q.x,q.z)>8)turn(")
rep("clock+=dt;bU.time.value=clock;","clock+=dt;aimNow();snowInk();meterDots();bU.time.value=clock;")
# ---- color en la nieve ----
rep("const lookV=V(0,0,0),","""let inkS=null;function snowInk(){const sn=!!(XM||Golf.FZ.on);if(sn===inkS)return;inkS=sn;const c=sn?'#e8262b':'#ffffff';aimL.material.opacity=sn?1:.95;aimL.material.color.set(c);aimR.material.color.set(c);aimC.material.color.set(sn?'#1668e8':'#ffc93c');guide.children.forEach(m=>m.material.color.set(c))}
const lookV=V(0,0,0),""")
# ---- barra con puntos de distancia ----
rep("TB=null;if(!sh())return;const c=club(),","TB=null;FB=null;if(!sh()){const c=club(),g=G?Golf.terrain(G,P.x,P.f,P.a):null,t=[];for(const k of [0,.1,.2,.3,.4,.5,.6,.7,.8,.9,1]){const o=Golf.place(Golf.shot(c,k,1,0,0,cfg.hand),c,bpos_);if(lieOn())lieFx(o,c);const q=Golf.launch(o,0);if(g)q.gnd=g;Golf.run(q);t.push([k,Math.max(t.length?t[t.length-1][1]+.01:0,q.p[0]),q.carry])}FB=t;return}const c=club(),")

rep("const LIEOF=s=>","""/* la barra: puntos cada tantos metros (dónde PARA la bola) y la bandera del hoyo. La subida que ves en la barra es K por la de la tabla */
let FB=null,dKey='',dEls=[];const mtab=()=>sh()?TB:FB,mK=()=>sh()?1:.97;
const tAt=(t,x,i,o)=>{for(let j=1;j<t.length;j++)if(t[j][i]>=x){const a=t[j-1],b=t[j];return lerp(a[o],b[o],clamp((x-a[i])/(b[i]-a[i]||1)))}return t[t.length-1][o]};
function meterDots(){const k=[tbKey,cfg.assist,cfg.unit,P.c?P.c.join():''].join('|');if(k===dKey)return;dKey=k;const bar=$('mB').children[1];let box=bar.querySelector('.dts');if(!box){box=document.createElement('div');box.className='dts';bar.appendChild(box)}
 const t=mtab();let h='';if(t&&cfg.assist!=='real'){const u=D(1),lo=t[0][1]*u,hi=t[t.length-1][1]*u,step=[.5,1,2.5,5,10,25,50,100].find(v=>(hi-lo)/v<=11)||100;let last=-1;
  for(let d=(Math.floor(lo/step)+1)*step;d<=hi+.01;d+=step){const x=tAt(t,d/u,1,0)*mK();if(x<.05||x>.975)continue;const lb=x>.06&&Math.abs(d/step%2)<.01&&x-last>=.11;if(lb)last=x;h+=`<em data-k="${x}" class="${lb?'':'mn'}" style="left:${x*100}%"><i></i><b>${lb?d:''}</b></em>`}
  if(P.c){const d=pinD()+(putt()?.25:0);if(d<=t[t.length-1][1]*1.02&&d>t[0][1])h+=`<div class="flg" style="left:${clamp(tAt(t,d,1,0)*mK(),.02,.98)*100}%"></div>`}}
 box.innerHTML=h;dEls=[...box.querySelectorAll('em')]}
const LIEOF=s=>""")
rep("function meters(x,s,lr=null){const c=sh();","function meters(x,s,lr=null){const c=sh();dEls.forEach(e=>e.classList.toggle('on',x>=+e.dataset.k));")
rep("$('tgS').style.display='none';if(S.ph==='addr'&&sh()&&TB&&cfg.assist!=='real'&&S.max>.04&&kAim<.05){","$('tgS').style.display='none';if(S.ph==='addr'&&mtab()&&cfg.assist!=='real'&&S.max>.04&&kAim<.05){")
rep("el=$('tgS'),m=distAt(clamp(S.max)),p=P.c?pinD():0;el.style.display='block';el.textContent=far(m);",
"el=$('tgS'),T=mtab(),kk=clamp(S.max/mK()),m=tAt(T,kk,0,1),cr=tAt(T,kk,0,2),p=P.c?pinD():0;el.style.display='block';el.innerHTML=far(m)+(!putt()&&m-cr>=1?`<small>${cfg.lang==='es'?'bota':'lands'} ${far(cr)}</small>`:'');")
rep("if(cfg.hud&&sty==='range'&&(kMap>.9||kMap===0))tg('tgC',V(0,aimA.g+aimA.D*(kMap>.5?.02:.052),-aimA.D),num(D(aimA.D))+' '+U());",
"if(cfg.hud&&(sty==='range'||S.cd>0)&&(kMap>.9||kMap===0))tg('tgC',V(0,aimA.g+aimA.D*(kMap>.5?.02:.052)+(S.cd?.2:0),-aimA.D),(cfg.lang==='es'?'Bota ':'Lands ')+num(D(aimA.D))+' '+U());")
rep("#tick{position:absolute;top:0;bottom:0;width:5px;margin-left:-2px;background:var(--ink);display:none}",
"""#tick{display:none!important}
#mB .bar{overflow:visible;height:34px!important;border-radius:13px!important}#mB .bar u{border-radius:9px}
.dts{position:absolute;inset:0;pointer-events:none}.dts em{position:absolute;top:2px;width:0;display:flex;flex-direction:column;align-items:center;font-style:normal}
.dts i{width:9px;height:9px;border-radius:50%;background:#fff;border:2px solid var(--ink);box-sizing:content-box;transition:transform .08s}.dts em.on i{background:var(--hot);transform:scale(1.35)}
.dts em.mn{top:4px}.dts em.mn i{width:4px;height:4px}.dts b{font:900 11.5px/13px Nunito,sans-serif;color:var(--ink);margin-top:1px}
.dts .flg{position:absolute;top:-27px;width:3px;margin-left:-1.5px;height:30px;background:var(--ink);border-radius:2px}.dts .flg::after{content:"";position:absolute;left:3px;top:0;width:19px;height:14px;background:#e8262b;clip-path:polygon(0 0,100% 50%,0 100%)}
#tgS small{display:block;font:900 13px/15px Nunito,sans-serif;text-align:center;opacity:.75}""")
open('/home/claude/golf/index.html','w',encoding='utf-8').write(s)
s=open('/home/claude/golf/index.html',encoding='utf-8').read()
rep('"The top 10 win the hat. Closes on December 31."','"Gold, silver and bronze hats for the podium; red for 4th to 7th, elf hats for 8th to 10th. Closes on December 31."')
open('/home/claude/golf/index.html','w',encoding='utf-8').write(s)

s=open('/home/claude/golf/index.html',encoding='utf-8').read()
rep("(isFull()?'':'hasta ')+num(D(reach()))","(cfg.lang==='es'?(isFull()?'bota a ':'bota hasta '):(isFull()?'lands ':'lands up to '))+num(D(reach()))")
rep("if(cfg.hud&&(sty==='range'||S.cd>0)&&(kMap>.9||kMap===0))","if((cfg.hud&&sty==='range'||S.cd>0)&&(kMap>.9||kMap===0))")
open('/home/claude/golf/index.html','w',encoding='utf-8').write(s)
