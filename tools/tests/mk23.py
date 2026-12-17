s=open('/home/claude/golf/v12.html').read()
i=s.index("const MOD={};");j=s.index("/* vuelve a montar palos y ropa cuando algo cambia */")
s=s[:i]+open('/home/claude/golf/clubs3.js').read()+s[j:]
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("JSON.stringify([cfg.set,cfg.eq,cfg.ch])","JSON.stringify([cfg.eq,cfg.ch])")
r("tbKey_=1;buildClubs(cfg.set||0);buildMan()}","tbKey_=1;const f=Object.keys(FAM).filter(q=>famN[q]!==cfg.eq[q]);f.forEach(q=>famN[q]=cfg.eq[q]);if(f.length)buildClubs(f);const m=JSON.stringify(cfg.ch);if(m!==famN.ch){famN.ch=m;buildMan()}}")
r("let setN='';","let setN='';const famN={};")
r("dark?M.ca[1]:c.kind==='wedge'?cfg.eq.wedge==='rust'?'#c4713d':'#dbe6ec':cfg.eq.iron==='blade'?'#e2ecf1':FCOL[M.ir]","dark?'#3a4248':c.kind==='wedge'&&cfg.eq.wedge==='rust'?'#a08c7e':'#d3dae0'")
r("ln=dark?M.a:'#16324a66'","ln=dark?'#a7b2ba':'#16324a66'")
r("if(o.material){if(o.material.map)o.material.map.dispose();o.material.dispose()}});g.remove(c)","if(o.material&&o.material.map)o.material.map.dispose()});g.remove(c)")
open('/home/claude/golf/p23.html','w').write(s)
