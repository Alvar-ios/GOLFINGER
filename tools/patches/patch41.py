import json,base64,re
s=open('v25.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:90],s.count(a));s=s.replace(a,b)
H=json.load(open('/tmp/hat.json'))
xb=base64.b64encode(open('/tmp/cargax.webp','rb').read()).decode()
xbody=open('/tmp/lgx_body.svg').read()
# 1) interruptor de Navidad, lo antes posible (antes de que se vea la pantalla de arranque)
rep('<script>window._b0=performance.now()</script>','''<script>window._b0=performance.now();
/* ===== VERSIÓN NAVIDEÑA =====
   Para activarla para todos: NAVIDAD_ACTIVA=true. Para verla antes sin activarla: añade ?navidad a la dirección (?navidad=0 la quita). */
const NAVIDAD_ACTIVA=false;
window.NAVIDAD=(()=>{try{const q=new URLSearchParams(location.search).get('navidad');if(q!==null)return q!=='0'}catch(e){}return NAVIDAD_ACTIVA})();
if(NAVIDAD){const i=document.querySelector('#boot img');i.height=338;i.src='data:image/webp;base64,'''+xb+'''';
 for(const l of document.querySelectorAll('link[rel=icon],link[rel=apple-touch-icon]'))l.href=l.rel==='icon'?'navidad/icon.svg':'navidad/apple-touch-icon.png'}
</script>''')
# 2) logo de la home: escena de noche con nieve, gorro en la bola y sonidos
rep("(()=>{const sv=$('lg'),F=$('lgF'),cv=$('lgC'),bub=$('lgB');if(!sv||!cv)return;",
 "(()=>{if(window.NAVIDAD&&$('lg'))$('lg').innerHTML="+json.dumps(xbody)+";const sv=$('lg'),F=$('lgF'),cv=$('lgC'),bub=$('lgB');if(!sv||!cv)return;const XM=!!window.NAVIDAD;")
snd=r'''
/* sonidos del logo: suenan con el sonido del juego activado */
const SND=(f0,f1,d,g,ty='sine',at=0)=>{if(!on())return;const t=AC.currentTime+at,o=AC.createOscillator(),a=AC.createGain();o.type=ty;o.frequency.setValueAtTime(f0,t);o.frequency.exponentialRampToValueAtTime(f1,t+d);a.gain.setValueAtTime(.0001,t);a.gain.exponentialRampToValueAtTime(g,t+.012);a.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(a).connect(AC.destination);o.start(t);o.stop(t+d+.03)};
const TIK=(g,f)=>{if(!on()||!nz)return;const t=AC.currentTime,b=AC.createBufferSource(),q=AC.createBiquadFilter(),a=AC.createGain();b.buffer=nz;q.type='bandpass';q.frequency.value=f;q.Q.value=2;a.gain.setValueAtTime(g,t);a.gain.exponentialRampToValueAtTime(.0001,t+.05);b.connect(q).connect(a).connect(AC.destination);b.start(t,Math.random()*.5);b.stop(t+.06)};
const sFlick=k=>{TIK(.22*k,1900);SND(170,380+240*k,.14,.2*Math.min(1.2,k),'triangle')},
 sPerf=()=>{SND(880,900,.2,.11,'sine',.03);SND(1320,1340,.28,.09,'sine',.1)},
 sLand=k=>{SND(150,70,.1,.16*k);TIK(.07*k,800)},
 sGone=()=>{SND(520,1700,.55,.1,'sine')};
/* gorro de Papá Noel (misma forma que en el logo) */
const HR=new Path2D('''+json.dumps(H['red'])+'''),HF=new Path2D('''+json.dumps(H['fold'])+'''),HB=new Path2D('''+json.dumps(H['band'])+'''),HP=new Path2D('''+json.dumps(H['pom'])+'''),HL=new Path2D('M-0.55 -1.42 C-0.4 -1.68 -0.15 -1.78 0.05 -1.78');
let hatR=7,hatW=0;
const hat=(cx,cy,Rp,sx,sy,rot)=>{x.save();x.translate(cx,cy);x.scale(sx,sy);x.translate(0,-.85*Rp);x.rotate(rot*Math.PI/180);x.translate(0,.85*Rp);x.scale(Rp,Rp);
 x.lineJoin='round';x.lineCap='round';x.strokeStyle=INK;x.lineWidth=.1;
 let g=x.createRadialGradient(-.29,-1.64,0,-.29,-1.64,1.45);g.addColorStop(0,'#f0605a');g.addColorStop(.55,'#d63a3a');g.addColorStop(1,'#a8262d');x.fillStyle=g;x.fill(HR);x.stroke(HR);
 x.globalAlpha=.45;x.strokeStyle='#8f1f27';x.lineWidth=.06;x.stroke(HF);x.globalAlpha=.6;x.strokeStyle='#ff8f86';x.lineWidth=.08;x.stroke(HL);x.globalAlpha=1;
 const w=(cx2,cy2,r)=>{const q=x.createRadialGradient(cx2,cy2,0,cx2,cy2,r);q.addColorStop(0,'#fff');q.addColorStop(.6,'#f6f4ee');q.addColorStop(1,'#d9dfe5');return q};
 x.strokeStyle=INK;x.lineWidth=.1;x.fillStyle=w(-.25,-.95,1.6);x.fill(HB);x.stroke(HB);x.fillStyle=w('''+f"{H['pc'][0]-.05},{H['pc'][1]-.06},.32"+''');x.fill(HP);x.stroke(HP);x.restore()};
/* nieve dentro del círculo */
const SN=[];if(XM){const g=$('lgS');for(let i=0;i<70;i++){const c=document.createElementNS('http://www.w3.org/2000/svg','circle'),r=[2.2,3,3.6,4.4,5.4][i%5];c.setAttribute('r',r);c.setAttribute('opacity',(.5+.45*Math.random()).toFixed(2));g.appendChild(c);SN.push({c,x:Math.random()*600-300,y:Math.random()*440-300,v:14+r*7,ph:Math.random()*6})}}
const snowStep=dt=>{for(const f of SN){f.y+=f.v*dt;f.ph+=dt*1.3;if(f.y>150){f.y=-305;f.x=Math.random()*600-300}f.c.setAttribute('cx',(f.x+Math.sin(f.ph)*9).toFixed(1));f.c.setAttribute('cy',f.y.toFixed(1))}};
'''
rep("const star=(cx,cy,r)=>",snd+"const star=(cx,cy,r)=>")
# lanzar: sonido del dedo
rep("function launch(H,k){v=Math.sqrt(2*G*Math.max(20,H));st='air';tL=now;kL=k;dip=0}",
    "function launch(H,k){v=Math.sqrt(2*G*Math.max(20,H));st='air';tL=now;kL=k;dip=0;sFlick(k);hatW=-14*Math.min(1.3,k)}")
rep("sv.addEventListener('pointerdown',e=>{e.preventDefault();if(gone)return;idle=4;","sv.addEventListener('pointerdown',e=>{e.preventDefault();if(gone)return;idle=4;audio();")
rep("if(pr&&(fall<.22||now-tLand<.09)){const H=Math.max(pr*1.5,H0);pr=H;launch(H,1.25);","if(pr&&(fall<.22||now-tLand<.09)){const H=Math.max(pr*1.5,H0);pr=H;launch(H,1.25);sPerf();")
rep("if(h<=0&&v<0){const iv=-v;h=0;tLand=now;sq=Math.min(1,iv/1500);","if(h<=0&&v<0){const iv=-v;h=0;tLand=now;sq=Math.min(1,iv/1500);sLand(Math.min(1,iv/1400));hatW+=iv/120;")
rep("if(y<-6){gone=1;st='gone';","if(y<-6){gone=1;st='gone';sGone();")
# el gorro se balancea como un muelle
rep("function step(dt){now+=dt;","function step(dt){now+=dt;if(XM){snowStep(dt);hatW+=(-(hatR-7)*60-hatW*7)*dt;hatR+=hatW*dt*6}")
rep("ball(bx,by,Rp,sx,sy,spin);","ball(bx,by,Rp,sx,sy,spin);if(XM)hat(bx,by,Rp,sx,sy,hatR);")
open('index.html','w',encoding='utf-8').write(s);print('ok',len(s))
