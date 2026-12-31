/* Bolas de marca: cada una cambia un poco el vuelo (Golf.bola) y se puede personalizar con lo justo. La llama pantalla.js con EQNbolas(k,E,L2).
   Se enseñan en la pestaña Bolas de Equipo. En modo pruebas: pru('bo'). Los números salen de tools/balance/bolas.js */
window.EQNbolas=(k,E,{MA,bar,L2})=>{
const {T,V,Golf,CLUBS,cfg,LX,num,D,U,tex,part,hull,lum,toon,stage,save}=k,INK='#16324a',W='#fffdf6';
/* v, la, sl, sw, cur, wd, pl: ver Golf.bola en index.html */
const B={
 cubo:{n:['Del cubo','Range ball'],m:'',t:['La de siempre. Ni quita ni pone.','The usual one. Nothing added, nothing taken.'],c:'#ff5a3c'},
 donut:{n:['Donut','Donut'],m:'ring',t:['Blandita y recta. Perdona hasta en el putt.','Soft and straight. Forgives even with the putter.'],c:'#ff8a3c',f:{v:.98,la:.2,sl:.94,sw:.86,cur:.91,wd:1,pl:.88}},
 globo:{n:['Globo','Balloon'],m:'ring',t:['La que más sube. Con viento, sufre.','The highest flier. Wind is not its friend.'],c:'#ff8a3c',f:{v:1.007,la:1.4,sl:.98,sw:.95,cur:.95,wd:1.05,pl:1}},
 fp5:{n:['FP5','FP5'],m:'finger',t:['Un poco más de todo, también al torcerse.','A bit more of everything, crooked shots included.'],c:'#2b8fe0',f:{v:1.005,la:0,sl:.98,sw:1.02,cur:1.09,wd:.98,pl:1}},
 dardo:{n:['Dardo','Dart'],m:'finger',t:['Va baja, el viento la mueve menos y rueda más.','Flies low, shrugs off wind and rolls out.'],c:'#2b8fe0',f:{v:.986,la:-1.1,sl:.94,sw:.88,cur:1.08,wd:.92,pl:1}},
 toe:{n:['Toe V1','Toe V1'],m:'feet',t:['La que más muerde en el green.','The most bite on the greens.'],c:'#d3262f',f:{v:1.001,la:.2,sl:1,sw:1.12,cur:1.05,wd:.96,pl:1}},
 toex:{n:['Toe V1x','Toe V1x'],m:'feet',t:['La más larga. Y la que más se tuerce.','The longest. Also the most crooked.'],c:'#d3262f',f:{v:1.02,la:0,sl:.94,sw:.98,cur:1.18,wd:.97,pl:1}}},
 KS=Object.keys(B),CO=['#ffffff','#ffe45c','#ff9a4d','#ff8fb1','#7fe3b0','#7cc4f0','#b79be8','#3a4650'],LI=[['1',['Línea','Line']],['3',['Triple','Triple']],['f',['Flecha','Arrow']],['0',['Sin línea','No line']]];
/* cfg.bl = {m: bola que llevas, p: {bola: {k color, l línea, n marca}}} */
const bl=()=>{const o=cfg.bl=cfg.bl||{m:'cubo',p:{}};if(!B[o.m])o.m='cubo';o.p=o.p||{};return o},di=id=>({k:'#ffffff',l:'1',n:'',...bl().p[id]});
/* ---------- El dibujo ---------- nombre de la bola en dos lados y, entre medias, la línea y tu marca */
const txt=(x,s,X,Y,px,mw,c,b)=>{x.save();x.font=`${px}px "Lilita One",Nunito,sans-serif`;x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';x.translate(X,Y);x.scale(Math.min(1,mw/x.measureText(s).width),1);x.strokeStyle=b;x.lineWidth=px*.24;x.strokeText(s,0,0);x.fillStyle=c;x.fillText(s,0,0);x.restore()};
const pinta=(x,w,h,id)=>{const q=B[id],o=di(id),cl=lum(o.k)>.45,c=q.c,tc=cl?INK:W;x.fillStyle=o.k;x.fillRect(0,0,w,h);
 x.fillStyle=cl?'#16324a22':'#ffffff26';for(let j=0;j<12;j++)for(let i=0;i<24;i++){const y=(j+.5)/12;x.beginPath();x.ellipse((i+(j%2)*.5)*w/24,y*h,5.2/Math.max(.35,Math.sin(y*Math.PI)),5.2,0,0,7);x.fill()}
 /* con marca, la marca va encima de la línea, como el número en las bolas de verdad */
 const n=(o.n||'').trim(),A=q.m?w*.098:w*.25,Y=n&&o.l!=='0'?h*.60:h*.5;x.fillStyle=c;
 for(const X of[0,w*.5,w]){x.fillStyle=c;if(o.l==='1')x.fillRect(X-A,Y-9,A*2,18);else if(o.l==='3'){x.fillRect(X-A,Y-7,A*2,14);for(const s of[-1,1])x.fillRect(X-A*.72,Y+s*20-4,A*1.44,8)}
  else if(o.l==='f'){const a=w*.098;x.fillRect(X-a,Y-7,a*1.5,14);x.beginPath();x.moveTo(X+a,Y);x.lineTo(X+a*.42,Y-24);x.lineTo(X+a*.42,Y+24);x.fill()}
  if(n)txt(x,n,X,o.l==='0'?h*.5+2:h*(o.l==='3'?.40:.425),56,104,tc,o.k)}
 if(q.m)for(const X of[w*.25,w*.75]){txt(x,L2(q.n),X,h*.455,50,150,c,o.k);txt(x,MA[q.m].n,X,h*.635,21,110,tc,o.k)}};
let tx=null,tk='';const clave=id=>{const o=di(id);return[id,o.k,o.l,o.n,cfg.lang].join('|')},
 dibuja=()=>{const c=clave(bl().m);if(c!==tk||!tx){const v=tx;tk=c;tx=tex(512,256,(x,w,h)=>pinta(x,w,h,bl().m));tx.anisotropy=4;if(mesh&&mesh.material){mesh.material.map=tx;mesh.material.needsUpdate=true}if(v)v.dispose()}return tx};
/* miniatura plana: la cara del nombre envuelta en un círculo */
const cara=(el,id)=>{const c=document.createElement('canvas');c.width=512;c.height=256;pinta(c.getContext('2d'),512,256,id);const s=c.getContext('2d').getImageData(0,0,512,256).data,N=92;el.width=el.height=N;const x=el.getContext('2d'),I=x.createImageData(N,N),d=I.data;
 for(let j=0;j<N;j++)for(let i=0;i<N;i++){const a=(i+.5)/N*2-1,b=(j+.5)/N*2-1,r=a*a+b*b;if(r>1)continue;const z=Math.sqrt(1-r),u=.25+Math.atan2(a,z)/6.2832,v=Math.acos(-b)/Math.PI,p=((Math.min(255,v*256|0))*512+(u*512|0))*4,q=(j*N+i)*4,l=.86+.14*Math.min(1,Math.max(0,(-a*.4-b*.6+z*.7)));d[q]=s[p]*l;d[q+1]=s[p+1]*l;d[q+2]=s[p+2]*l;d[q+3]=255*Math.min(1,(1-Math.sqrt(r))*N/2)}
 x.putImageData(I,0,0);x.lineWidth=7;x.strokeStyle=INK;x.beginPath();x.arc(N/2,N/2,N/2-4,0,7);x.stroke()};
/* ---------- Lo que hace: sale de las físicas, contra la de siempre ---------- */
let DA=null;const datos=()=>{if(DA)return DA;DA={};const v=llevo(),dr=CLUBS[0],i7=CLUBS.find(c=>c.id==='7I'),vu=(c,pa,w)=>{const b=Golf.launch(Golf.shot(c,1,1,pa,0,1),false);b.gnd=()=>({h:0,hf:0,hr:0,k:c===dr?'fairway':'green'});if(w)b.wind=[0,w*Golf.BL.wd];Golf.run(b);return b};
 for(const id of KS){Golf.bola(fis(id));const a=vu(dr,0),c=vu(dr,5),h=vu(i7,0),l=vu(i7,0,25/3.6);DA[id]={to:a.p[0],cu:Math.abs(c.p[2]),ro:h.p[0]-h.carry,vi:Math.abs(l.p[2])}}Golf.bola(v);return DA};
const fis=id=>B[id].f?{id,...B[id].f}:null,llevo=()=>on?fis(bl().m):null;
const far=v=>num(D(v))+' '+U();
function stats(id){const a=datos()[id],z=datos().cubo,d=Math.round(D(a.to-z.to));return`<div class="eqSt">${[[LX('Distancia','Distance'),d?(d>0?'+':'−')+num(Math.abs(d))+' '+U():LX('Normal','Normal'),.6+(a.to-z.to)/16],[LX('Recta','Straight'),'±'+far(a.cu),.6-(a.cu-z.cu)/11],[LX('Parada','Stopping'),a.ro<-.6?LX('vuelve ','back ')+far(-a.ro):'+'+far(Math.max(0,a.ro)),.6-(a.ro-z.ro)/7],[LX('Con viento','In wind'),'±'+far(a.vi),.6-(a.vi-z.vi)/7]].map(([n,t,v])=>`<div><span>${n}</span><b>${t}</b>${bar(v)}</div>`).join('')}</div>`}
/* ---------- Pantalla ---------- */
let ed=0;const nom=id=>L2(B[id].n),pen='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#16324a" stroke-width="3" stroke-linejoin="round" aria-hidden="true"><path d="M4 20l1-5L16 4l4 4L9 19z"/></svg>';
const html=go=>{const id=bl().m,o=di(id);if(ed)return`<div class="blF"><span>${LX('Color','Color')}</span><div class="blC">${CO.map(c=>`<button type="button" data-bc="${c}" aria-pressed="${o.k===c}" aria-label="${c}" style="--c:${c}"></button>`).join('')}</div></div><div class="blF"><span>${LX('Línea','Line')}</span><div class="blL">${LI.map(([v,n])=>`<button type="button" data-bv="${v}" aria-pressed="${o.l===v}">${L2(n)}</button>`).join('')}</div></div><label class="blF"><span>${LX('Tu marca','Your mark')}</span><input class="blN" maxlength="4" autocomplete="off" autocapitalize="characters" spellcheck="false" enterkeyhint="done" placeholder="${LX('Iniciales o número','Initials or number')}" value="${String(o.n).replace(/[<>&"]/g,'')}"></label><div class="eqA"><button type="button" class="lnk" data-bx="0">${LX('Dejarla de serie','Reset')}</button><button type="button" class="pill big eqGo" data-bx="e">${LX('Listo','Done')}</button></div>`;
 return`<div class="eqR blR">${KS.map(q=>`<button type="button" class="eqT${q===id?' bO':''}" data-b="${q}" aria-pressed="${q===id}" aria-label="${nom(q)}" style="--m:${B[q].m?MA[B[q].m].c:'#8f9ba5'}"><canvas data-bk="${q}"></canvas></button>`).join('')}</div><p class="eqX">${L2(B[id].t)}</p>${stats(id)}<div class="eqA eq2"><button type="button" class="pill big blP" data-bx="e">${pen}${LX('Personalizar','Customize')}</button>${go}</div>`};
const caras=R=>R.querySelectorAll('canvas[data-bk]').forEach(c=>cara(c,c.dataset.bk));
const mia=f=>{const o=bl();o.p[o.m]={...di(o.m),...f};pone()};
/* devuelve 1 si el toque era suyo */
function toca(d){if(d.b){bl().m=d.b;gi=0;pone(1);return 1}if(d.bc){mia({k:d.bc});return 1}if(d.bv!==undefined){mia({l:d.bv});return 1}if(d.bx){if(d.bx==='e')ed=ed?0:1;else{delete bl().p[bl().m];pone()}return 1}return 0}
/* ---------- La bola en 3D ---------- */
const G=new T.Group();let mesh=null,gi=0,ga=0,R0=.30;G.visible=false;stage.parent.add(G);
function monta(){mesh=new T.Mesh(new T.SphereGeometry(R0,48,32),toon('#ffffff',{map:dibuja(),emissive:'#667788',emissiveIntensity:.16}));const h=new T.Mesh(mesh.geometry,hull(.0105));G.add(mesh,h)}
const mueve=(p,l,t,gA)=>{if(!mesh)monta();gi+=.011;const d=R0/(.268*gA*1.12);G.position.set(0,1.5,0);mesh.rotation.set(.10,-1.5708*0+(ga+=((ed?-1.5708:0)-ga)*.1)+Math.sin(gi*.55)*(ed?.35:1.05)+3.1416,.06);l.set(0,1.5,0);p.set(0,1.5+d*.05,d);return d};
/* ---------- Encendido ---------- */
let on=0;function pone(f){if(f){Golf.bola(llevo());k.bolaCambia()}k.premPon();save()}
function pon(){const v=k.pru('bo')&&E.on()?1:0;if(v===on)return;on=v;DA=null;if(!on&&!cfg.bl)return;Golf.bola(llevo());k.bolaCambia();k.premPon()}
document.head.insertAdjacentHTML('beforeend',`<style>#eqn .blR{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px;margin:0;padding:1px 0 3px;overflow:visible}#eqn .blR .eqT{height:56px;border-radius:13px}.blR canvas{width:34px;height:34px;display:block;margin-top:-8px}
.blF{display:grid;gap:8px}.blF>span{font:800 14px/1 Nunito,sans-serif}.blC{display:grid;grid-template-columns:repeat(8,1fr);gap:6px}#eqn .blC button{aspect-ratio:1;min-width:0;padding:0;border:3px solid var(--ink);border-radius:50%;background:var(--c)}#eqn .blC [aria-pressed=true]{box-shadow:0 0 0 3px var(--paper),0 0 0 6px var(--hot)}
.blL{display:grid;grid-template-columns:repeat(4,1fr);border:2.5px solid var(--ink);border-radius:14px;overflow:hidden}#eqn .blL button{border:0;height:44px;padding:0 2px;background:#fff;font:800 14px/1 Nunito,sans-serif}#eqn .blL button+button{border-left:2px solid var(--ink)}#eqn .blL [aria-pressed=true]{background:var(--sun)}
.blN{height:48px;box-sizing:border-box;width:100%;border:2.5px solid var(--ink);border-radius:14px;background:#fff;color:var(--ink);padding:0 14px;font:800 18px/1 Nunito,sans-serif}.blN::placeholder{color:#16324a80}#eqn .blP{display:flex;align-items:center;justify-content:center;gap:7px;font-size:17px}
#eqn[data-b5] #enG{grid-template-columns:repeat(5,1fr)}#eqn[data-b5] #enG button{font-size:14px}@media(max-width:374px){#eqn[data-b5] #enG button{font-size:12.5px}.blR canvas{width:30px;height:30px}#eqn .blL button{font-size:12.5px}#eqn .blP{font-size:15px}}</style>`);
return window.BOLAS={B,KS,get on(){return on},pon,html,caras,toca,mia,mueve,G,nom:()=>nom(bl().m),marca:()=>B[bl().m].m,fis,datos,bl,sal(){ed=0;G.visible=false},viste(m){m.map=dibuja();m.color.set('#ffffff');m.emissive.set('#666677')}}};
