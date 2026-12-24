# patch103: dentro de la app de iPhone, la Navidad va por fechas (no se puede apagar cambiando la web) y el campo de prácticas no lleva la voz de elBokeron
s=open('/home/claude/golf/v103.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:160]);s=s.replace(a,b)
rep("const NAVIDAD_ACTIVA=true;","const NAVIDAD_ACTIVA=true&&(!window.GAPP||(d=>d.getMonth()===11||d.getMonth()===0&&d.getDate()<8)(new Date())); /* en la app va por fechas: del 1 de diciembre al 7 de enero */")
rep("const RETO_ACTIVO=true;","const RETO_ACTIVO=true&&NAVIDAD_ACTIVA;")
rep("function bkCheck(){if(EX||","function bkCheck(){if(window.GAPP||EX||")
open('/home/claude/golf/index.html','w',encoding='utf-8').write(s);print(len(s))
