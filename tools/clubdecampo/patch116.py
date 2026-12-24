# patch116: las 4 teselas del Club de Campo pasan a campos/cc/*.json y se bajan solo al elegir el campo (modo pruebas «cc»)
import re,os
R='/home/claude/golf/';s=open(R+'ok115.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:110]);s=s.replace(a,b)
os.makedirs(R+'campos/cc',exist_ok=True)
for k in('KK','KL','KM','KN'):
    m=re.search(r'<script type="application/json" id="campo'+k+r'">([\s\S]*?)</script>\n?',s);open(R+f'campos/cc/{k}.json','w').write(m.group(1));s=s[:m.start()]+s[m.end():]
rep("loadTile=k=>TB_[k]??=(async()=>{const d=JSON.parse($('campo'+k).textContent)","loadTile=k=>TB_[k]??=(async()=>{const e_=$('campo'+k),d=e_?JSON.parse(e_.textContent):await fetch('campos/cc/'+k+'.json?v=1').then(r=>{if(!r.ok)throw Error('tesela');return r.json()})")
open(R+'index.html','w',encoding='utf-8').write(s);print('ok',len(s))
