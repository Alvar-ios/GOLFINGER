import json
s=open('v36.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70])
    s=s.replace(a,b)
B=open('/home/claude/v7/v7.b64').read();Ls=json.load(open('/home/claude/v7/v7.json'))
rep('<script type="text/plain" id="golpesD">','<script type="text/plain" id="golpesV">'+B+'</script>\n<script type="text/plain" id="golpesD">')
rep("function sHit(c,p,q,L,pure){",'''/* Sonidos de referencia que eligió Álvaro (32 kHz, 16 bits, el impacto a los 25 ms):
   0 driver puro, 1-3 madera pura más aguda, 4-5 driver bien dado, 6 hierro puro.
   Cada golpe cambia un poco: tono, ecualizador, nivel y una segunda capa mezclada al azar. */
let GV=null;
function golpesV(){if(GV||!AC)return GV;const t=atob($('golpesV').textContent.trim());GV=[];let o=0;for(const N of '''+json.dumps(Ls)+'''){const B=AC.createBuffer(1,N,32000),d=B.getChannelData(0);for(let i=0;i<N;i++){const j=(o+i)*2;let v=t.charCodeAt(j)|t.charCodeAt(j+1)<<8;if(v>32767)v-=65536;d[i]=v/32768}o+=N;GV.push(B)}return GV}
const vR=(a,b)=>a+Math.random()*(b-a),vP=a=>a[Math.random()*a.length|0];
function layer(buf,rate,gain,lp,dl=0){const n=AC.currentTime,r=AC.createBufferSource(),pk=AC.createBiquadFilter(),hs=AC.createBiquadFilter(),lo=AC.createBiquadFilter(),g=AC.createGain();r.buffer=buf;r.playbackRate.value=rate*vR(.97,1.03);
 pk.type='peaking';pk.frequency.value=vR(1400,5200);pk.Q.value=1.3;pk.gain.value=vR(-3.5,3.5);hs.type='highshelf';hs.frequency.value=6000;hs.gain.value=vR(-2,2);lo.type='lowpass';lo.Q.value=.5;lo.frequency.value=lp;g.gain.value=gain*vR(.85,1.1);
 r.connect(pk).connect(hs).connect(lo).connect(g).connect(AC.destination);r.start(n+dl,vR(0,.004))}
function sHit(c,p,q,L,pure){''')
a=s.index(" const Gs=!put&&golpes(),sd=L==='sand'");b=s.index("const s=AC.createBufferSource(),g=AC.createGain();s.buffer=B;g.gain.value=.95*wS;s.connect(g).connect(AC.destination);s.start();",a)
old=s[a:b]
inner=old[old.index(" if(Gs&&Gs.length){")+1:]
new=''' const Gs=!put&&golpes(),V=!put&&golpesV(),sd=L==='sand',wd=c.kind==='wood',m=pure?0:clamp(q*1.4);let wS=1,dS=0;
 const lp=(sd?1400:L==='rough'?3400:pure?16000:9000-6800*m)*(sh()?.5+.5*p:1),G0=.85*(.40+.60*p)*(pure?1:.9-.45*m)*(L==='rough'?.75:1)*(res.fat>.3?.55:1);
 if(V&&V.length===7&&!sd){dS=.025;
  if(wd){const dr=c.id==='DR',rt={DR:1,'3W':1.03,HY:1.07}[c.id]||1;
   if(pure){layer(dr?V[0]:vP([V[1],V[2],V[3]]),rt,G0*.9,lp);layer(dr?vP([V[1],V[2],V[3],V[4],V[5]]):vP([V[1],V[2],V[3]]),rt,G0*vR(.12,.3),lp);wS=.06}
   else{layer(vP([V[4],V[5]]),rt*(dr?1:1.04),G0*.9,lp);if(m<.4)layer(vP([V[1],V[2],V[3]]),rt,G0*vR(.08,.2)*(1-2*m),lp);wS=.2+.7*m}}
  else{const rt={'5I':.96,'7I':1,'8I':1.015,'9I':1.03,PW:1.05,SW:1.08}[c.id]||1;
   if(pure){layer(V[6],rt,G0*.9,lp);if(Gs&&Gs.length)layer(vP(Gs),rt,G0*vR(.07,.18),lp,.021);wS=.07}
   else{if(!Gs||Math.random()<.5)layer(V[6],rt,G0*.85,lp);else layer(vP(Gs),rt,G0*.85,lp,.021);wS=(.40+.60*m)*.8}}}
 else '''+inner
s=s[:a]+new+s[b:]
rep("const s=AC.createBufferSource(),g=AC.createGain();s.buffer=B;g.gain.value=.95*wS;s.connect(g).connect(AC.destination);s.start();",
    "const s=AC.createBufferSource(),g=AC.createGain();s.buffer=B;g.gain.value=.95*wS;s.connect(g).connect(AC.destination);s.start(AC.currentTime+dS);")
open('index.html','w',encoding='utf-8').write(s);print('ok')
