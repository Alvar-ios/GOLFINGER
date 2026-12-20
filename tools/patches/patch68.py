import json,sys,importlib
sys.path.insert(0,'i18n')
import en1,en2,pat
importlib.reload(en1);importlib.reload(en2);importlib.reload(pat)
D={**en1.D1,**en2.D2}
try:
    import en3;D.update(en3.D3)
except ImportError: pass
s=open('v67.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
js=open('i18n/tr.js').read().replace('/*DICT*/{}',json.dumps(D,ensure_ascii=False)).replace('/*PAT*/[]',json.dumps(pat.PAT,ensure_ascii=False))
rep('</head><body>','</head><body><script id="i18n">'+js+'</script>')
rep('<html lang="es">','<html lang="en">')
rep("tee:'amarillas',wind:1,eq:{","tee:'amarillas',wind:1,lang:'en',eq:{")
rep("cfg[k]=k==='assist'||k==='unit'?v:+v;","cfg[k]=k==='assist'||k==='unit'||k==='lang'?v:+v;")
rep("hint();save();fxUI()}\nconst mouse=","window.I18N&&I18N.set(cfg.lang||'en');hint();save();fxUI()}\nconst mouse=")
rep('<div><span>Música</span>','<div><span>Idioma</span><div class="seg" data-k="lang"><button type="button" value="en">English</button><button type="button" value="es">Español</button></div></div>\n    <div><span>Música</span>')
rep("row('Recorrido',sg('c'","row('Hoyos a jugar',sg('c'")
import re
m=re.search(r'<meta name="claude:search" content="([^"]*)"',s)
s=s.replace(m[1],"Golfinger, a cartoon-style 3D golf game you play with your finger or mouse: take the club back and sweep through the ball. Play all 18 holes of Centro Nacional de Golf in Madrid and of Real Golf de Pedreña, single holes or full rounds with a scorecard, plus range, chip and putt practice. Cartoon golf with lakes, bunkers and rough.",1)
open('index.html','w').write(s)
print('ok',len(D),len(s))
