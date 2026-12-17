import re
s=open('v24.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:80],s.count(a));s=s.replace(a,b)
body=open('/tmp/lg_body.svg').read()
m=re.search(r'<img alt="" draggable="false" src="data:image/svg\+xml;base64,[^"]+"></div>',s);assert m
s=s.replace(m[0],'<svg id="lg" viewBox="-416 -338 857 810" role="button" aria-label="Lanzar la bola">'+body+'</svg></div><canvas id="lgC" aria-hidden="true"></canvas><div id="lgB" hidden>Buena bola, Sergio...</div>')
a=re.search(r'#logo img\{width:clamp\(200px,60vw,310px\)[^\n]*\n@media\(max-height:520px\)\{#logo img\{[^\n]*\n#menu:has\(#m3:not\(\[hidden\]\)\) #logo img\{display:none\}\n',s);assert a
s=s.replace(a[0],'''#logo>#lg{width:clamp(200px,60vw,310px);height:auto;aspect-ratio:857/810;display:block;margin-top:2px;overflow:visible;cursor:pointer;touch-action:manipulation;-webkit-tap-highlight-color:transparent;-webkit-user-select:none;user-select:none;filter:drop-shadow(0 5px 0 rgba(22,50,74,.35))}
@media(max-height:520px){#logo>#lg{width:auto;height:min(64vh,250px)}}
#menu:has(#m3:not([hidden])) #logo>#lg{display:none}
#lgC{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;z-index:1}
#lgB{position:absolute;z-index:2;transform:translate(-50%,-100%);background:#fffdf6;color:var(--ink);border:3px solid var(--ink);border-radius:16px;padding:.3em .7em .35em;font:400 22px/1.1 "Lilita One",sans-serif;white-space:nowrap;pointer-events:none;box-shadow:0 4px 0 var(--ink);animation:lgPop .45s cubic-bezier(.3,1.6,.5,1) both;transition:opacity .5s}
#lgB::after{content:"";position:absolute;left:50%;bottom:-9px;width:14px;height:14px;margin-left:-7px;background:#fffdf6;border:solid var(--ink);border-width:0 3px 3px 0;transform:rotate(45deg)}
#lgB.out{opacity:0}#lgB[hidden]{display:none}
@keyframes lgPop{0%{transform:translate(-50%,-100%) scale(.2);opacity:0}100%{transform:translate(-50%,-100%) scale(1);opacity:1}}
''')
js=r'''
/* Logo de la home: la bola gira sobre el dedo y da saltitos. Al tocar el logo se lanza; si se vuelve a tocar justo cuando
   cae al dedo, sube más. Si sale de la pantalla ya no vuelve (hasta recargar) y el dedo dice algo. */
(()=>{const sv=$('lg'),F=$('lgF'),cv=$('lgC'),bub=$('lgB');if(!sv||!cv)return;const x=cv.getContext('2d'),INK='#1d3527';
const VB=[-416,-338,857],R=96,REST=-82,TOP=18,G=2600;
const D=[];{const g=Math.PI*(3-Math.sqrt(5));for(let i=0;i<46;i++){const y=1-2*(i+.5)/46,r=Math.sqrt(1-y*y),t=g*i;D.push([Math.cos(t)*r,y,Math.sin(t)*r])}}
let st='rest',h=0,v=0,spin=0,sq=0,pr=0,tL=-9,kL=1,tLand=-9,dip=0,idle=2.2,now=0,last=0,gone=0,fx=[],cw=0,chh=0,drawn=0;
const ball=(cx,cy,Rp,sx,sy,sp)=>{x.save();x.translate(cx,cy);x.scale(sx,sy);
 const g=x.createRadialGradient(-.24*Rp,-.36*Rp,0,-.24*Rp,-.36*Rp,1.5*Rp);g.addColorStop(0,'#fff');g.addColorStop(.5,'#f4f4f0');g.addColorStop(.78,'#d7dbd4');g.addColorStop(1,'#a9b1a9');
 x.fillStyle=g;x.beginPath();x.arc(0,0,Rp,0,7);x.fill();
 const ct=Math.cos(.32),s1=Math.sin(.32),cs=Math.cos(sp),ss=Math.sin(sp),dr=Rp*.15;
 for(const[a,b,c]of D){const X=a*cs+c*ss;let Z=-a*ss+c*cs;const Y=b*ct-Z*s1;Z=b*s1+Z*ct;if(Z<.12)continue;
  const px=X*Rp*.93,py=-Y*Rp*.93,q=Math.round(205-Math.max(0,-Y*.9+.1+X*.3)*85);
  x.globalAlpha=Math.min(1,(Z-.12)*3)*Math.max(.18,Math.min(1,.3-1.1*Y+.35*X));x.fillStyle=`rgb(${q-12},${q-4},${q-8})`;
  x.beginPath();x.ellipse(px,py,dr*Math.max(.25,Z),dr,Math.atan2(py,px),0,7);x.fill()}
 x.globalAlpha=.9;x.strokeStyle='#fff';x.lineCap='round';x.lineWidth=Rp*.09;x.beginPath();x.arc(0,0,.73*Rp,Math.atan2(-.38,-.62),Math.atan2(-.7,-.22));x.stroke();
 x.globalAlpha=1;x.strokeStyle=INK;x.lineWidth=Rp*.15;x.beginPath();x.arc(0,0,Rp,0,7);x.stroke();x.restore()};
const star=(cx,cy,r)=>{x.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4-Math.PI/2,q=i%2?r*.38:r;x.lineTo(cx+Math.cos(a)*q,cy+Math.sin(a)*q)}x.closePath();x.fill();x.stroke()};
let rc,sc;const U=(ux,uy)=>[rc.left+(ux-VB[0])*sc,rc.top+(uy-VB[1])*sc];
const hExit=()=>{const y=U(0,REST)[1];return y/sc+R*1.3};
function launch(H,k){v=Math.sqrt(2*G*Math.max(20,H));st='air';tL=now;kL=k;dip=0}
function thrust(){const t=now-tL;return t<0?0:t<.07?-18*kL*t/.07:t<.42?-18*kL*(1-(t-.07)/.35)**2:0}
sv.addEventListener('pointerdown',e=>{e.preventDefault();if(gone)return;idle=4;
 const H0=hExit()*.38,fall=v<0&&st==='air'?(v+Math.sqrt(v*v+2*G*h))/G:9;   // tiempo hasta caer al dedo
 if(pr&&(fall<.22||now-tLand<.09)){const H=Math.max(pr*1.5,H0);pr=H;launch(H,1.25);
  for(let i=0;i<5;i++)fx.push({k:'s',t:0,a:i*1.26+Math.random()*.5,d:1.35+Math.random()*.35})}
 else if(st!=='air'||h<R*.5||fall<.22){pr=H0;launch(H0,1)}});
function step(dt){now+=dt;spin+=dt*(st==='air'?3.5+Math.abs(v)/320:2.2);sq*=Math.exp(-dt*11);
 if(gone)return;
 if(st==='air'){v-=G*dt;h+=v*dt;if(h<=0&&v<0){const iv=-v;h=0;tLand=now;sq=Math.min(1,iv/1500);
   if(iv>380)fx.push({k:'d',t:0,s:Math.min(1.3,iv/1100)});
   if(iv>500){v=iv*.26}else{st='rest';v=0;pr=0;idle=2.4+Math.random()*1.6}}
  const y=U(0,REST-h)[1]+R*sc;if(y<-6){gone=1;st='gone';bub.hidden=false;setTimeout(()=>bub.classList.add('out'),5000);setTimeout(()=>bub.hidden=true,5600)}}
 else if(st==='rest'){idle-=dt;if(idle<=0){st='dip';dip=0}}
 else if(st==='dip'){dip+=dt;if(dip>.16){pr=0;launch(60+Math.random()*55,.6);}}
 fx=fx.filter(f=>(f.t+=dt)<(f.k==='d'?.34:.5))}
function draw(){const s=cv.getBoundingClientRect(),dpr=Math.min(2,devicePixelRatio||1),W=Math.round(s.width*dpr),H=Math.round(s.height*dpr);
 if(W!==cw||H!==chh){cv.width=cw=W;cv.height=chh=H}
 rc=sv.getBoundingClientRect();const on=document.body.classList.contains('menu')&&rc.width>0;
 if(!on){if(drawn){x.clearRect(0,0,cw,chh);drawn=0}return 0}
 sc=rc.width/VB[2];x.setTransform(dpr,0,0,dpr,-s.left*dpr,-s.top*dpr);x.clearRect(s.left,s.top,s.width,s.height);drawn=1;
 const fo=thrust()+(st==='dip'?7*Math.sin(Math.min(1,dip/.16)*Math.PI/2):0)+(st==='rest'||st==='gone'?1.6*Math.sin(now*2.4):0);
 F.setAttribute('transform',`translate(0 ${(20+fo).toFixed(2)})`);
 const p=U(0,0);x.lineCap='round';
 for(const f of fx)if(f.k==='d'){const q=f.t/.34;x.lineWidth=3*sc*2.2;x.strokeStyle=INK;x.fillStyle='#fff';x.globalAlpha=(1-q)**1.2;
   for(const sd of[-1,1])for(let j=0;j<3;j++){const[a,b]=U(sd*(70+j*30)*(.55+.7*q)*f.s,TOP+fo-6-14*q*(1+j*.4));x.beginPath();x.arc(a,b,(16-j*4)*(.6+.8*q)*(1-q*.55)*sc*1.6,0,7);x.fill();x.stroke()}x.globalAlpha=1}
 if(gone)return 1;
 const rest=st!=='air',ld=rest?REST+fo:REST-h;
 let sx=1+.22*sq,sy=1-.2*sq;if(!rest){const k=Math.min(.12,Math.abs(v)/14000);sx*=1-k*.7;sy*=1+k}
 const cy=ld+R*(1-sy);const[bx,by]=U(0,cy),Rp=R*sc;
 if(!rest&&v>900){const a=Math.min(1,(v-900)/900);x.strokeStyle=INK;x.lineWidth=6*sc*1.4;x.globalAlpha=.75*a;
  for(const[dx,L]of[[-34,30],[0,46],[34,30]]){const[a1,b1]=U(dx,cy+R*sy+18);x.beginPath();x.moveTo(a1,b1);x.lineTo(a1,b1+L*a*sc*1.6);x.stroke()}x.globalAlpha=1}
 if(!rest&&h>R*.4){const a=Math.min(1,(h-R*.4)/R)*.8,ph=(spin*.6)%(Math.PI/6),rx=Rp*sx*1.3,ry=Rp*sy*1.3;x.strokeStyle=INK;x.lineWidth=7*sc*1.4;x.globalAlpha=a;
  for(const b0 of[0,Math.PI]){x.beginPath();x.ellipse(bx,by,rx,ry,0,b0-.49+ph,b0+.49+ph);x.stroke()}x.globalAlpha=1}
 ball(bx,by,Rp,sx,sy,spin);
 for(const f of fx)if(f.k==='s'){const q=f.t/.5,r=Rp*f.d*(1+q*.5);x.fillStyle='#ffc93c';x.strokeStyle=INK;x.lineWidth=2.5;x.lineJoin='round';
   x.lineWidth=Math.max(2,Rp*.05);star(bx+Math.cos(f.a)*r,by+Math.sin(f.a)*r,Rp*.42*(.35+.65*Math.sin(Math.PI*q)))}
 return 1}
function loop(t){const dt=Math.min(.05,(t-last)/1000||.016);last=t;step(dt);if(gone&&!bub.hidden){const[a,b]=U(0,-4);bub.style.left=a+'px';bub.style.top=b+'px';bub.style.fontSize=Math.max(16,Math.min(28,64*sc))+'px'}
 draw();requestAnimationFrame(loop)}
window._lgo=({get pr(){return pr},get v(){return v},get st(){return st},get h(){return h},get gone(){return gone},hExit,tap:()=>sv.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}))});
requestAnimationFrame(loop)})();
'''
rep('requestAnimationFrame(loop);\n/* Pantalla de arranque','requestAnimationFrame(loop);'+js+'/* Pantalla de arranque')
open('index.html','w',encoding='utf-8').write(s);print('ok',len(s))
