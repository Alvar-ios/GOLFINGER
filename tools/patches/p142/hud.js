/* ---------- HUD nuevo (31 dic, parche 142) ----------
   Una sola versión, con pocos datos. Cada dato va siempre en el mismo sitio y quiere decir siempre lo mismo:
   en rojo, lo que falta al hoyo · en la caja del palo, lo que da el palo · arriba en grande, lo que lleva la bola · abajo a la izquierda, cómo ha salido el swing */
const FLG='<svg width="13" height="17" viewBox="0 0 13 17" aria-hidden="true"><path d="M2 16V1.500l9 3.300L2 8.200" fill="#fff" stroke="#fff" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"/></svg>';
/* desnivel hasta el hoyo, solo si se nota: en metros, y en el putt en centímetros */
const desn=()=>{const h=cupL.y,a=Math.abs(h),f=h>0?' ↗ ':' ↘ ';return putt()?a<.02?'':f+(cfg.unit==='m'?Math.round(a*100)+' cm':Math.max(1,Math.round(a*39.37))+' in'):a<Math.max(1,.02*pinD())?'':f+num(D(a))+' '+U()},
 alHoyo=()=>num(D(pinD()),putt()?1:0)+' '+U()+desn();
let hiK='';
function huInfo(){const p=putt(),am=S.ph==='aim',ho=zone==='hole',d=P.c?pinD():0,i=$('info');
 $('cDist').textContent=p?tgOn()?LX('hasta ','up to ')+num(D(TGP[tgP_]))+' '+U():alHoyo():(isFull()&&!tgC()?LX('vuela ','carry '):LX('hasta ','up to '))+num(D(tgC()?tgT(club()).m:reach()))+' '+U();
 let h='',c='out';
 if(S.gv&&am&&S.gl>.5)h=gvTxt();
 else if(!am&&P.c){c='ral';h=FLG+alHoyo()}
 else if(ho)h=`<b>Golpe ${RD.n+1}</b><small>Hoyo ${hn(HN)} · ${lie==='tee'?'Par '+HO.par:siteTxt()}</small>`;
 else if(zone!=='range')h=`<b>${siteTxt()}</b>`;
 if(hiK!==c+h){hiK=c+h;i.className=c;i.innerHTML=h}
 /* los botones de la derecha, solo cuando sirven: el mapa, lejos; la lupa del green, si se llega */
 body.toggle('sMp',ho&&(p||d<45));body.toggle('sLp',ho&&!p&&d>1.2*reachOf(CLUBS[lie==='tee'?0:1]))}
/* al botar, los datos de los lados pasan a ser lo que ha volado y lo que rueda: entre los dos dan el total del centro */
let huB='';const huL=(id,v,t)=>{$(id).textContent=v;$(id).nextElementSibling.textContent=t};
function huVuela(){if(!b.bounces||putt()||b.carry==null||b.mode==='water')return;const n=Math.round(D(runOut())),k=n+'|'+b.carry;if(k===huB)return;huB=k;$('big').classList.add('bot');huL('fV',num(D(b.carry)),LX('vuelo','carry'));huL('fS',(n<0?'−':n?'+':'')+Math.abs(n),n<0?LX('atrás','back'):LX('rueda','roll'))}
/* cómo ha salido el swing, en una frase: de todo lo que ha fallado, lo que más se nota */
const huAb=()=>putt()?res.path>0:res.path<0;
function huDi(){const c=club(),q=Math.abs(res.strike),a=Math.abs(res.path),ab=huAb(),lr=res.sc?res.lr||0:0,z=Golf.TEMPO[cfg.assist].dead;
 if(res.shank)return[LX('Con el cuello','Shank'),'k3'];if(res.thin>.3)return[LX('De filo','Thin'),'k3'];if(res.fat>.3)return[LX('Pesada','Heavy'),'k3'];
 const L=[[(a-2.2)/5.8,a>8?ab?LX('Muy abierta','Way open'):LX('Muy cerrada','Way closed'):a>4.5?ab?LX('La has abierto','Open'):LX('La has cerrado','Closed'):ab?LX('Un poco abierta','A touch open'):LX('Un poco cerrada','A touch closed'),a>8?'k3':'k2'],
  [q>.62+c.g.sweet*.7?1+q:0,res.strike>0?LX('De punta','Off the toe'):LX('De talón','Off the heel'),'k3'],
  [(Math.abs(lr)-z)/(.62-z),lr>0?LX('Con prisa','Too quick'):LX('Te has frenado','You slowed down'),'k2'],
  [res.sc?0:(.88-res.sp)/.3,LX('Falta velocidad','Needs more speed'),'k2']].sort((x,y)=>y[0]-x[0])[0];
 if(L[0]>0)return L.slice(1);const y=ST();return res.pure&&y==='range'?[LX('¡Pura!','Pure!'),'pu']:res.pure&&y==='chip'?[LX('Limpia','Clean'),'k1']:[LX('Recta','Straight'),'k1']}
$('imp').insertAdjacentHTML('beforeend','<div id="imV"><b></b><i><s></s></i><small><span></span><span></span></small></div>');
function huSw(){const[t,k]=huDi(),e=$('imV'),[l,r]=e.querySelectorAll('span'),x=clamp(Math.abs(res.path)/11)*(huAb()?1:-1)*cfg.hand,q=[LX('cerrada','closed'),LX('abierta','open')];
 $('imp').classList.remove('pu','k1','k2','k3');$('imp').classList.add(k);e.firstChild.textContent=t;e.querySelector('s').style.left=50+44*x+'%';l.textContent=q[cfg.hand>0?0:1];r.textContent=q[cfg.hand>0?1:0]}
/* lo que ha costado cada fallo: con la bola ya parada, se repite el golpe en calma quitando uno cada vez y se mira dónde bota */
function huEf(){const c=CLUBS[res.club],bs=res.sc?res.bs*res.kg:res.bs,{sp,path,strike}=res,lr=res.lr||0,cae=(p,s,l,v)=>{const r=res.sc?Golf.short(c,bs,l,p,s,cfg.hand,cfg.assist):Golf.shot(c,bs,v,p,s,cfg.hand);if(res.jt)r.v*=res.jt;Golf.high(r,c,res.high||0);Golf.place(r,c,bpos_);if(lieOn())lieFx(r,c);else if(zone==='range')Golf.contact(r,c,c.tee?'tee':'fairway',.3,cfg.hand);
  const q=Golf.launch(r,0);q.gnd=b.gnd;for(let i=0;i<2400&&!q.bounces&&!Golf.over(q);i++)Golf.step(q,1/120);return q.land?q.land.p:[q.p[0],q.p[2]]},A=cae(path,strike,lr,sp),e={};
 if(Math.abs(path)>1)e.pa=A[1]-cae(0,strike,lr,sp)[1];
 if(Math.abs(strike)>.36+c.g.sweet)e.st=cae(path,0,lr,sp)[0]-A[0];
 if(res.sc&&Math.abs(lr)>Golf.TEMPO[cfg.assist].dead)e.lr=A[0]-cae(path,strike,0,sp)[0];
 if(!res.sc&&sp<.95)e.sp=cae(path,strike,lr,1)[0]-A[0];
 return e}
/* y al parar, la razón en una línea: lo que más metros ha movido la bola */
function huPor(){if(b.treed)return b.treed===3?LX('Ha dado en un muñeco de nieve','It hit a snowman'):b.treed===2?LX('Ha dado en un tronco','It hit a trunk'):LX('La han frenado las ramas','The branches slowed it down');if(b.poled)return LX('Ha dado en la bandera','It hit the flagstick');
 if(res.shank)return LX('Con el cuello del palo','Off the neck of the club');if(res.thin>.3)return LX('De filo: baja y sin spin','Thin: low and no spin');if(res.fat>.3)return LX('Pesada: se queda corta','Heavy: comes up short');
 const e=huEf(),L=[],lado=m=>m>0?LX(' a la derecha',' to the right'):LX(' a la izquierda',' to the left'),pon=(m,es,en,q)=>L.push([Math.abs(m),LX(es,en)+': '+num(D(Math.abs(m)))+' '+U()+(q===undefined?lado(m):q)]),menos=LX(' menos',' short'),mas=LX(' de más',' long'),h=drawn();
 if(Math.abs(e.pa||0)>=Math.max(1.5,.02*(b.carry||0))&&e.pa*cfg.hand>0===huAb())huAb()?pon(e.pa,'Abierta','Open'):pon(e.pa,'Cerrada','Closed');
 if(e.st>=3)res.strike>0?pon(e.st,'De punta','Off the toe',menos):pon(e.st,'De talón','Off the heel',menos);
 if(Math.abs(e.lr||0)>=1.5)e.lr>0?pon(e.lr,'Con prisa','Too quick',mas):pon(e.lr,'Te has frenado','You slowed down',menos);
 if(e.sp>=4)pon(e.sp,'Falta velocidad','Needs more speed',menos);
 if(res.calm&&b.land){const x=b.land.p[0]-res.calm[0],y=b.land.p[1]-res.calm[1];Math.abs(y)>Math.abs(x)?Math.abs(y)>=4&&pon(y,'Viento','Wind'):Math.abs(x)>=4&&pon(x,'Viento','Wind',x>0?LX(' más',' longer'):menos)}
 if(h>=1.5)L.push([4*h,'Backspin: '+num(D(h))+' '+U()+LX(' atrás',' back')]);
 return L.length?L.sort((x,y)=>y[0]-x[0])[0][1]:''}
/* el putt que no ha entrado: si es la distancia, el swing o la caída, lo que más lo haya desviado al pasar por el hoyo */
function huPutt(){if(!b.cup||!b.nearP)return'';const al=(b.p[0]*b.cup[0]+b.p[2]*b.cup[1])/b.D-b.D,n=b.nearP,f=n[1]-b.cup[1],a=Math.abs(f),sw=Math.tan(res.dir/57.3)*n[0],ca=n[1]-sw;
 return b.lip?LX('Con menos fuerza entraba','A bit softer and it drops'):al<-.15&&-al>=a?(res.lr||0)<-Golf.TEMPO[cfg.assist].dead?LX('Corta: te has frenado','Short: you slowed down'):LX('Corta: sube más el palo','Short: longer backswing')
 :al>1.2&&al>4*a?LX('Larga: sube menos el palo','Long: shorter backswing'):a<.08?LX('Rozando el hoyo','Just missed'):sw*f>0&&Math.abs(sw)>=.5*a?huAb()?LX('La has abierto','You left it open'):LX('La has cerrado','You closed it')
 :ca*f>0?LX('Lado bajo: apunta más arriba','Low side: aim higher'):LX('Lado alto: dale menos caída','High side: play less break')}
/* los pies (dónde queda la bola) van con el tipo de golpe, junto al palo: a la derecha solo quedan las vistas y el viento */
const huVe=()=>{const h=HU(),g=$('fG');body.toggle('hu',h);if(h!==(g.lastElementChild===$('posB'))){if(h){$('aimP').insertBefore($('pos'),g);g.append($('posB'))}else{g.prepend($('pos'));$('col').insertBefore($('posB'),$('movB'))}}
 body.toggle('all',TD());hiK=huB='';$('info').className='out';huL('fV',$('fV').textContent,'mph');$('fS').nextElementSibling.textContent='rpm';$('big').classList.remove('bot')};
