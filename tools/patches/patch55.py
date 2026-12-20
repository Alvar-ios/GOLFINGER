s=open('v54.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90])
    s=s.replace(a,b)
PF=r'''/* telemetria ligera de rendimiento (anonima) */
const PFM={h:new Uint16Array(202),n:0,sec:0,long:0,frz:0,mx:0,last:0,sid:Math.random().toString(36).slice(2,10)+Date.now().toString(36),ne:0,seen:{},ver:'p55'};
function pfInfo(){const u=navigator.userAgent,o=/iPhone|iPad|iPod/.test(u)?'iOS':/Android/.test(u)?'Android':/Windows/.test(u)?'Windows':/Mac/.test(u)?'macOS':/Linux/.test(u)?'Linux':'?',b=/Edg\//.test(u)?'Edge':/OPR\//.test(u)?'Opera':/CriOS|Chrome\//.test(u)?'Chrome':/FxiOS|Firefox\//.test(u)?'Firefox':/Safari\//.test(u)?'Safari':'?';
 let m=0;try{m=Math.round(performance.memory.usedJSHeapSize/1048576)}catch(e){}
 return {dev:matchMedia('(pointer:coarse)').matches?'movil':'pc',os:o,br:b,scr:innerWidth+'x'+innerHeight+'@'+(window.devicePixelRatio||1).toFixed(1).replace('.0',''),ver:PFM.ver,course:(typeof cfg!=='undefined'&&cfg.campo==='p')?'p':'n',mem:m,sid:PFM.sid}}
function pfSend(o){try{fetch(API+'perf',{method:'POST',keepalive:true,headers:{apikey:KEY,'Content-Type':'application/json'},body:JSON.stringify({p:o})}).catch(()=>{})}catch(e){}}
function pfFlush(min){try{if(PFM.sec<min||PFM.n<30)return;const n=PFM.n,H=PFM.h;let c=0,p95=0;const lim=n*.95;for(let i=0;i<202;i++){c+=H[i];if(c>=lim){p95=i;break}}
 const o=pfInfo();o.kind='perf';o.secs=Math.round(PFM.sec/1000);o.frames=n;o.fps_avg=Math.round(n*10000/PFM.sec)/10;o.fps_p5=Math.round(10000/Math.max(8,p95))/10;o.fps_min=Math.round(10000/Math.max(8,PFM.mx))/10;o.long_n=PFM.long;o.freeze_n=PFM.frz;
 PFM.h.fill(0);PFM.n=0;PFM.sec=0;PFM.long=0;PFM.frz=0;PFM.mx=0;pfSend(o)}catch(e){}}
function PF(t){const l=PFM.last;PFM.last=t;if(!l||document.hidden)return;const d=t-l;if(d>1500)return;PFM.n++;PFM.sec+=d;PFM.h[Math.min(201,Math.round(d))]++;if(d>PFM.mx)PFM.mx=d;if(d>50)PFM.long++;if(d>200)PFM.frz++;if(PFM.sec>=60000)pfFlush(0)}
document.addEventListener('visibilitychange',()=>{if(document.hidden){pfFlush(8000);PFM.last=0}else PFM.last=0});addEventListener('pagehide',()=>pfFlush(8000));
function pfErr(m,src){try{m=String(m||'').slice(0,300);if(!m||/ResizeObserver|Script error\.?$/.test(m))return;const k=m.slice(0,80);if(PFM.seen[k]||PFM.ne>=5)return;PFM.seen[k]=1;PFM.ne++;const o=pfInfo();o.kind='error';o.msg=m;o.src=String(src||'').replace(/^https?:\/\/[^/]+/,'').slice(0,160);pfSend(o)}catch(e){}}
addEventListener('error',e=>pfErr(e.message,(e.filename||'')+':'+(e.lineno||0)));addEventListener('unhandledrejection',e=>pfErr('promesa: '+((e.reason&&e.reason.message)||e.reason),''));
'''
rep("let last=0,run=true;function loop(t){if(run){",PF+"let last=0,run=true;function loop(t){if(run){PF(t);")
open('index.html','w',encoding='utf-8').write(s)
