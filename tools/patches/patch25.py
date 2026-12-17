s=open('p24.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
i=s.index("function sHit(k,p,q,L){");j=s.index("/* ---------- Centro Nacional: terreno",i)
s=s[:i]+open('snd.js').read()+"\n"+s[j:]
r("sHit(c.kind,p,q,lieOn()?lie:'');if(pure&&sty==='range'){tone(1568,1568,.35,.05,'sine',.05);tone(2093,2093,.45,.045,'sine',.11)}","sHit(c,p,Math.min(1,Math.hypot(res.es||0,(res.high||0)*c.g.hi*.5)),lieOn()?lie:c.tee?'tee':'fairway',pure);")
# primera síntesis en frío: se calienta al activar el audio
r("function sHit(c,p,q,L,pure){","setTimeout(()=>{for(let i=0;i<2;i++)impact(44100,{id:'7I',kind:'iron',v:'cav',p:1,pure:!i,miss:.5*i,lie:'fairway'})},2500);\nfunction sHit(c,p,q,L,pure){")
# rusty más contenido
r("rust:{carry:.94,spin:1.22}","rust:{carry:.965,spin:1.07}")
r("k==='putt'?.07:.036","k==='putt'?cfg.eq.putt==='blade'?.045:.07:.036");r("k==='putt'?.02:-.022","k==='putt'?cfg.eq.putt==='blade'?-.004:.02:-.022")
r("window.lab={","window.lab={impact,get AC2(){return AC},")
open('index.html','w').write(s)
