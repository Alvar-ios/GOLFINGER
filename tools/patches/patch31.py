s=open('index.html',encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
r("function newMatch(g){const o=Object.assign({c:'a',hole:1,fmt:'stroke',pairs:false,wind:2,swing:'mid'}",
  "function newMatch(g){const o=Object.assign({c:'a',hole:1,fmt:'stroke',pairs:false,wind:2,swing:'mid',hcp:false}")
r("${row('Dificultad del swing',sg('swing',[['easy','Fácil'],['mid','Normal'],['real','Real']],o.swing))}",
  "${row('Dificultad del swing',sg('swing',[['easy','Fácil'],['mid','Normal'],['real','Real']],o.swing))}${row('Hándicap',sg('hcp',[[false,'Sin'],[true,'Con']],o.hcp))}")
r("o[d.o]=d.o==='pairs'?d.x==='true':d.o==='wind'?+d.x:d.x;",
  "o[d.o]=d.o==='pairs'||d.o==='hcp'?d.x==='true':d.o==='wind'?+d.x:d.x;")
r("p_wind:o.wind,p_swing:o.swing});q.onclick=null;",
  "p_wind:o.wind,p_swing:o.swing,p_hcp:!!o.hcp});q.onclick=null;")
open('index.html','w',encoding='utf8').write(s);print('ok')
