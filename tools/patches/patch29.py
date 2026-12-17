# v1.6: cuatro canciones con el audio original
import base64,re
s=open('v15.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
U='/mnt/user-data/uploads/'
ST=[(.09,19.6),(0,18.28),(0,31.74),(.41,19.85)]
F=[('6704f936-leonworfner_Audio_original_29315172514803804.mp3','Tiger on the Woods (crashed)',1),
   ('0b2b2885-leonworfner_Audio_original_40670256759287265.mp3','Nokie Golf Song',1),
   ('f7bb8d37-ReelAudio-78269.mp3','Mickelson touching your Daughter',1),
   ('0479eb9f-leonworfner_Audio_original_30059069153679501.mp3','Roque Rage',1)]
for i in ('mTiger','mNokie'):
    s,n=re.subn(r'<script type="text/plain" id="%s">[^<]*</script>\n'%i,'',s);assert n==1
tags=''.join('<script type="text/plain" id="mS%d">%s</script>\n'%(k,base64.b64encode(open(U+f,'rb').read()).decode()) for k,(f,_,_) in enumerate(F))
i=s.index('<script type="application/json" id="campoA">');s=s[:i]+tags+s[i:]
r("const SONG=[{id:'mTiger',t:'Tiger on the Woods (crashed)',L:1924363/44100},{id:'mNokie',t:'Nokie Golf Song',L:1899692/44100}];",
  "const SONG=["+','.join("{id:'mS%d',t:%s,s:%s,e:%s,L:20}"%(k,repr(t),ST[k][0],ST[k][1]) for k in (1,0,3,2) for _,t,g in [F[k]])+"];")
m=re.search(r"async function music\(skip\).*?\nconst nextSong=",s,re.S);assert m
M="""async function music(skip,pl){songUI();if(!AC||mBusy)return;if(!cfg.mus){if(mS_){const o=mS_;mS_=null;o.g.gain.setTargetAtTime(0,AC.currentTime,.12);o.s.stop(AC.currentTime+.8)}return}if(mS_&&!skip)return;
 mBusy=1;try{const q=SONG[mN];if(!q.b){const t=atob($(q.id).textContent),u=new Uint8Array(t.length);for(let i=0;i<t.length;i++)u[i]=t.charCodeAt(i);q.b=await new Promise((y,n)=>AC.decodeAudioData(u.buffer,y,n));q.L=Math.min(q.e,q.b.duration)-q.s}
  if(!cfg.mus)return;if(!mG){mG=AC.createGain();mG.gain.value=.0001;mG.connect(AC.destination);mLv=-1}
  const n=AC.currentTime,o=mS_,c=AC.createBufferSource(),g=AC.createGain(),X=o?XF:.9;c.buffer=q.b;g.gain.setValueAtTime(0,n);g.gain.setValueCurveAtTime(cvF(1),n,X);c.connect(g).connect(mG);c.start(n,q.s,q.L);
  if(o){const v0=o.g.gain.value,G=o.g.gain;(G.cancelAndHoldAtTime||G.cancelScheduledValues).call(G,n);G.setValueCurveAtTime(cvF(0).map(x=>x*v0),n,XF);o.s.stop(n+XF+.1)}mS_={s:c,g,end:n+q.L,pl:pl||1}}catch(e){}finally{mBusy=0}}
const XF=2,cvF=u=>Float32Array.from({length:48},(_,i)=>{const x=i/47;return u?Math.sin(x*Math.PI/2):Math.cos(x*Math.PI/2)});
const nextSong="""
s=s[:m.start()]+M+s[m.end():]
r("if(AC.currentTime>mEnd&&!mBusy)nextSong()}","if(AC.currentTime>mS_.end-XF&&!mBusy){mS_.pl<2?music(1,mS_.pl+1):nextSong()}}")
r("Banda sonora: dos temas en bucle que se van turnando cada dos vueltas","Banda sonora: cuatro temas en bucle que se van turnando cada dos vueltas")
open('index.html','w').write(s)
