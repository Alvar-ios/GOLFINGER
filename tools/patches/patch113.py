# patch113: el puesto mundial en inglés, con # (salía «1th»)
s=open('/home/claude/golf/v113.html',encoding='utf-8').read()
a="`Vuelta: ${o.rpos}.º del mundo desde negras.`";assert s.count(a)==1
s=s.replace(a,"LX(`Vuelta: ${o.rpos}.º del mundo desde negras.`,`Round: #${o.rpos} in the world from the black tees.`)")
open('/home/claude/golf/index.html','w',encoding='utf-8').write(s);print(len(s))
