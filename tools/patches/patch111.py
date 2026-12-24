# patch111: los trofeos de vuelta de 18 y de bajo par también salen de lo que ya hay en el perfil (la 110 está pendiente: amistades y torneos)
s=open('/home/claude/golf/v111.html',encoding='utf-8').read()
a="tope('drive',s.drive_max||0);const n=trMira(1);"
assert s.count(a)==1
s=s.replace(a,"tope('drive',s.drive_max||0);if(s.best18)tope('vu18',1);if((s.recent||[]).some(q=>(q.c==='c'||q.c==='r')&&q.d<0))tope('bajo',1);const n=trMira(1);")
open('/home/claude/golf/index.html','w',encoding='utf-8').write(s);print(len(s))
