/* Ropa de las marcas: tres conjuntos de RING, FingerMade y Feetleist. La llama nuevo.js con EQNropa(k,E).
   Cada prenda se lleva por separado: cfg.eqr={c,t,p,g,z} con «marca y número de conjunto» (ring0…feet2); lo que falta, la ropa lisa de siempre (cfg.ch) */
window.EQNropa=(k,E)=>{
const {T,V,cfg,tex,toon,part,hull,LX,shade,lum}=k,PR=['c','t','p','g','z'],INK='#16324a';
/* t: prenda de arriba (c color, a detalle, d dibujo, l logo) · p: pantalón (r raya) · g: guante · z: zapatos (s 0 clásicos, 1 deportivas) · c: gorra (v visera) */
const CO={
 ring:[
  {n:['Perdonado','Forgiven'],t:{c:'#fdfaf2',a:'#ff8a3c',d:'hombros',l:'#23282e'},p:{c:'#76828c',l:'#ffffff'},g:{c:'#fffdf6',a:'#ff8a3c'},z:{s:1,c:'#fffdf6',a:'#ff8a3c'},c:{c:'#23282e',v:'#ff8a3c',l:'#ffffff'}},
  {n:['Desierto','Desert'],t:{c:'#dd6529',a:'#ffc07a',d:'dunas',l:'#fffdf6'},p:{c:'#d8c49a',l:'#23282e'},g:{c:'#23282e',a:'#ff8a3c'},z:{s:0,c:'#a8683a',a:'#fffdf6'},c:{c:'#fffdf6',v:'#dd6529',l:'#dd6529'}},
  {n:['Puntitos','Dots'],t:{c:'#22384c',a:'#ff8a3c',d:'puntos',l:'#fffdf6'},p:{c:'#f3efe4',l:'#22384c'},g:{c:'#fffdf6',a:'#22384c'},z:{s:1,c:'#22384c',a:'#ff8a3c'},c:{c:'#22384c',v:'#22384c',l:'#fffdf6'}}],
 finger:[
  {n:['Carbono','Carbon'],t:{c:'#1d2329',a:'#2b9bff',d:'carbono',l:'#ffffff'},p:{c:'#272e35',r:'#2b9bff',l:'#ffffff'},g:{c:'#1d2329',a:'#2b9bff'},z:{s:1,c:'#1d2329',a:'#2b9bff'},c:{c:'#1d2329',v:'#2b9bff',l:'#ffffff'}},
  {n:['Congelado','Frozen'],t:{c:'#eaf7ff',a:'#4fb4f0',d:'copos',l:'#1b4f7c'},p:{c:'#41586b',r:'#bfe8ff',l:'#ffffff'},g:{c:'#fffdf6',a:'#4fb4f0'},z:{s:1,c:'#fffdf6',a:'#4fb4f0'},c:{c:'#4fb4f0',v:'#eaf7ff',l:'#ffffff'}},
  {n:['Pulgar arriba','Thumbs up'],t:{c:'#e5382f',a:'#23282e',d:'corte',l:'#ffffff'},p:{c:'#fdfaf2',r:'#e5382f',l:'#23282e'},g:{c:'#fffdf6',a:'#e5382f'},z:{s:1,c:'#fffdf6',a:'#e5382f'},c:{c:'#fffdf6',v:'#e5382f',l:'#23282e'}}],
 feet:[
  {n:['Domingo','Sunday'],t:{c:'#fffdf6',a:'#1d2a44',d:'rayas',l:'#1d2a44'},p:{c:'#1d2a44',l:'#ffffff'},g:{c:'#fffdf6',a:'#1d2a44'},z:{s:0,c:'#fffdf6',a:'#1d2a44'},c:{c:'#fffdf6',v:'#fffdf6',l:'#1d1f22'}},
  {n:['Casa club','Clubhouse'],t:{c:'#26344f',a:'#c8b68c',d:'rombos',l:'#fffdf6'},p:{c:'#cdbb93',l:'#26344f'},g:{c:'#fffdf6',a:'#c23a34'},z:{s:0,c:'#7a4a2b',a:'#fffdf6'},c:{c:'#26344f',v:'#26344f',l:'#fffdf6'}},
  {n:['Abril','April'],t:{c:'#1f7a4d',a:'#f6e27a',d:'pecho',l:'#fffdf6'},p:{c:'#f4eedd',l:'#1f7a4d'},g:{c:'#fffdf6',a:'#1f7a4d'},z:{s:0,c:'#fffdf6',a:'#1f7a4d'},c:{c:'#1f7a4d',v:'#f6e27a',l:'#fffdf6'}}]};
const eqr=cfg.eqr=cfg.eqr&&typeof cfg.eqr==='object'?cfg.eqr:{},pz=(q,id)=>{const m=/^(ring|finger|feet)([0-2])$/.exec(id||'');return m?{m:m[1],i:+m[2],...CO[m[1]][m[2]][q]}:null};
/* logos */
const RL={ring:[0,0,640,128],finger:[0,134,640,193],feet:[0,333,640,156],fm:[0,495,190,147]},im=new Image();let ok=0;im.onload=()=>{ok=1;if(E.on())k.re()};im.src='equipo/logos.webp?v=1';
const tin={};function logo(x,n,cx,cy,w,c){if(!ok)return;const[X,Y,W,H]=RL[n],q=tin[n+c]??=(()=>{const a=document.createElement('canvas');a.width=W;a.height=H;const b=a.getContext('2d');b.drawImage(im,X,Y,W,H,0,0,W,H);b.globalCompositeOperation='source-in';b.fillStyle=c;b.fillRect(0,0,W,H);return a})();x.drawImage(q,cx-w/2,cy-w*H/W/2,w,w*H/W)}
/* lo que se lleva puesto: la ropa lisa con las prendas de marca encima */
function ropa(){const M={...cfg.ch,b:{}};for(const q of PR){const o=pz(q,eqr[q]);if(!o)continue;M.b[q]=eqr[q];if(q==='t')M.tc=o.c;else if(q==='p')M.pc=o.c;else if(q==='g'){M.g=1;M.gc=o.c}else if(q==='z'){M.z=o.s;M.zc=o.c}}if(ok)M.l=1;return M}
/* ---------- Telas ---------- */
const copo=(x,X,Y,r,c)=>{x.strokeStyle=c;x.lineWidth=r*.16;x.lineCap='round';for(let i=0;i<6;i++){const a=i*Math.PI/3,C=Math.cos(a),S=Math.sin(a);x.beginPath();x.moveTo(X,Y);x.lineTo(X+C*r,Y+S*r);for(const d of[-.6,.6]){x.moveTo(X+C*r*.55,Y+S*r*.55);x.lineTo(X+C*r*.55+Math.cos(a+d)*r*.38,Y+S*r*.55+Math.sin(a+d)*r*.38)}x.stroke()}},DOT=['#ff5a3c','#ffc93c','#4fb4f0','#63c04a','#fffdf6','#c58bff'];
/* dibujo de la tela sobre un lienzo w × h; e: tamaño del motivo */
function tela(x,w,h,o,e,to){x.fillStyle=o.c;x.fillRect(0,0,w,h);const R=(n=>()=>(n=(n*16807)%2147483647)/2147483647)(11);
 if(o.d==='puntos')for(let j=0,y=e*.6;y<h+e;y+=e*1.15,j++)for(let X=(j%2)*e*.75,i=0;X<w+e;X+=e*1.5,i++){x.fillStyle=DOT[(i*5+j*3)%6];x.beginPath();x.arc(X,y,e*.21,0,7);x.fill()}
 else if(o.d==='carbono'){const s=e*.34;for(let y=0,j=0;y<h;y+=s,j++)for(let X=0,i=0;X<w;X+=s,i++){x.fillStyle=(i+j)%2?'#262e36':'#171c21';x.fillRect(X,y,s,s)}if(to){x.strokeStyle=o.a;x.lineWidth=e*.20;for(const u of[.36,.64]){x.beginPath();x.moveTo(w*u,0);x.quadraticCurveTo(w*(u+(u<.5?-.10:.10)),h*.5,w*u,h);x.stroke()}}}
 else if(o.d==='copos'){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#fafdff');g.addColorStop(1,'#a9dcf8');x.fillStyle=g;x.fillRect(0,0,w,h);for(let j=0,y=e*.5;y<h+e;y+=e*1.5,j++)for(let X=(j%2)*e;X<w+e;X+=e*2)copo(x,X,y,e*(.30+.18*R()),'#ffffff')}
 else if(o.d==='rombos'){const a=e*1.25,b=e*1.9;for(let j=-1;j*b<h+b;j++)for(let i=-1;i*a*2<w+a*2;i++){const X=i*a*2,Y=j*b*2*.5+(0),f=(i+j)%2;x.fillStyle=f?o.a+'d8':'#40537aee';x.beginPath();const q=X+(j%2?a:0);x.moveTo(q,Y-b*.5);x.lineTo(q+a*.5,Y);x.lineTo(q,Y+b*.5);x.lineTo(q-a*.5,Y);x.fill()}x.strokeStyle='#c23a34aa';x.lineWidth=e*.05;x.setLineDash([e*.2,e*.13]);for(let i=-20;i<40;i++){x.beginPath();x.moveTo(i*a,0);x.lineTo(i*a+h*a/b,h);x.moveTo(i*a,0);x.lineTo(i*a-h*a/b,h);x.stroke()}x.setLineDash([])}
 else if(o.d==='rayas'){for(let y=e*.4;y<h;y+=e*.95){x.fillStyle=o.a+'d0';x.fillRect(0,y,w,e*.13)}}
 else if(o.d==='dunas'&&to){for(const[Y,c]of[[.58,'#ee8a45'],[.70,'#f6ae6a'],[.82,'#fbd29b']]){x.fillStyle=c;x.beginPath();x.moveTo(0,h);x.lineTo(0,h*Y);for(let i=0;i<=8;i++)x.lineTo(w*i/8,h*(Y+.045*Math.sin(i*1.7+Y*20)));x.lineTo(w,h);x.fill()}}
 else if(o.d==='corte'&&to){x.fillStyle=o.a;x.beginPath();x.moveTo(0,h);x.lineTo(0,h*.60);x.lineTo(w*.5,h*.72);x.lineTo(w,h*.60);x.lineTo(w,h);x.fill();x.strokeStyle='#ffffff';x.lineWidth=e*.16;x.beginPath();x.moveTo(0,h*.60);x.lineTo(w*.5,h*.72);x.lineTo(w,h*.60);x.stroke()}
 else if(o.d==='pecho'&&to){x.fillStyle=o.a;x.fillRect(0,h*.475,w,h*.045);x.fillRect(0,h*.545,w,h*.018)}
 else if(o.d==='hombros'&&to){x.fillStyle=o.a;x.fillRect(0,0,w,h*.27);x.fillStyle='#23282e';x.fillRect(0,h*.27,w,h*.018)}}
const mat=t=>toon('#ffffff',{map:t}),pega=t=>new T.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2}),SL={ring:'ring',finger:'finger',feet:'feet'};
/* logo en una pieza redonda: un trozo de cilindro o de esfera un pelo por encima */
const parcheC=(rt,rb,h,g,y,f,u0=0,uL=6.2832,W=512,H=256)=>{const m=new T.Mesh(new T.CylinderGeometry(rt,rb,h,26,1,true,u0,uL),pega(tex(W,H,f)));m.position.y=y;m.renderOrder=1;g.add(m);return m},
 parcheE=(r,phi,dp,th,dt,f,W=512,H=256)=>new T.Mesh(new T.SphereGeometry(r,18,10,phi-dp/2,dp,th-dt/2,dt),pega(tex(W,H,f)));
/* cambia el color liso de las piezas que lo lleven por la tela */
const forra=(g,c,m)=>g.traverse(q=>{if(q.isMesh&&q.material.color&&q.material.isMeshToonMaterial&&!q.material.map&&'#'+q.material.color.getHexString()===c)q.material=m});
const hex=c=>'#'+new T.Color(c).getHexString();
function marca(M,{hands,arms,shoes,torso}){const t=pz('t',M.b.t),p=pz('p',M.b.p),g=pz('g',M.b.g),z=pz('z',M.b.z);
 if(t){const li=hex(t.c),LG=SL[t.m],tr=torso.children.filter(q=>q.material.color&&'#'+q.material.color.getHexString()===li);
  /* el tronco: frente en u=.5, espalda en u=0 */
  const tt=tex(1024,512,(x,w,h)=>{tela(x,w,h,t,64,1);const bl=/puntos|rombos|rayas/.test(t.d);
   if(bl){x.fillStyle=t.c;for(const[X,Y,a,b]of[[.60,.40,150,52],[.02,.36,250,84]]){x.beginPath();x.roundRect(w*X-a/2,h*Y-b/2,a,b,b/2);x.fill()}}
   logo(x,LG,w*.60,h*.40,t.m==='ring'?104:130,t.l);for(const X of[.02,1.02])logo(x,LG,w*X,h*.36,t.m==='ring'?200:226,t.l)});tt.wrapS=T.RepeatWrapping;
  tr.forEach((q,i)=>{if(q.scale.x>.12)q.material=mat(tt);else if(t.d==='hombros')q.material=toon(t.a);else if(t.d!=='pecho'&&t.d!=='corte'&&t.d!=='dunas')q.material=mat(tex(256,128,(x,w,h)=>tela(x,w,h,t,30,0)))});
  /* mangas, con el logo a lo largo */
  arms.forEach((a,i)=>{const T_=M.t,h=T_?.46:1,y=T_?-.27:0,f=(x,w,H)=>{tela(x,w,H,t,T_?52:58,0);if(t.d==='hombros'){x.fillStyle=t.a;x.fillRect(0,H*(T_?.72:.80),w,H*.3);x.fillStyle='#23282e';x.fillRect(0,H*(T_?.70:.785),w,H*.016)}if(t.d==='corte'){x.fillStyle=t.a;x.fillRect(0,0,w,H*(T_?.18:.20));x.fillStyle='#fff';x.fillRect(0,H*(T_?.18:.20),w,H*.014)}if(t.d==='pecho'){x.fillStyle=t.a;x.fillRect(0,H*.10,w,H*.03);x.fillRect(0,H*.15,w,H*.014)}if(t.d==='dunas'){x.fillStyle='#f6ae6a';x.fillRect(0,0,w,H*.10);x.fillStyle='#fbd29b';x.fillRect(0,0,w,H*.05)}if(t.d==='carbono'){x.fillStyle=t.a;for(const u of[.0,.333,.667])x.fillRect(w*u,0,w*.022,H)}
    /* tres veces alrededor, para que siempre se vea una */
    const L=T_?H*.62:H*.36,bl=/puntos|rombos|rayas/.test(t.d);for(const u of[.167,.5,.833]){x.save();x.translate(w*u,H*(T_?.42:.50));x.rotate(-Math.PI/2);if(bl){x.fillStyle=t.c;x.beginPath();x.roundRect(-L*.56,-L*.16,L*1.12,L*.32,L*.12);x.fill()}logo(x,LG,0,0,L,t.l);x.restore()}},
    q=a.children.find(q=>q.geometry.parameters&&Math.abs(q.geometry.parameters.height-h)<.001&&'#'+q.material.color.getHexString()===li);if(q)q.material=mat(tex(384,T_?384:768,f))});
}
 if(p)shoes.forEach((s,i)=>{const li=hex(p.c);let mx=null;s.traverse(q=>{const G=q.geometry&&q.geometry.parameters;if(q.isMesh&&q.material.color&&G&&G.height&&G.radiusTop&&'#'+q.material.color.getHexString()===li&&q.scale.y>.3&&(!mx||q.position.y>mx.position.y))mx=q});
   if(!mx)return;const G=mx.geometry.parameters,s1=i?1:-1;/* fuera: +z en la pierna derecha (u=0) y -z en la izquierda (u=.5) */
   const m=new T.Mesh(new T.CylinderGeometry(G.radiusTop+.0016,G.radiusBottom+.0016,1,24,1,true),pega(tex(512,512,(x,w,h)=>{const f=i?0:.5;if(p.r)for(const o of[f,f+1]){x.fillStyle=p.r;x.fillRect(w*o-15,0,30,h)}const c=i?.17:.33;x.save();x.translate(w*c,h*.30);x.scale(1,.62);logo(x,p.m==='finger'?'fm':SL[p.m],0,0,p.m==='finger'?56:104,p.l);x.restore()})));m.renderOrder=1;mx.add(m);m.material.map.wrapS=T.RepeatWrapping;
   if(p.r)s.traverse(q=>{const G=q.geometry&&q.geometry.parameters;if(q!==mx&&q.isMesh&&q.material.color&&G&&G.height&&G.radiusTop&&'#'+q.material.color.getHexString()===li&&q.scale.y>.2){const r=new T.Mesh(new T.CylinderGeometry(G.radiusTop+.0014,G.radiusBottom+.0014,1,10,1,true,(i?0:Math.PI)-.18,.36),toon(p.r));q.add(r)}})});
 if(g){const b=part(new T.BoxGeometry(.034,.022,.038),g.a,hands,.002);b.position.set(.012+.004,-.030+.050,-.012+.010);const m=new T.Mesh(new T.PlaneGeometry(.030,.012),pega(tex(256,102,(x,w,h)=>logo(x,g.m==='finger'?'fm':SL[g.m],w/2,h/2,g.m==='finger'?h*1.1:w*.9,lum(g.a)>.5?INK:'#ffffff'))));m.rotation.x=-Math.PI/2;m.position.set(.016,.0325,-.002);hands.add(m)}
 if(z)shoes.forEach((s,i)=>{/* logo en la lengüeta, para leerlo desde arriba, y detalle en el talón */
   const m=new T.Mesh(new T.PlaneGeometry(.052,.026),pega(tex(256,128,(x,w,h)=>{x.fillStyle=z.a;x.beginPath();x.roundRect(4,18,w-8,h-36,30);x.fill();logo(x,z.m==='finger'?'fm':SL[z.m],w/2,h/2,z.m==='finger'?h*.72:w*.74,lum(z.a)>.5?INK:'#ffffff')})));m.rotation.set(-Math.PI/2,0,-Math.PI/2);m.rotation.order='YXZ';m.position.set(-.005,z.s?.121:.103,0);m.rotation.set(-Math.PI/2+.0,0,-Math.PI/2);s.add(m)})}
/* gorra, para las repeticiones y para Ropa */
function gorra(H,M){const o=pz('c',M.b.c);if(!o)return 0;const d=part(new T.SphereGeometry(.129,26,14,0,6.2832,0,1.52),o.c,H,.006);d.position.set(-.006,.034,0);d.rotation.z=-.10;const v=part(new T.CylinderGeometry(.108,.108,.013,24,1,false,0,Math.PI),o.v,H,.005);v.position.set(.072,.046,0);v.scale.set(1.08,1,1.05);v.rotation.z=-.14;
 const b=part(new T.SphereGeometry(.013,10,8),o.v===o.c?shade(o.c,.7):o.v,H,.004);b.position.set(-.02,.166,0);b.scale.y=.6;
 const m=parcheE(.1305,Math.PI,1.5,.93,.66,(x,w,h)=>logo(x,o.m==='finger'?'fm':SL[o.m],w/2,h/2,o.m==='finger'?h*1.02:w*(o.m==='ring'?.74:.86),o.l),512,226);m.position.copy(d.position);m.rotation.copy(d.rotation);m.renderOrder=2;H.add(m);return 1}
/* ---------- Pestaña Ropa ---------- */
const NP={c:['Gorra','Cap'],t:['Arriba','Top'],p:['Pantalón','Pants'],g:['Guante','Glove'],z:['Zapatos','Shoes']},ICO={c:'M3 14c0-6 4-9 9-9s8 4 8 8l6 1c1 2-1 3-3 3H4c-1 0-1-1-1-3z',t:'M9 3 3 7l2 5 3-1v10h12V11l3 1 2-5-6-4c-1 2-9 2-10 0z',p:'M8 3h12l1 18h-5l-2-11-2 11H7z',g:'M8 21V11L6 7l2-1 2 3V3h2v5l1-6h2v6l2-5 2 1-2 6 1 5-2 6z',z:'M3 9h5l4 3 10 3c3 1 3 5 1 5H4c-1 0-2-1-1-3z'};
let mv=null;const puesta=()=>{const c={};for(const q of PR)if(pz(q,eqr[q])){const m=eqr[q].slice(0,-1);c[m]=(c[m]||0)+1}return c},veM=()=>mv??(Object.entries(puesta()).sort((a,b)=>b[1]-a[1])[0]||['lisa'])[0];
const MN={lisa:['Lisa','Plain'],ring:['RING','RING'],finger:['FingerMade','FingerMade'],feet:['Feetleist','Feetleist']},MC_={lisa:'#5d7587',ring:'#ff8a3c',finger:'#2b8fe0',feet:'#d3262f'},L2=a=>LX(...a),
 mini=o=>`<svg viewBox="0 0 44 58" aria-hidden="true"><g stroke="${INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M15 34h14l1 18h-6l-2-12-2 12h-6z" fill="${o.p.c}"/><path d="M14 14 6 19l3 7 4-2v11h18V24l4 2 3-7-8-5c-3 3-13 3-16 0z" fill="${o.t.c}"/><path d="M14 14 6 19l1.500 3 7-3zM30 14l8 5-1.500 3-7-3z" fill="${o.t.a}"/><path d="M13 9c0-5 4-7 9-7s8 3 8 6l6 1c0 2-1 3-3 3H14c-1 0-1-1-1-3z" fill="${o.c.c}"/><path d="M30 8l6 1c0 2-1 3-3 3h-7z" fill="${o.c.v}"/></g></svg>`;
/* ropa lisa: se elige la prenda y salen solo sus opciones (las filas son las de siempre, eqRopa en index.html) */
let gr='t';const LI=[['t',2],['p',1],['g',3],['z',0],['s',4]];
function lisa(){const d=document.createElement('div');d.innerHTML=k.eqRopa();const f=d.children[LI.find(q=>q[0]===gr)[1]];const M=cfg.ch;return`<div class="roP">${LI.map(([q])=>`<button type="button" data-rg="${q}" aria-pressed="${q===gr}">${q==='s'?`<i style="background:${M.s}"></i>`:`<svg viewBox="0 0 28 24" aria-hidden="true"><path d="${ICO[q]}"/></svg>`}<small>${q==='s'?LX('Piel','Skin'):L2(NP[q])}</small></button>`).join('')}</div><div class="roO">${f.innerHTML}</div>`}
function html(){const m=veM(),tabs=`<div class="roM">${Object.keys(MN).map(x=>`<button type="button" data-rm="${x}" aria-pressed="${x===m}" style="--m:${MC_[x]}">${L2(MN[x])}</button>`).join('')}</div>`;if(m==='lisa')return tabs+lisa();
 const n=PR.map(q=>eqr[q]),pu=i=>PR.every(q=>eqr[q]===m+i),M=cfg.ch,i0=+((n.find(x=>x&&x.startsWith(m))||m+'0').slice(-1));
 return tabs+`<div class="roC">${CO[m].map((o,i)=>`<button type="button" data-rc="${m+i}" aria-pressed="${pu(i)}">${mini(o)}<b class="big">${L2(o.n)}</b></button>`).join('')}</div>
<div class="roP">${PR.map(q=>{const o=pz(q,eqr[q]),de=o&&o.m===m;return`<button type="button" data-rp="${q}" aria-pressed="${!!de}"><svg viewBox="0 0 28 24" aria-hidden="true"><path d="${ICO[q]}"${de?` style="fill:${o.c}"`:''}/></svg><small>${L2(NP[q])}</small></button>`}).join('')}</div>
<div class="roF"><div class="sg"><button type="button" data-w="t" data-v="0" aria-pressed="${!M.t}">${LX('Jersey','Sweater')}</button><button type="button" data-w="t" data-v="1" aria-pressed="${!!M.t}">Polo</button></div><div class="sg"><button type="button" data-w="p" data-v="0" aria-pressed="${!M.p}">${LX('Largo','Long')}</button><button type="button" data-w="p" data-v="1" aria-pressed="${!!M.p}">${LX('Corto','Short')}</button></div></div>`}
/* toques en la pestaña; dice si ha cambiado algo de lo que se lleva */
function toca(d){if(d.rm){mv=d.rm;if(d.rm==='lisa')for(const q of PR)delete eqr[q];else if(!PR.some(q=>(eqr[q]||'').startsWith(d.rm)))for(const q of PR)eqr[q]=d.rm+'0';return 1}
 if(d.rc){for(const q of PR)eqr[q]=d.rc;return 1}
 if(d.rp){const m=veM(),q=d.rp,n=(PR.map(x=>eqr[x]).find(x=>x&&x.startsWith(m))||m+'0');mv=m;if((eqr[q]||'').startsWith(m))delete eqr[q];else eqr[q]=n;return 1}return 0}
const abre=()=>{mv=null},grupo=q=>{gr=q};
document.head.insertAdjacentHTML('beforeend',`<style>.eqW{display:grid;grid-template-columns:minmax(0,1fr);gap:12px}
#eqn :is(.roM,.sg){display:grid;grid-auto-flow:column;border:2.5px solid ${INK};border-radius:14px;overflow:hidden;background:#fff}.roM{grid-template-columns:.75fr .85fr 1.25fr 1fr}#eqn .sg{grid-auto-columns:1fr}#eqn :is(.roM,.sg) button{border:0;background:none;height:42px;min-height:0;padding:0 3px;font:800 14.5px/1 Nunito,sans-serif;white-space:nowrap}#eqn :is(.roM,.sg) button+button{border-left:2.5px solid ${INK}!important}#eqn :is(.roM,.sg) [aria-pressed=true]{background:var(--sun)}
.roC{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}#eqn .roC button{border:3px solid ${INK};border-radius:16px;background:#fff;padding:8px 2px 9px;box-shadow:0 3px 0 ${INK};display:grid;justify-items:center;gap:5px}#eqn .roC button:active{transform:translateY(3px);box-shadow:0 0 0 ${INK}}#eqn .roC [aria-pressed=true]{background:var(--sun)}.roC svg{width:46px;height:60px}.roC b{font-weight:400;font-size:16px;line-height:1;white-space:nowrap}
.roP{display:grid;grid-template-columns:repeat(5,1fr);gap:7px}#eqn .roP button{border:2.5px solid #16324a2e;border-radius:14px;background:#fff;height:58px;padding:0;display:grid;justify-items:center;align-content:center;gap:4px}#eqn .roP [aria-pressed=true]{border-color:${INK};background:var(--sun)}.roP svg{width:29px;height:25px}.roP path{fill:#fff;stroke:${INK};stroke-width:2.2;stroke-linejoin:round}.roP i{width:23px;height:23px;margin:1px;border-radius:50%;box-shadow:inset 0 0 0 2.5px ${INK}}.roP small{font:800 12.5px/1 Nunito,sans-serif;letter-spacing:-.1px}
.roF{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.roO{display:flex;align-items:center;justify-content:center;gap:16px;min-height:47px}.roO>span{display:none}.roO .sg{flex:1;max-width:190px}.roO .dots{gap:11px}.roO .dots button{width:34px;height:34px;border-width:2.5px}
@media(max-height:700px){.roC svg{width:36px;height:47px}#eqn .roP button{height:52px}.eqW{gap:10px}#eqn .roC button{padding:6px 2px 8px}}@media(max-width:400px){.roO{gap:12px}.roO .dots{gap:8px}.roO .dots button{width:29px;height:29px}#eqn .roO .sg button{font-size:13.5px;padding:0 1px}}@media(max-width:374px){#eqn .roP small{font-size:11.5px;letter-spacing:-.2px}#eqn :is(.roM,.sg) button{font-size:13px}.roC b{font-size:14.5px}.roP small{font-size:12px}.roO .dots button{width:27px;height:27px}}
</style>`);
Object.assign(E,{ropa,marca:(M,g)=>{if(Object.keys(M.b).length)marca(M,g)},gorra,CO,logo,roHtml:html,roToca:toca,roAbre:abre,roGrupo:grupo})};
