s=open('v35.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70])
    s=s.replace(a,b)
B=open('/home/claude/imp/golpes.b64').read()
# 1) 8 real pure strikes, 16-bit PCM 32 kHz, 0.5 s each
rep('<script id="phys">','<script type="text/plain" id="golpesD">'+B+'</script>\n<script id="phys">')
# 2) synth: less boom (the hollow, deep part), cleaner low end
rep("loA=(pure?1.22:1-.50*ms)*(thin?.35:1)","loA=(pure?.85:.75-.40*ms)*(thin?.35:1)")
rep("const f0=put?360:pure?520:430,f1=put?210:pure?172:185","const f0=put?520:pure?900:760,f1=put?300:pure?330:300")
rep("*(.35+.65*p)*(put?.8:.62);let ph=0;","*(.35+.65*p)*(put?.6:.40);let ph=0;")
rep(" /* saturación suave y eco del campo",
 " /* fuera graves que suenan a hueco */\n {const fc=put?170:320,w=fc*two,al=Math.sin(w)/1.4142,cw=Math.cos(w),a0=1+al,b0=(1+cw)/2/a0,b1=-(1+cw)/a0,a1=-2*cw/a0,a2=(1-al)/a0;let x1=0,x2=0,y1=0,y2=0;for(let n=0;n<Q;n++){const s0=x[n],y=b0*s0+b1*x1+b0*x2-a1*y1-a2*y2;x2=x1;x1=s0;y2=y1;y1=y;x[n]=y}}\n /* saturación suave y eco del campo")
# 3) new sHit: real strike sample + synth, and the swoosh
a=s.index("function sHit(c,p,q,L,pure){if(!on())return;try{const[a,b_]=impact(");b=s.index("s.connect(g).connect(AC.destination);s.start();",a)
old=s[a:b+len("s.connect(g).connect(AC.destination);s.start();")]
new=r'''/* Golpes reales: ocho impactos puros grabados (0,5 s, 32 kHz). Puro: suena la grabación tal cual; cuanto peor el contacto,
   más apagada la grabación y más se oye el sintetizado (vibración, golpe sordo). */
let GOLPES=null,gLast=-1;
function golpes(){if(GOLPES||!AC)return GOLPES;const t=atob($('golpesD').textContent.trim()),N=16000,K=t.length/2/N|0;GOLPES=[];
 for(let k=0;k<K;k++){const B=AC.createBuffer(1,N,32000),d=B.getChannelData(0);for(let i=0;i<N;i++){const j=(k*N+i)*2;let v=t.charCodeAt(j)|t.charCodeAt(j+1)<<8;if(v>32767)v-=65536;d[i]=v/32768}GOLPES.push(B)}return GOLPES}
/* Swoosh: el palo cortando el aire. Sube con la velocidad del dedo en la bajada y se va tras el impacto */
let SWH=null;
function swMk(){const n=AC.currentTime,s=AC.createBufferSource(),f=AC.createBiquadFilter(),h=AC.createBiquadFilter(),g=AC.createGain();s.buffer=nz;s.loop=true;f.type='bandpass';f.Q.value=1.6;f.frequency.value=600;h.type='highpass';h.frequency.value=350;g.gain.value=0;s.connect(f).connect(h).connect(g).connect(AC.destination);s.start(n,Math.random()*.5);return{s,f,g}}
function swStart(){if(!on()||putt())return;swStop();try{SWH=swMk()}catch(e){SWH=null}}
function swUpd(v){if(!SWH)return;const n=AC.currentTime,k=clamp(v/1.05);SWH.g.gain.setTargetAtTime(.36*k*k*(sh()?.5:1),n,.02);SWH.f.frequency.setTargetAtTime(500+2400*k,n,.025)}
function swStop(){if(!SWH)return;try{const n=AC.currentTime;SWH.g.gain.cancelScheduledValues(n);SWH.g.gain.setTargetAtTime(0,n,.05);SWH.s.stop(n+.5)}catch(e){}SWH=null}
function swHit(p,pure,c){if(!on()||c.kind==='putt')return;try{const o=SWH||swMk();SWH=null;const n=AC.currentTime,G=o.g.gain,F=o.f.frequency,k=Math.pow(p,1.3)*(c.kind==='wood'?1.15:c.kind==='wedge'?.85:1)*(sh()?.5:1)*(pure?1.1:.9);
 (G.cancelAndHoldAtTime||G.cancelScheduledValues).call(G,n);G.setTargetAtTime(.30*k,n,.008);G.setTargetAtTime(0,n+.03,.065);
 (F.cancelAndHoldAtTime||F.cancelScheduledValues).call(F,n);F.setTargetAtTime(2900*(.6+.4*p),n,.01);F.setTargetAtTime(1000,n+.045,.10);o.s.stop(n+.6)}catch(e){}}
function sHit(c,p,q,L,pure){if(!on())return;const put=c.kind==='putt';swHit(p,pure,c);try{const[a,b_]=impact(AC.sampleRate,{id:c.id,kind:c.kind,v:c.g.id,p,pure,miss:q,lie:L,thin:res.thin>.3,fat:res.fat>.3}),B=AC.createBuffer(2,a.length,AC.sampleRate);B.copyToChannel(a,0);B.copyToChannel(b_,1);
 const Gs=!put&&golpes(),sd=L==='sand',wd=c.kind==='wood',m=pure?0:clamp(q*1.4);let wS=1;
 if(Gs&&Gs.length){let k;do{k=Math.random()*Gs.length|0}while(k===gLast&&Gs.length>1);gLast=k;const r=AC.createBufferSource(),lp=AC.createBiquadFilter(),hs=AC.createBiquadFilter(),gr=AC.createGain();r.buffer=Gs[k];
  r.playbackRate.value=({DR:1.16,'3W':1.12,HY:1.05,'5I':.97,'7I':1,'8I':1.01,'9I':1.02,PW:1.04,SW:1.06}[c.id]||1)*(1+(Math.random()-.5)*.04);
  lp.type='lowpass';lp.Q.value=.5;lp.frequency.value=(sd?1400:L==='rough'?3400:pure?16000:9000-6800*m)*(sh()?.5+.5*p:1);hs.type='highshelf';hs.frequency.value=3500;hs.gain.value=wd?5:0;
  gr.gain.value=.85*(.40+.60*p)*(pure?1:.9-.45*m)*(sd?.35:L==='rough'?.75:1)*(res.fat>.3?.55:1)*(wd?.78:1);r.connect(lp).connect(hs).connect(gr).connect(AC.destination);r.start();
  wS=sd?1:pure?(wd?.4:.16):(.40+.60*m)*(wd?1:.8)}
 const s=AC.createBufferSource(),g=AC.createGain();s.buffer=B;g.gain.value=.95*wS;s.connect(g).connect(AC.destination);s.start();'''
s=s[:a]+new+s[b+len("s.connect(g).connect(AC.destination);s.start();"):]
# 4) hooks in the swing
rep("else if(!S.turn&&S.x<S.max-.04){S.turn=1;","else if(!S.turn&&S.x<S.max-.04){S.turn=1;swStart();")
rep(" meters(S.max,live(t))}"," {const lv=live(t);meters(S.max,lv);swUpd(lv)}}")
rep("function calmClub(){","function calmClub(){swStop();")
rep("if(res.whiff){$('imp').classList.remove('on');","if(res.whiff){swHit(p,0,c);$('imp').classList.remove('on');")
rep("puff('lowpass',380,.13,.10+.16*deep);tone(95,48,.09,.10+.10*deep);","puff('bandpass',700,.09,.05+.08*deep,.7);")
open('index.html','w',encoding='utf-8').write(s);print('ok')
