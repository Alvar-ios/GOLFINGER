from hl import *
import json,urllib.request,urllib.error
H={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'};CALLS=[];OFF=[0]
def rt(r):
    q=r.request
    if OFF[0]:r.abort();return
    if q.method=='OPTIONS':r.fulfill(status=200,headers=H);return
    t=time.time();rq=urllib.request.Request(q.url,data=(q.post_data or '{}').encode(),headers={'apikey':q.headers.get('apikey',''),'Content-Type':'application/json'},method='POST')
    try:
        with urllib.request.urlopen(rq,timeout=20) as a:s,bd=a.status,a.read()
    except urllib.error.HTTPError as e:s,bd=e.code,e.read()
    f=q.url.split('golf_')[-1];CALLS.append((f,s,round(time.time()-t,2),len(q.post_data or ''),len(bd)))
    if s>=400:print('   API',f,s,bd[:200])
    try:r.fulfill(status=s,headers={**H,'content-type':'application/json'},body=bd)
    except Exception:pass
def mk2(b,w=390,h=780,url=''):
    c=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True);pg=c.new_page()
    pg.on('console',lambda m:errs.append(m.text[:300]) if m.type in('error','warning') and 'stall' not in m.text else None);pg.on('pageerror',lambda e:errs.append('PE '+str(e)+(e.stack or '')[:400]))
    pg.route('**/fonts.g*/**',lambda r:r.abort());pg.route('**/cdn.jsdelivr.net/**',lambda r:r.fulfill(path='node_modules/three/build/three.min.js',content_type='text/javascript'));pg.route('**/*.supabase.co/**',rt)
    ld(pg,url);return pg
def ld(pg,url=''):
    pg.goto('http://127.0.0.1:8765/index.html'+url,wait_until='domcontentloaded');pg.wait_for_function('window.lab',timeout=60000)
    pg.evaluate('lab.pause(1);window.R0=lab.ren.render;Promise.all(["A","B","C","D","E","P","Q","R"].map(k=>lab.loadTile(k))).then(()=>1)');pg.evaluate("document.body.classList.remove('new')")
def fast(pg,t,dt=1/30):pg.evaluate("([n,d])=>{lab.ren.render=()=>{};for(let i=0;i<n;i++)lab.frame(d);lab.ren.render=R0;lab.frame(d)}",[max(1,round(t/dt)),dt])
SHOT="""(e)=>{const L=lab;L.ren.render=()=>{};if(L.S.ph==='aim')L.toAddr();for(let i=0;i<16;i++)L.frame(.05);
  const putt=L.cfg.club===9,D=Math.hypot(L.cupL.x,L.cupL.z);let sp=1,bs=1,lr=0;
  if(L.sh()){bs=Math.min(1,L.bsAt(D+(putt?.25:0)));bs=Math.max(.03,bs+.02*e*(Math.random()-.5)*2);lr=.45*e*(Math.random()-.5)}
  else{const car=Golf.CLUBS[L.cfg.club].carry*Golf.YD;if(D<car*.98&&D>30)sp=Math.max(.3,Math.pow(D*.95/car,.72))}
  const x=e*(Math.random()-.5);L.hit(bs,sp*(1+.1*x),x*(L.sh()?3:6),x*(L.sh()?.5:.9),lr);let k=0;while((L.S.ph==='hit'||L.S.ph==='fly')&&k++<1500)L.frame(1/30);L.ren.render=R0;return[L.S.ph,L.RD.n]}"""
def shot(pg,e=.6):
    """un golpe; deja la pantalla en rp si toca ver a los demás"""
    r=pg.evaluate(SHOT,e);t=time.time()
    while pg.evaluate("lab.S.ph==='rp'&&!lab.RP") and time.time()-t<6:zz(.05)
    return pg.evaluate("[lab.S.ph,lab.RD.n,lab.RP&&lab.RP.L.length]")
def skip(pg):
    n=0
    while pg.evaluate("lab.S.ph==='rp'") and n<400:fast(pg,.5);n+=1
    return n*.5
def hole(pg,e=.6,see=False):
    L=[]
    for _ in range(40):
        s=shot(pg,e);L.append(s)
        if s[0]=='rp':
            if see:L[-1].append(skip(pg))
            else:pg.evaluate("document.getElementById('rpA').onclick()")
        if pg.evaluate("lab.S.ph")=='end':break
    zz(.8);return L
def txt(pg,s):return pg.evaluate("s=>document.querySelector(s).innerText.replace(/\\n+/g,' | ')",s)
def img(pg,n):pg.screenshot(path=f'shots/{n}.png')
_PG=[]
def zz(t):_PG[-1].wait_for_timeout(t*1000)
_mk2=mk2
def mk2(b,w=390,h=780,url=''):
    pg=_mk2(b,w,h,url);_PG.append(pg);return pg
